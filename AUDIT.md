# Final audit — DriveReady OPC Days 1–5

## Scope and confidence

The new executed ZIP was treated as the primary submission. The original ZIP was used only to recover useful root configuration/documentation and to compare source files. Day-specific original task sheets/rubrics were not included in either archive, so scores are a technical estimate against the task descriptions and implementation evidence available in the repository—not an official instructor score.

## Estimated scores

| Day | Score | Main evidence / deduction |
|---|---:|---|
| Day 1 | 91/100 | Live API experiments and results are present. Missing-fact experiment shows hallucination risk; injection classifier is only a demonstration, not a security control. |
| Day 2 | 83/100 | Classifier 10/10, JSON extraction, pricing and decorator are demonstrated. The saved 1/2/4-turn memory trials did not recall the name and returned refusals, so the memory experiment is not successful evidence. |
| Day 3 | 86/100 | Notebook reports baseline 10%, improved prompt 70%, and temperature-1.0 80%. The matcher is keyword-based; one improved answer for two plum cakes was blank. Some safe responses are marked FAIL due to wording mismatch. |
| Day 4 | 82/100 | Price/hours/order validation, CSV fallback, Sheets worksheet abstraction, and five passing tests are present. The notebook does not demonstrate the README-claimed five-message extraction/tool-description experiment or a complete LLM agent invoking the tools. |
| Day 5 | 91/100 | 18 facts, Chroma retrieval, live QA, interactive chat, and asserted thread isolation are evidenced. Strict QA matcher has two semantic false negatives; retrieval preview shows irrelevant facts for the wedding-cake query. |

**Estimated overall score: 87/100** (simple average; not an official rubric score).

## Verification performed

- Inspected source files, README/requirements/results, notebook code and outputs.
- Confirmed all five new notebooks have executed code cells and no saved notebook error outputs.
- Compared new source code against matching original source files: the main Day 1–5 source/test files were byte-identical; the new ZIP's primary improvement is the executed notebook/output evidence.
- Reran Day 4 unit tests: 5/5 passed.
- Reran Day 5 static fact tests: 4/4 passed.
- Python source files compile successfully.
- Scanned ZIP contents for common Groq/OpenAI/AWS key patterns and Google private-key blocks; no matches found. No service-account credential file was present.
- Confirmed `.env.example` contains a placeholder, not a key.

## Remaining improvements before aiming above 90

1. Day 2: replace the out-of-domain name recall trial with a flower-business memory test and rerun it.
2. Day 3: rerun the failed two-plum-cakes question; add semantic/normalized evaluation so safe wording is not marked incorrectly.
3. Day 4: implement and execute the missing structured extraction/tool-calling demonstration if it is part of the assigned rubric. Add tests for the actual agent path, not only direct helper functions and a fake worksheet.
4. Day 5: improve the QA matcher and retrieval relevance threshold; rerun the notebook after changing the evaluator. Preserve the current notebook outputs as the original run evidence.

No live API results were invented or changed. The executed notebooks were preserved.
