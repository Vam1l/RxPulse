# RxPulse

**Mobile-first drug reference and weight-based prescription calculator**

[![Launch RxPulse](https://img.shields.io/badge/Launch-RxPulse-0d9488?style=for-the-badge)](https://vam1l.github.io/RxPulse/?v=0.9.1)

**Current source version:** v0.9.1 · Expanded monograph pilot

## Overview

RxPulse is a public-source-code project designed to streamline medication lookup and prescription arithmetic for primary care, urgent care, pediatrics and telehealth. The goal is a fast, accessible reference with independently reviewable clinical sources, without requiring an account.

## Features

- Generic and brand-name medication search
- Separate versioned medication catalog with embedded amoxicillin pilot and external reference fallback
- Separate adult and pediatric indication sections
- Structured pediatric dosing pilot for amoxicillin, including acute otitis media and streptococcal pharyngitis
- Weight-based calculator with dose, frequency, duration, concentration and maximum-dose inputs
- Direct links to original clinical references and drug labeling
- Mobile-responsive interface with system light/dark appearance

## Access

**[Open the v0.9.1 test app](https://vam1l.github.io/RxPulse/index.html?v=0.9.1&refresh=7)**

On iPhone, open the app in Safari and use Share → Add to Home Screen for convenient access. Full offline PWA support is not yet implemented.

## Clinical content and safety

RxPulse is an experimental reference, not a clinically validated prescribing system. The catalog includes entries pending review. Missing content does not imply absence of risk. Verify indications, dosing, age eligibility, contraindications, interactions, organ-function adjustments and formulation against current authoritative sources before prescribing.

The calculator performs arithmetic; it does not establish clinical appropriateness. Do not enter identifiable patient information. External drug searches may send medication names to public APIs.

### Reference sources

- [DailyMed](https://dailymed.nlm.nih.gov/)
- [openFDA](https://open.fda.gov/apis/drug/label/)
- [RxNorm](https://lhncbc.nlm.nih.gov/RxNav/)
- [CDC clinical guidance](https://www.cdc.gov/)
- [American Academy of Pediatrics](https://www.aap.org/)

## Development roadmap

| Milestone | Status |
| --- | --- |
| Search, navigation and calculator | Implemented |
| Separate versioned medication catalog | Implemented (catalog only) |
| Structured indication-based dosing | Partial pilot |
| Expanded adult and pediatric formulary | Planned |
| Independent clinical review and regression testing | Pending |
| Offline PWA support and versioned releases | Planned |

## Development

The current application is a static HTML/CSS/JavaScript web app. Open `index.html` through a local HTTP server to develop or test. External API features require network access.

Report reproducible bugs or content discrepancies through [GitHub Issues](https://github.com/Vam1l/RxPulse/issues). Include the medication, section, source and app version; never include patient identifiers.



### v0.8.1
External labeling is supplementary and cannot replace the local monograph. Automatic retrieval for non-amoxicillin catalog entries includes a retry control and a direct DailyMed link. The embedded amoxicillin pilot and calculator are unchanged. Live API availability and clinical validation remain unverified.

### FDA snapshot pipeline (v0.8.2)

A weekly or manually triggered GitHub Actions workflow retrieves five single-ingredient medications (azithromycin, cephalexin, ibuprofen, acetaminophen and doxycycline). All five must pass identity and required-field checks before snapshots are committed to `data/labels/`. Failed acquisition leaves the prior committed snapshots intact. The v0.8.2 client checks this directory before attempting live FDA retrieval. These are unreviewed source labels, not validated clinical monographs. Full offline support, browser regression tests and deployment verification remain pending. A successful workflow does not by itself establish that GitHub Pages has deployed the snapshots.

### v0.8.2 verification

GitHub Actions run 49512506242 passed retrieval and publication; all five repository snapshots were independently read back, each with five oral label records. Browser and GitHub Pages deployment verification remain pending. Oral-only snapshots are supplementary and unreviewed; no dosing interchangeability is implied. Publication uses bounded synchronized rebase retries without force pushes.

### v0.8.3 integrated reference pilot

FDA excerpts now appear inside existing local reference sections, separately identified as unreviewed source material. A single oral product is selected at a time, with manufacturer and revision metadata where supplied. Curated content and amoxicillin calculator are unchanged. Adult source excerpts may include pediatric dosing; pediatric use is not an extracted dosing regimen. Original source links and retrieved verbatim sections are grouped under references. Browser testing and clinical validation remain pending.

### v0.8.4 readability pilot

Single expansion per monograph section, sentence-level visual spacing for FDA excerpts, compact source attribution, and conditional hiding of empty curated placeholders when source content exists. Original label links remain in references. No clinical summarization or dosing changes; browser verification pending.

### v0.8.5 clinical abstraction pilot

Azithromycin pilot uses concise, source-linked summaries for selected product strengths, contraindications and interactions, restricted to inspected label identifiers and matching source text. Missing boxed-warning fields explicitly indicate absence is unverified; populated warnings remain verbatim. Other sections retain source excerpts. No dosing or calculator changes. Summaries are experimental and not independently clinically validated; browser testing pending.

### v0.8.6 compact reference pilot

Match inspected azithromycin source sections by normalized exact text instead of label identifier. Unabstracted sections link to original labeling rather than displaying long text inline; populated boxed warnings remain verbatim. Curated content remains unchanged, including existing dosing content requiring separate clinical review. Browser verification pending.

### v0.8.7 source fallback pilot

Restore expandable verbatim FDA excerpts within sections lacking concise summaries. Boxed warnings remain prominent. No clinical dosing changes. Deployment and interactive testing pending.

### v0.9.0 structured monograph pilot

`data/monographs-v1.json` separates source-linked draft clinical bullets from raw FDA snapshots. Azithromycin is the first entry; all 11 sections are populated with selected, non-exhaustive content. Draft content replaces the old mixed-age pilot display when loaded, independently of FDA retrieval. Original labels remain accessible. Pediatric maximum doses and calculator integration are pending; FDA label regimens are not necessarily preferred guideline therapy. Amoxicillin remains unchanged. Clinical and interactive validation pending.


### v0.9.1 expanded monograph pilot

Azithromycin draft dosing is organized into five adult and three pediatric indication blocks with age, dose and clinical notes. Selected abbreviations are expanded. The existing amoxicillin calculator remains unchanged. Additional indications, verified pediatric maximums, phased azithromycin calculator, clinical review and browser regression testing remain pending.
