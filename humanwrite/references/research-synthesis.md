# Research synthesis

**Human-Centered & Natural Content Generation** · Evidence reviewed 17 December 2026 · Release review 18 December 2026

## Decision

Judge a revision by what the intended reader can understand, trust and do. A good edit can be a deletion, a clearer condition, a better placement for evidence or no change. A smooth sentence that changes who qualifies, who spoke or how certain a claim is fails review.

## Method and scope

This was a targeted review, not a systematic review or a meta-analysis. We started with the two requested pages, traced overlapping examples and citations, then searched for original empirical studies, counterexamples, corrections, professional guidance, current product documentation and the implementation standard. Search topics included model register variation, excess vocabulary, creative diversity, bibliography errors, cohesion, plain-language comprehension, CEFR production, plagiarism, detector accuracy, language effects and mixed authorship. We preferred primary evidence and current first-party policy over commentary. We deliberately retained dated, derivative or unrelated records to explain exclusions.

The register contains 30 records. Twenty-three inform decisions within their stated scope. Three are restricted to observations or product behavior. One is a linked correction. Three are excluded from current supporting evidence. Follow S01–S30 in the source inventory for titles, dates, authors, URLs, findings and use limits. Undated web resources carry the review date. The parent revision for S01 is [1392052166](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1392052166). S02 entered the toolkit in [the January addition](https://github.com/softaworks/agent-toolkit/commit/011baf4acea99174acb5486a9b662a7e084be63b).

Six specialist agents covered discovery, analysis, critical evaluation, editorial application, architecture and adversarial review. The lead checked the two seeds, the final source set, material figures, scope, source overlap and correction independently. Reviewers used the same model family and were not independent human experts. The critical review considered relevance, authority, method, technical accuracy, practical use, novelty and duplication separately. The 0–10 rating expresses editorial relevance only. A vendor can be essential for understanding a report while offering little independent evidence of performance. S24 received 7 in the final review because the Czech study is useful counterevidence with limited direct transfer to English.

Full texts or relevant passages were consulted where available. S04 and S06 used PubMed records and abstracts, S09 indexed university text, S15 its abstract and S17 indexed full-text excerpts plus bibliographic metadata. Some direct research pages returned browser challenges. S19 and S24 conclusions rely on the authors’ abstracts. We did not reproduce underlying studies or independently inspect proprietary detector models.

## What the starting pages establish

S01 is a changing community field guide. S02 repeats its examples, caveats and organization in an earlier form. Treat them as one observational family. Both point to useful inspection questions about a missing source, unsupported importance, vague actors, residual prompts and repetitive concluding sections. A repeated term can help a novice use a product. A heading can be the easiest way to find a warning. Wikipedia conventions for punctuation, markup and tone do not transfer automatically to emails, fiction or manuals.

Two checks illustrate the difference between a plausible sentence and a supported one.

- **Citation identity.** The reviewed S02 reference 8 pairs the correct Kobak article title and DOI with PMID 40009654. That record is a robotics paper, S30. The corresponding record for the writing study is PMID 40601754, S04. A successful link check would miss this. Check identity first, then read the relevant passage.
- **Conditional probabilities.** S02 turns an approximate classification accuracy into a prediction about false accusations among flags. That inference lacks a base rate and error breakdown. In an illustrative set of 100 items with 10 generated and 90 human items, detecting 9 generated items and falsely flagging 9 human ones gives 90 correct classifications. Yet half of the 18 flags are false. These are invented numbers for arithmetic, not detector data.

## Evidence and its limits

| Category | Finding | Editorial decision and boundary |
|---|---|---|
| Empirical · S03, S04, S29 | Paired corpora show differences in genre matching. Aggregate lexical frequencies shifted in biomedical abstracts. Some generic rewrites compressed vocabulary. | Compare genre and meaning, preserve precise terms and reject word bans. The studies do not establish a universal style test. |
| Empirical · S05 | Access to suggested ideas improved rated creativity on average while stories became more alike across writers. | Choose a brief-specific point of view. A single story’s originality cannot be inferred from group similarity. |
| Empirical · S06 | In 84 generated reviews, the researchers checked 636 references and found both fictitious works and metadata errors. | Verify identity and bibliographic details separately. Check exact support under S11 and S13. No current fabrication rate is implied. |
| Professional · S08–S11, S22 | Editing scope, coherence and global technical style can demand repetition or passive voice. | Keep matching terms and deliberate rhythms. Let the role of each sentence determine the structure. |
| Professional · S11–S13, S28 | Quotes need fidelity. Borrowed ideas need credit. AI policies vary by publisher. | Separate quotations from fact notes, compose from understanding and compare with sources. Cite nearby. Follow the actual venue’s rules. |
| Framework and experiment · S07, S14, S15 | Language tasks differ. Surface counts omit reader purpose. In a trial of two evidence summaries, readers struggled with a non-benefit finding across formats. | Adapt complexity while preserving conditions. State the direction of evidence. The trial did not show all formats equivalent. |
| Contextual preference · S08, S10, S22 | Direct address fits many tutorials and an opening decision fits many memos. | Use professional judgment. A character revealing a decision late can be the point of a scene. |
| Experimental design · S07, S14, S20 | Brief chat estimates, score thresholds, the seven-stage sequence and the selected examples have no validation as psychometric instruments. | Obtain confirmation, evaluate with users and test per deployment. The weights and workflow come from the project brief. |

## Why detector outcomes cannot serve as a quality target

A **false positive** flags human material as generated. A **false negative** misses generated material. Rates depend on what counts as a positive, the comparison set, the text unit, language, tool version and threshold. A document with mixed contributions can fall outside a simple binary label. Authorship, textual overlap, inappropriate borrowing and compliance with a particular policy require separate evidence.

**Turnitin.** S16 describes the reported percentage as the share of qualifying long-form prose the model flags. It is separate from a similarity percentage and cannot be read as the probability of misconduct. The reviewed guide indicates an asterisk for nonzero values below 20% because of false-positive concerns. Zero means nothing was identified in qualifying text. Neither result settles provenance. Turnitin advises against adverse action on this report alone. S27 documents an English update on 14 October 2026 without retrospective changes. The product documentation establishes interface behavior, not independently verified accuracy.

**Evidence in both directions.** S17 reported an average 61.3% false-positive rate across seven then-tested tools on 91 TOEFL essays. The comparison group, writing conditions and sample differ. This statistic cannot be applied to a current Turnitin submission. S24 found no systematic disparity in the Czech setting it examined. Both findings can hold in their respective domains. S19 tested 12 detectors across varied conditions and illustrates the difficulty of transferring performance across generators.

**Reconciling studies.** In S18, Turnitin performed well on untouched generated classes in a 2023 suite, though the wider tool set missed generated content. In S25, the authors placed all 40 fully generated papers in Turnitin’s false-negative band, using their low-score definition. This does not mean each returned a literal zero. GPTZero and Copyleaks also underestimated generation, while Pangram performed better on that test. The same study’s known human group had few false alarms. Its 1,163 additional theses lacked ground truth. S26 corrected the generation method to an o3-based Deep Research run in May 2025. Different thresholds, corpora and versions prevent a trend claim. S23 also found problems classifying hybrids for Turnitin and Originality in 192 texts under a three-class mapping.

**Action.** Never adjust prose for a classifier, promise a score or infer deception from style. Check claim provenance, legitimate drafts and permitted disclosures. Offer transparent revision under the relevant policy. No detector was run for this project.

## Resolved tensions and remaining gaps

- Use the current S12 announcement in place of S21 for AP’s position. AP policy cannot authorize another institution’s use of AI.
- S09’s optional synonym strategy yields to S10 where changing a label would suggest a second object. Avoiding mechanical repetition can coexist with repeating a required warning.
- S03 and S29 support caution about flattening voice. The instruction to make the smallest useful edit is a professional choice grounded in S08. The studies did not test this exact workflow.
- S07 describes capabilities across activities. A suggested level from chat is a convenience that requires confirmation. Neither the estimate nor any output is CEFR-certified.
- These tests cover short English tasks. Long manuscripts, varied dialects, specialist publication rules, audience comprehension, cross-model consistency and robustness to model updates still need local review. Use qualified reviewers for high-stakes work. Refresh dynamic policies and check for corrections before consequential use.
