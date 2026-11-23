# Test Scenarios — AMP-Trust Pharmacy

## Scenario 1: Standard Reference Peptide (`GIGKFLHSAKKFGKAFVGEIMNS`)

- **Input sequence:** `GIGKFLHSAKKFGKAFVGEIMNS`
- **Sequence length:** 23 amino acids
- **Reported descriptor engine:** Biopython / ProtParam
- **Reported output:**

| Descriptor | Reported value | Reported precision |
|---|---:|---:|
| Molecular weight | 2466.90 Da | 2466.8972 Da |
| Theoretical pI | 10.00 | 10.00 |
| Aromaticity | 0.130 | 0.1304 |
| Instability index | -0.10 | -0.1043 |
| GRAVY | 0.083 | 0.0826 |

### Evidence status

These values were supplied by the project owner as the output of a test run in the AMP-Trust Pharmacy application. They are recorded here as **owner-reported application output**. The repository has not independently reproduced this run, captured its environment, or verified the exact Biopython version; therefore this record is not yet an independently reproducible golden test fixture.

To promote this scenario to a versioned regression baseline:

1. Record the Python and Biopython versions used by the application run.
2. Re-run the exact sequence through `src.preprocessing.descriptors.calculate_descriptors` in a controlled environment.
3. Compare unrounded values using explicit numerical tolerances; do not compare formatted display strings.
4. Save the test command and CI run URL or other execution evidence.

### Optional descriptive explanation

If an optional Cent AI explanation is enabled, it should be generated from the computed descriptors only, as configured by the application. It must not infer antimicrobial activity, toxicity, safety, or therapeutic suitability from these descriptors. Confirm the actual data flow before claiming that raw peptide sequences are never transmitted.

### Scientific and governance guardrail

This is a computational/descriptive research and educational prototype. These physicochemical descriptors do not establish antimicrobial efficacy, toxicity, safety, or clinical suitability. Experimental validation and expert human review remain necessary.
