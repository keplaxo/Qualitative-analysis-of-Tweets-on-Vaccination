# A Decade of Vaccine Conversations — investigator visual edition v3

**Research author:** William Kane Olwit  
**Edition:** 8 December 2026  
**Status:** 26-page first-person investigative research report; working scientific draft, not peer reviewed.

The visual publication edition has been rewritten throughout as a sustained investigator narrative. It is not a promotional infographic, a journal abstract stretched across pages, or a claim of validated vaccine-hesitancy prevalence. The visual identity and quantitative figures are retained, but the report now presents the scientific reasoning in full prose: why the archive was revisited, the distinction between text polarity and inferred vaccination stance, deduplicated versus source-occurrence estimands, full-corpus computational reconciliation, yearly observations, model limitations, exploratory unmatched CDC surveillance comparison, sensitivity analyses, and the next research design.

## Distribution files

- [Illustrated investigative PDF, v3 (26 pages)](https://drive.google.com/file/d/1m5Wum25U3qO2xL6tZsBBVhDB6Fp3P6ve/view).
- [Editable Word narrative and figures](https://docs.google.com/document/d/1zOafCR8V6C3ZNYWiMzkv984h-GLRO3U3/edit).
- [Publication and reproducibility package](https://drive.google.com/file/d/1SWzxtvsvaKNXGvg4zaTYXpdkvDF4keS9/view).
- [Project Google Drive folder](https://drive.google.com/drive/folders/13xDSPFUmCtVFezCLhBBRE_7fULIIvX62).

The 26-page PDF contains 13 data figures, a source-denominator appendix, detailed numbered references and an original vector cover chart. The distributable ZIP includes approved aggregate-only JSON/CSV files, figure exports and the document-generation source script. It exposes no tweets, user identifiers, text hashes or individual model predictions.

## Main quantitative conclusions

- Total archive: **2,285,081 original source occurrences**, **1,944,361 distinct exact texts**, and **1,616,714 English-screened distinct texts**.
- Model-generated multilingual polarity across distinct strings: neutral **53.1%**, negative **36.5%**, positive **10.4%**.
- Automatically English-screened exploratory stance assignments: support **46.6%**, oppose **14.0%**, insufficient context **26.2%**, no expressed stance **11.5%**. Neither stance class nor language-screen accuracy was independently adjudicated for this historical archive.
- The negative-label share was **29.2% (2009)** and **49.8% (2019)**, as observed within the convenience corpus; this is not a verified population time trend.
- Exploratory 2009–2019 rank co-movement with **U.S. measles reported cases**: Spearman rho **+0.63**, falling to **+0.13** for changes between adjacent years. No established geographic or measles-topic match exists, and CDC figures are case counts, not outbreak-event counts.

The report explicitly treats the final outputs as computational descriptions of a supplied, non-probability archive rather than behavioral, clinical or epidemiological measurements.

## Research citations and verification

Peer-reviewed/contextual evidence and primary methodological references have been cited in the report. The most relevant sources include:

1. Piedrahita-Valdés H, et al. *Vaccine hesitancy on social media: sentiment analysis from June 2011 to April 2019.* Vaccines. 2021;9(1):28. https://doi.org/10.3390/vaccines9010028.
2. Barbieri F, et al. *XLM-T: multilingual language models in Twitter for sentiment analysis and beyond.* LREC 2022. https://aclanthology.org/2022.lrec-1.27/.
3. Loureiro D, et al. *TimeLMs: diachronic language models from Twitter.* ACL 2022. https://aclanthology.org/2022.acl-demo.25/.
4. Huang LC, et al. *Natural language processing–powered real-time monitoring solution for vaccine sentiments and hesitancy on social media.* JMIR Med Inform. 2024;12:e57164. https://doi.org/10.2196/57164.
5. von Elm E, et al. *The STROBE statement.* BMJ. 2007;335:806–808. https://doi.org/10.1136/bmj.39335.541782.AD.
6. WHO. *Behavioural and social drivers of vaccination.* 2022. https://www.who.int/publications/i/item/9789240049680/.
7. CDC. [Measles Cases and Outbreaks](https://www.cdc.gov/measles/data-research/) and [Pertussis Surveillance](https://www.cdc.gov/pertussis/php/surveillance/).

Model cards for Twitter-RoBERTa and DeBERTa zero-shot are included in the PDF bibliography as technical, not peer-reviewed, supporting sources.

**Consensus limitation:** The Consensus literature tool had exhausted the available research allowance. Bibliographic details were instead checked against journal publishers, PubMed, ACL Anthology, WHO and CDC. A Consensus-derived research synthesis is **not** claimed.

## Versioning note

The 14-page original illustrated atlas remains a separate v1.0 outreach summary. The 12-page scientific report is v2.0. This investigator visual edition v3.0 is now the preferred public-facing scientific narrative. The manuscript still requires governance, ethics, authorship, and task-specific validation review before any submission.
