# Historical vaccine-preventable disease surveillance and model-predicted tweet sentiment

**Author:** Dr William Kane Olwit  
**Status:** Exploratory secondary analysis of *completed*, privacy-preserving 2006–2019 aggregate research. Not evidence of outbreak effects or vaccine hesitancy.  
**Date:** 8 December 2026.

## Original Twitter collection and limitations

This is one originally investigator-collected TWINT/JOGL corpus, processed from a master export and derivative subset. Its annual counts and pooled row weights cannot be assumed to reflect a stable sampling design or independent tweet frequencies. The CDC case comparison also lacks matched geography and disease-specific text attribution. See [collection provenance](COLLECTION_PROVENANCE.md).

## Motivation

The archive's later years, especially 2019, contained more model-generated negative-sentiment labels. I examined whether annual model-label shares happened to move with two established vaccine-preventable disease surveillance series: U.S. **measles** and **pertussis**. The external data contain annual reported **cases**, not annual counts of outbreaks.

### Surveillance provenance

- CDC Measles Cases and Outbreaks: https://www.cdc.gov/measles/data-research/ (accessed 8 Dec 2026).
- CDC Pertussis Surveillance and Trends: https://www.cdc.gov/pertussis/php/surveillance/ (accessed 8 Dec 2026).
- Validated privacy-preserving full-corpus pipeline: https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48043788416 .
- Approved aggregate extraction: https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48132971746 .

## Exploratory comparison window

The main exploratory calendar window was **2009–2019 (11 annual pairs)**. For 2006, 2007 and 2008 the archive contains only 1, 156 and 1,495 distinct text records, respectively, so these years were excluded from the primary trend comparison. Annual negative sentiment was the proportion of **all distinct exact texts** assigned 'negative' by the multilingual model. Exploratory vaccine opposition is a separate zero-shot prediction among automatically English-screened distinct texts.

Spearman rank correlations describe co-movement of **two annual aggregates**. Their conventional nominal p-values must not be used to infer that the diseases influenced social-media behavior. Sensitivity specifications include the removal of 2019, the interval 2013–2019, source-event weighting of negative sentiment and a first-difference comparison.

| Annual U.S. cases vs archived model label | 2009–2019 rho | 2009–2018 rho | 2013–2019 rho |
| --- | ---: | ---: | ---: |
| Measles vs predicted negative sentiment (distinct texts) | +0.63 | +0.50 | +0.61 |
| Measles vs predicted vaccine opposition (English-screened) | +0.29 | +0.05 | +0.07 |
| Pertussis vs predicted negative sentiment (distinct texts) | -0.09 | +0.02 | -0.21 |
| Pertussis vs predicted vaccine opposition (English-screened) | -0.57 | -0.58 | -0.39 |

**Selected case counts:** CDC lists 1,274 U.S. measles cases for 2019, 667 for 2014; the U.S. pertussis series lists 48,277 cases for 2012 and 18,617 for 2019. These are case notifications; not outbreak-event counts.

## Why this cannot be called an outbreak effect

- The source tweets were not verified as authored or observed in the United States. **Geographic correspondence is absent.**
- The final aggregate does not distinguish measles-specific messages from pertussis-specific ones. **Disease-topic correspondence is absent.**
- **Sentiment is not stance.** Negative tone can concern illness, misinformation, mandates, adverse experiences or other topics; no human-ground-truth stance validation was completed.
- Only 11 annual observations support the main numerical comparison. Such short series are sensitive to 2019, common time trends, source selection and the changing platform.
- These CDC records are annual disease **cases**. A true outbreak study requires separately verified outbreak counts or episode-onset dates.
- Causality, individual vaccine uptake, incidence rates among users and general-population attitudes are **not measured**.

## Next study

The appropriate next phase is to use *private* tweet-level source data to derive a disease-specific topic ontology, verify geographic metadata and dates, and compare a validated, disease-specific outcome with matching weekly or monthly case/outbreak surveillance. Prespecify temporal lags, event-study controls, negative controls, source shifts and uncertainty metrics. Any observed relationship would remain subject to an epidemiologic design review.

## Distribution package

A v1.0 editorial research atlas, two-page brief, manuscript with outbreak subsection, poster, conference slides, interactive offline dashboard and source-attributed aggregate CSVs have been created. The dashboard uses only approved aggregate data and never requests raw tweet text. Public online hosting is a separate deployment decision; local interactive HTML and the reproducibility scripts are included in the distributable package.

## First-annual-change sensitivity

For the 2009–2019 annual levels, U.S. measles case counts and the share of distinct texts assigned negative sentiment had unadjusted Spearman **ρ = +0.627** (11 annual pairs). Comparing **first annual changes**, specifically changes in log reported cases and changes in model-output percentage points, gave **ρ = +0.127** (10 changes). Pertussis had **ρ = −0.091** for the corresponding annual levels.

The sharp reduction for measles raises concern about shared temporal patterns and influential years. First differencing does not solve the more fundamental geographic, disease-topic or classification-validity mismatches. These are ecological descriptive correlations, not outbreak-related causal effects.

The annual join, external case counts and sensitivity values are available in [the public data folder](data/) and can be explored in [the dashboard](showcase/index.html).
