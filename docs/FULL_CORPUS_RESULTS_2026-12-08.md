# Full-corpus vaccination tweet results: verified aggregate checkpoint

**Research author:** Dr William Kane Olwit  
**Verified aggregate extraction:** 8 December 2026  
**Interpretation status:** Descriptive model predictions; no independent estimate of stance accuracy or population vaccine-hesitancy prevalence.

## Interpretation of the original corpus and exported files

The tweets originated in the investigator's [JOGL project](https://app.jogl.io/project/20) and were collected through TWINT keyword searches. The 2026 pipeline loaded the compiled master archive and a derivative subset, not two independent collections. Thus, **2,285,081** is the number of **pooled input rows across overlapping exports**, not independently collected tweets. **1,944,361** distinct exact text strings are the main computational analysis unit. Pooled occurrence-weighted percentages are retained as historical sensitivity results but should not be interpreted as independent post frequency or amplification; a master-only ID and overlap audit is required for that. [Original provenance](COLLECTION_PROVENANCE.md).

## Source archive and computational integrity

The [final successful controller run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48043788416) confirms `FULL_CORPUS_RESEARCH_FINISHED`. All **64 sentiment** and **64 exploratory stance** shards and the **16 private four-shard aggregation waves** have passed the pipeline's prescribed controller checks. A separate [aggregate-only export run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746) revalidated source totals, yearly/source denominators and per-model label coverage and retained a downloadable GitHub Actions artifact with the approved final JSON. The original tweets and per-record predictions were not exported.

| Counting unit | Count |
| --- | ---: |
| Original source rows, nonblank | 2,285,081 |
| Distinct exact texts (SHA-256 exact-text deduplication) | 1,944,361 |
| Duplicate occurrences above distinct-text total | 340,720 (14.9% of original rows) |
| English-screened distinct texts | 1,616,714 (83.1% of distinct texts) |
| English-screened source events | 1,907,838 |
| Source years | 2006–2019 |

## Full-corpus multilingual model-predicted sentiment

| Model label | Distinct texts, n (%) | Original events, n (%) |
| --- | ---: | ---: |
| Negative | 709,414 (36.5%) | 818,162 (35.8%) |
| Neutral | 1,033,419 (53.1%) | 1,242,646 (54.4%) |
| Positive | 201,528 (10.4%) | 224,273 (9.8%) |

## English-specific model-predicted sentiment

Automatic English screening is heuristic and has not been independently validated in this archive.

| Label | English-screened distinct texts, n (%) |
| --- | ---: |
| Negative | 462,818 (28.6%) |
| Neutral | 950,843 (58.8%) |
| Positive | 203,053 (12.6%) |

The English-specific and multilingual predictions use different eligible text sets. Their marginal percentages **cannot** be used to calculate instance-level agreement, classification accuracy or model superiority.

## Exploratory zero-shot author stance

**These are predictions, not measured personal beliefs or vaccine hesitancy.**

| Predicted class | English-screened distinct texts, n (%) |
| --- | ---: |
| Support | 752,580 (46.6%) |
| Oppose | 225,728 (14.0%) |
| Uncertain | 11,643 (0.7%) |
| Mixed | 16,642 (1.0%) |
| No expressed stance | 186,350 (11.5%) |
| Insufficient context | 423,771 (26.2%) |

The corresponding original-event counts are provided in the approved aggregate artifact. Development comparison between DeBERTa and Qwen previously found 31/290 (10.7%) agreement on a deliberately selected uncertainty-enriched subset. This **is not** a full-corpus accuracy metric. The six-way stance classifier remains unvalidated for this historical task.

## Yearly descriptive pattern

The annual proportions below are *multilingual negative sentiment predictions among distinct exact texts*.

| Year | Distinct texts | Negative sentiment prediction (%) |
| --- | ---: | ---: |
| 2009 | 80,044 | 29.2 |
| 2010 | 74,045 | 27.1 |
| 2011 | 99,436 | 28.8 |
| 2012 | 123,870 | 32.7 |
| 2013 | 163,814 | 34.7 |
| 2014 | 176,887 | 33.5 |
| 2015 | 273,272 | 33.3 |
| 2016 | 155,167 | 30.0 |
| 2017 | 198,679 | 34.7 |
| 2018 | 226,266 | 39.5 |
| 2019 | 371,229 | 49.8 |

The first three years contain only **1, 156 and 1,495** distinct texts, respectively; those years remain in the archive but should not be used to characterize major temporal shifts. The apparent later increase may reflect changing query coverage, source composition, events, text features or temporal domain shift, rather than a causal change in public attitudes. No population estimates, causal explanations or hypothesis tests are claimed.

## Source distribution

The compiled `master.csv` contains **2,195,108** archived rows; its derivative `vaccination2.csv` subset contains **89,973** rows. Within the respective exports, negative sentiment predictions were **35.4%** and **45.5%**. **These are overlapping file representations of one project and must not be interpreted as a two-cohort comparison.**

## Next scientific phase

The full-corpus descriptive computational analysis is complete. For a submission making validated author-stance claims, the next separate phase requires an untouched, historically appropriate, independently annotated reference with readable texts, frozen task definitions and per-class precision, recall, macro-F1, abstention and invalid-output reporting. Current conclusions must remain about **model-generated labels in the supplied archive**, not the prevalence or causes of vaccine refusal.

Related documentation: [methods](RESEARCH_METHODS.md), [operations](PIPELINE_OPERATIONS.md), [project history](PROJECT_HISTORY.md), [references](REFERENCES.md). The [8 December export run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746) contains the approved aggregate JSON as an artifact.

## Current interpretation and public interface

The [current illustrated investigator's report](https://drive.google.com/file/d/1xLhtf2wQB544ILVrul-Iv1x4TLbdSekq/view) and [interactive dashboard](showcase/index.html) use these verified grouped results. The dashboard permits independent inspection of annual denominators and an exploratory U.S. measles/pertussis comparison; the [disease-context methods](OUTBREAK_CONTEXT_2026-12-08.md) document the first-annual-change sensitivity.

The analysis remains descriptive. Neither a validated prevalence of vaccine hesitancy nor a causal relationship with outbreaks has been established.
