# Interactive research atlas

This folder provides the approved aggregate-only static dashboard for **A Decade of Vaccine Conversations**, December 2026.

The dashboard is pure HTML/CSS/JavaScript with embedded approved annual aggregates. It requests **no raw tweet text, personal identifiers, exact-text hashes, per-record predictions or third-party chart APIs**. Public CSV supporting tables live at [../data](../data).

- Primary interval: 2009–2019, with an alternate 2013–2019 and an exclusion of 2019; 2006–2008 are extremely sparse.
- Tweet outcome: unvalidated model-predicted negative sentiment, source-event-weighted negative sentiment, support, opposition or insufficient context.
- External surveillance: CDC U.S. reported annual **case counts**, not outbreak event counts.
- Statistical display: unadjusted Spearman rho across annual aggregates; not disease-specific, geographically matched, causal or confirmatory.

## Distribution

A [versioned publication ZIP](https://drive.google.com/file/d/1fyyf-0MyFctWj8Bzj3GWFpCxCe2-9Iyr/view) contains the dashboard and CSVs and works offline after extracting the whole ZIP. A self-contained [dashboard HTML file](index.html) can also be downloaded, though its CSV download links depend on having the accompanying data folder.

The repo's GitHub Pages site was not enabled as of 8 December 2026. To publish this static site: in the repository **Settings → Pages**, set source to **GitHub Actions**, then manually trigger [Publish Vaccination Research Showcase](../../.github/workflows/vax-research-showcase-pages.yml) in the Actions tab. Do not use a guessed live URL before confirming deployment.

CDC sources: [measles](https://www.cdc.gov/measles/data-research/) and [pertussis](https://www.cdc.gov/pertussis/php/surveillance/).

Research methods, caveats and sensitivities: [outbreak context](../OUTBREAK_CONTEXT_2026-12-08.md).
