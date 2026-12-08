# Vaccination Tweet Sentiment & Stance Research

**Research author:** Dr William Kane Olwit  
**Documentation checkpoint:** 8 December 2026

I returned to an archived collection of vaccination-related tweets to investigate something that a simple positive/negative sentiment score could not capture: what, if anything, did the author actually say about vaccination? Negative language about an infection, opposition to a vaccine mandate, and an expressed decision not to be vaccinated are different things. This project develops a reproducible model-assisted pipeline that treats those distinctions seriously.

This public repository documents the research questions, data processing, model comparisons, failed attempts, workflow repairs and current full-corpus analysis. It does **not** publish source tweets, identifiers or individual predictions, and it does **not** claim independent accuracy for vaccination stance.

## Investigator visual report v4 — current release

The principal public-facing publication is the **[26-page illustrated investigative report](https://drive.google.com/file/d/1xLhtf2wQB544ILVrul-Iv1x4TLbdSekq/view)**, with an [editable Word edition](https://docs.google.com/document/d/1Jif234Vi1mLDmhc2WeB85G50MQx3JKcq/edit) and a [complete aggregate-only reproducibility package](https://drive.google.com/file/d/10wrG1YV7D3jsu95aPiYGHn8eHVJHPPt_/view).

The narrative follows the reconstruction of the historical archive, methods for sentiment and exploratory stance inference, annual results and an ecological comparison with U.S. measles and pertussis case surveillance. The publication retains 14 data and methods figures, its quantitative results, scientific references and clearly defined methodological limitations. Earlier editions remain part of the research's version history.

## Investigator visual edition v3.0 — first-person scientific narrative

The newest public-facing publication is the [26-page illustrated research investigation](https://drive.google.com/file/d/1m5Wum25U3qO2xL6tZsBBVhDB6Fp3P6ve/view), accompanied by an [editable Word version](https://docs.google.com/document/d/1zOafCR8V6C3ZNYWiMzkv984h-GLRO3U3/edit) and [full reproducible release ZIP](https://drive.google.com/file/d/1SWzxtvsvaKNXGvg4zaTYXpdkvDF4keS9/view). The prose is an evidence-led first-person author account, with numbered scholarly references and critical discussion; visualizations remain integral rather than replacing analytical explanation. See the [v3 release and citation record](docs/INVESTIGATIVE_VISUAL_REPORT_V3_2026-12-08.md).

The v2 manuscript-style report and original v1 illustrated atlas remain available as earlier formats. Neither the current report nor its historical disease context establishes validated population vaccine attitudes, or a causal link between outbreaks and sentiment.

## Primary scientific report: revised version 2.0 (8 December 2026)

The primary research document is now the [12-page scientific report, v2.0](https://drive.google.com/file/d/1GFkgaZhArgCoSFunN6-y7VUDFtutSt3g/view), with an [editable Word version](https://docs.google.com/document/d/1x7WWVIEycgy9tczznaD0OHIPGcScWfKu/edit) and [figures/reproducibility package](https://drive.google.com/file/d/1y9FbRN3FqUecoDNgL-4tExAJrf_aMYg-/view). It supersedes the editorial atlas as the **scientific** interpretation. The [scientific revision record](docs/SCIENTIFIC_REPORT_REVISION_V2_2026-12-08.md) documents methods, count denominators, model validity boundaries and pre-submission requirements.

The CDC disease-context analysis is exploratory and unmatched; notably, measles cases versus model-predicted negative text share have annual-level Spearman rho approximately +0.63, but first-difference rho approximately +0.13. This is **not** evidence of outbreak-induced vaccine hesitancy. Full-corpus machine-learning classification was computationally complete, while independent accuracy/stance validation remains incomplete.

## Research publication edition and outbreak-context extension

An illustrated, fully packaged **research atlas (v1.0, 8 December 2026)** now accompanies the completed computational study. It includes a 14-page research report, 2-page executive brief, updated manuscript (Word/PDF), conference presentation (editable PowerPoint and PDF), A0 poster, five social-media graphics, an original authorial blog essay, an interactive static dashboard and only approved aggregate CSVs. The publication edition is backed up to the [project Google Drive](https://drive.google.com/drive/folders/13xDSPFUmCtVFezCLhBBRE_7fULIIvX62); the [complete packaged ZIP](https://drive.google.com/file/d/1fyyf-0MyFctWj8Bzj3GWFpCxCe2-9Iyr/view) is the preferred distribution asset.

**New exploratory comparison:** In an unmatched ecological annual comparison for 2009–2019, the Spearman correlation between U.S. CDC measles case counts and the share of broad vaccine-related texts assigned negative sentiment was **+0.63**, versus **−0.09** for pertussis. The measles coefficient was **+0.50 after 2019 was excluded**. These are historical co-movement statistics, **not outbreak effect estimates or measures of vaccine opposition**. The tweet authors' geography and disease-specific content were not validated in these aggregates. See the [full outbreak-context methods, sensitivity and limitations](docs/OUTBREAK_CONTEXT_2026-12-08.md), [interactive dashboard source](docs/showcase/index.html) and [approved public annual context data](docs/data/annual_joint_context_2006_2019.csv).

**Public hosting note:** Dashboard HTML and CSVs are committed and fully usable offline. GitHub Pages is *not enabled* for this repository; an attempted automated enablement failed due to GitHub's permission restrictions. A [manual Pages deployment workflow](.github/workflows/vax-research-showcase-pages.yml) is ready after the repository owner enables **Settings → Pages → Build and deployment: GitHub Actions**. Do not assume that a live website exists until a subsequent deployment succeeds.

**Editorial status:** The manuscript is a complete draft, not an accepted paper. Ethics determination, coauthor approval, author affiliations, journal-specific formatting and independent stance-validation questions remain subject to investigator review. The CDC disease counts are reported annual U.S. **cases**, not numbers of outbreak episodes.

## Final results verified: 8 December 2026

The computational analysis is now **complete**: 64/64 sentiment shards, 64/64 exploratory stance shards, all 16 CPU aggregation waves, and private final research synthesis. The [final controller run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48043788416) confirmed `FULL_CORPUS_RESEARCH_FINISHED`. A [separate 8 December approved aggregate extraction](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746) retrieved and reconciled the final grouped counts without exposing tweet-level data.

The source archive contains **2,285,081 original records** and **1,944,361 distinct exact texts**. Across the distinct texts, multilingual model-predicted sentiment was **53.1% neutral, 36.5% negative and 10.4% positive**. The exploratory author-stance categories are model predictions and **not independently validated measurements of vaccine hesitancy**. The [final results and research interpretation](docs/FULL_CORPUS_RESULTS_2026-12-08.md) document the denominators, class counts, annual trends and limitations. Previous checkpoints below are intentionally retained as historical research records.

## 26 November 2026: accelerated completion attempt

The [26 November 08:30 EAT controller run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/45761948718) validated **64/64 sentiment** and **56/64 exploratory stance** partitions, submitted stance shard 56, and submitted private CPU aggregation wave 13 (waves 0–12 had been completed). This checkpoint is historical; it is not a claim that the remaining tasks are finished.

The previous best-effort three-times-hourly GitHub schedule was substantially delayed in practice. A [same-day accelerated controller run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/45805697524) is now active. It checks Kaggle every four minutes during bounded runner sessions and requests the next workflow run automatically, with an explicit **26 November 23:45 Africa/Nairobi cutoff for repeated dispatches**. The normal scheduled controller resumes after that cutoff. The [one-time authenticated relay test](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/45805830588) succeeded and created a queued workflow_dispatch run; the temporary test workflow was then removed.

The throughput change preserves the **two-active-GPU ceiling**, at most **one new GPU submission per controller pass**, existing notebook registration and exact-hash validation gates, and private tweet storage. Independent scientific validation of vaccination stance is **not** established by completed inference. Kaggle GPU quota, hardware scheduling and report-access throttling may still prevent same-day final synthesis.

For current state, use the [live workflow runs and aggregate-only controller logs](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/workflows/vax-full-corpus-inference.yml), not the dated table below.

## Verified status as of 10 November 2026

| Component | Evidence-based status |
| --- | --- |
| Original source rows | 2,285,081 across two private Kaggle CSVs |
| Exact-text distinct records | 1,944,361; 340,720 duplicate occurrences |
| Processing partitions | 64 deterministic SHA-256 shards |
| Development stages | 100-record smoke, 2,000-record benchmark, Qwen 20-record pilot and 300-record review complete |
| Qwen vs DeBERTa stance agreement | 31/290 (10.7%) valid paired predictions, **not accuracy** |
| Qwen v2 controlled experiment | 57/60 structurally valid outputs |
| Published VACMA intention-proxy comparison | 12/61 (19.7%) strict alignment, macro-F1 0.337; **not six-class stance accuracy** |
| Full-corpus sentiment | **64/64 shards validated (indices 00–63)** |
| Exploratory full-corpus stance | **1/64 validated**; stance 01 running and stance 02 submitted, neither yet verified complete |
| Full aggregation and final report | 0/16 aggregation waves verified; final report pending |

The [first accelerated run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771438209) confirmed all 64 sentiment shards and the first stance shard, then submitted stance 01. A [follow-up live run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771840544) observed stance 01 RUNNING and submitted stance 02 under the bounded concurrency rule. The controller now checks three times an hour, permits up to two outstanding GPU shards (subject to Kaggle quota), and can start eligible four-shard CPU aggregation waves before the last stance shard finishes. A green GitHub workflow means that orchestration worked, **not necessarily that a submitted Kaggle kernel completed**. This is a dated checkpoint, not a live counter.

## Objectives and analytical design

The four practical questions are how sentiment varies in historical vaccine-related discourse; whether English-specific and multilingual social-media models agree; whether author stance differs from emotional tone, policy discussion and individual vaccination intention; and how much uncertainty remains when models disagree.

The historical archive covers observed years **2006–2019**. The [private approved Kaggle dataset](https://www.kaggle.com/datasets/keplaxo/twitter-vaccination-dataset) supplies master.csv and vaccination2.csv. Preparation preserves date/source provenance, calculates canonical exact-text SHA-256 keys, deduplicates for inference, and separately reconstructs original-event weights so that repeated posts do not disappear from later reporting.

Three task types remain distinct:

- **Sentiment:** positive, neutral or negative. The pipeline uses [Twitter XLM-T](https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment) across eligible texts and [Twitter-RoBERTa](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest) on English-screened records.
- **Author vaccine stance:** support, oppose, uncertain, mixed, no expressed stance or insufficient context. The [DeBERTa zero-shot NLI](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0) component is **exploratory and not independently validated** for the historical vaccine-stance task.
- **Author vaccination intention:** accept, reject, undecided, not expressed or insufficient context. This is a separate v3 development axis, not a synonym for stance. [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) was used for capped semantic experiments, **not** mass inference on the full corpus.

No human-label approval pipeline is required by the project. This places particular importance on appropriately matched independent published benchmarks and explicit abstention. Cross-model agreement, JSON validity, and source-text evidence substrings are not ground-truth accuracy. Model-predicted stance rates must not be reported as true population vaccine-hesitancy prevalence.

## Repository architecture and documentation

The default [master branch](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/tree/master) holds registered GitHub Actions orchestration, the research record and public progress articles. The implementation, Kaggle scripts, tests and original detailed protocols are on the [feature/kaggle-model-benchmark-v1 branch](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/tree/feature/kaggle-model-benchmark-v1), associated with [draft pull request #1](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/pull/1). That PR has not been merged.

- [Research history and dated evidence](docs/PROJECT_HISTORY.md) reconstructs the process from the October restart through the latest run, including unsuccessful attempts.
- [Research methods and validation boundaries](docs/RESEARCH_METHODS.md) specifies source handling, denominators, model targets and interpretation.
- [Pipeline operations and recovery](docs/PIPELINE_OPERATIONS.md) explains dependencies, stages, failures and safe progression.
- [Scientific sources and primary execution references](docs/REFERENCES.md) provides model cards, studies, datasets, commits and Actions runs.
- [Progress articles](progress-articles/README.md) contains blog-ready first-person articles, with a consistent voice and linked evidence.
- The feature branch retains the [original workflow protocol](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/WORKFLOW.md), [full-corpus runbook](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/FULL_CORPUS_PIPELINE.md), [v2 ontology record](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/ONTOLOGY_V2_EXPERIMENT.md) and [v3 intention record](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/STANCE_INTENTION_V3_DEVELOPMENT.md).

The feature branch uses Python 3.11, synthetic unit tests and private Kaggle notebooks for actual inference. Passing code tests establishes implementation behavior, not scientific validity. Do not copy private tweet text, tweet IDs, dataset row hashes, model weights, credentials, per-record predictions or licensed reference datasets into this public repository.

**Next objective:** verify the stance-01 output, continue the remaining 63 stance shards under the quota gates, overlap eligible CPU aggregation waves with later GPU inference, finish original-event-weighted synthesis, and resolve independent target-matched model validation before interpreting vaccine stance distributions.
