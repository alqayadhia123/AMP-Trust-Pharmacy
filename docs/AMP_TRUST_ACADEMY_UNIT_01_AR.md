# AMP-Trust Academy — Unit 01

## Purpose and audience
An interactive, self-paced Arabic learning unit with English scientific terminology for pharmacy students and early-career researchers. Estimated duration: 90 minutes.

## Instructional design
- ADDIE: this document and page define the analysis/design baseline; subsequent units should be iterated after learner feedback.
- Action Mapping: activities focus on observable performance—classifying evidence, reading a peptide sequence, and writing a bounded assessment.
- Gagné: objectives, prerequisite recall, content, guided practice, feedback, assessment, and transfer task are included.
- Kolb: the sequence activity provides a concrete task, followed by interpretation and a report task.
- Kirkpatrick: this release implements only learner-level quiz/assessment interactions. It does not measure durable behavior change or organizational outcomes.

## Learning outcomes
1. Define antimicrobial peptides (AMPs).
2. Describe common peptide sequence properties.
3. Explain selected proposed mechanisms without universalizing them.
4. Distinguish computational analysis, model prediction, and experimental validation.
5. Define MIC and explain why assay context matters.
6. Describe the implemented scope and limitations of AMP-Trust.

## Unit structure
1. AMP overview.
2. Sequence structure and physicochemical properties.
3. Proposed mechanisms of action.
4. Computational analysis vs prediction vs experimental validation.
5. MIC and assay context.
6. Sequence exercise, formative quiz, summative quiz, and report template.

## Evidence and product boundaries
The current Streamlit prototype calculates five Biopython ProtParam descriptors (molecular weight, theoretical pI, aromaticity, instability index, and GRAVY) and offers user-supplied CSV/TSV evidence-table structural/context auditing. It does not provide validated antimicrobial activity prediction, validated toxicity prediction, experimental validation, direct APD6/DBAASP/CAMP ingestion, automated license authentication, or persistent learner records. The academy page must not imply otherwise.

The training example sequence is illustrative only. It is not identified as a known AMP and no activity claim is made. Its length is 18 residues.

## Assessment
- Formative activity: 4 items with answer explanations.
- Summative assessment: 8 items; pass threshold is 80% in the application (7/8 correct answers are required).
- Final task: one-page computational assessment report template.
- The pass threshold is set to 80%; with eight questions, this means at least 7 correct answers (87.5%). This is an instructional choice, not an externally validated cut score.

## Limitations
Quiz scores and learner progress are held only in the active Streamlit session. They are not stored in a database and are not certificates or verified credentials. The page has not been user-tested with a target learner cohort.

## References
- Brogden, K. A. (2005). Antimicrobial peptides: Pore formers or metabolic inhibitors in bacteria? *Nature Reviews Microbiology, 3*, 238–250. https://doi.org/10.1038/nrmicro1098
- Hancock, R. E. W., & Sahl, H.-G. (2006). Antimicrobial and host-defense peptides as new anti-infective therapeutic strategies. *Nature Biotechnology, 24*, 1551–1557. https://doi.org/10.1038/nbt1267
- Jenssen, H., Hamill, P., & Hancock, R. E. W. (2006). Peptide antimicrobial agents. *Clinical Microbiology Reviews, 19*(3), 491–511. https://doi.org/10.1128/CMR.00056-05

Verify full bibliographic metadata and consult the full text before formal academic citation.
