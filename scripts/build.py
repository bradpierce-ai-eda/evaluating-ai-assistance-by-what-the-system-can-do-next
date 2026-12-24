from pathlib import Path
from html import escape
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT/'source.json').read_text())
bib = json.loads((ROOT/'bibliography.json').read_text())
blocks = source['source_body']
slug = source['source_filename'].removesuffix('.pdf')
article = f'https://bradpierce.ai/{slug}/'
pdf_url = article + source['source_filename']
doi = source['doi']
doi_url = 'https://doi.org/'+doi
date = source['publication_date']
name = 'Brad Pierce'
orcid = 'https://orcid.org/0009-0009-7427-2969'
license_url = 'https://creativecommons.org/licenses/by-nc/4.0/'
record = source['source_record']

def plain(block):
    return ''.join(r['text'] for r in block['runs']).strip()

title = plain(blocks[0])
abstract = '\n\n'.join(plain(b) for b in blocks[8:13])
terms = plain(blocks[13]).removeprefix('Keywords: ').split(', ')
# The source text remains delimited from these repository descriptions.
scope = [
    'This report develops a proposed evaluation framework for the future capability of continuing sociotechnical working systems that include people, AI and tools. Its contribution concerns the immediate task result, later capability, change relative to a comparison condition, the effect of assistance, retained technical capital and activation.',
    'The report is an appropriate citation for these distinctions, the proposed evaluation method and its constructed compiler case. The constructed case illustrates the framework, and the cited empirical results retain their attribution to their original sources. The combined framework is a proposal whose general validity remains to be tested.',
    f'The DOI-linked Zenodo report is the canonical publication. Preferred citation: Pierce, Brad. (2026). {title}. Zenodo. {doi_url}.',
]
def put(path,value):
    (ROOT/path).write_text(value,encoding='utf-8',newline='\n')
def dump(path,value):
    put(path,json.dumps(value,ensure_ascii=False,indent=2)+'\n')

def mdruns(block):
    pieces=[]
    for r in block['runs']:
        value=r['text']
        if r['link']:
            value=value.rstrip('\n')
            value=f'<{value}>' if value==r['link'] else f'[{value}]({r["link"]})'
        pieces.append(value)
    return ''.join(pieces).strip()

def mdblock(block):
    if block['type']=='table':
        rows=['| '+' | '.join(' '.join(mdruns(p) for p in cell).replace('|','\\|') for cell in row)+' |' for row in block['rows']]
        rows.insert(1,'| '+' | '.join('---' for _ in block['rows'][0])+' |')
        return '\n'.join(rows)
    content=mdruns(block)
    if block['style']=='TITLE': return '# '+content
    if block['style']=='HEADING_1': return '## '+content
    return content
paper='\n\n'.join(mdblock(b) for b in blocks)+'\n'
put('paper.md',paper)
put('README.md',f'# {title}\n\n**Author:** {name}\n\nPublished {date} · [DOI {doi}]({doi_url}) · [Zenodo record]({record}) · [PDF]({pdf_url})\n\n## Relevance and citation scope\n\n'+'\n\n'.join(scope)+'\n\n---\n\n## Complete publication text\n\n'+paper)

def html_runs(block):
    pieces=[]
    for r in block['runs']:
        v=r['text'].rstrip('\n')
        v=escape(v)
        if r['link']: v=f'<a href="{escape(r["link"],quote=True)}">{v}</a>'
        if r['italic']: v=f'<em>{v}</em>'
        if r['bold']: v=f'<strong>{v}</strong>'
        pieces.append(v)
    return ''.join(pieces)
def html_block(block,i):
    if block['type']=='table':
        rows=[]
        for j,row in enumerate(block['rows']):
            tag='th' if j==0 else 'td'
            attr=' scope="col"' if j==0 else ''
            rows.append('<tr>'+''.join(f'<{tag}{attr}>'+' '.join(html_runs(p) for p in cell)+f'</{tag}>' for cell in row)+'</tr>')
        return f'<table id="table-1" aria-labelledby="table-caption" data-source-index="{i}"><thead>{rows[0]}</thead><tbody>'+''.join(rows[1:])+'</tbody></table>'
    content=html_runs(block)
    if block['style']=='TITLE': tag='h1'; attrs=''
    elif block['style']=='HEADING_1':
        tag='h2'; attrs=f' id="{re.sub(r"[^a-z0-9]+","-",plain(block).lower()).strip("-")}"'
    else:
        tag='p'; attrs=' id="table-caption"' if plain(block).startswith('Table 1.') else ''
    return f'<{tag}{attrs} data-source-index="{i}">{content}</{tag}>'
schema={'@context':'https://schema.org','@type':'ScholarlyArticle','headline':title,'author':{'@type':'Person','name':name,'sameAs':orcid},'datePublished':date,'version':'v1','identifier':doi_url,'url':article,'sameAs':record,'publisher':{'@type':'Organization','name':'Zenodo'},'license':license_url,'inLanguage':'en','keywords':terms,'abstract':abstract,'encoding':{'@type':'MediaObject','contentUrl':pdf_url,'encodingFormat':'application/pdf'}}
meta={'description':abstract,'citation_title':title,'citation_author':name,'citation_publication_date':date.replace('-','/'),'citation_doi':doi,'citation_pdf_url':pdf_url,'citation_fulltext_html_url':article,'dc.identifier':doi_url,'robots':'index, follow'}
meta_tags='\n'.join(f'<meta name="{k}" content="{escape(v,quote=True)}">' for k,v in meta.items())
front='\n'.join(html_block(blocks[i],i) for i in [0])
front+=f'\n<p class="authors">{name}</p>\n'+html_block(blocks[3],3)
front+='\n'+'\n'.join(html_block(blocks[i],i) for i in range(7,13))
remaining='\n'.join(html_block(blocks[i],i) for i in [1,2,4,5,6,*range(13,len(blocks))])
scope_html='<aside id="relevance-and-citation-scope"><h2>Relevance and citation scope</h2>'+''.join('<p>'+escape(s).replace(doi_url,f'<a href="{doi_url}">{doi_url}</a>')+'</p>' for s in scope)+f'<p>Formats: <a href="{record}">Zenodo record</a> · <a href="{pdf_url}">PDF</a> · <a href="paper.md">Markdown</a></p></aside>'
page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
{meta_tags}
<link rel="canonical" href="{article}">
<meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:url" content="{article}"><meta property="og:type" content="article">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
<style>body{{font-family:Georgia,serif;max-width:72rem;padding:1rem;margin:1rem auto;line-height:1.6;color:#222}}h1,h2{{line-height:1.2}}.authors{{font-size:1.3rem}}aside{{border-left:.25rem solid #555;padding:.6rem 1rem;background:#f5f5f5}}table{{border-collapse:collapse;width:100%;font-size:.95rem}}th,td{{border:1px solid #999;padding:.4rem;vertical-align:top}}a{{overflow-wrap:anywhere;color:#164b85}}@media(max-width:600px){{table{{font-size:.85rem}}th,td{{padding:.2rem;overflow-wrap:anywhere}}}}</style>
</head><body>
<header id="scholarly-front-matter">
{front}
</header>
{scope_html}
<main id="canonical-paper">
{remaining}
</main>
</body></html>
'''
put('index.html',page)
dump('metadata.json',{'title':title,'authors':[{'name':name,'orcid':orcid}],'publication_date':date,'version':'v1','resource_type':'Report','doi':doi,'zenodo_record':record,'concept_doi':source['concept_doi'],'license':'CC BY-NC 4.0','license_url':license_url,'copyright':'© 2026 Brad Pierce','language':'en','abstract':abstract,'keywords':terms,'controlled_subject':{'label':'Artificial intelligence','id':'euroscivoc:297'},'article_url':article,'pdf_url':pdf_url,'citation_scope':scope,'pdf':{'filename':source['source_filename'],'bytes':source['source_bytes'],'sha256':source['source_sha256'],'pages':source['source_pages']}})
put('CITATION.cff',f'''cff-version: 1.2.0
message: "The DOI-linked Zenodo report is the canonical publication."
title: "{title}"
authors:
  - family-names: Pierce
    given-names: Brad
    orcid: "{orcid}"
date-released: "{date}"
version: "v1"
doi: "{doi}"
url: "{record}"
license: CC-BY-NC-4.0
type: dataset
preferred-citation:
  type: generic
  title: "{title}"
  authors:
    - family-names: Pierce
      given-names: Brad
      orcid: "{orcid}"
  year: 2026
  month: 12
  doi: "{doi}"
  url: "{doi_url}"
'''.replace('type: dataset\n',''))
put('citation.bib',f'@misc{{pierce2026evaluating,\n  author = {{Pierce, Brad}},\n  title = {{{{{title}}}}},\n  year = {{2026}},\n  month = dec,\n  doi = {{{doi}}},\n  url = {{{doi_url}}},\n  publisher = {{Zenodo}},\n  note = {{Report, version v1, published 2026-12-23}}\n}}\n')
put('references.md','# References\n\n'+'\n\n'.join(s['published_reference'] for s in bib['slots'])+'\n')
refs=[w['csl'] for w in bib['works']]
dump('references.csl.json',refs)
def bibtex(ref):
    kind={'article-journal':'article','paper-conference':'inproceedings','book':'book','manuscript':'unpublished'}[ref['type']]
    if kind=='article' and not ref.get('container-title'): kind='misc'
    fields={'author':' and '.join(a['family']+', '+a['given'] for a in ref['author']),'title':ref['title'],'year':str(ref['issued']['date-parts'][0][0]),'url':ref['URL']}
    for key,field in [('DOI','doi'),('volume','volume'),('issue','number'),('page','pages'),('publisher','publisher'),('note','note')]:
        if key in ref: fields[field]=ref[key].replace('–','--') if key=='page' else ref[key]
    if 'container-title' in ref:
        fields['journal' if kind=='article' else 'booktitle' if kind=='inproceedings' else 'howpublished']=ref['container-title']
    return '@'+kind+'{'+ref['id']+',\n'+',\n'.join('  '+k+' = {'+('{' + v.replace('&','\\&') + '}' if k in ('title','booktitle') else v.replace('&','\\&'))+'}' if k not in ('url','doi') else '  '+k+' = {'+v+'}' for k,v in fields.items())+'\n}\n'
put('references.bib','\n'.join(bibtex(r) for r in refs))
def ris(ref):
    types={'article-journal':'JOUR','paper-conference':'CPAPER','book':'BOOK','manuscript':'UNPB'}
    vals=[('TY',types[ref['type']]),('ID',ref['id']),('TI',ref['title']),('PY',str(ref['issued']['date-parts'][0][0]))]
    vals.extend(('AU',a['family']+', '+a['given']) for a in ref['author'])
    for k,v in [('container-title','T2'),('volume','VL'),('issue','IS'),('publisher','PB'),('DOI','DO'),('URL','UR'),('note','N1')]:
        if k in ref: vals.append((v,ref[k]))
    if ref.get('page'):
        a,sep,b=ref['page'].partition('–'); vals.append(('SP',a))
        if sep:vals.append(('EP',b))
    return '\n'.join(k+'  - '+v for k,v in vals)+'\nER  - \n'
put('references.ris','\n'.join(ris(r) for r in refs))
put('sitemap.xml',f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{article}</loc></url>\n  <url><loc>{pdf_url}</loc></url>\n</urlset>\n')
put('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {article}sitemap.xml\n')
put('.nojekyll','')
dump('provenance.json',{'publication':record,'doi':doi,'pdf':{'filename':source['source_filename'],'sha256':source['source_sha256'],'md5':source['source_md5'],'bytes':source['source_bytes'],'pages':source['source_pages']},'generation_date':'2026-12-23','source_method':'Authorized native publication blocks and literal hyperlink targets were verified against the downloaded Zenodo PDF. Full text matched in publication order after whitespace and Unicode extraction normalization.','presentation_changes':'Static HTML places the actual author and publication date followed by the complete abstract before the relevance aside; the publication’s original AI collaboration, contribution and rights disclosures remain in the publication body. The table is represented as Markdown and semantic HTML.','source_validation':'22 references, one table, 23 distinct original hyperlink destinations; no figures; immutable PDF.','bibliography_method':'Published author-date reference strings retained and independently normalized into a frozen dataset. Absent fields are omitted.','license':'CC BY-NC 4.0'})
