# Project history: the vaccination tweet research, in sequence

**Author:** Dr William Kane Olwit  
**Evidence review:** 8 December 2026; previous dated checkpoints retained as history

This is my dated account of the research decisions, implementation stages, unsuccessful attempts and verified findings. Historical checkpoints remain historical; they should not be confused with the current state of private Kaggle notebooks.

## 2019–2020: collection and original JOGL project

The corpus originated in the investigator-led [JOGL project](https://app.jogl.io/project/20), before the October 2026 model analysis. Preserved 2019 TWINT scripts demonstrate vaccination-related searches. The master export was assembled from scraped Twitter posts; the file `vaccination2.csv` was a **subset of master**, not a separately collected dataset. This is independently contextualized by [Masselot et al. (2022)](https://doi.org/10.2196/32125) and [Sorokovikova et al. (2024)](https://aclanthology.org/2024.politicalnlp-1.pdf#page=101). The complete run history and collection coverage are not fully recoverable. [Original collection provenance](COLLECTION_PROVENANCE.md).

## 6–16 October: beginning with the research question

I revisited an archived vaccination tweet dataset because polarity-only sentiment did not answer my real question. A tweet could be negative about an outbreak, neutral about a vaccine trial, or critical of compulsory vaccination without opposing vaccines themselves. The project moved away from the original VADER-style approach toward task-specific social-media transformers and a separate semantic investigation of author vaccination stance. I also decided against creating or manually approving a new label set. Any validity claims would need suitable independently published references, not an LLM's confidence in itself.

The source archive predates this October research restart. The present GitHub implementation began on **17 October 2026**, not at the creation of the original tweet corpus. The observed source years span **2006–2019**. Early shorthand of pro/anti/neutral/unresolved evolved into distinct sentiment, vaccine stance and intention ontologies.

## 17 October: data, reproducibility and the first failed run

I initialized the public repository with a strict data policy: the code and safe research documentation could be public, while tweet texts, source IDs, credentials, model weights and individual predictions would stay in controlled storage ([initial commit](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/1bddd9be504e4c5e7957771a6b844ebb44178cc4)). Development proceeded on the [feature branch](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/tree/feature/kaggle-model-benchmark-v1), now covered by [draft PR #1](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/pull/1).

The [historical Kaggle archive](https://www.kaggle.com/datasets/keplaxo/twitter-vaccination-dataset) contains the compiled `master.csv` and its derived `vaccination2.csv` subset. The initial schema investigation identified tweet text, date and an ID field in the master file, but no language field, so language screening became an explicit pipeline stage.

The first smoke run failed on something less interesting than a transformer: tweet IDs represented in scientific notation could collide. The correction was to derive canonical inference IDs from SHA-256 of **exact text**, rather than a numerically read source ID. The corrected 100-record pilot then returned 100 multilingual sentiment, 85 English sentiment and 85 exploratory stance predictions. The two sentiment models agreed on 56/85 English overlap records, **65.9% agreement, not accuracy** ([completed smoke run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/39046209397)). The first 2,000-record full benchmark was subsequently canceled ([cancellation evidence](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/39046808459)). Submission, cancellation and successful inference became explicitly different statuses.

## 18 October: the benchmark worked, but the concepts did not yet align

The retried 2,000-record development benchmark eventually completed. All 2,000 selected tweets received multilingual sentiment; 1,666 English-screened records received English sentiment and DeBERTa zero-shot stance. Paired sentiment agreement on the 1,666 English records was 1,340/1,666 (80.4%). The Qwen3 20-record pilot and deliberately selected 300-record review also finished; 290 of the 300 outputs passed structural parsing.

The substantive surprise was **31/290 (10.7%)** exact DeBERTa–Qwen stance agreement. An additional private CPU audit verified all 300 text hashes and paired joins, reducing the plausibility of an ID mismatch. Of the 259 discordances, **130** matched a DeBERTa insufficient-context output with a Qwen uncertain output. In the 176-valid-case deliberately enriched low-margin/abstention subset, agreement was 0/176; in 114 comparison cases, it was 31/114 (27.2%). Those are descriptions of two models and a selected sample, not model accuracy ([audit protocol and results](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/STANCE_DISAGREEMENT_AUDIT.md); [safe audit run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/39109108830)).

I responded by clarifying the categories instead of forcing a convenient label crosswalk. Ontology v2 separated the author's **expressed hesitation**, a readable tweet expressing **no author stance**, and a tweet with **insufficient attribution or context**. A 60-case controlled experiment produced 57 structurally valid results; 27 original Qwen uncertain cases became no-expressed-stance. This assessed consistency under revised rules, not whether v2 became scientifically accurate ([v2 experiment](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/ONTOLOGY_V2_EXPERIMENT.md)).

An independent, text-bearing public resource, [VACMA-PUBLIC](https://github.com/peregilk/VACMA-PUBLIC), was then used for a **different target**: personal vaccination intention. Of 200 public cases, 43 had an acceptance-intention label and 18 had a rejection-intention label. The strict Qwen v2 proxy crosswalk matched **12/61 (19.7%)**, with macro-F1 0.337 and binary model coverage 18/61 (29.5%). It would be incorrect to present those as six-class stance accuracy. The distinction motivated v3, which asks separately about **the author's general vaccine stance** and **their personal vaccination intention**. Because the 61 reference cases had already influenced development, any subsequent v3 evaluation on them is **post-hoc development**, never untouched validation ([v3 protocol](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/STANCE_INTENTION_V3_DEVELOPMENT.md)).

The independently annotated [VaxxHesitancy V2 reference](https://zenodo.org/records/7601328) was also examined. The accessible files contained tweet IDs and annotation fields but not the tweet texts needed for direct inference; lawful authorized rehydration would be required. Its COVID-era stance definitions also differ from the intended historical author-stance task.

## 19 October: scaling to the original corpus

The private CPU index completed both sources with **2,285,081 original rows**, **1,944,361 unique exact texts** and **340,720 repeated occurrences**. Texts were deterministically assigned to **64 SHA-256 shards**. Unique-text inference saves compute; a distinct private event-join stage reconstructs the original source occurrence weights needed for year/source denominators.

A 1,000-record GPU capacity probe completed, followed by a first sentiment shard of 30,365 unique records. The first shard yielded 30,365 multilingual and 25,380 English-screened sentiment predictions. The design deliberately separates **64 sentiment jobs** from **64 exploratory DeBERTa stance jobs**, followed by **16 CPU aggregation waves** and a final report. Qwen is not being applied to millions of tweets ([index commit](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/1f112fecc02238332c29814cfd8f85e22e88a4a3); [shard scheduling commit](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/cb227e7bc42c644997ec40416b9a2368a66c405b); [full corpus runbook](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/blob/feature/kaggle-model-benchmark-v1/docs/FULL_CORPUS_PIPELINE.md)).

## 25–27 October: the output existed, but the controller could not retrieve it

The full-corpus controller stalled when private Kaggle report retrieval intermittently failed. An independent read-only check showed that sentiment shards 13 and 14 were complete and their reports retrievable. The original-event-weight backfill was also **COMPLETE**. The controller was revised to recognize the API's regex pattern behavior for nested paths, retry report reads within limits, and never rerun a completed model merely because metadata retrieval had failed. The [27 October recovery run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/40475556667) revalidated sentiment **00–14** and **submitted** shard 15 ([read-only diagnostic](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/40474727433)). Submission is not completion.

## 1–5 November: dependency repair, rate limits and the real checkpoint

Early November brought a Kaggle CLI startup problem, repaired with an explicit six dependency ([repair commit](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/ddf2c0416bff0cd20b8d1542faaf8a07cd2279a1)). A sanitized diagnostic detected intermittent **HTTP 429** private-output rate limiting ([diagnostic](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/41641762607)). Some Qwen/v2/v3 legacy controllers remained blocked by missing accessible summaries, rather than evidence of missing inference. Unnecessary repeat polling was curtailed ([change](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/commit/f5e97ca79f73bd4c442ddb0d57f5d2382a241dba)).

Meanwhile, the full-corpus sentiment workflow continued to progress. On [4 November](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/41922232916) it verified 44 completed sentiment shards and submitted shard 44. On **5 November, 02:43 UTC**, it had validated **45 shards (00–44)**, with **zero** validated stance shards, and **submitted shard 45** ([latest run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/41956954067)). This is the precise status I can document, not a declaration of completed corpus analysis.

## 10 November: the sentiment phase finished, then the controller got faster

On [10 November at 02:52 UTC](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42745672807), the controller validated all **64 sentiment shards** (1,944,361 distinct source texts indexed across the partitions) and submitted exploratory stance shard 00. This closes the GPU sentiment inference stage, not the overall analysis. The existing model-validity caveats and distinction between unique-text and original-event denominators remain.

The controller's hourly, single-in-flight design had been conservative but was now adding avoidable waiting time. I introduced bounded lookahead (two active GPU shards maximum; one new submission per pass), moved the scheduled controller checks to three per hour and enabled early submission of CPU aggregation waves as each group of four stance shards passes validation. The extra synthetic tests for concurrency limits, contiguous verified prefixes and aggregation gates passed on [GitHub Actions](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771358795). This changes scheduling, **not model weights, labels or the immutable data index**.

The [first successful accelerated run at 06:53 UTC](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771438209) independently confirmed **64/64 sentiment shards and 1/64 stance shards** and submitted stance 01. The [06:56 UTC follow-up run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/42771840544) observed stance 01 RUNNING and submitted stance 02 without disturbing the verified prefix of one. The two-GPU submission capability is deployed, but simultaneous completed inference, speedup and sustainability within Kaggle limits are not yet established. Green orchestration continues to be distinct from completed and validated notebook output.

## 26 November: completion of full-corpus computational research

The accelerated controller finished the remaining stance inference and aggregation work. The [26 November run](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/45829141333) recorded the final research-completion marker. The earlier checkpoints in this document describe the difficulties encountered before completion.

## 8 December: verification, scientific interpretation and dissemination

The [final controller](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48043788416) again confirmed completion. A distinct [aggregate-only extraction](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746) checked the 2,285,081 source records, 1,944,361 distinct exact strings, 64 sentiment and 64 stance partitions and 16 aggregate waves. The resulting grouped data support descriptive report tables and an [interactive dashboard](showcase/index.html).

An exploratory comparison with historical U.S. measles and pertussis reported cases was subsequently added, with geographic and disease-topic mismatches explicitly retained as limitations. The 2009–2019 annual-level measles versus negative-label Spearman coefficient was +0.63; its first-difference counterpart was approximately +0.13. Neither demonstrates that outbreaks altered vaccine attitudes. The [Version 4 illustrated investigation](https://drive.google.com/file/d/1xLhtf2wQB544ILVrul-Iv1x4TLbdSekq/view) documents the results and uncertainty.

The computational stage is complete. Independent historical stance validation, original collection provenance and publication governance remain outstanding.

See [methods](RESEARCH_METHODS.md), [operations](PIPELINE_OPERATIONS.md) and [references](REFERENCES.md).

## 8 December: public dashboard published

After the final documentation and annual-grouped interface were reconciled, the [GitHub Pages dashboard](https://keplaxo.github.io/Qualitative-analysis-of-Tweets-on-Vaccination/) was deployed with [successful data checks and Pages publication](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48156418910). The public site exposes only the approved aggregate tables and an exploratory interface, not individual tweets or private model outputs.
