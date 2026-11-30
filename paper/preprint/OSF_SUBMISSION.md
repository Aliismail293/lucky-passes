# OSF Preprints submission sheet

Everything needed for https://osf.io/preprints/osf/submit. Claude could not fill in the form itself: OSF requires a
sign-in, and Claude does not enter passwords. Paste each field below; the final **Submit** click is Ali's.

| Field | Value |
|---|---|
| Server | OSF Preprints |
| File | `paper/preprint/lucky_passes_preprint.pdf` (in the `lucky-passes-paper` worktree, branch `phase-8-preprint`; also at tag `preprint-v2` on GitHub, which supersedes `preprint-v1`) |
| Title | Lucky Passes in Small Local RAG Are Rare, and Test Sets Inflate Them (or the option Ali picks in NEEDS_ALI.md) |
| Licence | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Subject | Physical Sciences and Mathematics → Computer Sciences → Artificial Intelligence and Robotics |
| Keywords / tags | retrieval-augmented generation; RAG evaluation; question answering; LLM-as-a-judge; gold labels; small language models |
| Authors | Ali Ismail (University of Toronto Mississauga), the only author |
| Published elsewhere / DOI | No |
| Conflict of interest | No |
| Public data | Yes: https://github.com/Aliismail293/lucky-passes/tree/preprint-v2 |
| Preregistration | No. The hypotheses were committed to the repository before the full run, not registered with a registry. If OSF asks for an explanation, paste: "Hypotheses H1–H4 were written and committed to the public repository before the full run; they were not filed with a registry. Post-hoc analyses are labelled as such in the paper." |

## Abstract (plain text, for the OSF form)

The same text as the PDF's abstract.

Retrieval-augmented generation (RAG) is usually evaluated by answer accuracy alone, yet a correct answer does not show that retrieval found the evidence. We measure "lucky passes", correct answers with no gold passage among those retrieved, for three small open-weight models served locally, three retrievers and four datasets: HotpotQA, Natural Questions, a university course calendar and an invented corpus. We find three things. First, on the public benchmarks lucky passes are rare, at most 1.3% per setting, because retrieval almost never misses every gold passage. Second, correct answers from partial evidence are common: on HotpotQA, models answered up to 44.6% of questions correctly when one of their two gold paragraphs was missing. Third, on real documents, test-set artifacts can masquerade as lucky passes: on the course calendar, most apparent lucky passes came from questions that name no course or from answers shared by many entries. A four-step check, which bounds lucky passes by the miss rate and tests whether the answer appears in the retrieved text, separates such artifacts from genuine lucky passes. We release the code, per-question records and the check.
