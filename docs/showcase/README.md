# Interactive research dashboard

The original data were collected in the investigator's JOGL project using TWINT. The archive processed in 2026 comprises a compiled master export and its **derived subset**, not two independent datasets. The pooled 2,285,081 source rows include overlapping material and should not be described as independently scraped tweets. See [collection provenance](../COLLECTION_PROVENANCE.md).

**A Decade of Vaccine Conversations | 2006–2019 historical archive | December 2026**

The **[live GitHub Pages dashboard](https://keplaxo.github.io/Qualitative-analysis-of-Tweets-on-Vaccination/)** was deployed on **8 December 2026** after the source and aggregate-data checks passed ([deployment record](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48156418910)). This interactive page accompanies the [current illustrated research report](https://drive.google.com/file/d/1xLhtf2wQB544ILVrul-Iv1x4TLbdSekq/view). Its purpose is to make the descriptive distributions, annual denominators and disease-surveillance sensitivities inspectable. It does not constitute a survey of the general population, an outbreak surveillance system or an independently validated measure of vaccine attitudes.

## Open and explore

Open [`index.html`](index.html) in a browser. It contains the approved annual values directly, needs no external JavaScript libraries, and does not send tracking requests. The page includes:

- Separate multilingual sentiment and automatically English-screened exploratory stance distributions, with class denominators.
- Annual model-output trends with a selectable outcome and time interval. The default period is 2009–2019 because 2006–2008 each contain very few texts.
- An archive-volume chart and a changeable annual data table.
- Measles or pertussis CDC U.S. annual case series with a selected tweet outcome and interval.
- An unadjusted rank correlation for the annual levels, plus a **first-annual-difference** comparison that uses changes in log(case counts) and percentage-point changes in the model-output share. These are sensitivity checks, not estimates of outbreak effects.
- Direct links to public aggregate CSVs, source surveillance pages, research methods and the illustrated report.

## Source data

The page embeds approved group-level data that also appear in:

- [`../data/annual_joint_context_2006_2019.csv`](../data/annual_joint_context_2006_2019.csv), annual archive counts, model predictions and surveillance join.
- [`../data/exploratory_correlation_sensitivity.csv`](../data/exploratory_correlation_sensitivity.csv), additional period and weighting comparisons.
- [`../data/cdc_us_reported_cases_2006_2019.csv`](../data/cdc_us_reported_cases_2006_2019.csv), external case counts and CDC provenance links.

Source labels are **model predictions**, not independently measured beliefs. Distinct text strings do not imply unique users. The surveillance data describe **U.S. reported cases, not outbreak episode counts**. The geographic and disease-topic mismatches are not solved by a large record count or an annual correlation. See the [study methods](../RESEARCH_METHODS.md) and [disease-context discussion](../OUTBREAK_CONTEXT_2026-12-08.md).

## Verification

Run from the repository root:

```bash
python scripts/validate_showcase.py
```

The validator uses the Python standard library. It checks that all 14 annual rows are present in the HTML, that embedded values reconcile with the public CSV, that core denominators match the validated corpus, and that no record-level observations appear in the published data.

## GitHub Pages publication

The [live research dashboard](https://keplaxo.github.io/Qualitative-analysis-of-Tweets-on-Vaccination/) is hosted through GitHub Pages. The [publishing workflow](../../.github/workflows/vax-research-showcase-pages.yml) validates public annual data before staging the dashboard and approved CSVs, then deploys the restricted static site. The [8 December deployment](https://github.com/keplaxo/Qualitative-analysis-of-Tweets-on-Vaccination/actions/runs/48156418910) completed successfully.

For later updates, commits to dashboard files or a manual workflow run trigger validation and deployment. If GitHub Pages settings change, the repository owner can restore **Settings → Pages → Build and deployment → GitHub Actions**. The dashboard is also usable as a local HTML file.

## Privacy and distribution

Only approved yearly statistics and public source links are published. Raw tweet text, identifiers, private hashes, credentials and individual model predictions are deliberately excluded from the dashboard and data files. No external analytics, tracking libraries or remote fonts are loaded.
