# Original Twitter collection and archive provenance

**Research lead:** William Kane Olwit. **Origin:** [Qualitative Analysis of Tweets on Vaccination](https://app.jogl.io/project/20), within JOGL/Co-Immune. **Collection method:** investigator-run keyword searches using **TWINT**, an open-source Twitter scraping tool. **Tweet publication years represented:** 2006–2019; these are **not** fourteen years of continuous scraping.

## How the archive was assembled

I originally collected vaccination-related Twitter posts for the JOGL open-research project. The archival master file was assembled from successive scraped subsets. The separate file named `vaccination2.csv` is a **subset of `master.csv`**, not another independent Twitter dataset. This relationship was confirmed in the project's early records. [Masselot et al. (2022)](https://doi.org/10.2196/32125) document the originating project, including an early collection of approximately 89,979 posts. [Sorokovikova, Becker and Yamshchikov (2024)](https://aclanthology.org/2024.politicalnlp-1.pdf#page=101) identify TWINT as the collection tool for the historical Kaggle archive.

## What the original source code establishes

A surviving TWINT Python script dated **22 September 2019** configures searches for terms including `vaccination`, `antivaxx`, `vaccine`, `immunisation`, `vaccines`, `vaccineswork` and `vaccinehesitancy`; it specifies a 2019-01-01 to 2019-09-01 posting-date window and CSV, JSON and database storage. A second early notebook documents a `vaccination` search for a 2014-01-01 to 2019-01-01 posting-date window. **These are preserved configurations, not a complete capture log**: the complete list of search terms, all run dates, exact per-run results, TWINT versions, and changes in collection rules have not been independently recovered.

The collection was conceived as global rather than geographically restricted. Original notes describe an intent to work with English posts, but the preserved snippets do not establish consistent language filtering; the 2026 analysis independently applied an automated English screen. Author geolocation remains unverified for the full corpus. Retweet and reply identifiers were not consistently retained in the original extraction.

## What the 2026 analysis processed

| Item | Rows / strings | Correct interpretation |
| --- | ---: | --- |
| Compiled master export | 2,195,108 | Principal historical Twitter archive |
| Derivative `vaccination2` export | 89,973 | Selected subset of the master |
| Both exports read by the 2026 pipeline | 2,285,081 | Overlapping **input rows**, not independently collected tweets |
| Exact-text strings retained after SHA-256 grouping | 1,944,361 | Distinct written strings, not verified unique tweet IDs or authors |
| Rows in excess of distinct strings | 340,720 | A mixture of repetition within the archive and potentially overlapping exports; not automatically retweets |

The legacy pipeline deliberately processed both preserved exports; it cannot treat all pooled rows as independent events. Accordingly, the **distinct-exact-text analysis** is the main descriptive computational result. **Pooled row-weighted** class percentages are historical sensitivity calculations, not estimates of independent tweet frequency or audience amplification. Before interpreting those weights, one would need to reconcile the original tweet identifiers and exact-text overlap with a master-only index.

## Scope of the claims

The corpus was originally collected before the October 2026 reanalysis, and the project did **not** collect new historical tweets in 2026. The year assigned to a tweet refers to its posting date, not necessarily the date of retrieval. Because the complete collection record is incomplete, archive volumes cannot be used as a census of annual vaccination conversation, and there is no basis for treating the archive as a representative population sample.

The original 2019 scripts, notebooks and contemporaneous collection notes remain in controlled project storage; private correspondence and tweet-level data are not published in this repository. This public methodological reconstruction draws on those original records and the independently published [JOGL study](https://doi.org/10.2196/32125) and [TWINT source description](https://aclanthology.org/2024.politicalnlp-1.pdf#page=101).

See [research methods](RESEARCH_METHODS.md), [full-corpus model outputs](FULL_CORPUS_RESULTS_2026-12-08.md) and the [interactive dashboard](showcase/index.html).
