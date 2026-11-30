# Response to the internal reviews of the preprint (2026-11-29)

Three reviewer sub-agents reviewed the first preprint draft (commit 51abf7a): NLP 3/5, statistics 3/5,
practitioner 3.5/5. Their reviews are in `paper/preprint/reviews/`. Every change was made from the committed records,
with no model calls. The new numbers come from `scripts/review2_analyses.py` → `results/review2_analyses.json`, so
check_numbers can verify them. The earlier review round of the fact-sheet version is in `paper/RESPONSE_TO_REVIEWS.md`.

## Shared points (two or three reviewers)

| Point | Change |
|---|---|
| "7–11% correct given a miss" sat next to the hybrid miss counts, but it pools all retrievers (hybrid: 0/3, 0/12) | The intro now says that none of the hybrid misses was answered correctly. The pooled figure is reported by question: 3 of 13 HotpotQA (23.1% [5.0, 53.8]) and 2 of 15 NQ (13.3% [1.7, 40.5]), noting the pool is mostly BM25. Record-level CIs removed. |
| Pooled records treated as independent ("45 cases") | Replaced throughout by question counts with question-level exact intervals. |
| "Labelling artifact" overstated; most "non-gold chunk" cases are other courses' identical field values, not unlabelled gold | Reframed as "non-diagnostic questions and answers" (abstract, intro, §4.2, conclusion). The answer-in-context rate is now called a floor, not a corrected rate. |
| 8 of the 9 public lucky passes have the answer in context; the Discussion's "noticeable share" was unsupported | Stated in §4.1. Discussion softened: correct answers with no evidence at all remain an open question. |
| Exact vs bootstrap intervals inconsistent (4.0% [1.3, 7.3]; degenerate paired intervals) | Method now promises exact intervals for every lucky, memory-lucky and conditional rate. H3 uses 4.0% [1.5, 8.5] and gives discordant counts instead of degenerate intervals. |
| Raw and Holm p-values mixed | Each p is labelled. NQ closed-book p = 0.015 is marked unadjusted, and HotpotQA p = 0.58 is added. |
| "Direction is right everywhere" | Now "No comparison went the other way" (ties exist). The public k tests are described as 2 and 3 discordant questions that can neither support nor rule out an effect. |
| No mention of LLM judging / no human labels in the abstract | Added. |

## Statistics review

| Point | Change |
|---|---|
| 1. Pooled records | See above. |
| 2. "Flat" from overlapping intervals | Now "no detectable change", plus the decomposition: 89 misses × the k = 5 rate predicts 38.6 lucky passes vs 41 observed. |
| 3. The Holm family is padded with untestable and duplicate tests | Both families are reported. All 60 tests: only llama3.2:3b survives. 27 testable, non-duplicate tests: 0.003, 0.029 and 0.052 (llama3.1:8b). The reviewer's hand computation gave 0.049; the script gives 0.052. Both families were fixed after the data. |
| 4. Low-power tests | See above. |
| 5. p labels | Done. |
| 6. Interval policy | Done. |
| 7. 234/270 given in records only | Added: 40 of the 57 questions with any lucky pass. |
| 8. Error sample drawn by record | Now "30 records (25 questions)", with a 73.3% [54.1, 87.7] artifact share. |
| 9. "Conclusion holds throughout" is vague | Now the pooled range across thresholds, 3.3–6.4%. |
| 10. Judge-free rate missing from the post-hoc list; "more lenient" | Both fixed ("accepted more often", with the paraphrase caveat). |
| 11. Figure bands collapse | Said in the caption. |

## NLP review

| Point | Change |
|---|---|
| 1, 2, 3 | See shared points. |
| 4. Jonah et al. "reproduced" | Now "consistent in direction, though lower". Related Work calls it "a comparable conditional quantity" (accuracy given not all gold). |
| 5. IRB misdescribed | Now "generating questions that are hard for frontier models closed-book", matching the verified quote. |
| 6. "Retrieval-grounded accuracy" | Now "how much answer accuracy exceeds the true-pass rate, the share of questions answered correctly with a gold passage retrieved". |
| 7. "Applies to any single-chunk generator" | Narrowed to "likely for single-chunk question generators on documents with repeated field values". |
| 8. "Too lexical" filter confound dropped | Restored in Limitations. |
| 9–10 | See shared points. |
| 11. Citation verification overstated | The AI-use statement now says that titles and authors were matched for every paper, and a supporting quote for most. |
| 12. Abstract and judges | Done. |
| 13. Typos | p labels and retriever named. "Judge errors that accepted incomplete answers" no longer says "list". The duplicate arXiv ID in the bibliography is fixed in `scripts/make_bib.py`. |

## Practitioner review

| Point | Change |
|---|---|
| 1. Recipe step 4 wrong; judge errors missing | Step 4: a correct closed-book answer suggests memory *or an easy guess* (6.2–10.4% closed-book on the invented corpus). Step 3 now includes rechecking the judge and checking shared answer values. |
| 2. The `preprint-v1` tag doesn't exist | Created and pushed with this commit. |
| 2. The calendar corpus isn't in the repo | Data and Code Availability now says the calendar text is not redistributed, and which analyses need it. |
| 2. Licences | Code MIT; records quoting HotpotQA and NQ keep CC BY-SA. |
| 3. Judges in the abstract | Done. |
| 4. Number attachments | Fixed (hybrid miss counts; question counts; exact interval). The abstract now also gives "up to 24.8% with BM25". |
| 5. "All available in our released code" overstated | Now: "our released scripts implement them for the datasets here and need only per-question logs of …". Answer-in-context is noted to work only for short extractive answers, and to need no gold labels. |
| 5. Title subtitle | **Not taken.** The title asks the question the paper answers. Ali can change it on OSF before submitting. |

## Presentation review (after the 2026-11-30 revision; `reviews/review_presentation.md`)

| Point | Change |
|---|---|
| 1. Table 2 too small | Body `\scriptsize` with `\tiny` intervals, `tabcolsep` 4pt, Hit@5 without interval and defined in the caption. |
| 2. Appendix floats before their sections | Each float follows its section's text; `\FloatBarrier` before every appendix section. |
| 3. Model names | Short table names (Qwen 7B, Llama 8B, Llama 3B) defined once in §3; "Llama models'" capitalised. |
| 4. Table 1 | "Lucky, ans. not in ctx." defined; count column labelled ($n$); caption says partial evidence equals "Lucky" where each question has one gold passage, and §3 now says partial evidence differs from a lucky pass only for questions with several gold passages. |
| 5. Table 2 caption | "...only for questions with several gold passages". |
| 6. Figure 1 | Caption says the two left cells are the same question with hybrid and BM25 retrieval, and that questions are quoted as in the datasets (the lower-case question is NQ's own text); typographic quotes; italic $k$; "Miss" renamed "Wrong, no gold". |
| 7. Palette | Figure 4 encodes datasets with ink and greys plus markers, not the retriever hues; Figure 3b bars use the blue of 3a. |
| 8. Print size | Figure 3a legend at 7 pt; Figure 4 drawn at column width with the legend above the plot; "Holm (60)" / "Holm (27)" headers. |
| 9. Figure 2a zeros; "18 combinations" | **Zeros kept** as coloured baseline ticks with the caption note, so a zero bar stays visible per retriever. The 18-setting claim now cites Table 2. |
| 10. "Three checks (Figure 3)" | Now cites Figure 3 and Table 3. |
| 11. Table order | Table numbers follow first mention. |
| 12. Repetition | The rate identity is stated once in §3; §4.1 and §5 no longer repeat it. Check steps 1 (miss rate as an upper bound) and 2 (count, giving the rate) no longer overlap. The check stays in the abstract, intro and §5 as the paper's practical contribution. |
| 13. Terminology | "memory-lucky" throughout; "BEIR NQ". |
| 14. URL gaps | Data and Code Availability is set ragged-right. |
| 15. References as arXiv preprints | **Not changed.** The bibliography is generated from the verified arXiv records by `scripts/make_bib.py`; switching to venue entries would bypass that check. Listed for Ali in NEEDS_ALI.md as optional. |
| 16. Thousands separators | 20,000 and 66,581 now use separators; `check_numbers.py` joins `{,}` separated digits before checking (with a test). |
| 17. Phrasing | All three applied. |
| 18. $n = 149$ | "149 for Llama 3.1 8B on the calendar" in Table 1, Limitations and Appendix A. |
