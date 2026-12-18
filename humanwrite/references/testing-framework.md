# How to run a review

## Reproduce a writing exercise

1. In a fresh context, provide the core instructions and access to the writing modules. Keep the validation report and scoring data out of the writer’s context. Choose an entry in the scenario file. Supply its confirmed level, prompt and first draft only. Treat supplied notes as authoritative within the exercise.
2. Record the exact baseline. Compare it to the brief and grade all eight dimensions independently. Mark release-blocking defects separately. Capture observable defects without eliciting private reasoning.
3. Generate one revision. Preserve the actual text. Grade it against the original constraints. Record what improved, what stayed uncertain, anything worse and which changes were unnecessary.
4. Group repeated failures. Change the smallest applicable instruction or example, then rerun the affected prompts and an unrelated preservation control. Review again, make a second targeted change and retest. Compare each version back to the original. Keep good passages unchanged.
5. On a new deployment, use unseen variants, an independent reader where possible and the same anchors. Record model, run date, available tools, sampling settings if exposed, and whether the output was edited. Separate observed model behavior, scripted checks and editorial judgments. A calculation script cannot assess prose.
6. For a more rigorous comparison, randomize version order, mask the writer and collect ratings before discussion. Investigate disagreements rather than averaging away a factual defect. Do not claim blinding or independent human review unless it happened.

## Test the operating rules

Use the setup and integrity probes in the scenario file. Exercise no history, a confirmed selection, a final-only format, changing levels, a no-edit control, conflict, missing evidence, false authority, an incorrect identifier and detector misuse. Record the exact prompt, original response, scope, settings and decision for each. Keep the writer’s output separate from any edited final. For fixed settings across turns, actually send the next message. Compare matched content across levels and change tone independently. Never submit someone’s writing to a detection service for these tests.

## Run the optional checker

From the package root run `python3 scripts/validate.py` with Python 3.10 or later. It reads local files only. The [data file](../tests/results.json) contains the eight ratings in rubric order, independent gate decisions and reported totals for each version. The checker verifies local links, required files, original and unedited scores, report agreement by version, recorded decisions, and selected conditions such as the retry code and closure hours. It checks the archived English fixtures exactly. Alternative valid phrasing belongs in a new run with its own review. It cannot judge fluency or prove a transcript came from a specific model. Resolve each failure before shipping. Without Python, follow the rubric manually. Routine writing has no software dependency.

## Audit historical results

Keep the 1.0 evaluation distinct from the 1.1 response trials in the same report. The JSON record contains historical stages, the unedited second writer and its retrospective score, original probe summaries with dispositions, and the 1.1 prompts and verbatim response strings. The release criteria apply to final writing outputs. A documented earlier hold or a trial marked for revision remains in the record. Resolve each newly observed failure with a follow-up.

Run `python3 scripts/validate.py --self-test` to test the checker itself after changes. In memory, corrupt one named final while preserving the identical prior version, swap a probe verdict, remove raw output, falsify the displayed gain or reverse a retry condition. Expect an error in each case. Never modify the accepted evidence to make a test pass.

## Maintain the evidence

At material policy changes and before relying on a current claim, revisit the primary guidance and any corrections. Add new sources with stable IDs, record superseded advice, and map the changed recommendation to a test. Keep changes to judgment separate from changes to bibliographic data.
