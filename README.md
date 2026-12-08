# Vaccination-related Twitter discourse, 2006–2019

**Retrospective computational research | William Kane Olwit | Results verified 8 December 2026**

I revisited a historical archive of vaccination-related Twitter records to investigate two related but distinct questions: what emotional tone did the collected messages convey, and what position toward vaccination, if any, could be inferred from their language? The distinction matters. Negative language about an outbreak is not necessarily opposition to vaccination; an apparently neutral sentence may express an unmistakable position. The analysis therefore separates **textual sentiment** from **exploratory vaccination stance**, and reports both as model-generated classifications rather than independently established public attitudes.

This repository contains the study documentation, computational workflow and approved aggregate research outputs. Raw tweet content, account identifiers, per-record predictions and private dataset credentials are not published.

## Current release

The full-corpus computational analysis is complete. The final controller and aggregate extraction checks succeeded on **8 December 2026**. The public-facing investigator's report is the **27-page illustrated Version 4**.

| Research output | Access |
| --- | --- |
| Illustrated investigation (PDF, 27 pages) | [Read the current report](https://drive.google.com/file/d/1xLhtf2wQB544ILVrul-Iv1x4TLbdSekq/view) |
| Editable research report (Word) | [Open editable version](https://docs.google.com/document/d/1Jif234Vi1mLDmhc2WeB85G50MQx3JKcq/edit) |
| Full distribution and reproduction package | [Access package](https://drive.google.com/file/d/10wrG1YV7D3jsu95aPiYGHn8eHVJHPPt_/view) |
| Interactive research dashboard | **[Open live GitHub Pages dashboard](https://keplaxo.github.io/Qualitative-analysis-of-Tweets-on-Vaccination/)** · [Source](docs/showcase/index.html) · [Dashboard guide](docs/showcase/README.md) |
| Original approved grouped results | [Full-corpus results](docs/FULL_CORPUS_RESULTS_2026-12-08.md) |
| Exploratory disease-surveillance comparison | [Outbreak-context analysis](docs/OUTBREAK_CONTEXT_2026-12-08.md) |

The [GitHub Pages research dashboard](https://keplaxo.github.io/Qualitative-analysis-of-Tweets-on-Vaccination/) was deployed successfully on **8 December 2026**, following automated validation of the approved public aggregates. The [successful deployment run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48156418910) is recorded in GitHub Actions. The same HTML works offline when saved locally, and the [Pages publishing workflow](.github/workflows/vax-research-showcase-pages.yml) is retained for subsequent releases.

## Original collection and archive lineage

The original Twitter archive was assembled as part of my earlier research on vaccination discourse through the JOGL collaborative research project. Using TWINT, I collected vaccination-related posts through a series of keyword-based searches and subsequently consolidated the material into a master dataset. A smaller export was drawn from this same collection. When I returned to the archive for the present analysis, it was therefore necessary to distinguish the original collection from the files in which it had been preserved.

The processing pipeline included 2,285,081 records, comprising 2,195,108 rows from the master file and a further 89,973 from the subset file. Because the latter was a subset of the master, these figures did not represent an equivalent number of independently collected tweets. After identifying identical text strings using SHA-256 hashing, 1,944,361 distinct texts remained.

I based the primary analysis on these distinct texts to avoid giving additional weight to material that appeared more than once in the processing files. Of these, 1,616,714 were identified as English by the automated language-screening procedure and were eligible for the English-language models. I retained the original row-weighted results for comparison with the initial processing outputs, but they cannot reliably describe the frequency with which individual tweets were posted, encountered or amplified.

The original collection method, surviving TWINT search configurations and source evidence are described in [the source provenance record](docs/COLLECTION_PROVENANCE.md). The original JOGL project is documented in [Masselot et al. (2022)](https://doi.org/10.2196/32125), and the use of TWINT in the historical Kaggle archive is described by [Sorokovikova et al. (2024)](https://aclanthology.org/2024.politicalnlp-1.pdf#page=101).

## Dataset and analytic units

| Analytic denominator | Count |
| --- | ---: |
| Rows read across master and its subset export, not independent tweets | **2,285,081** |
| Distinct exact text strings | **1,944,361** |
| Input rows above distinct-string count, including overlapping exports | **340,720** |
| Distinct strings passing the automatic English screen | **1,616,714** |
| Source years represented | **2006–2019** |

The distinct-text counts do not identify distinct people or provide a probability sample of Twitter users.

## Main descriptive findings

The multilingual sentiment model assigned **53.1%** of distinct strings to neutral, **36.5%** to negative and **10.4%** to positive. Among English-screened distinct strings, the separate exploratory stance model assigned **46.6%** to support, **14.0%** to opposition and **26.2%** to insufficient context. The remaining stance assignments include no expressed stance, mixed and uncertain classifications. These are **predicted labels**, not observed vaccination decisions or verified attitude prevalence.

Annual negative-sentiment predictions accounted for **29.2%** of distinct strings in 2009 and **49.8%** in 2019. The archive's annual sample composition also changed substantially; the 2006–2008 cells are exceptionally small and are excluded from the primary temporal display. Neither the rise in predictions nor any other archive pattern establishes a general-population trend.

### Exploratory disease-surveillance context

I compared selected annual model-output shares with historical **U.S. reported case counts** for measles and pertussis. In the **2009–2019** window, the unadjusted Spearman correlation between measles cases and negative sentiment predictions was **ρ = +0.63**. When I compared first annual changes, the corresponding coefficient fell to approximately **ρ = +0.13**. The pertussis annual-level coefficient was **ρ = −0.09**. These statistics involve **11 annual observations**, not millions of independent comparisons.

**The archive was not geographically matched to the CDC surveillance series, nor were its broad vaccination-related messages classified by specific disease.** The numerical comparisons are exploratory co-movement only: they cannot establish that outbreaks altered attitudes, and CDC case reports are not equivalent to counts of outbreak episodes. [Methods and sensitivity tables](docs/OUTBREAK_CONTEXT_2026-12-08.md).

## Methods and computational verification

Multilingual polarity, English-specific polarity and exploratory zero-shot stance were processed under separate model and denominator definitions. Deterministic indexing generated **64 corpus partitions**. The controller confirmed **64/64 multilingual sentiment partitions**, **64/64 exploratory stance partitions**, **16/16 aggregation waves**, and final research synthesis. The final aggregate was retrieved through a privacy-limited export with checks against the source manifest and label denominators.

The final verification can be examined in [the successful controller run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48043788416) and [approved aggregate extraction run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746). Processing notebooks and research pipelines are retained on [the development feature branch](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/tree/feature/kaggle-model-benchmark-v1). The public dashboard uses only the approved grouped research data.

**Completion of inference does not establish accuracy.** In particular, the English language screen and six-way vaccination stance classifier do not have an independent task-matched validation estimate for this historical archive. Claims about actual vaccine hesitancy, causation, individual behavior, or disease-specific responses would require further evidence.

## Documentation

| Document | Purpose |
| --- | --- |
| [Original Twitter collection and provenance](docs/COLLECTION_PROVENANCE.md) | JOGL, TWINT, original collection examples and overlapping exports |
| [Methods and validation boundaries](docs/RESEARCH_METHODS.md) | Source definitions, model targets, processing logic and interpretation limits |
| [Verified results](docs/FULL_CORPUS_RESULTS_2026-12-08.md) | Total counts, source distributions, labels and annual summaries |
| [Disease-surveillance analysis](docs/OUTBREAK_CONTEXT_2026-12-08.md) | CDC case data, ecological comparisons and sensitivity specifications |
| [Pipeline operations](docs/PIPELINE_OPERATIONS.md) | Partition controls, recovery decisions and final completion evidence |
| [Project history](docs/PROJECT_HISTORY.md) | Dated investigation and implementation history; earlier checkpoints are historical |
| [Reference register](docs/REFERENCES.md) | Scholarly, model, surveillance and execution sources |
| [Dashboard guide](docs/showcase/README.md) | Interactions, data provenance, accessibility and publication status |
| [Progress articles](progress-articles/README.md) | Dated research development accounts |

## Reproducing the published descriptive figures

1. Use the approved annual table in [`docs/data/annual_joint_context_2006_2019.csv`](docs/data/annual_joint_context_2006_2019.csv). It contains no individual tweet-level records.
2. For disease context, use [`docs/data/cdc_us_reported_cases_2006_2019.csv`](docs/data/cdc_us_reported_cases_2006_2019.csv) and [`docs/data/exploratory_correlation_sensitivity.csv`](docs/data/exploratory_correlation_sensitivity.csv).
3. Open [`docs/showcase/index.html`](docs/showcase/index.html) to inspect the embedded grouped series. Its interactive rank correlations are computed from the same annual values. A standard-library [dashboard validation script](scripts/validate_showcase.py) checks the embedded table, denominator reconciliation and reference links.
4. For private full-corpus inference reproduction, the original licensed/private input files, model revisions and Kaggle execution environment are required. The public aggregate data alone cannot reproduce record-level model inference.

## Scientific status and reuse

This is a completed **descriptive computational analysis** and an accompanying working research report, not an accepted peer-reviewed study. The source archive's sampling provenance, permissions and ethical determination, independent model-label validity, author approval and journal-specific requirements need review before scientific submission. The dashboard and grouped data are intended for inspection and hypothesis generation, not for inferring vaccination behavior in a defined population.

Relevant background includes the social-media models in [XLM-T](https://aclanthology.org/2022.lrec-1.27/) and [TimeLMs](https://aclanthology.org/2022.acl-demo.25/), vaccine-hesitancy research in [Piedrahita-Valdés et al.](https://doi.org/10.3390/vaccines9010028), and official [CDC measles](https://www.cdc.gov/measles/data-research/) and [pertussis](https://www.cdc.gov/pertussis/php/surveillance/) surveillance sources. A fuller citation register is maintained in [`docs/REFERENCES.md`](docs/REFERENCES.md).
