# Practitioner review: "Right Without the Evidence? Measuring Lucky Passes in Small Local RAG" (preprint)

## Summary
The preprint counts correct RAG answers with no gold passage in the top k, for three small local models, three retrievers and four datasets. They are rare on HotpotQA and NQ because retrieval almost never misses. On a course calendar they look common, but they mostly come from incomplete single-chunk gold labels. The framing is much better than in the fact-sheet version. The takeaway ("a lucky-pass count is only as good as the gold labels behind it") is clear and useful. It is honest about having no human labels. What remains: the recipe's step 4 is wrong as written, the repository link does not resolve, and the calendar analyses cannot be rerun from the repository.

**Score: 3.5 / 5.** Confidence 4/5. I spot-checked 25 numbers; see the end.

## Points

1. **MAJOR: Discussion, recipe step (4).** "A correct closed-book answer points to memory, a wrong one to a guess from neighbouring passages." Your data contradict both halves. Closed-book accuracy on the invented corpus is 6.2–10.4% although memory is impossible, and "In Class" or "Science" can be guessed with no context. Judge errors (6 of 30 sampled lucky passes) are not mentioned; the README's step 4 mentions them. Fix: "A correct closed-book answer is memory *or* a guessable default. A wrong one is a guess, an unlabelled passage, or a judge error. Read a sample by hand."

2. **MAJOR: Data and Code Availability.** `\repolink` points to `tree/preprint-v1`. No such tag exists locally or on `origin` (`git ls-remote --tags` returns nothing). Fix: push the tag before posting, and cite a commit hash or a Zenodo DOI.

3. **MAJOR: Availability, reproducibility of the calendar result.** The UTM corpus is not in the repository and is not downloaded. `LP_UTM_CORPUS` defaults to `~/Desktop/waypoint/data/corpus`. `scripts/extra_analyses.py` (`passage_texts`) and `utm_sensitivity.py` need it, so the answer-in-context rule, the boilerplate counts and the sweep cannot be rerun from a fresh clone. That is the main finding. The statement also lists licences for HotpotQA and NQ only, while `data/LICENSES.md` marks the calendar text's terms as **open**. Fix: say the calendar text is not redistributed, and that its analyses need a local copy. Note that MIT covers the code, not the CC BY-SA question text in `results/`.

4. **MAJOR: Abstract.** The abstract never says that all correctness labels come from LLM judges with no human audit. Fix: add "Correctness is judged by LLMs; no human audit was done."

5. **MINOR: Discussion, recipe steps (1)–(3), usability.** "All available in our released code" overstates what the release does. The scripts read hard-coded `results/` paths, with no entry point for one's own logs. Fix: add a short script that takes JSONL, or say "implemented for our records". Add two caveats. Answer-in-context works only for short extractive answers: it fails on long-form answers, and very short ones ("3", "Science") match too easily. And for the common case of *no* gold labels, answer-in-context alone is a usable proxy; say so in one line.

6. **MINOR: Introduction, first bullet.** The "7–11% … when it missed" follows the hybrid miss counts, but it is pooled over all retrievers. With hybrid retrieval, the 15 miss records had 0 correct answers. Fix: "pooled over all retrievers, …".

7. **MINOR: Abstract and §4.1, "45 cases" and "57 cases".** These are records from only 13 and 15 distinct questions (`distinct_questions`), so the intervals treat dependent records as independent. Fix: "45 records from 13 questions", and say the intervals ignore clustering.

8. **MINOR: Abstract.** It gives only the hybrid calendar range; BM25 and dense give 19.3–24.8% (README: "13–25%"). Fix: "12.7–15.4% with hybrid retrieval (up to 24.8% with BM25)".

9. **MINOR: Title.** It fits the question, not the answer. Consider a subtitle such as "…: Rare, and Mostly Missing Gold Labels".

10. **MINOR: Table 1.** "No gold retrieved" is a count, but the caption says "rates in %". Fix: "(count)" in the header. Non-specialists stall in the §4.1 secondary-rule paragraph and in H2. Gloss McNemar, Holm and reciprocal rank fusion in a few words each.

11. **MINOR: Use of AI Tools.** Clear and honest. Say how the author "checked the results", whether a human read each cited paper (not only "checked … by script"), and which Claude Opus version wrote the reference labels.

12. **MINOR: Limitations, "No human labels".** Plain and honest. Add that the judge error rates (16.0% false accept, 17.4% false reject) are as large as the calendar effect.

13. **TYPO: Introduction, contributions.** "The reasons are the main contribution" introduces three bullets, but the third (the harness) is not a reason. Reword to "The reasons, and a harness, are the contributions."

## Number spot-check (25 checked)
These match the results files: the public 0.0–1.3% and its top cells, the bounds 2.4/4.7, misses 1/4, pooled 11.1/7.0 with their intervals, the secondary-rule 6.7/24.7/17.9–44.6, calendar 12.7–15.4, 2.7–6.0, 5.3, 74 questions / 234 of 270 records / the 2–20 sweep, the sample's 11/11/6/1/1, contains-only 8.0–19.5, the k and BM25 effects with Holm p, 46.1/49.3/43.4, closed-book 42.7 vs 34.0, ρ = −0.57, judge 26.0/3.1, and H3 +0.7.

**Wrong or mislabelled:**
- §4.3 H3: "4.0% [1.3, 7.3]" is the bootstrap interval. §3 says exact intervals are used for rates near zero. The exact interval for 6/150 is **[1.5, 8.5]** (`memory_lucky_exact`).
- Introduction: the "7–11%" is attributed to hybrid misses (point 6); under hybrid it is 0/3 and 0/12.
