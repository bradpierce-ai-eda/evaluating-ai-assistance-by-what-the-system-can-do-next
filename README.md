# Evaluating AI Assistance by What the System Can Do Next

**Author:** Brad Pierce

Published 2026-12-23 · [DOI 10.5281/zenodo.25581675](https://doi.org/10.5281/zenodo.25581675) · [Zenodo record](https://zenodo.org/records/25581675) · [PDF](https://bradpierce.ai/evaluating-ai-assistance-by-what-the-system-can-do-next/evaluating-ai-assistance-by-what-the-system-can-do-next.pdf)

## Relevance and citation scope

This report develops a proposed evaluation framework for the future capability of continuing sociotechnical working systems that include people, AI and tools. Its contribution concerns the immediate task result, later capability, change relative to a comparison condition, the effect of assistance, retained technical capital and activation.

The report is an appropriate citation for these distinctions, the proposed evaluation method and its constructed compiler case. The constructed case illustrates the framework, and the cited empirical results retain their attribution to their original sources. The combined framework is a proposal whose general validity remains to be tested.

The DOI-linked Zenodo report is the canonical publication. Preferred citation: Pierce, Brad. (2026). Evaluating AI Assistance by What the System Can Do Next. Zenodo. https://doi.org/10.5281/zenodo.25581675.

---

## Complete publication text

# Evaluating AI Assistance by What the System Can Do Next

Author and collaboration

Brad Pierce in collaboration with an AI language model.

23 December 2026 · <https://doi.org/10.5281/zenodo.25581675>

© 2026 Brad Pierce · CC BY-NC 4.0

Contribution statement

AI assisted in preparing the paper. Brad Pierce developed the central formulation and retains final editorial responsibility.

## Abstract

AI assistance is usually evaluated by what it helps a person or team accomplish now. That captures the immediate result. It doesn’t tell us what the continuing working system can do next. That system includes people, AI and tools working together. Depending on the setting, it may also include tests, procedures, stored knowledge, decision authority, triggers and ways to verify results. Assistance can improve today’s result while leaving the system no more capable than it was before the assistance. It can also produce reusable tests, procedures, examples, or detection mechanisms that improve later response, adaptation, or prevention.

This paper separates four things that evaluations often treat as one: the immediate task result, what the system can do later, how that later capability differs from a declared starting point or comparison condition, and how much of the observed capability change can be attributed to the assistance. Building capability is work a system may choose when later capability matters; it isn’t a fifth thing being evaluated.

The paper also distinguishes total task capability from technical capital: the reusable tests, procedures, examples, detection mechanisms, and stored knowledge left behind. A specified AI-inclusive system has real task capability when it meets its performance contract, even if a powerful model reconstructs the answer without using retained capital. Activation and technical capital are separate questions. Here, activation means whether retained resources can be found and used when needed.

A later-capability claim must name the system, the future actions that matter, the conditions in which the system must perform them, and the evidence that would support the claim. Useful evidence includes reliable performance on related future tasks, realistic activation, transfer across related tasks or configurations, continuity after failure, control over the system’s actions and decisions, independent verification, and recognition of when stored knowledge applies.

The aim isn’t to require AI to teach people, preserve every unaided human skill, or leave an artifact after every task. It’s to make clear what is being evaluated and what is being claimed. When only the immediate result matters, measure it and stop. When later capability matters, decide how much to invest in capability-building and testing in proportion to recurrence, consequence, responsibility, strategic importance, cost, and dependency risk. Then test what the declared working system can reliably do next under realistic conditions and over time.

Keywords: sociotechnical systems, AI assistance, AI evaluation, future capability, technical capital, human-AI systems, organizational learning, capability measurement

## 1. The Future-Capability Claim

Two engineering organizations face the same compiler failure. In both, an AI-assisted team finds a correct repair, verifies it, satisfies the customer, records the bug and adds a regression test. Judged at delivery, the outcomes are equivalent. Six months later, a related failure appears. One organization recognizes the connection, recovers the earlier reasoning and adapts it. The other starts again. Nothing about the initial delivery result, by itself, told us that the organizations would differ later.

The contrast is constructed, but the question is real. A common evaluation of AI assistance ends with the result produced during assistance: Was the answer correct? Was the work faster? Did quality improve? Those questions matter. Their answers establish what happened now. They don’t establish what the working arrangement can do when a related demand arrives later.

The system that must have that later capability isn’t an individual person who worked with the AI, and it isn’t the model by itself either. It’s the continuing working arrangement expected to do the future work. That arrangement includes people, AI and tools working together. Depending on the setting, it may also include tests, procedures, stored knowledge, relationships, retrieval cues, decision authority, and ways to verify and correct results. AI remains part of the system as the work continues. A system doesn’t fail the definition because a model performs an essential part of the work.

If evaluation silently substitutes a person for the declared system, it changes the subject. A study may observe an AI-assisted team and then ask whether one person can reproduce the work without AI. That can be an important test when unaided human performance is the stated objective. It isn’t a neutral test of every AI-assisted arrangement. Because the future system includes AI, the relevant question is whether that specified arrangement can perform as promised.

A claim about future capability needs more than a general hope that the organization will be “better prepared.” It first needs a declared future task or task class: the same failure recurring, a related but unfamiliar variant, or an upstream intervention that makes the class less likely or easier to detect. It also needs a performance contract. That contract states the required quality and safety, operating conditions, time horizon, available people and tools, model or model class, access to records, authority to act, response time, and material cost. These terms should be fixed before the later result is known. Otherwise, the system boundary can move after the fact until almost any outcome looks like success.

The contract also has to say what happens when a dependency degrades or disappears. A working system may rely on a particular model, expert, service, repository, or tool. That reliance doesn’t make its capability unreal. It creates a separate promise about failure: the system may transfer the work, restrict its scope, postpone it safely, fall back to a weaker mode, or stop. Normal operating capability and failure-management capability are different claims. Neither can stand in for the other.

Once the arrangement and contract are declared, the evaluator should grant real capability when the arrangement meets the contract. This is an important stopping rule. If the claim concerns only the immediate compiler repair, verify the repair and stop. Don’t inflate a present result into a claim about future readiness, but also don’t withhold present credit just because no later-capability study was performed.

Christoph Trattner’s epistemic-transfer framework draws a narrower version of this distinction. It separates successful AI-assisted verification from what a person can verify later without the tool. A related two-wave study by Trattner and colleagues tested delayed unaided verification after assistance was removed. Those are valuable targets when independent human verification is the capability of interest. My paper uses a more expansive system boundary, one where AI is part of the continuing working system. The shared point is that the result achieved during assistance and the capability available later are different claims (Trattner 2026; Trattner et al. 2026).

The compiler repair can establish exactly what was observed: a correct repair under a specified configuration. A stronger claim requires a declared later task, a continuing system, realistic conditions, and a performance contract. The next question is what kind of claim the evidence is meant to support, which future function matters, and how much additional work that claim warrants.

## 2. What Is Being Evaluated

Once the continuing system and future task have been declared, four different evaluation objects must be kept apart. Later capability belongs to that declared system; it isn’t limited to what an individual person learned.

The first is the immediate task result: what the assisted work produced now. In the compiler example, this includes the repair, its correctness, the time and resources used and the regression test that was added.

The second is later capability state: what the declared working system can do at a later point under the stated conditions. Can it handle a recurrence, adapt to a related variant or carry out an upstream reduction while meeting its performance contract?

The third is capability change: how that later state differs from a relevant earlier state or alternative. A system may perform well later without having improved, because it was already capable. It may improve in one respect while losing capability in another. A claim of change needs a baseline or comparison suited to the claim.

The fourth is the effect of assistance: what difference the AI-assisted practice caused. This is a causal claim and requires more than observing that assistance occurred before a good result. The later state may reflect which people or tasks were selected, prior expertise, organizational changes, a different model, a new tool or ordinary experience. An appropriate comparison is needed before the change can be attributed to assistance.

Table 1. The four evaluation objects

| Evaluation object | Question | Evidence required |
| --- | --- | --- |
| Immediate task result | What did the assisted work produce now? | Direct verification of the result, including quality, safety, time and cost as relevant. |
| Later capability state | What can the declared system do later under the stated conditions? | Performance evidence under the declared conditions, with the system configuration and activation conditions recorded. |
| Capability change | How does that later state differ from a relevant earlier state or alternative? | A baseline or comparison suited to the claim, with relevant configuration changes recorded. |
| Effect of assistance | What difference did the AI-assisted practice cause? | An attribution design and suitable comparison, with the AI’s function, authority and intervention rights reported. |

These are different claims, not stages. Evidence for one does not by itself establish another.

These objects permit different conclusions from the same episode. A correct repair can establish immediate success without establishing a later state. Good performance six months later can establish a later state without establishing improvement. Improvement relative to an earlier baseline can establish change without identifying its cause. Only an evaluation design that supports attribution can establish an assistance effect. Trattner’s assisted-then-delayed framework and related transfer studies illustrate the value of separating immediate supported performance from later performance, although their usual target is the unaided person rather than the continuing AI-inclusive system used here. A dynamic-complementarity model likewise shows that similar cumulative output can leave different later human competence under different collaboration policies. These sources support the individual distinctions, not the complete set used here (Trattner 2026; Trattner et al. 2026; Yazdani Motlagh, Yazdani Motlagh and Tseng 2026).

Work done to build future capability isn’t a fifth evaluation object. It’s an intervention or mechanism. Writing a procedure, constructing a reduced example, building a checker, conducting a debrief or assigning an owner may be sensible preparation. None of those activities proves that the resulting system can perform later. Their value depends on whether they change the declared system in a way that survives realistic use.

The evaluation also has to name which future function matters. Three overlapping lenses are useful. Repeated response concerns performing substantially the same task again. Adaptation concerns handling a related but nonidentical event. Problem reduction concerns making the class rarer, less severe or easier to detect. These aren’t stages of a ladder. A team may need dependable response even while pursuing prevention. An upstream change may reduce incidents without eliminating the need to respond when one occurs. A regression test can support response and detection; a generalized invariant or diagnostic method may support adaptation; an interface or architectural correction may reduce the problem itself. Research on resilience supports parts of this function map, but the broader measurement literature remains fragmented and doesn’t provide one settled universal measure.

The choice among these functions determines what should be retained and how it should be tested. A replay of the original compiler bug may say something about repeated response but little about adaptation. An unfamiliar variant provides stronger evidence of adaptation. A checker that catches the class earlier may support problem reduction even if it doesn’t improve diagnosis after a failure has escaped. If an evaluation claims more than one function, each needs evidence.

None of this implies a learning ritual after every AI-assisted task. Capability-building work has costs: attention, delay, maintenance, validation and the possibility that a misleading lesson will be preserved. The investment should be proportionate to recurrence, consequence, continuing responsibility, strategic importance, transferability, capture and maintenance cost, activation difficulty and dependency risk. A one-off anomaly with low consequence may rationally receive a verified repair and regression test and nothing more. A recurring, expensive failure class owned by the same organization may justify a deeper investment while evidence and reasons are still fresh.

The choice should be explicit at the appropriate level. An individual episode may not merit extra work even when the organization has a standing practice for high-consequence classes. Conversely, an organization with a generally lightweight practice may make an exception for a strategic dependency. If a deeper investment is chosen, it needs an owner and enough authority, time or budget to be more than an aspiration.

This produces a bounded decision rather than a universal mandate. State which object is being evaluated. Name the future function that matters. Set the capability-building and testing burden in proportion to the stakes. If only the immediate result matters, measure it and stop. If later capability matters enough to warrant investment, the next question is what governed, reusable capacity that work is intended to leave behind.

## 3. Task Capability and Retained Technical Capital

A declared AI-inclusive system that meets its performance contract has real task capability. That conclusion shouldn’t be withdrawn merely because a strong model reconstructed the answer, an expert remained essential or little was retained from an earlier episode. Task capability concerns whether the specified arrangement can do the work.

When an organization has chosen to evaluate later capability and invest beyond the current task, a second question becomes relevant: what reusable capacity did the work leave behind for the chosen future function? The answer may include tests, reduced examples, invariants, tools, procedures, explanations, retrieval cues, interfaces, practiced methods, ownership and decision rights. Taken together, these can form organizational technical capital: a governed substrate that makes later response, adaptation or problem reduction more reliable, efficient, controllable or correctable.

The distinction isn’t a ranking. One organization may repeatedly solve a compiler problem from scratch with an AI-inclusive arrangement and reliably satisfy its contract. Another may use retained tests, explanations and diagnostic methods. Both may possess task capability. The second may also have accumulated technical capital that serves objectives such as faster adaptation, lower dependence on a particular expert or model, easier verification, continuity after turnover or upstream problem reduction. Whether those benefits justify the cost is the proportional choice already made, not something the presence of an artifact decides automatically.

A repository entry isn’t technical capital merely because it exists. A useful retained substrate must be connected to the conditions under which it applies, interpretable by the people and tools expected to use it, open to correction and governed by someone with responsibility and authority. Research on incident learning repeatedly finds that reporting, analysis, sharing, storage, application and evaluation are distinct steps. The existence of a report doesn’t establish that an organization learned from it (Drupsteen and Guldenmund 2014; Guan et al. 2024). Similar problems arise in technical work: text without rationale may be hard to retrieve or dangerous to reuse, while a test without an explanation may detect a recurrence but fail to support adaptation (Weber, Breslow and Sandhu 2001).

The retained substrate should preserve enough of the work’s epistemic history to remain open to correction. During the compiler episode, participants can record the observed conditions, experiments, counterexamples, rejected explanations, chosen repair and verification results. They should also distinguish those observations from their current interpretation. For example, later evidence may show that a delay blamed on weak project discipline was partly caused by an interface contract. The durable record should append that correction and show why the understanding changed rather than silently rewriting the original account.

Preserving epistemic history doesn’t mean preserving every conversation or provisional belief. Selectivity is part of governance. Organizations routinely enlarge sparse experience through interpretation, but an agreed story, sound knowledge and improved performance aren’t the same thing (March, Sproull and Tamuz 1991). A useful record keeps the observations, reasoning and rejected alternatives needed for later judgment while discarding noise that has no plausible future job. An immediate debrief can capture facts while they’re fresh; later analysis can revise the interpretation (Stoto et al. 2019). Those activities complement each other rather than requiring an exhaustive archive.

AI-produced material has to meet the same standard. A model can draft an explanation, generate a reduced example, propose an invariant or organize a diagnostic path. That can be valuable capability-building work. It can also produce a fluent but incomplete account. The artifact’s origin neither validates nor disqualifies it. What matters is whether the continuing system can verify, govern, correct and use it for the declared future function.

Technical capital is bounded by purpose. For repeated response, a regression test, recognition cue and known recovery path may be enough. For adaptation, the system may need a more general explanation, diagnostic method and authority to alter the design. For problem reduction, it may need instrumentation, a checker, a revised interface or an upstream architectural change. Retaining more isn’t inherently better, and a system that already meets its needs through reliable reconstruction may rationally choose little additional accumulation.

Even well-designed technical capital remains only a substrate. It may be accurate, selective and well governed yet still go unused when the signal is unfamiliar, the record can’t be found, its meaning is misunderstood, authority is absent or verification doesn’t occur. The next question is whether the continuing arrangement can activate what it has retained under realistic pressure, and whether a powerful model can conceal a broken activation path by solving the task another way.

## 4. Activation, Masking and Change Over Time

Availability isn’t activation. A compiler organization can possess the right regression test, explanation, diagnostic script and owner yet fail to bring them into effective use when a related problem appears.

An activation diagnostic can localize the failure. A signal must occur; the system must recognize that it may matter; relevant material or expertise must be retrieved; its meaning must be interpreted in the new setting; pieces may need to be assembled; the appropriate actor must have authority to act; the action must be carried out and verified; and the retained record may need to be updated. Real work loops, branches and combines these functions. The sequence isn’t a universal workflow. It’s a way to ask where a declared capability broke. Keeping the functions separate also makes the division of work and authority between people and AI visible (Parasuraman, Sheridan and Wickens 2000; Chappidi, Singh and Krauze 2026; Lee, Lee and Mutlu 2026).

The diagnostic should be staged. Begin with a realistic case and the cues the normal working system would receive. If it fails, add bounded support: a prompt that the case may be related, access to a repository, a named record, help from a particular expert or model, or additional time and compute. The pattern of recovery can distinguish failure to recognize a relationship from failure to retrieve, interpret, assemble, authorize or verify. Team research on distributed expertise supports the importance of knowing who knows what, credibility and coordination, but also shows that these resources affect performance through enacted routines rather than mere presence (Argote and Ren 2012; Kost, Hærem and Pentland 2026). A measure of who-knows-what accuracy and consensus can screen one part of this path, but it isn’t a complete activation test (Ellwart, Konradt and Rack 2014).

One successful test can establish performance on that case; it can’t by itself identify every activation failure or establish persistence. Resilience research likewise uses context-specific profiles and mixed methods rather than one settled measure for every sociotechnical system (Hollnagel 2017; Karimi, Smith and Salehi 2026).

A human-only test isn’t the default. Human-only transfer studies can only answer the narrower question of what a person later does without assistance. In one two-phase study, model ability during assistance didn’t by itself predict human knowledge transfer (Shi et al. 2025). The declared system here includes AI, and its activation path may depend on AI for search, interpretation, synthesis or verification. The diagnostic should remove assistance or another component only when the claim concerns performance without it or when removal helps locate a failure relevant to the organization’s contract. Any added friction must serve that declared purpose and be justified in proportion to its expected value. Otherwise the test should preserve the real operating arrangement. Accessibility is part of the working system’s capability, not noise to be designed out of the test.

Generative AI creates a special masking problem. A powerful model may solve the later compiler case from first principles even when the retained substrate was never recognized or used. That successful result is genuine evidence of the declared arrangement’s task capability. It isn’t evidence that its technical capital activated. If the evaluator reports only total task performance, a broken retrieval path, stale procedure or absent owner can remain invisible. This resembles a broader capability-trap pattern: successful workarounds can keep output moving while hiding or eroding the capacity to improve (Repenning and Sterman 2001, 2002; Tucker and Edmondson 2003; Morrison 2015).

The same model can also help convert an episode into better technical capital by generating tests, reduced examples, explanations, retrieval structures or alternative hypotheses. Intelligence isn’t the problem. The evaluation error is allowing successful reconstruction to stand in for every other capability claim.

If the organization makes no claim about retained technical capital, ordinary task-performance evidence may be enough. When the distinction matters, the evaluator can compare performance while holding the declared configuration stable and varying access to the retained substrate, or hold the substrate stable while reporting model and tool changes. A bounded right-sizing test may expose whether retained capital carries useful work. For a recurring task, the evaluator can hold the task and contract fixed, begin with the least powerful configuration expected to satisfy them, and add stronger help in stages if the system fails. Used diagnostically, the test can show whether the retained capital contributes and where performance recovers. This isn’t a preference for weaker models. Novel, urgent and high-consequence work may warrant the strongest available system. These comparisons separate the sources of capability when the organization has made a claim about them.

Configuration must remain visible over time. A later success with a new model, a larger context window, different tools or a different expert team may establish the capability of the new arrangement. It doesn’t automatically establish continuity of the old one or improvement caused by the earlier practice. Model tier, access, tools, authority and relevant personnel belong in the capability record because the task may migrate from one part of the system to another.

Capability is also a trajectory, not a permanent asset. It can improve, decay, migrate, be corrected, be maintained or be deliberately retired. An upstream compiler change may make a failure class rare. That’s a success, but it reduces natural occasions to practice the response. If residual response remains important, the organization may test occasional variants, drills or re-entry tests. It can also reconsider the target and the maintenance burden as the operating contract changes. If the residual risk no longer warrants maintenance, retirement may be the correct decision. These are options to evaluate, not guarantees that any one routine will preserve capability.

The distinction avoids two opposite mistakes. One is to infer continuing capability from stored resources that never activate. Incident-learning research likewise finds that participants, inputs, process and context all matter; the existence of a report alone doesn’t show that a learning system works (Guan et al. 2024). The other is to treat every reduction in a particular human skill or old procedure as loss even when capability has migrated to a maintained AI-inclusive arrangement. The relevant question is whether the declared system, in its current configuration, can meet the future contract and manage the dependencies and failures that the contract includes.

No additional concept is needed to follow the compiler sequence from the original repair through retained capital, later recurrence and variation, model masking, upstream reduction, correction, maintenance, reconsideration and retirement. That full chronology tests whether the framework governs one coherent technical story rather than a collection of labels.

## 5. The Compiler Case Across Time

The earlier distinctions can now be tested together in one constructed compiler case. Consider a compiler organization facing a rare miscompilation involving parameterization and an interface contract. Before the repair begins, the organization declares the immediate target: produce a correct repair, preserve intended language behavior and pass the relevant verification. It also declares a possible future target: under a specified configuration of people, AI and tools, recognize and handle a related failure within an agreed time and cost while preserving correctness. If a critical dependency is unavailable, the team must either transfer the work, narrow the claim, postpone safely or stop.

The original AI-assisted investigation succeeds. The team reduces the failure, tests hypotheses, finds a repair and verifies it. The customer problem is resolved and a regression is added. That’s an immediate result and deserves full credit. Nothing further follows automatically.

The organization now chooses the future function. If the failure is judged a disposable anomaly with low recurrence and consequence, the verified repair and regression may be enough. The organization can stop without claiming that it improved its ability to handle related failures. That’s one rational path through the framework, not a failure to learn.

Suppose instead that the class is costly, recurring or strategically important. While the evidence is fresh, the organization funds additional capability-building work. It preserves the reduced counterexample, the conditions under which the defect appears, the invariants that the repair must maintain, the diagnostic experiments, rejected explanations, the regression and verification method. It records those observations separately from its provisional interpretation, assigns an owner and gives the owner authority to update or retire the material. These elements are candidate technical capital, not proof of later capability.

Months later, substantially the same defect recurs. The organization tests the declared working system under realistic conditions. If the ordinary signal leads the system to recognize the class, retrieve the earlier material, interpret it correctly, act and verify the result, the recurrence supplies evidence about later capability state and activation. Comparison with a predeclared baseline may support a claim of capability change. It still doesn’t identify the effect of AI assistance without an attribution design. That a document existed establishes only that material was available. A person’s forgetting identifies one possible component failure, not the capability of the whole arrangement.

The next case is related but not identical. The original regression doesn’t fire, and the stored repair can’t simply be replayed. The system must decide whether the prior invariant and diagnostic method apply. Success here is stronger evidence of adaptation than identical replay. Failure can be staged diagnostically: first add a relationship cue, then retrieval access, then the relevant explanation or expert, and observe where the system recovers. The purpose isn’t to force work through a linear checklist but to locate the missing part of the declared capability.

The unfamiliar variant also corrects the original story. What participants first described as weak project discipline turns out to be partly produced by an interface contract that made an unsafe interpretation easy. The organization appends that correction to the earlier record. The original observations remain; the interpretation changes. The correction becomes part of the technical capital because the system now knows both what it believed and how that belief proved incomplete.

Now consider model masking. A stronger model is introduced and solves the variant from scratch without retrieving any earlier material. If the declared AI-inclusive system still meets its performance contract, it possesses real task capability. But the result doesn’t show that the retained substrate activated. The evaluation records both outcomes: successful total performance and a failed or unused retained-capital path. This prevents a strong model from hiding a brittle retrieval process, while also preventing the evaluator from denying genuine capability because the model reconstructed the reasoning.

The organization may then pursue problem reduction. It adds a checker, improves instrumentation, changes the interface contract or removes an upstream source of ambiguity. Incidents become rarer or easier to detect. Problem reduction doesn’t replace response or adaptation; residual failures may still require both. Prevention can also reduce natural practice. In proportion to the remaining stakes, the organization decides whether to maintain response through occasional variants, migrate the capability to a new configuration or retire it.

Across the sequence, the four evaluation objects remain separate. The original repair and every later repair are immediate results. Performance on recurrence and variation establishes later capability state for the tested configuration. A comparison with an earlier state can support capability change. Only a suitable attribution design can support an assistance-effect claim. The construction itself validates none of these empirical claims; it shows what each claim would require.

The same sequence keeps task capability and technical capital separate. Reliable solving from scratch may satisfy the future task contract. Retained examples, invariants, tools, explanations, ownership and correction history may create a second strategic resource. An organization may value that resource for continuity, control, adaptation or verification. It may also decide that repeated reconstruction is cheaper and sufficiently reliable. The framework makes the choice and its evidence visible without declaring one design universally superior.

Two contrary paths test the boundaries. In the first, the anomaly is disposable and little additional investment is rational. The evaluation stops at the verified immediate result. In the second, the strongest available model repeatedly succeeds despite a broken activation path. The system earns task-capability credit, but a claim about accumulated and activated technical capital fails. Both outcomes are coherent because they answer different declared questions.

Evaluation must follow configuration and time. A result produced by one model, team or toolchain can’t silently be transferred to another. A capability may improve, decay, migrate or become unnecessary as prevention changes the environment. The organization records those changes and revisits the contract rather than treating capability as a permanent property acquired by completing one assisted task.

A constructed sequence can be tailored to fit a framework and can’t establish prevalence or effect. Its value here is narrower. It demonstrates that the distinctions produce concrete choices: what to claim, what to retain, what to test, how to diagnose failure, what to credit when a model solves from scratch and when to maintain, migrate or retire a capability. The remaining practical question is what minimum record allows another evaluator to make those choices without replaying the entire argument.

## 6. A Modular Evaluation Method

The framework can be used as a modular evaluation record. It isn’t a universal score and shouldn’t become an enormous mandatory checklist. The record begins with a minimum core, then adds modules only for claims the evaluator actually intends to make.

The minimum core contains five things. First, identify who chooses the objective and which parties are materially affected. Second, declare the continuing working system and its relevant configuration: people, AI, tools, access, authority and dependencies. Third, state the target task or task class, operating conditions and performance contract. Meeting that contract establishes capability only relative to it. It doesn’t establish that the contract is adequate, legitimate or acceptable to the people materially affected by it. Fourth, record the immediate result, including quality, safety, time and material cost as relevant. Fifth, state which evaluation object is being claimed: immediate result, later capability state, capability change or assistance effect. If the claim stops at the immediate result, the record may stop here.

A later capability-state claim adds a future function, time horizon, capability location, realistic activation conditions and later performance. The future function may be repeated response, adaptation, problem reduction or a stated combination. If the claim depends on retained technical capital, the record should name the technical capital expected to carry it and the cues, access, authority, coordination and verification needed to activate it. The test should use the declared system rather than silently substituting an unaided person or a different configuration.

A capability-change claim adds a baseline or comparison appropriate to the asserted change and records any capability-building investment made between the observations. The evaluator shouldn’t infer improvement merely because the later result is good.

An assistance-effect claim adds an attribution design and describes the AI’s function, authority and intervention rights. “AI-assisted” is too coarse. Automation research distinguishes information acquisition, analysis, decision or action selection and implementation; recent role research similarly shows that assistant, arbiter and manager roles create different arrangements of control and responsibility (Parasuraman, Sheridan and Wickens 2000; Lee, Lee and Mutlu 2026). The record should say what the AI did and what comparison supports the causal claim.

A trajectory claim adds configuration changes, maintenance, migration, correction and retirement. A deployment decision also identifies continuing responsibility: who watches the claim, who may change the system and who decides that a capability should be maintained or allowed to lapse. If a deployment claims that responsibility has moved with the capability, the record should show that the transfer is real, lawful, clear to affected parties and accepted by the person or organization that now bears it. Otherwise practical capability can move while nominal responsibility stays behind.

Every activated module should state the stakes that justify its burden, the strength of the evidence and whether the resulting claim is supported, conditional, diagnostic or hypothetical. If the evidence can’t support the claim, the claim should be withheld rather than filled with a proxy. A resource list, fluent explanation, completed training, participation in a debrief, reduced effort or reduced escalation can be useful observations. None alone proves later capability. Context-specific resilience measures can profile capacities to respond, monitor, learn and anticipate, but the measurement literature remains fragmented and doesn’t supply one settled score for socio-technical capability (Hollnagel 2017; Karimi, Smith and Salehi 2026).

Narrower delayed human-only designs show how the later claim can be separated from the assisted result. One two-phase study examined what AI-assisted participants later retained and applied on their own. Trattner’s epistemic-transfer protocol similarly separates assisted verification from later independent human verification on new claims. These designs can only answer narrower questions than this whole-system record because they remove AI from the later arrangement by design (Shi et al. 2025; Trattner 2026).

Delayed related variants are generally stronger evidence of adaptation than identical replay. Uncued and progressively cued cases can help separate having a resource from being able to activate it. Matched contrasts may support claims of change or assistance effect when their assumptions fit. Escalation data should be interpreted with task difficulty, model and tool configuration, prevention and hidden error. Lower escalation may mean increased capability, easier cases, a stronger model, suppressed help-seeking or failures that went unnoticed.

Human-only performance is optional unless the declared contract requires it. It can be a useful diagnostic for independent human capability, continuity during tool loss or knowledge transfer. It shouldn’t be treated as the privileged endpoint of an AI-inclusive system. The same rule applies to right-sizing. When a recurring configuration already satisfies the quality, safety and governance contract, a bounded test may try a smaller model or the least extra help needed beyond that recurring configuration. The point is to expose how much useful work the retained capital carries. This diagnostic shouldn’t displace strongest-available systems in novel, urgent or high-consequence work.

Keep the evidence labels visible. Prior research directly supports some component mechanisms, including the distinction between reporting and completed organizational learning (Drupsteen and Guldenmund 2014; Drupsteen, Groeneweg and Zwetsloot 2013). No single study validates the combined framework. The literature review found no validated test that distinguishes every failure of recognition, retrieval, coordination, authority, application and effectiveness, and no universal rule determines the right time for capture and later review. The compiler sequence is a constructed illustration. Right-sizing is a conditional diagnostic that requires empirical testing. Claims about generative AI making organizations more likely either to persist with a path or to reconsider it remain hypotheses.

This modular design also creates a stopping rule. An immediate-productivity study can declare that it makes no claim about later state, change, assistance effect or trajectory and stop after the minimum core. A deployment review that claims durable adaptation must add the relevant modules. The burden grows with the claim rather than with the evaluator’s enthusiasm for process.

A usable record can be brief: chooser and affected parties; system and configuration; task and contract; immediate result; exact evaluation object. The later-state, change, assistance-effect, trajectory and continuing-responsibility modules are activated only when needed. This preserves distinctions that a single score would hide and makes gaps explicit instead of filling them with proxies.

With the method complete, the final question is practical: how should researchers, product teams, buyers, managers and people responsible for governance, audit or regulation change their decisions, and when should they decline further evaluation and stop?

## 7. What Changes in Practice

Evaluators should match the evaluation to the claim. Judge the present result for what it establishes. If an evaluation also makes a later-capability claim, require the continuing system, future task, operating conditions and performance contract to be declared, then test that claim at the strength asserted.

Researchers should predeclare the evaluation object. A study of immediate productivity should say that it doesn’t establish later capability, capability change or an assistance effect beyond its design. A study of later capability should preserve the intended AI-inclusive configuration. Claims of improvement need a baseline; causal claims need attribution. Model, tool, access and authority changes should be reported because they change the system being evaluated.

Product teams should design for the future function that actually matters. A feature intended to improve repeated response may need triggers, retrieval and verification. One intended to support adaptation may need general explanations, editable procedures and ways to test unfamiliar variants. One intended to reduce a problem may need detection, instrumentation or upstream redesign. Teams shouldn’t assume that a generated summary or repository entry proves any of these outcomes.

Buyers and procurement groups should evaluate maintained working configurations rather than model names alone. The relevant object may include people, integration, tests, knowledge stores, update processes, access controls, support and failure-management provisions. A demonstration under ideal conditions can establish an immediate result. A stronger procurement claim about continuity or adaptation requires evidence under the conditions in which the purchased arrangement will operate.

Managers should decide when capability-building investment is justified. Recurrence, consequence, continuing responsibility, strategic importance, cost and dependency risk can warrant additional capture, testing and ownership. A low-stakes one-off may not. When investment is chosen, it needs time, budget, authority, a maintenance plan and a future owner; otherwise delivery pressure can crowd it out while successful workarounds make the system appear healthier than it is.

People responsible for governance, audit or regulation should ask where the capability resides and which failure modes matter. If a model can solve cold, that may be enough for the declared task contract. If continuity, control, auditability, adaptation or independence from a particular dependency also matters, those are separate claims and require separate evidence. The goal isn’t to force every system to accumulate as much technical capital as possible.

Tool builders can make the distinctions easier to act on. Systems can preserve verified counterexamples, tests, alternatives and correction histories. They can record when retained material was retrieved and support tests that distinguish reuse from cold reconstruction. They can also support realistic retrieval and activation, record configuration changes and make ownership and update paths visible. These features are valuable only where they serve a declared future function, not because every interaction should leave a permanent artifact.

The stopping conditions are as important as the added work. Stop when only the immediate result matters and it has been adequately verified. Stop capability-building when expected recurrence, consequence or strategic value no longer justifies capture and maintenance. Retire a capability when the operating contract has changed, the problem has been reduced or another maintained configuration now carries the work. Don’t preserve an old skill, artifact or process merely to demonstrate that something was learned.

A shift of work from people to AI isn’t by itself a capability loss. What matters is whether the continuing AI-inclusive system loses a capability its contract requires, such as continuity, control, auditability, adaptation or verification. Evaluation should state which system capability is being protected and why. The system may become more capable even as work migrates among people, models and tools.

Four bounded empirical questions remain open: Which kinds of retained material improve adaptation rather than replay? Which activation diagnostics predict performance under real pressure? When does a smaller-model or minimum-intervention test reveal useful technical capital, and when does it merely handicap the system? How do model and tool changes alter maintenance and retirement decisions? These questions test components of the framework; they aren’t reasons to pretend that the four evaluation objects are interchangeable.

The compiler organizations can now make different rational choices. One may verify the immediate repair, add the regression and stop because recurrence and consequence are low. Another may invest in technical capital with clear ownership, test its activation on related variants, reduce the upstream problem and maintain the remaining response capability because the class is costly and strategically important. Neither choice is universally superior. Each should be judged against its declared future function, stakes and evidence.

Don’t inflate a present result into a claim about future readiness, but don’t withhold present credit because the continuing system still includes AI. When a later-capability claim matters, ask what the declared continuing system can reliably do next, under realistic conditions and over time.

## References

Argote, Linda, and Yuqing Ren. 2012. “Transactive Memory Systems: A Microfoundation of Dynamic Capabilities.” Journal of Management Studies 49 (8): 1375–1382. <https://doi.org/10.1111/j.1467-6486.2012.01077.x>.

Chappidi, Shreya, Jatinder Singh, and Andra Valentina Krauze. 2026. “Who Does What? Archetypes of Roles Assigned to LLMs During Human-AI Decision-Making.” Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, Article 920, 1–30. <https://doi.org/10.1145/3772318.3791428>.

Drupsteen, Linda, and Frank W. Guldenmund. 2014. “What Is Learning? A Review of the Safety Literature to Define Learning from Incidents, Accidents and Disasters.” Journal of Contingencies and Crisis Management 22 (2): 81–96. <https://doi.org/10.1111/1468-5973.12039>.

Drupsteen, Linda, Jop Groeneweg, and Gerard I. J. M. Zwetsloot. 2013. “Critical Steps in Learning From Incidents: Using Learning Potential in the Process From Reporting an Incident to Accident Prevention.” International Journal of Occupational Safety and Ergonomics 19 (1): 63–77. <https://doi.org/10.1080/10803548.2013.11076966>.

Ellwart, Thomas, Udo Konradt, and Oliver Rack. 2014. “Team Mental Models of Expertise Location: Validation of a Field Survey Measure.” Small Group Research 45 (2): 119–153. <https://doi.org/10.1177/1046496414521303>.

Guan, Junfeng, Zixuan Yan, Albert P. C. Chan, Tracy N. Y. Choi, and Jackie Yang. 2024. “Factors Affecting Learning from Incidents: A Cross-Industry Review.” Journal of Loss Prevention in the Process Industries 89: 105297. <https://doi.org/10.1016/j.jlp.2024.105297>.

Hollnagel, Erik. 2017. Safety-II in Practice: Developing the Resilience Potentials. Routledge. <https://doi.org/10.4324/9781315201023>.

Karimi, Mohammad Hossein, Doug Smith, and Vahid Salehi. 2026. “Resilience Measurement in Socio-Technical Systems: A Systematic Review.” Reliability Engineering & System Safety, 112816. <https://doi.org/10.1016/j.ress.2026.112816>.

Kost, Dominique, Thorvald Hærem, and Brian Pentland. 2026. “Transactive Memory Systems and Team Performance: The Mediating Role of Routines.” Industrial and Corporate Change 35 (4): 955–982. <https://doi.org/10.1093/icc/dtaf062>.

Lee, Christine P., Min Kyung Lee, and Bilge Mutlu. 2026. “From Tool to Agent: How Worker Needs Reorganize Across the Agentic Roles of Workplace AI.” Proceedings of the 14th International Conference on Human-Agent Interaction, 420–429. <https://doi.org/10.1145/3841580.3841599>.

March, James G., Lee S. Sproull, and Michal Tamuz. 1991. “Learning from Samples of One or Fewer.” Organization Science 2 (1): 1–13. <https://doi.org/10.1287/orsc.2.1.1>.

Morrison, Bradley. 2015. “The Problem with Workarounds Is That They Work: The Persistence of Resource Shortages.” Journal of Operations Management 39–40: 79–91. <https://doi.org/10.1016/j.jom.2015.07.008>.

Parasuraman, Raja, Thomas B. Sheridan, and Christopher D. Wickens. 2000. “A Model for Types and Levels of Human Interaction with Automation.” IEEE Transactions on Systems, Man, and Cybernetics, Part A: Systems and Humans 30 (3): 286–297. <https://doi.org/10.1109/3468.844354>.

Repenning, Nelson P., and John D. Sterman. 2001. “Nobody Ever Gets Credit for Fixing Problems That Never Happened: Creating and Sustaining Process Improvement.” California Management Review 43 (4): 64–88. <https://doi.org/10.2307/41166101>.

Repenning, Nelson P., and John D. Sterman. 2002. “Capability Traps and Self-Confirming Attribution Errors in the Dynamics of Process Improvement.” Administrative Science Quarterly 47 (2): 265–295. <https://doi.org/10.2307/3094806>.

Shi, Quan, Carlos E. Jimenez, Shunyu Yao, Nick Haber, Diyi Yang, and Karthik Narasimhan. 2025. “When Models Know More Than They Can Explain: Quantifying Knowledge Transfer in Human-AI Collaboration.” Advances in Neural Information Processing Systems 38. <https://doi.org/10.52202/085713-3512>.

Stoto, Michael A., Christopher Nelson, Rachael Piltch-Loeb, Landry Ndriko Mayigane, Frederik Copper, and Stella Chungong. 2019. “Getting the Most from After Action Reviews to Improve Global Health Security.” Globalization and Health 15: 58. <https://doi.org/10.1186/s12992-019-0500-z>.

Trattner, Christoph. 2026. “Epistemic Transfer in AI-Assisted Verification: A Framework and Evaluation Protocol.” arXiv:2608.08882, version 5. <https://doi.org/10.48550/arXiv.2608.08882>.

Trattner, Christoph, Tobias Jovall Wessel, Yelyzaveta Lysova, and Alain Starke. 2026. “How AI Interface Design Shapes Independent Judgment After Assistance Is Removed.” Preprint. <https://www.christophtrattner.info/pubs/Trattner_et_al_AI_Interface_Design_Preprint.pdf>.

Tucker, Anita L., and Amy C. Edmondson. 2003. “Why Hospitals Don’t Learn from Failures: Organizational and Psychological Dynamics That Inhibit System Change.” California Management Review 45 (2): 55–72. <https://doi.org/10.2307/41166165>.

Weber, Rosina, Leonard Breslow, and Nabil Sandhu. 2001. “On the Technological, Human, and Managerial Issues in Sharing Organizational Lessons.” In Proceedings of the Fourteenth International Florida Artificial Intelligence Research Society Conference, 334–338. AAAI Press. <https://cdn.aaai.org/FLAIRS/2001/FLAIRS01-065.pdf>.

Yazdani Motlagh, Negin, Negar Yazdani Motlagh, and Lewis Tseng. 2026. “Dynamic Complementarity in Human–LLM Collaboration.” HCOMP/Collective Intelligence 2026 poster and submitted manuscript. <https://ci.acm.org/2026/pdf/CI_2026_and_HCOMP_2026_camera_ready_XXX53.pdf>.
