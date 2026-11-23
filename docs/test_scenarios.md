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

## Scenario 2: High-hydrophobicity stress case (`LLLLIIIIVVVVFFFFAAAA`)

- **Purpose:** Exercise descriptor calculation for a deliberately hydrophobic, compositionally biased 20-residue sequence.
- **Input sequence:** `LLLLIIIIVVVVFFFFAAAA`
- **Sequence length:** 20 amino acids.
- **Expected input handling:** The sequence contains only standard amino-acid symbols and should pass the current standard-alphabet audit. This is not a claim that it is biologically active, safe, soluble, or suitable as a therapeutic candidate.
- **Owner-supplied reference values (unverified):**

| Descriptor | Supplied value | Evidence status |
|---|---:|---|
| Molecular weight | 2226.83 Da | Dataset-provided; not independently recalculated |
| Theoretical pI | 5.52 | Dataset-provided; not independently recalculated |
| Aromaticity | 0.200 | Dataset-provided; not independently recalculated |
| Instability index | 10.50 | Dataset-provided; not independently recalculated |
| GRAVY | 2.415 | Dataset-provided; not independently recalculated |

### Execution and acceptance criteria

1. Submit the exact sequence to the application and retain a screenshot or exported result with date/time and app version/commit.
2. Confirm that the input is accepted by sequence validation and that all five descriptors are returned as finite numeric values.
3. Recalculate the descriptors using the repository implementation and the recorded Python/Biopython versions.
4. Compare unrounded values using documented tolerances. Treat the supplied values above as provisional comparison targets, not golden values, until independently reproduced.
5. Confirm that the interface does not label high GRAVY or any other descriptor as proof of antimicrobial activity, toxicity, safety, or clinical suitability.

**Evidence status:** This scenario is a prepared test specification. No application execution or independent numerical reproduction is claimed in this document.

## Scenario 3: Malformed sequence input (`KWKLFKK123@VL`)

- **Purpose:** Verify that non-amino-acid characters are detected and that malformed input is not silently treated as a valid standard peptide sequence.
- **Input sequence:** `KWKLFKK123@VL`
- **Expected audit behavior from the current sequence-validation implementation:** Digits and the `@` symbol are reported as invalid characters; the sequence must not pass the standard-only validity check.
- **Expected user-facing behavior:** The application should show a clear validation error and should not present descriptor values as if the submitted string were a valid peptide sequence.

### Execution and acceptance criteria

1. Submit the exact malformed string to the application.
2. Verify that validation rejects it or clearly blocks descriptor calculation.
3. Verify that the invalid characters are identified in the validation result where that detail is exposed.
4. Confirm that no valid-sequence success state or misleading descriptor result is displayed.
5. Save the screenshot or test output, application version/commit, and execution date.

**Evidence status:** The invalid-character expectation is consistent with the repository's current sequence-audit logic. The end-to-end application behavior has not been independently executed or verified here; attach runtime evidence before marking this scenario as passed.

## Scenario record status

| Scenario | Current status | What is still needed |
|---|---|---|
| 1 — Standard reference peptide | Owner-reported application output recorded | Independent reproduction, environment/version record, and test evidence |
| 2 — High-hydrophobicity stress case | Test specification prepared; reference values unverified | Run in the app and independently recalculate descriptors |
| 3 — Malformed sequence input | Expected validation behavior documented from code inspection | End-to-end app test and saved execution evidence |

Do not mark a scenario **Passed** until its execution evidence is attached and reviewed. A documented expectation, a supplied value, or a code-level inspection is not equivalent to a completed runtime test.

