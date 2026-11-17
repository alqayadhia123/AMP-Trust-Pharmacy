# AMP-Trust Pharmacy — Project File Manifest

**Reported source directory:** `/kaggle/working`  
**Purpose:** Inventory and integrity/provenance record for artifacts reported by the project owner.

## Verification status

The file names, byte counts, and abbreviated SHA-256 values below were supplied in a project note and have **not been independently recomputed** in this session. The hashes are truncated and therefore are not sufficient for a cryptographic integrity check; obtain the complete 64-character SHA-256 digest from the original Kaggle files.

Repository presence was checked before this update:
- `models/amp_trust_cnn_balanced.keras`: not found.
- `reports/audit_report.csv`: not found.
- `reports/clustering_validation.csv`: not found.

Accordingly, this manifest does not claim that these artifacts have been uploaded.

## Generated artifacts

| File name | Reported size (bytes) | Reported SHA-256 prefix | Repository status | Review status |
|---|---:|---|---|---|
| `amp_features_dataset.csv` | 266,529 | `a7ef5130126eda7b203ded9724…` | Withheld; derived dataset | Source provenance and redistribution terms require review |
| `amp_trust_cnn_balanced.h5` | 681,688 | `3524b1a20964a95292b6522be3…` | Not uploaded; legacy format | Model audit pending |
| `amp_trust_cnn_balanced.keras` | 680,416 | `ff60a32289d303ad6b072b0cbc…` | Not found in repository | Model, preprocessing, label, and license audit pending |
| `audit_report.csv` | 24 | `7b8e02587da2dbfb587305e774…` | Not found in repository | Inspect contents; reported size is very small |
| `cam_cleaned_dataset.csv` | 125,203 | `6a86bb376f69d67b83efabea94…` | Withheld; derived dataset | Source provenance and redistribution terms require review |
| `cleaned_camp_data.csv` | 470 | `28c2121bff10ec0c61e155d032…` | Withheld; derived dataset | Source provenance and redistribution terms require review |
| `clustering_validation.csv` | 196 | `f788671772bb700d7d24f61ed2…` | Not found in repository | Inspect contents and clustering methodology |
| `dbaasp_clean_sequences.csv` | 264,662 | `e21774e6655ff81477d0962f13…` | Withheld; derived dataset | Source provenance and redistribution terms require review |

## Publication and reproducibility rules

1. Do not publish raw or derived database records until the applicable source terms explicitly permit redistribution. “Withheld pending license review” is safer than assuming that every derivative is either permitted or prohibited.
2. Generate full SHA-256 hashes from the exact files used in the analysis and record their origin.
3. Record each database source, release/version, retrieval date, and applicable terms.
4. Preserve the notebook and code used to generate each artifact.
5. Inspect small report files before publication; a filename alone does not establish completeness or validity.
6. Do not publish trained model weights until the target definition, label mapping, training-data provenance, exact preprocessing, held-out evaluation, similarity-aware split, and model license are documented.
7. A hash can support file-integrity checking only when the complete digest is compared with a trusted value. It does not establish scientific validity, provenance, licensing permission, model quality, or reproducibility.

*Artifact metadata transcribed from the project owner's supplied note; full hashes and Kaggle file contents remain unverified in this repository session.*
