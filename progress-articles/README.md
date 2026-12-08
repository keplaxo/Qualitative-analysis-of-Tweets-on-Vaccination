# Vaccination research journal — blog articles

The articles record how the vaccination Twitter corpus was collected, re-examined and processed, including experiments that failed, changes in model definitions and the decisions needed to complete the analysis. Each dated account links to the underlying research evidence where available.

The article dates refer to **when the episode took place**, not a claim that the article was publicly published on that date. A final authorial and factual review is appropriate before publishing.

1. [Why I went back to old vaccine tweets](2026-10-06-why-revisit-vaccine-tweets.md) — project question, reasons for changing models, goals.
2. [The first thing that broke wasn't the model](2026-10-17-the-first-thing-that-broke.md) — public code, Kaggle preflight, ID collisions, first successes and cancellation.
3. [When two models could barely agree](2026-10-18-when-models-disagree.md) — the 31/290 result, sampling bias and uncertainty categories.
4. [Vaccine stance is not vaccination intention](2026-10-18-stance-is-not-intention.md) — ontology v2/v3, public reference data and honest validation.
5. [Two million records, without pretending to have infinite compute](2026-10-19-scaling-the-corpus.md) — deduplication, sharding, GPU constraints and original-event denominators.
6. [A green check is not the finish line](2026-11-05-a-green-check-is-not-finished.md) — late-October recovery and early-November throttling at that date.
7. [The sentiment run is done. The bottleneck isn't.](2026-11-10-the-sentiment-run-is-done.md) — completion of all sentiment shards, the first stance run, and a conservative throughput redesign.

## Research records

The original tweets were collected through the earlier JOGL/TWINT study; `vaccination2.csv` is a subset of the consolidated master archive, not an independent data source. The [original collection record](../docs/COLLECTION_PROVENANCE.md) and [final computational results](../docs/FULL_CORPUS_RESULTS_2026-12-08.md) document the current analytical denominators.

[Project history](../docs/PROJECT_HISTORY.md) · [Research methods](../docs/RESEARCH_METHODS.md) · [Pipeline operations](../docs/PIPELINE_OPERATIONS.md) · [References](../docs/REFERENCES.md)
