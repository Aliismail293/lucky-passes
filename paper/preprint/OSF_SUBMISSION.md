# OSF Preprints submission sheet

Everything needed for https://osf.io/preprints/osf/submit. Claude could not fill in the form itself: OSF requires a
sign-in, and Claude does not enter passwords. Paste each field below; the final **Submit** click is Ali's.

| Field | Value |
|---|---|
| Server | OSF Preprints |
| File | `paper/preprint/lucky_passes_preprint.pdf` (in the `lucky-passes-paper` worktree, branch `phase-8-preprint`; also at tag `preprint-v1` on GitHub) |
| Title | Right Without the Evidence? Measuring Lucky Passes in Small Local RAG |
| Licence | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Subject | Physical Sciences and Mathematics → Computer Sciences → Artificial Intelligence and Robotics |
| Keywords / tags | retrieval-augmented generation; RAG evaluation; question answering; LLM-as-a-judge; gold labels; small language models |
| Authors | Ali Ekramy Ismail (University of Toronto Mississauga), the only author |
| Published elsewhere / DOI | No |
| Conflict of interest | No |
| Public data | Yes: https://github.com/Aliismail293/lucky-passes/tree/preprint-v1 |
| Preregistration | No. The hypotheses were committed to the repository before the full run, not registered with a registry. If OSF asks for an explanation, paste: "Hypotheses H1–H4 were written and committed to the public repository before the full run; they were not filed with a registry. Post-hoc analyses are labelled as such in the paper." |

## Abstract (plain text, for the OSF form)

Retrieval-augmented generation (RAG) is usually scored by answer accuracy alone, but a correct answer does not show that retrieval found the evidence. We call a correct answer with no gold passage in the top k a "lucky pass" and measure how often it happens with three small open-weight models (3B–8B parameters), three retrievers and four datasets: HotpotQA, Natural Questions (NQ), a university course calendar, and an invented corpus that no model can have seen. Correctness is decided by string matching and, where that fails, by LLM judges that were checked against another model's labels, not human ones. On HotpotQA and NQ, lucky passes are rare: at most 1.3% in each of 18 settings (n = 150 questions each; exact upper bounds 2.4–4.7%), mainly because retrieval almost never missed every gold passage, and 8 of the 9 lucky passes there had the answer in a retrieved passage anyway. Models did often answer correctly with only part of the evidence: 17.9–44.6% correct per setting on HotpotQA questions missing one of their two gold paragraphs. On the course calendar, 12.7–15.4% of answers were lucky passes with hybrid retrieval at k = 5 (up to 24.8% with BM25), but most cannot be told apart from artifacts of the test set: questions that name no course, and answers such as "In Class" that appear in many courses' entries. Lucky passes whose retrieved context did not contain the answer were 2.7–6.0% per setting. The invented-corpus control was uninformative, because dense and hybrid retrieval never missed on it. The practical lesson is that a lucky-pass count is only as good as the gold labels and questions behind it. We release the code, per-question records, and a four-step check for one's own RAG application.
