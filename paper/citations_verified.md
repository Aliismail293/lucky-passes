# Citations verified

Ground rule B2.3: a reference is used only if its page was fetched and the title and authors match.

**How this was checked (2026-11-24):** `uv run python scripts/verify_citations.py --file paper/references.txt
--out paper/verified_pages.json`. For arXiv and ACL Anthology the script fetches the abstract page and reads its
`citation_title` / `citation_author` / `citation_date` meta tags. For DOIs it fetches the Crossref record. Every
page returned HTTP 200 with a title matching the one we cite. The raw fetched metadata, including abstracts, is in
`paper/verified_pages.json`. The supporting quotes in `related_work_notes.md` are copied from those fetched abstracts.
For Natural Questions the quote comes from the ACL Anthology page (https://aclanthology.org/Q19-1026/), which was also
fetched. The same command re-runs the check (Phase 7, step 4).

33 references, all verified; 25 cited in their published version since 2026-11-30 (see below) (6 added on 2026-11-26 after the Phase 7 review). "Authors" lists the first three as the page gives them; the full list is in the JSON.

| # | Key | Title (as on the page) | Authors (first 3) | Date on page | Link | Status |
|---|---|---|---|---|---|---|
| 1 | liu2026seedrg | Generating Leakage-Free Benchmarks for Robust RAG Evaluation | Liu, Jiayi; Zhang, Jiaxing; Jin, Bowen (4 total) | 2026-05-09 | https://arxiv.org/abs/2605.08838 | verified |
| 2 | cho2026rare | RARE: Redundancy-Aware Retrieval Evaluation Framework for High-Similarity Corpora | Cho, Hanjun; Lee, Jay-Yoon | 2026 (Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 20160–20185) | https://aclanthology.org/2026.acl-long.923/ | verified (venue page) |
| 3 | yigitsert2026reliability | Evaluating RAG Reliability under Clean, Misleading, and Mixed Retrieval | Yigit-Sert, Sevgi | 2026-06-05 | https://arxiv.org/abs/2606.07783 | verified |
| 4 | astaraki2026iterative | When Iterative RAG Beats Ideal Evidence: A Diagnostic Study in Scientific Multi-hop Question Answering | Astaraki, Mahdi; Saloot, Mohammad Arshi; Kasmaee, Ali Shiraee (5 total) | 2026 (Transactions on Machine Learning Research) | https://openreview.net/forum?id=pa5TnBdyDP | verified (TMLR BibTeX) |
| 5 | jonah2026controlled | Controlled Evaluation of Graph and Multimodal Augmentation in RAG for Document Question Answering | Jonah, Sokipriala; Akinseloyin, Opeoluwa; Ajao-Olarinoye, Michael (4 total) | 2026-07-18 | https://arxiv.org/abs/2607.16604 | verified |
| 6 | li2025okbench | OKBench: Democratizing LLM Evaluation with Fully Automated, On-Demand, Open Knowledge Benchmarking | Li, Yanhong; Xu, Tianyang; Tang, Kenan (6 total) | 2025-10-31 | https://arxiv.org/abs/2511.08598 | verified |
| 7 | do2026irb | IRB: Automated Generation of Robust Factuality Benchmarks | Do, Lam Thanh; Taleka, Bhagyashree; Bhutta, Hozaifa Ammar (6 total) | 2026-02-08 | https://arxiv.org/abs/2602.08070 | verified |
| 8 | lin2026hybridrag | How Much Reasoning Do Retrieval-Augmented Models Add beyond LLMs? A Benchmarking Framework for Multi-Hop Inference over Hybrid Knowledge | Lin, Junhong; Zhang, Bing; Wang, Song (7 total) | 2026 (Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2, pp. 9403–9414) | https://doi.org/10.1145/3770855.3817481 | verified (Crossref) |
| 9 | zhang2024retrievalqa | RetrievalQA: Assessing Adaptive Retrieval-Augmented Generation for Short-form Open-Domain Question Answering | Zhang, Zihan; Fang, Meng; Chen, Ling | 2024 (Findings of the Association for Computational Linguistics: ACL 2024, pp. 6963–6975) | https://aclanthology.org/2024.findings-acl.415/ | verified (venue page) |
| 10 | salemi2024erag | Evaluating Retrieval Quality in Retrieval-Augmented Generation | Salemi, Alireza; Zamani, Hamed | 2024 (Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval, pp. 2395–2400) | https://doi.org/10.1145/3626772.3657957 | verified (Crossref) |
| 11 | mallen2023popqa | When Not to Trust Language Models: Investigating Effectiveness of Parametric and Non-Parametric Memories | Mallen, Alex; Asai, Akari; Zhong, Victor (6 total) | 2023 (Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 9802–9822) | https://aclanthology.org/2023.acl-long.546/ | verified (venue page) |
| 12 | roberts2020knowledge | How Much Knowledge Can You Pack Into the Parameters of a Language Model? | Roberts, Adam; Raffel, Colin; Shazeer, Noam | 2020 (Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 5418–5426) | https://aclanthology.org/2020.emnlp-main.437/ | verified (venue page) |
| 13 | lewis2021overlap | Question and Answer Test-Train Overlap in Open-Domain Question Answering Datasets | Lewis, Patrick; Stenetorp, Pontus; Riedel, Sebastian | 2021 (Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: Main Volume, pp. 1000–1008) | https://aclanthology.org/2021.eacl-main.86/ | verified (venue page) |
| 14 | longpre2021conflicts | Entity-Based Knowledge Conflicts in Question Answering | Longpre, Shayne; Perisetla, Kartik; Chen, Anthony (6 total) | 2021 (Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, pp. 7052–7063) | https://aclanthology.org/2021.emnlp-main.565/ | verified (venue page) |
| 15 | lewis2020rag | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | Lewis, Patrick; Perez, Ethan; Piktus, Aleksandra (12 total) | 2020 (Advances in Neural Information Processing Systems, vol. 33, pp. 9459–9474) | https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html | verified (venue page) |
| 16 | es2024ragas | RAGAs: Automated Evaluation of Retrieval Augmented Generation | Es, Shahul; James, Jithin; Espinosa-Anke, Luis (4 total) | 2024 (Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations, pp. 150–158) | https://aclanthology.org/2024.eacl-demo.16/ | verified (venue page) |
| 17 | saadfalcon2024ares | ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems | Saad-Falcon, Jon; Khattab, Omar; Potts, Christopher (4 total) | 2024 (Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 338–354) | https://aclanthology.org/2024.naacl-long.20/ | verified (venue page) |
| 18 | chen2024rgb | Benchmarking Large Language Models in Retrieval-Augmented Generation | Chen, Jiawei; Lin, Hongyu; Han, Xianpei (4 total) | 2024 (Proceedings of the AAAI Conference on Artificial Intelligence, vol. 38(16), pp. 17754–17762) | https://doi.org/10.1609/aaai.v38i16.29728 | verified (Crossref) |
| 19 | ru2024ragchecker | RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation | Ru, Dongyu; Qiu, Lin; Hu, Xiangkun (18 total) | 2024 (Advances in Neural Information Processing Systems, vol. 37, pp. 21999–22027) | https://proceedings.neurips.cc/paper_files/paper/2024/hash/27245589131d17368cccdfa990cbf16e-Abstract-Datasets_and_Benchmarks_Track.html | verified (venue page) |
| 20 | kamalloo2023evaluating | Evaluating Open-Domain Question Answering in the Era of Large Language Models | Kamalloo, Ehsan; Dziri, Nouha; Clarke, Charles L. A. (4 total) | 2023 (Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 5591–5606) | https://aclanthology.org/2023.acl-long.307/ | verified (venue page) |
| 21 | zheng2023judge | Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Zheng, Lianmin; Chiang, Wei-Lin; Sheng, Ying (13 total) | 2023 (Advances in Neural Information Processing Systems 36, pp. 46595–46623) | https://doi.org/10.52202/075280-2020 | verified (Crossref) |
| 22 | yang2018hotpotqa | HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering | Yang, Zhilin; Qi, Peng; Zhang, Saizheng (7 total) | 2018 (Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, pp. 2369–2380) | https://aclanthology.org/D18-1259/ | verified (venue page) |
| 23 | kwiatkowski2019nq | Natural Questions: A Benchmark for Question Answering Research | Tom Kwiatkowski; Jennimaria Palomaki; Olivia Redfield (18 total) | 2019-11 (TACL vol. 7) | https://doi.org/10.1162/tacl_a_00276 and https://aclanthology.org/Q19-1026/ | verified |
| 24 | lee2019latent | Latent Retrieval for Weakly Supervised Open Domain Question Answering | Lee, Kenton; Chang, Ming-Wei; Toutanova, Kristina | 2019 (Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pp. 6086–6096) | https://aclanthology.org/P19-1612/ | verified (venue page) |
| 25 | thakur2021beir | BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models | Thakur, Nandan; Reimers, Nils; Rücklé, Andreas (5 total) | 2021 (Proceedings of the Neural Information Processing Systems Track on Datasets and Benchmarks, vol. 1) | https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/65b9eea6e1cc6bb9f0cd2a47751a186f-Abstract-round2.html | verified (venue page) |
| 26 | robertson2009bm25 | The Probabilistic Relevance Framework: BM25 and Beyond | Stephen Robertson; Hugo Zaragoza | 2009 (Foundations and Trends in IR) | https://doi.org/10.1561/1500000019 | verified (Crossref) |
| 27 | cormack2009rrf | Reciprocal rank fusion outperforms condorcet and individual rank learning methods | Gordon V. Cormack; Charles L A Clarke; Stefan Buettcher | 2009 (SIGIR '09) | https://doi.org/10.1145/1571941.1572114 | verified (Crossref) |
| 28 | karpukhin2020dpr | Dense Passage Retrieval for Open-Domain Question Answering | Karpukhin, Vladimir; Oğuz, Barlas; Min, Sewon (8 total) | 2020 (Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 6769–6781) | https://aclanthology.org/2020.emnlp-main.550/ | verified (venue page) |
| 29 | min2019compositional | Compositional Questions Do Not Necessitate Multi-hop Reasoning | Min, Sewon; Wallace, Eric; Singh, Sameer (6 total) | 2019 (Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pp. 4249–4257) | https://aclanthology.org/P19-1416/ | verified (venue page) |
| 30 | kandpal2022longtail | Large Language Models Struggle to Learn Long-Tail Knowledge | Kandpal, Nikhil; Deng, Haikang; Roberts, Adam (5 total) | 2023 (International Conference on Machine Learning, pp. 15696–15707) | https://proceedings.mlr.press/v202/kandpal23a.html | verified (venue page) |
| 31 | gao2023alce | Enabling Large Language Models to Generate Text with Citations | Gao, Tianyu; Yen, Howard; Yu, Jiatong (4 total) | 2023 (Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488) | https://aclanthology.org/2023.emnlp-main.398/ | verified (venue page) |
| 32 | rashkin2021ais | Measuring Attribution in Natural Language Generation Models | Rashkin, Hannah; Nikolaev, Vitaly; Lamm, Matthew (10 total) | 2023 (Computational Linguistics, vol. 49(4), pp. 777–840) | https://doi.org/10.1162/coli_a_00486 | verified (Crossref) |
| 33 | arabzadeh2021shallow | Shallow pooling for sparse labels | Arabzadeh, Negar; Vtyurina, Alexandra; Yan, Xinyi (4 total) | 2022 (Information Retrieval Journal, vol. 25(4), pp. 365–385) | https://doi.org/10.1007/s10791-022-09411-0 | verified (Crossref) |

Notes
- Dates are the arXiv first-submission dates shown on each page. Where a paper was later published at a venue, the
  BibTeX in Phase 6 must use the venue version, and that version must be checked again before it is used.
- Refs 26 and 27 were checked through Crossref only; neither page has an abstract. They are cited only for the
  methods their titles name (BM25, RRF). The quote in the notes is therefore the title.
- Two close papers (refs 4 and 5) were also read in full HTML for NOVELTY.md. Claims about their method details
  that go beyond the abstract are marked "(full text)" in the notes and must be re-read before the paper cites them.

## Re-verification (Phase 7, step 4)

- 2026-11-25 02:00: `scripts/verify_citations.py --file paper/references.txt --check-quotes paper/related_work_notes.md` re-fetched all 28 pages: every one HTTP 200 with the same title and authors as `verified_pages.json`; 0 quotes not found. Every key cited in `paper/main.tex` and `paper/sections/` is in `references.bib`. Re-run once more on the final reference list before submission.
- 2026-11-26 (Phase 7, after the internal review): added 6 references suggested by the NLP reviewer (rows 28–33). `scripts/verify_citations.py --file paper/references.txt --out paper/verified_pages.json --check-quotes paper/related_work_notes.md` re-fetched all 34 pages (33 references plus the Natural Questions ACL page): every one resolved with a matching title; 0 quotes not found. Re-run once more on the final reference list before submission.

## Published versions (2026-11-30)

Every arXiv entry was checked for a published version: Semantic Scholar's API (`venue`, `externalIds`) to find
candidates, the arXiv page's journal-ref and comments fields, and the ACL Anthology event pages for ACL 2026,
EACL 2026, EMNLP 2025 and Findings 2026. (DBLP and OpenReview were not usable: both put a bot check in front of
scripted requests.) Each published version was then fetched from the venue itself with
`scripts/verify_citations.py`: the ACL Anthology, NeurIPS, PMLR pages through their `citation_*` meta tags, DOIs
through Crossref, and TMLR through the BibTeX record on jmlr.org (`bib:` kind). The title and author list were
compared with the arXiv record: all 25 match. The only differences are spellings on the venue page: BEIR's
"Heterogenous" is "Heterogeneous" there, Ragas is "RAGAs", and two names drop an accent or hyphen
("Espinosa Anke", "Oguz"). `paper/references.bib` now uses the venue version (`scripts/make_bib.py`), with pages
and volume where the venue gives them. The arXiv pages stay in `references.txt` and `verified_pages.json`,
because the supporting quotes in `related_work_notes.md` come from those abstracts; the quote check still finds
every quote. Full re-check: 59 pages fetched, 59 resolved, 0 quotes not found.

| Key | Was | Now | Verified at | How |
|---|---|---|---|---|
| lin2026hybridrag | arXiv:2602.10210 | Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2, pp. 9403–9414, 2026 | https://doi.org/10.1145/3770855.3817481 | doi |
| salemi2024erag | arXiv:2404.13781 | Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval, pp. 2395–2400, 2024 | https://doi.org/10.1145/3626772.3657957 | doi |
| mallen2023popqa | arXiv:2212.10511 | Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 9802–9822, 2023 | https://aclanthology.org/2023.acl-long.546/ | url |
| roberts2020knowledge | arXiv:2002.08910 | Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 5418–5426, 2020 | https://aclanthology.org/2020.emnlp-main.437/ | url |
| lewis2021overlap | arXiv:2008.02637 | Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: Main Volume, pp. 1000–1008, 2021 | https://aclanthology.org/2021.eacl-main.86/ | url |
| longpre2021conflicts | arXiv:2109.05052 | Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, pp. 7052–7063, 2021 | https://aclanthology.org/2021.emnlp-main.565/ | url |
| lewis2020rag | arXiv:2005.11401 | Advances in Neural Information Processing Systems, vol. 33, pp. 9459–9474, 2020 | https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html | url |
| es2024ragas | arXiv:2309.15217 | Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations, pp. 150–158, 2024 | https://aclanthology.org/2024.eacl-demo.16/ | url |
| saadfalcon2024ares | arXiv:2311.09476 | Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 338–354, 2024 | https://aclanthology.org/2024.naacl-long.20/ | url |
| chen2024rgb | arXiv:2309.01431 | Proceedings of the AAAI Conference on Artificial Intelligence, vol. 38(16), pp. 17754–17762, 2024 | https://doi.org/10.1609/aaai.v38i16.29728 | doi |
| kamalloo2023evaluating | arXiv:2305.06984 | Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 5591–5606, 2023 | https://aclanthology.org/2023.acl-long.307/ | url |
| zheng2023judge | arXiv:2306.05685 | Advances in Neural Information Processing Systems 36, pp. 46595–46623, 2023 | https://doi.org/10.52202/075280-2020 | doi |
| yang2018hotpotqa | arXiv:1809.09600 | Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, pp. 2369–2380, 2018 | https://aclanthology.org/D18-1259/ | url |
| lee2019latent | arXiv:1906.00300 | Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pp. 6086–6096, 2019 | https://aclanthology.org/P19-1612/ | url |
| karpukhin2020dpr | arXiv:2004.04906 | Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 6769–6781, 2020 | https://aclanthology.org/2020.emnlp-main.550/ | url |
| min2019compositional | arXiv:1906.02900 | Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pp. 4249–4257, 2019 | https://aclanthology.org/P19-1416/ | url |
| kandpal2022longtail | arXiv:2211.08411 | International Conference on Machine Learning, pp. 15696–15707, 2023 | https://proceedings.mlr.press/v202/kandpal23a.html | url |
| gao2023alce | arXiv:2305.14627 | Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488, 2023 | https://aclanthology.org/2023.emnlp-main.398/ | url |
| rashkin2021ais | arXiv:2112.12870 | Computational Linguistics, vol. 49(4), pp. 777–840, 2023 | https://doi.org/10.1162/coli_a_00486 | doi |
| arabzadeh2021shallow | arXiv:2109.00062 | Information Retrieval Journal, vol. 25(4), pp. 365–385, 2022 | https://doi.org/10.1007/s10791-022-09411-0 | doi |
| zhang2024retrievalqa | arXiv:2402.16457 | Findings of the Association for Computational Linguistics: ACL 2024, pp. 6963–6975, 2024 | https://aclanthology.org/2024.findings-acl.415/ | url |
| ru2024ragchecker | arXiv:2408.08067 | Advances in Neural Information Processing Systems, vol. 37, pp. 21999–22027, 2024 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/27245589131d17368cccdfa990cbf16e-Abstract-Datasets_and_Benchmarks_Track.html | url |
| thakur2021beir | arXiv:2104.08663 | Proceedings of the Neural Information Processing Systems Track on Datasets and Benchmarks, vol. 1, 2021 | https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/65b9eea6e1cc6bb9f0cd2a47751a186f-Abstract-round2.html | url |
| cho2026rare | arXiv:2604.19047 | Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 20160–20185, 2026 | https://aclanthology.org/2026.acl-long.923/ | url |
| astaraki2026iterative | arXiv:2601.19827 | Transactions on Machine Learning Research, 2026 | https://openreview.net/forum?id=pa5TnBdyDP | bib |

Kept as arXiv preprints, because no published version was found by any of the checks above:
liu2026seedrg (2605.08838), yigitsert2026reliability (2606.07783), jonah2026controlled (2607.16604),
li2025okbench (2511.08598), do2026irb (2602.08070).
