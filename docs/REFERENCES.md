# Sources and references

**Original reference record 5 November 2026; final verification and surveillance sources added 8 December 2026.** Sources are separated into external scholarly/model materials and actual project execution evidence. A model's published benchmark, a green Actions run and an independently validated result are three different kinds of evidence.

## Scientific and model references

1. Barbieri F, Camacho-Collados J, Espinosa Anke L, et al. **TweetEval: Unified Benchmark and Comparative Evaluation for Tweet Classification.** Findings of EMNLP 2020. [ACL Anthology](https://aclanthology.org/2020.findings-emnlp.148/). Methodological background for Twitter-specific classification benchmarks.
2. Barbieri F, Espinosa Anke L, Camacho-Collados J. **XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and Beyond.** LREC 2022:258–266. [Paper](https://aclanthology.org/2022.lrec-1.27/) | [XLM-T sentiment model](https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment). Multilingual sentiment model rationale.
3. Loureiro D, Barbieri F, Neves L, Espinosa Anke L, Camacho-Collados J. **TimeLMs: Diachronic Language Models from Twitter.** ACL System Demonstrations 2022:251–260. [Paper](https://aclanthology.org/2022.acl-demo.25/) | [Twitter-RoBERTa latest](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest). English tweet sentiment and temporal domain shift.
4. Laurer M et al. **Building Efficient Universal Classifiers with Natural Language Inference.** [arXiv:2312.17543](https://arxiv.org/abs/2312.17543) | [DeBERTa zero-shot classifier model card](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0). General NLI classification, not vaccine-stance-specific validation.
5. Qwen Team. **Qwen3 Technical Report.** 2025. [Paper](https://arxiv.org/abs/2505.09388) | [Qwen3-4B-Instruct-2507 model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507). Large language model used in capped semantic ontology experiments.
6. Mu Y, Jin M, Grimshaw C, Scarton C, Bontcheva K, Song X. **VaxxHesitancy: A Dataset for Studying Hesitancy Towards COVID-19 Vaccination on Twitter.** Proc ICWSM 2023;17:1052–1062. [Zenodo V2, DOI 10.5281/zenodo.7601328](https://zenodo.org/records/7601328). Independently labeled reference; the inspected files carried tweet IDs/annotations rather than directly usable tweet text.
7. Kummervold and colleagues. **VACMA-PUBLIC**, associated with *JMIR Medical Informatics* 2021, article e29584. [Public source repository](https://github.com/peregilk/VACMA-PUBLIC) | [Journal article](https://medinform.jmir.org/2021/10/e29584/). Text-bearing published *vaccination intention* proxy, not the project's six-category author-stance ground truth.
8. [Kaggle public API documentation](https://www.kaggle.com/docs/api) and [GitHub Actions documentation](https://docs.github.com/en/actions). Software/infrastructure references, distinct from evidence of completed private inference.

## Source data and project implementation

9. [Approved Kaggle source dataset](https://www.kaggle.com/datasets/keplaxo/twitter-vaccination-dataset): master.csv and vaccination2.csv. Raw text remains in controlled storage.
10. [Initial research implementation commit, 17 Oct](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/1bddd9be504e4c5e7957771a6b844ebb44178cc4); [research feature branch](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/tree/feature/kaggle-model-benchmark-v1); [draft PR #1](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/pull/1).
11. [Corrected 100-record smoke completion](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/39046209397) and [original canceled 2,000-record run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/39046808459).
12. [Stance disagreement audit](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/STANCE_DISAGREEMENT_AUDIT.md); [safe aggregate audit Action](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/39109108830); [Qwen 300-stage notebook](https://www.kaggle.com/code/keplaxo/vax-qwen-300).
13. [Frozen v2 ontology experiment](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/ONTOLOGY_V2_EXPERIMENT.md) and [post-hoc v3 intention protocol](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/STANCE_INTENTION_V3_DEVELOPMENT.md).
14. [Full-corpus index submission commit](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/1f112fecc02238332c29814cfd8f85e22e88a4a3); [corpus workflow/runbook](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/FULL_CORPUS_PIPELINE.md).
15. [27 Oct private-output diagnostic](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/40474727433) and [controller resumption](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/40475556667).
16. [3 Nov connectivity/rate-limit diagnostic](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/41641762607); [CLI dependency repair](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/ddf2c0416bff0cd20b8d1542faaf8a07cd2279a1); [legacy polling revision](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/f5e97ca79f73bd4c442ddb0d57f5d2382a241dba).
17. [4 Nov full-corpus controller](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/41922232916): 44 sentiment shards validated; shard 44 submitted.
18. [5 Nov full-corpus controller](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/41956954067): **45 sentiment shards validated; shard 45 submitted; zero verified stance shards**.

19. [10 Nov full sentiment completion](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42745672807): **64 verified sentiment shards**; stance 00 submitted.
20. [10 Nov accelerated run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771438209): **stance 00 verified, stance 01 submitted**; [concurrency tests](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771358795); [bounded lookahead controller code](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/scripts/advance_full_corpus.py).

21. [10 Nov bounded concurrency live check](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771840544): stance 01 RUNNING, stance 02 submitted with one verified stance shard.

These references document choices and execution, not a verified population-level vaccine-hesitancy estimate. Use each citation for the exact claim it supports. Do not publish underlying private tweet IDs, source content, record hashes or individual model responses.

## Original collection and archive provenance

- [Original JOGL Qualitative Analysis of Tweets on Vaccination project](https://app.jogl.io/project/20).
- Masselot CM, et al. [Implementing the Co-Immune Open Innovation Program to Address Vaccination Hesitancy and Access to Vaccines](https://doi.org/10.2196/32125). *Journal of Participatory Medicine*. 2022. Describes the original project and early release.
- Sorokovikova A, Becker M, Yamshchikov IP. [Echo-chambers and Idea Labs: Communication Styles on Twitter](https://aclanthology.org/2024.politicalnlp-1.pdf#page=101). *PoliticalNLP*. 2024:91–95. Describes the Kaggle corpus as TWINT-collected.
- The original 2019 TWINT script and notebook, and contemporaneous project source correspondence, are retained privately and summarized in [collection provenance](COLLECTION_PROVENANCE.md).

## Final completion and external surveillance

22. [Full-corpus completion controller, 26 November 2026](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/45829141333). Full research synthesis recorded as finished.
23. [Final controller verification, 8 December 2026](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48043788416). The 64/64 sentiment and 64/64 stance shards, 16/16 aggregation waves, and final checkpoint.
24. [Aggregate-only extraction, 8 December 2026](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746). Independent source-count and class-denominator checks.
25. Centers for Disease Control and Prevention. [Measles cases and outbreaks](https://www.cdc.gov/measles/data-research/). U.S. reported cases; **not** counts of outbreak episodes.
26. Centers for Disease Control and Prevention. [Pertussis surveillance and trends](https://www.cdc.gov/pertussis/php/surveillance/). Historical U.S. reported cases.
27. Piedrahita-Valdés H, et al. [Vaccine hesitancy on social media: sentiment analysis from June 2011 to April 2019](https://doi.org/10.3390/vaccines9010028). *Vaccines*. 2021;9(1):28.
28. von Elm E, et al. [The STROBE statement](https://doi.org/10.1136/bmj.39335.541782.AD). *BMJ*. 2007;335:806–808.

The [scientific results](FULL_CORPUS_RESULTS_2026-12-08.md), [outbreak context](OUTBREAK_CONTEXT_2026-12-08.md), and [interactive dashboard](showcase/index.html) use these sources with their respective limitations.
