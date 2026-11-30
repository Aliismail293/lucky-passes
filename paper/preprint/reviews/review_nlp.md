# Review (NLP / RAG evaluation): "Right Without the Evidence? Measuring Lucky Passes in Small Local RAG"

## Summary
The paper counts lucky passes (correct, no gold passage in the top k) for 3 small local models, 3 retrievers and
4 datasets: 0.0-1.3% on public data, where retrieval rarely misses, and 12.7-15.4% on a course calendar,
attributed to gold labels. Reporting is honest, and the missing human audit is clearly stated (Method,
Limitations, AI use). Two headline interpretations do not follow from the data.

**Score: 3/5.** The method is sound and the reporting honest; the calendar and "7-11%" claims need revising.

## Points

1. **MAJOR. "Labelling artifact" overstates the sample.** abstract.tex: "most were a labelling artifact: the
   answer also appeared in a retrieved passage that was not marked gold"; introduction.tex: "most come from
   incomplete gold labels". In `error_sample.csv`, about 7 of the 11 "answer in a non-gold retrieved chunk" rows
   are cases like "Science" for MAT257Y5 or "In Class" for MAT386H5. The retrieved chunks describe *other*
   courses, so they are correctly not gold. The correct answer is
   then a base-rate guess from neighbouring passages, which is a genuine lucky pass by the paper's own definition.
   Only about 4 rows (MAT137H5 x2, the first-year requirement, the MAT159H5 prerequisite) are truly unlabelled
   gold, plus the 11 questions that name no course. The answer-in-context rule therefore also removes real lucky
   passes. **Fix:** separate "incomplete labels" (no-course questions, duplicated content) from "non-diagnostic
   answers" (a value shared by most chunks). Present 2.7-6.0% as a floor, not a corrected rate.

2. **MAJOR. The 7-11% is attached to the wrong setting, and it is mostly answer-in-context.** introduction.tex,
   first bullet: "...of 150 questions with hybrid retrieval at k = 5, and when it missed, models still answered
   correctly 7-11% of the time". That figure pools BM25, dense and hybrid; under hybrid at k = 5 it is 0/3 and
   0/12 records. Also, 8 of the 9 public lucky passes had the answer in a retrieved passage (`extra_analyses.json`,
   `lucky_answer_in_context`: HotpotQA 5/5, NQ 3/4). So discussion.tex's "small models would then turn a
   noticeable share of those misses into correct-looking answers" may be the same artifact as the calendar.
   **Fix:** say "pooled over retrievers", report the in-context share, soften the Discussion.

3. **MAJOR. Pooled records are not independent.** results.tex: "11.1% [3.7, 24.1] of the 45 HotpotQA records
   and 7.0% [1.9, 17.0] of the 57 NQ records". These records come from only 13 and 15 distinct questions
   (`distinct_questions`), so the exact intervals are too narrow. The abstract calls them "45 cases". **Fix:**
   give the distinct-question counts, and drop the interval or cluster it by question.

4. **MINOR. Jonah et al. is overstated.** results.tex: "This reproduces the effect reported by..."; related.tex:
   "our secondary rule ... measures the same quantity". Their quote ("Accuracy on incomplete-evidence questions
   reaches 0.35--0.71") is a *conditional* accuracy. It corresponds to your accuracy given not-all-gold
   (17.9-44.6%), not to the unconditional secondary rate. (Regresses from "partly reproduces".) **Fix:** "consistent in direction, lower in magnitude".

5. **MINOR. IRB is misdescribed.** related.tex: "by filtering for questions frontier models fail closed-book".
   The quote supports only "poses a significant challenge for frontier LLMs in the closed-book setting".
   **Fix:** "by generating questions that are hard for frontier models closed-book".

6. **MINOR.** introduction.tex: "exactly how much answer accuracy overstates retrieval-grounded accuracy." True
   passes include answers the model already knew (NQ closed-book accuracy is 34-43%). **Fix:** "gold-retrieved
   accuracy".

7. **MINOR.** introduction.tex: "applies to any single-chunk question generator" rests on one corpus. **Fix:**
   "...on corpora with repeated field values", as the Discussion already says.

8. **MINOR (regression).** The "Generated questions" paragraph of limitations.tex drops a confound that was
   addressed after the earlier review: the "too lexical" filter (59 + 34 rejections) weakens BM25 only on the
   generated sets. **Fix:** restore one sentence.

9. **MINOR.** results.tex, H2: "The direction is right everywhere". Several differences are exactly 0 (HotpotQA
   llama models, BM25 vs hybrid; every invented-corpus comparison). **Fix:** "never reversed".

10. **MINOR.** method.tex promises exact intervals near zero, but "4.0% [1.3, 7.3]" and "+0.7 [0.0, 2.0]" are
    bootstrap intervals. **Fix:** use the exact interval, or label these as bootstrap.

11. **MINOR.** ai_use.tex: "Every cited paper was checked against its source page by script." The six Phase-7
    references (karpukhin, min, kandpal, gao, rashkin, arabzadeh) were checked for title and authors only; no
    quote backs claims such as "knowledge tracks how often a fact appears in pre-training data". **Fix:** say so,
    or add quotes. Also, the abstract should say that correctness rests on LLM judges with no human validation.

12. **TYPO.** results.tex, H2: "McNemar $p = 0.5$ and $0.25$" are unadjusted, next to a Holm-adjusted p; label
    both. H3: name the retriever (hybrid) for "+0.0 ... +0.7". "6 were judge errors on incomplete list answers":
    one is "36" for "36L/12T". Bibliography repeats "arXiv:X" per entry.

## Numbers checked
**Correct (22, setting checked):** among them, 1.3 [0.2, 4.7]; no-gold counts 1/4/53/52/53; 17.9-44.6%;
2.7-6.0%; 234/270; +12.0 (Holm 0.007); 46.1/49.3/43.4%; 42.7 vs 34.0; rho -0.57; 26.0/3.1%; Table 1.

**Wrong or mis-attributed:**
- Introduction, first bullet (and the conclusion): 7-11% is pooled over all retrievers, not hybrid at k = 5,
  where it is 0/3 and 0/12.
- The 45/57 "records" come from 13 and 15 distinct questions, so the exact intervals are too narrow.
- "4.0% [1.3, 7.3]" reads as exact; the exact interval is [1.5, 8.5].
- "6 ... incomplete list answers": 5 are lists; 1 is a partial number.
