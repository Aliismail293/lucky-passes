# Statistics review: preprint "Right Without the Evidence?"

## Summary

Most of the earlier review is fixed. The preprint now has exact intervals at zero, accuracy given a miss, the
answer-in-context rule, a judge-free rate, Holm adjustment and a threshold sweep, and it calls H3 and H4 "not
testable". Method lists the post-hoc analyses clearly. Four problems remain:

- The 7–11% accuracy-given-miss headline rests on **5 distinct questions**, and its intervals treat correlated
  records as independent.
- "Flat" is read from overlapping intervals.
- The Holm family is padded with untestable and duplicate tests.
- Several numbers are attached to the wrong setting.

All are text fixes.

**Score: 3 / 5.** It moves to 4 once points 1–4 are fixed.

## Points

1. **MAJOR. Pooled accuracy given a miss counts records, and its intervals are too narrow.** Abstract, §4.1, Intro,
   Discussion, Conclusion. The 45 HotpotQA records come from 13 distinct questions and the 57 NQ records from 15.
   The correct ones come from only **3** and **2** questions. Clopper–Pearson on 45 records assumes independent
   trials; at question level, 3/13 gives [5.0, 53.8] and 2/15 gives [1.7, 40.5]. Most records are BM25 misses
   (30/45, 42/57). **Fix:** state the question counts in the abstract and §4.1, use a question-cluster bootstrap
   or the question-level exact interval, and soften the Discussion's "noticeable share" to an existence claim.

2. **MAJOR. "Flat" is claimed from overlapping intervals.** Location: H2, "flat across k (46.1%, 49.3%, 43.4%)". The
   exact intervals are [35.4, 57.0], [37.2, 61.4] and [29.8, 57.7]. There is no test. A change of 15–20 points cannot be excluded. **Fix:** write "no detectable change". Add the
   decomposition: holding 43.4% fixed, the 89 misses at k = 1 predict about 39 of the 41 lucky passes. That
   supports "mostly more misses" without claiming flatness.

3. **MAJOR. The Holm family decides "only llama3.2:3b".** Location: Method; H2. Of the 60 tests, 24 have zero
   discordant pairs and cannot reject. Nine more are duplicates: on the calendar and the invented corpus,
   `lucky_pass` and `lucky_pass_all` are the same test. Holm over the 27 remaining tests gives UTM BM25 vs hybrid
   p = 0.028 (qwen2.5:7b), 0.049 (llama3.1:8b) and 0.003 (llama3.2:3b), so all three survive. The family was
   chosen post hoc. **Fix:** drop the duplicates, and either report both families or declare the main-rule H2
   tests as the family. Do not let qwen2.5:7b's p = 0.07 read as no effect.

4. **MAJOR. Tests with almost no power are read as showing a direction.** Location: H2, "direction is right
   everywhere ... clear only on the calendar". The public k tests have 2 and 3 discordant pairs, so the smallest
   possible p is 0.5 or 0.25. **Fix:** remove "everywhere", and say these tests can neither support nor rule out an
   effect.

5. **MINOR. Raw and adjusted p values are mixed.** H2 sets "Holm p = 0.007" beside the raw p = 0.5 and 0.25 (their
   Holm values are 1.0). H3's p = 0.015 lies outside the family, and HotpotQA (p = 0.58) is omitted. **Fix:** label
   each p as raw or Holm, and write "on NQ (unadjusted p = 0.015; HotpotQA p = 0.58)".

6. **MINOR. The interval policy is inconsistent.** Method promises exact intervals "for rates near zero". The table
   uses exact intervals for every lucky-pass cell, including 15.4%, while H3's 4.0% carries a bootstrap interval
   [1.3, 7.3] (exact [1.5, 8.5]). The paired differences "+1.3 [0.0, 3.3]" and "+0.7 [0.0, 2.0]" are still
   degenerate bootstrap intervals; this was W2 of the earlier review. **Fix:** use exact intervals for all lucky,
   memory-lucky and conditional rates. Where five or fewer pairs are discordant, give the discordant counts.

7. **MINOR. A share is given in records only.** Location: §4.2, "234 of the 270 ... records". The 270 records come
   from 57 questions; the earlier review found 40 of 57 (70%, not 87%). The figure "1.3–11.8% (n = 75–76)" is for a
   different population. **Fix:** add the question counts and write "on the remaining questions".

8. **MINOR. The categorised sample is drawn by record.** Its 30 records cover only 25 questions. **Fix:** "22 of 30
   (73% [54, 88]) were label or question artifacts".

9. **MINOR. "Conclusion holds throughout" is vague.** At threshold 5 the per-setting maximum is 13.2%, which
   overlaps 12.7–15.4%. **Fix:** give the pooled 3.3–6.4% across thresholds.

10. **MINOR.** The contains-only (judge-free) rate is missing from Method's post-hoc list. In §4.5, "more lenient"
    should be "accepted more often", since the judge may be correctly accepting paraphrases.

11. **TYPO.** Figure 1: note that the bootstrap bands collapse to zero on public data.

## Wrong or mis-attributed numbers

- **Intro, bullet 1:** "7–11%" directly follows the hybrid k = 5 miss counts. Under hybrid k = 5 it is 0/3
  (HotpotQA) and 0/12 (NQ) records. The 7–11% pools all retrievers.
- **H3, "never exceed 4.0% in any setting":** the k-sweep calendar cell at k = 1 is 4.7% (7/150). The interval given
  with 4.0% is the bootstrap interval, not the exact one.
- **H2, "direction is right everywhere":** the invented corpus (k test) and HotpotQA BM25 vs hybrid for both llama
  models are ties (0 vs 0).
- **Abstract, "45 / 57 cases":** these are records, from 13 and 15 questions.
- **H2, p = 0.5 and p = 0.25:** these are unadjusted, while the 0.007 beside them is Holm-adjusted.

**Verified correct (29 numbers):** the table cells, and every Results-section rate, interval, count and p value not listed above.
