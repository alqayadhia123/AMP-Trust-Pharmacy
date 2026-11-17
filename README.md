# AMP-Trust Pharmacy

**Computational Framework for Antimicrobial Peptide Screening, Safety Assessment, and Evidence-Based Evaluation**

إطار حاسوبي لفحص الببتيدات المضادة للميكروبات وتقييم سلامتها وتحليل الأدلة العلمية.

## Project scope
AMP-Trust Pharmacy is a computational research project for data curation, peptide sequence quality control, physicochemical feature extraction, baseline machine-learning evaluation, uncertainty-aware prioritization, and evidence traceability.

**It does not discover or validate a drug, establish clinical efficacy, or prove safety.** Predictions are computational hypotheses requiring experimental validation. Missing activity data must not be interpreted as inactivity; missing toxicity data must not be interpreted as safety.

## Data sources
- [APD6](https://aps.unmc.edu/) — antimicrobial peptide records and annotations.
- [DBAASP](https://dbaasp.org/) — peptide activity and safety-related experimental measurements.
- [CAMP](http://www.camp.bicnirrh.res.in/) — complementary AMP sequence/classification resource.
- [UniProt](https://www.uniprot.org/) — supporting protein reference data, not a substitute for experimental MIC measurements.

Check each source's current access terms, license, version, and citation requirements before downloading or redistributing data. Raw database exports are not included in this repository.

## Repository status
Initial project scaffold. No dataset, trained model, experimental result, or candidate ranking is included yet.

## Environment
Designed for **Kaggle Notebooks** using Python. Start with CPU-only execution; a GPU is not required for the initial audit and baseline workflow.

1. Create a Kaggle Notebook.
2. Add permitted database exports using **Add Input**.
3. Set input paths in your notebook/configuration; Kaggle inputs are read-only under `/kaggle/input/`.
4. Write generated reports to `/kaggle/working/`.
5. Save a notebook version or download outputs to retain them.

Install the initial dependencies:
```bash
pip install -r requirements-p0.txt
```

## Planned workflow
1. Inventory and provenance audit.
2. Sequence and measurement quality checks.
3. Physicochemical feature extraction.
4. Similarity-aware grouping and leakage-resistant data splitting.
5. Baseline models (only after data quality gates pass).
6. Optional ESM-2 embeddings and model comparison.
7. Calibration, uncertainty analysis, interpretability, and evidence-based prioritization.

All model comparisons must use the same pre-defined train/validation/test split. Sequence similarity must be considered before final splitting to reduce homology leakage.

## Scientific safeguards
- Preserve raw measurements and qualifiers (e.g. `<`, `>`) with units, organism/strain, assay conditions, and source identifiers.
- Do not silently convert censored MIC values into exact point values.
- Calculate selectivity index (HC50/MIC) only when measurements are compatible and units/conditions are interpretable.
- Keep predicted activity, observed activity, observed toxicity, missing safety evidence, and uncertainty as distinct fields.
- Do not treat database absence as a negative label.
- Do not publish fabricated data, performance metrics, or citations.

## Structure
See `docs/methodology_en.md`, `docs/methodology_ar.md`, and `docs/data_dictionary.md`.

## Tests
```bash
pytest -q
```

## License and data
No license is assigned to third-party database contents. Review source terms before use. A project code license can be selected separately before public release.


## Web app (initial prototype)

A Streamlit interface is provided in `app.py`. The current version performs:
- Input normalization and validation for standard amino-acid sequences.
- Basic physicochemical descriptor calculation with Biopython ProtParam.
- Explicit display of the prototype's scientific limitations.

**Activity prediction is intentionally disabled.** This repository does not currently contain a validated, versioned model artifact or a documented training-time preprocessing pipeline. Do not interpret sequence descriptors as antimicrobial activity, toxicity, or safety predictions.

### Run locally or deploy

Install the app dependencies:

```bash
pip install -r requirements.txt
streamlit run app.py
```

For Streamlit Community Cloud, connect this repository, select branch `main`, and set the main file path to `app.py`. The app uses only the dependencies in `requirements.txt`; the Kaggle research environment remains separately defined in `requirements-p0.txt`.

Before enabling any model inference, document the target-label definition, training dataset provenance, exact preprocessing/encoding, model version and checksum, homology-aware held-out evaluation, calibration, and limitations. Never expose an uncalibrated model score as clinical confidence.
