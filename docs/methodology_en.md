# Methodology (English)

## Research design
A computational, evidence-traceable framework for prioritizing antimicrobial peptide (AMP) candidates. The work is exploratory and does not establish therapeutic efficacy, clinical utility, or safety.

## Data acquisition and provenance
Use APD6, DBAASP, and CAMP subject to their current access and reuse terms. Record source, version, retrieval date, original record identifier, citation, and file checksum. Keep original source fields alongside normalized fields. Do not commit raw database exports unless redistribution is explicitly permitted.

## Data curation
Audit file integrity, schemas, sequence alphabet/length, duplicate identifiers and sequences, missingness, measurement validity, units, organism/strain, and assay context. Retain ambiguous/non-standard residues for review rather than silently deleting them.

## Activity and safety evidence
Preserve MIC raw strings, censoring operators, numeric component, units, organism/strain, assay method, and source. Missing activity is unknown, not inactive. Missing toxicity/hemolysis is unknown, not safe. A selectivity index may be calculated only when HC50 and MIC are compatible and their units and experimental context are sufficiently comparable.

## Features and modeling
Derive documented physicochemical descriptors. Cluster or otherwise group homologous sequences before creating train/validation/test partitions. Use a single frozen split for all model families. Establish simple baselines before optional protein-language-model embeddings. Prevent duplicate and homology leakage.

## Evaluation
Report class balance and data limitations, AUROC, AUPRC, MCC, sensitivity, specificity, calibration, confidence intervals, and subgroup performance where justified. Do not select models using the held-out test set. Quantify uncertainty and abstain from ranking candidates outside the model's supported domain.

## Candidate prioritization
Present predicted activity separately from experimentally observed activity and observed safety evidence. Include provenance, applicability limitations, uncertainty, and missing-data flags for every candidate. The final output is a research shortlist for further investigation, not a drug recommendation.
