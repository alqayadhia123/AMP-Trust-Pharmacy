# Kaggle Artifact Manifest

**Project:** AMP-Trust Pharmacy  
**Reported source directory:** `/kaggle/working`  
**Purpose:** Inventory and provenance record for files reported by the project owner.

## Verification status

The file names, byte counts, and abbreviated SHA-256 prefixes below were supplied in a project note. They have **not yet been independently verified** against the Kaggle files in this session. An abbreviated hash is not sufficient for an integrity check; replace it with the complete 64-character SHA-256 digest generated from the original file before treating this manifest as verified.

No binary model, Kaggle output CSV, or raw/derived database export is committed to this repository as part of this manifest update.

| File | Reported size (bytes) | Reported SHA-256 prefix | Repository decision | Verification |
|---|---:|---|---|---|
| `amp_features_dataset.csv` | 266,529 | `7535d2046506ed…` | Not uploaded; derived dataset | Pending full hash and provenance |
| `amp_trust_cnn_balanced.h5` | 681,688 | `cc09caa42b3964…` | Not uploaded; legacy model format | Pending model audit |
| `amp_trust_cnn_balanced.keras` | 680,416 | `4e70f07ddcade6…` | Not uploaded | Pending model/preprocessing/label audit |
| `audit_report.csv` | 24 | `7b8e02587da2…` | Not uploaded | Pending content inspection |
| `cam_cleaned_dataset.csv` | 125,203 | `8f34c81bfcff5c…` | Not uploaded; derived database data | Pending source/license review |
| `cleaned_camp_data.csv` | 470 | `28c212e891929a…` | Not uploaded; derived database data | Pending source/license review |
| `clustering_validation.csv` | 196 | `f70bf41fbb700d…` | Not uploaded | Pending content and methodology review |
| `dbaasp_clean_sequences.csv` | 264,662 | `22a14d09b35445…` | Not uploaded; derived database data | Pending source/license review |

## Reproducibility requirements

1. Generate full SHA-256 hashes from the exact files used in the analysis.
2. Record each source database, release/version, retrieval date, and applicable terms.
3. Preserve the notebook and code that generated each artifact.
4. Inspect reports before publication; a filename alone does not establish that a report is valid or complete.
5. Do not publish trained model weights until the target definition, training data provenance, preprocessing, held-out evaluation, and model license are documented.

## Important distinction

A hash establishes file identity/integrity when compared with a trusted full hash. It does not establish scientific validity, data provenance, licensing permission, model quality, or reproducibility by itself.
