# Day 5 results

## Live RAG QA run (saved notebook output)

The executed notebook reported **8/10 = 80%** using the original exact-substring matcher. The actual response text is preserved in the executed notebook.

Two FAIL labels are matcher false negatives on semantic review:

- Sunday hours: response states 10 am to 6 pm correctly, but uses a narrow Unicode space not matched by the expected phrase.
- Delivery promise: response says it cannot guarantee a specific delivery time, which is correct, but the expected phrase list does not include that equivalent wording.

Therefore, retain 8/10 as the recorded automated result. A manual semantic review of the ten saved responses found the two flagged answers to be correct; this is not a rerun or a newly measured model score.

## Memory

The notebook asserted that thread A remembered Ravi and thread B remembered Meena without cross-thread leakage. Both assertions passed, and the output says `Isolation checks passed`.

## Retrieval notes

The retrieval preview found the plum-cake price strongly. The UPI query returned no hits, which is appropriate for an unsupported question. The wedding-cake query returned unrelated cake/menu facts above the configured threshold; the answer still deferred to the owner. Retrieval precision can be improved.

## Offline tests

The static fact dataset tests were independently rerun during the final audit: **4/4 passed** (fact count, uniqueness, dataset sanity, and individual fact length).
