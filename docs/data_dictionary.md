# Data dictionary (initial)

| Field | Meaning | Rule |
|---|---|---|
| amp_id | Internal stable peptide identifier | Never replace source IDs |
| source_name | APD6/DBAASP/CAMP/other | Controlled vocabulary |
| source_record_id | Original database identifier | Preserve exactly |
| sequence_raw | Original sequence text | Immutable |
| sequence_normalized | Whitespace-stripped uppercase sequence | Keep raw alongside |
| sequence_length | Number of normalized residues | Recalculate and validate |
| mic_raw | Original MIC expression | Preserve qualifiers |
| mic_operator | =, <, <=, >, >= | Do not discard |
| mic_value | Numeric component | Not necessarily an exact value |
| mic_unit | Original/normalized unit | Record conversion provenance |
| organism | Tested organism | Preserve source spelling |
| strain | Tested strain | Missing means unknown |
| assay_method | Experimental method | Do not infer |
| hc50_raw | Original HC50 expression | Preserve raw |
| hemolysis_raw | Original hemolysis measurement | Preserve raw |
| toxicity_evidence_status | observed / not_reported / conflicting | Never map missing to safe |
| activity_evidence_status | observed / not_reported / conflicting | Never map missing to inactive |
| retrieval_date | Date acquired | ISO 8601 |
| source_version | Source version/snapshot | Record if available |
| source_citation | Citation or DOI | Verify before publication |

This is a starting schema, not a claim that all source databases expose every field.
