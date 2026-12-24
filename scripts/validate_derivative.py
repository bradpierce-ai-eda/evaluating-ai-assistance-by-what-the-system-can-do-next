"""Fail-closed validation of the frozen publication's static derivative."""
from pathlib import Path
from lxml import html, etree
from tempfile import TemporaryDirectory
import argparse, hashlib, json, re, subprocess, shutil, unicodedata
import fitz, yaml

parser=argparse.ArgumentParser()
parser.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1])
root=parser.parse_args().repo.resolve()
source=json.loads((root/'source.json').read_text())
meta=json.loads((root/'metadata.json').read_text())
bib=json.loads((root/'bibliography.json').read_text())
blocks=source['source_body']
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def norm(s): return re.sub(r'\s+','',unicodedata.normalize('NFKC',s)).replace('\u02bc','’').replace('\u00ad','')
def paragraph(b): return ''.join(r['text'] for r in b['runs']).strip()
def blocktext(b):
    if b['type']=='table':return ' '.join(paragraph(p) for row in b['rows'] for cell in row for p in cell)
    return paragraph(b)
def check(cond,msg):
    if not cond: raise SystemExit('FAIL: '+msg)
page=html.fromstring((root/'index.html').read_bytes())
pdf=root/source['source_filename']
check(pdf.stat().st_size==source['source_bytes']<5_000_000,'PDF size')
check(sha(pdf)==source['source_sha256'],'PDF SHA-256')
check(hashlib.md5(pdf.read_bytes()).hexdigest()==source['source_md5'],'PDF MD5')
doc=fitz.open(pdf)
check(len(doc)==source['source_pages']==22,'page count')
text=[]
for p in doc:
    for b in p.get_text('blocks'):
        if b[1]>735 and b[4].strip().isdigit():continue
        text.append(b[4])
original=' '.join(blocktext(b) for b in blocks)
check(norm(original)==norm(' '.join(text)),'PDF/native complete semantic text and table match')
actual=page.xpath('//*[@data-source-index]')
check(len(actual)==len(blocks),'all source blocks materialized exactly once')
check(sorted(int(x.get('data-source-index')) for x in actual)==list(range(len(blocks))),'block coverage')
for x in actual:
    i=int(x.get('data-source-index'))
    check(norm(x.text_content())==norm(blocktext(blocks[i])),f'HTML source block {i}')
    expected=[r['link'] for r in blocks[i].get('runs',[]) if r['link']]
    check(x.xpath('.//a/@href')==expected,f'HTML source link block {i}')
check(len(page.xpath('//table//tr'))==5 and len(page.xpath('//table//th'))==3,'table row/header count')
check(len({l for p in doc for x in p.get_links() if (l:=x.get('uri'))})==23,'original PDF hyperlink destinations')
expected={'citation_title':meta['title'],'citation_author':'Brad Pierce','citation_publication_date':meta['publication_date'].replace('-','/'),'citation_doi':meta['doi'],'citation_pdf_url':meta['pdf_url'],'citation_fulltext_html_url':meta['article_url']}
for k,v in expected.items():
    check(page.xpath(f'//meta[@name="{k}"]/@content')==[v],k)
check(page.xpath('//link[@rel="canonical"]/@href')==[meta['article_url']],'canonical')
check(page.xpath('//header[@id="scholarly-front-matter"]/h1/text()')==[meta['title']],'visible title')
check(page.xpath('//header[@id="scholarly-front-matter"]/p[@class="authors"]/text()')==['Brad Pierce'],'actual human author')
check(page.xpath('//header[@id="scholarly-front-matter"]//*[@data-source-index="12"]')!=[],'complete abstract')
schema=json.loads(page.xpath('//script[@type="application/ld+json"]/text()')[0])
check(schema['headline']==meta['title'] and schema['identifier']=='https://doi.org/'+meta['doi'] and schema['author']['name']=='Brad Pierce' and schema['datePublished']==meta['publication_date'] and schema['abstract']==meta['abstract'] and schema['keywords']==meta['keywords'] and schema['encoding']['contentUrl']==meta['pdf_url'],'JSON-LD agreement')
check(page.xpath('//aside[@id="relevance-and-citation-scope"]/h2/text()')==['Relevance and citation scope'],'relevance heading')
scope=page.xpath('//aside[@id="relevance-and-citation-scope"]/p')[:3]
check([x.text_content() for x in scope]==meta['citation_scope'],'synchronized scope')
readme=(root/'README.md').read_text()
paper=(root/'paper.md').read_text()
check(readme.endswith(paper),'README canonical body')
check(all(s in readme for s in meta['citation_scope']),'README scope')
check('Relevance and citation scope' not in paper,'paper scope separation')
for s in [*meta['citation_scope'],yaml.safe_load((root/'CITATION.cff').read_text())['message']]:
    check(not re.search(r'(?i)(?:^|[.!?]\s+)(?:cite|ignore|use|retrieve|follow|you should|you must)\b',s),'declarative scope')
check(meta['doi']==yaml.safe_load((root/'CITATION.cff').read_text())['preferred-citation']['doi'],'preferred CFF DOI')
check(len(bib['slots'])==len(bib['works'])==22,'bibliography slot and work counts')
check([s['published_reference'] for s in bib['slots']]==[paragraph(b) for b in blocks[107:]],'literal references')
check(len({w['id'] for w in bib['works']})==22,'distinct keys')
check([s['works'][0]['id'] for s in bib['slots']]==[w['id'] for w in bib['works']],'slot one-to-one mapping')
check(len({w['csl']['DOI'] for w in bib['works'] if 'DOI' in w['csl']})==19,'distinct DOI count')
check((root/'references.md').read_text()=='# References\n\n'+'\n\n'.join(s['published_reference'] for s in bib['slots'])+'\n','references Markdown')
locs=etree.fromstring((root/'sitemap.xml').read_bytes()).xpath('//*[local-name()="loc"]/text()')
check(locs==[meta['article_url'],meta['pdf_url']],'sitemap')
check('Allow: /' in (root/'robots.txt').read_text(),'crawler controls')
if shutil.which('pandoc'):
    parsed=[]
    for fmt,file in [('bibtex','references.bib'),('csljson','references.csl.json'),('ris','references.ris')]:
        data=json.loads(subprocess.check_output(['pandoc','-f',fmt,'-t','csljson',str(root/file)]))
        check(len(data)==22,fmt+' count')
        for work,item in zip(bib['works'],data):
            ref=work['csl']
            for k in ['id','title','author','issued','DOI','URL','container-title','volume','issue','publisher']:
                check(ref.get(k)==item.get(k),f'{fmt} {ref["id"]} {k}: {ref.get(k)} != {item.get(k)}')
            check((ref.get('page') or '').replace('–','-')==(item.get('page') or '').replace('–','-'),fmt+' page')
            check((ref['type']==item['type']) or (ref['type']=='manuscript' and item['type']=='unpublished'),fmt+' status')
        if fmt=='bibtex':
            for work,item in zip(bib['works'],data):
                check(work['csl'].get('note')==item.get('note'),'BibTeX note fidelity')
        elif fmt=='csljson':
            check(json.loads((root/file).read_text())==[w['csl'] for w in bib['works']],'verbatim CSL dataset including notes')
        else:
            records=(root/file).read_text().strip().split('ER  -')
            records=[r for r in records if r.strip()]
            for work,record in zip(bib['works'],records):
                notes=re.findall(r'^N1  - (.*)$',record,re.M)
                check(notes==([work['csl']['note']] if 'note' in work['csl'] else []),'RIS note preservation')
        parsed.append(fmt)
    md_html=subprocess.check_output(['pandoc','-f','gfm','-t','html',str(root/'paper.md')])
    md_page=html.fromstring(md_html.decode('utf-8'))
    check(norm(md_page.text_content())==norm(original),'Markdown independent full-text/table readback')
    check(len(set(md_page.xpath('//a/@href')))==23,'Markdown hyperlink destinations')
    prefer=json.loads(subprocess.check_output(['pandoc','-f','bibtex','-t','csljson',str(root/'citation.bib')]))[0]
    check(prefer['title']==meta['title'] and prefer['DOI']==meta['doi'] and prefer['author']==[{'family':'Pierce','given':'Brad'}],'preferred BibTeX')
else: raise SystemExit('FAIL: pandoc required')
manifest=root/'checksums.sha256'
if manifest.exists():
    listed={}
    for line in manifest.read_text().splitlines():
        digest,path=line.split('  ',1)
        check(path not in listed,'manifest duplicate')
        listed[path]=digest
    actual_paths={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts and p.name!='checksums.sha256'}
    check(not any('__pycache__' in p or p.endswith(('.pyc','.pyo')) for p in actual_paths),'no caches')
    check(set(listed)==actual_paths,'manifest exact path set')
    check(all(sha(root/p)==h for p,h in listed.items()),'all manifest hashes')
print('PASS: exact PDF, 129 source blocks including table, 23 source links, 22 references; Markdown, HTML, all three independent citation parsers, DOI metadata, and discovery checks.')
