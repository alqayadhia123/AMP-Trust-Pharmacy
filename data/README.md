# Data directory policy — AMP-Trust

This directory is reserved for metadata, schemas, and user-authorized examples. Do not commit raw APD6, DBAASP, CAMPR4, UniProt, or Kaggle exports until source-specific rights and redistribution terms are verified.

## Current status
- No internal AMP database is implemented.
- No external AMP database API integration is implemented.
- User-supplied CSV/TSV files are audited in memory by the application.
- The source register is metadata only; blank fields are intentionally blank until evidence is captured.
- The E. coli MIC dataset provenance/license and validation split remain unresolved.

## Files
- metadata/dataset_registry.csv: provenance and license register template.

## Minimum record before using a dataset
Record the source URL, release/version, retrieval date, license/terms snapshot, complete SHA-256, organism/strain, assay method/conditions, raw MIC value, unit, and human review status.
