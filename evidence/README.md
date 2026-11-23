# AMP-Trust Pharmacy — Visual Evidence Record

**Evidence collection:** 2026-11-23  
**Project:** AMP-Trust Pharmacy  
**Repository branch:** `audit/amp-trust-p0`  
**Application:** https://amp-trust-pharmacy-abdo.streamlit.app/

## Purpose

This record documents a user-captured view of the running Streamlit research prototype and a screen-recording supplied by the project owner. These materials are intended as demonstrative evidence of the interface and the visible workflow, not as independent scientific validation.

## Evidence supplied

| Asset | Original supplied filename | Observed format / metadata | Intended repository path |
|---|---|---|---|
| Application screenshot | `Screenshot_٢٠٢٦١١٢٣-١٣٣١٢٤_Chrome.jpg` | JPEG, 747 × 1536 px | `evidence/screenshots/01-streamlit-sequence-explorer.jpg` |
| Screen recording | `XRecorder_23112026_133029.mp4` | MP4, H.264 video + AAC audio, 720 × 1488 px, 43.68 seconds | `evidence/video/amp-trust-screen-recording.mp4` |

> The source media were supplied in the ChatGPT conversation. This Markdown record is committed separately; the binary media still need to be uploaded to the repository at the paths above if they are not already present.

## What the screenshot visibly demonstrates

The captured page is titled **Antimicrobial Peptide Sequence Explorer**. It shows:

- A peptide-sequence input containing a 23-amino-acid sequence.
- An **Analyze sequence** action and the displayed sequence.
- Calculated physicochemical descriptors, shown in the interface as:
  - Molecular weight: **2466.90 Da**
  - Theoretical pI: **10.00**
  - Aromaticity: **0.130**
  - Instability index: **-0.10**
  - GRAVY: **0.083**
- An Arabic explanatory section describing the descriptors.
- Explicit notices that the current version calculates sequence descriptors only and does not establish antimicrobial activity, toxicity, safety, or therapeutic suitability.
- An optional Cent AI interpretation control; its presence in the screenshot does not prove that an API request was made or that an AI response was returned.

Values above are transcribed from the supplied screenshot as displayed (rounded). They are not independently recalculated in this evidence record.

## Scientific and evidentiary boundaries

This screenshot supports the limited claim that the prototype interface displayed a sequence-analysis workflow and descriptor values for the entered sequence at capture time.

It does **not** establish:

- Experimental antimicrobial activity or potency.
- Cytotoxicity, hemolysis, toxicity, or clinical safety.
- Therapeutic efficacy, suitability, or readiness.
- Independent validation or reproducibility of the displayed calculations.
- Successful use of the optional Cent AI integration.
- Any database retrieval, RAG, autonomous-agent behavior, or external evidence verification not directly shown.

Do not describe these values as proof that the peptide is an antimicrobial candidate. They are computational descriptors only and require independent verification and experimental assessment before biological or therapeutic conclusions.

## Recommended demonstration protocol

For a reviewer-facing demonstration:

1. Open the deployed application and show the project title and its research-prototype notice.
2. Enter a documented test sequence and identify its source or label it clearly as a test input.
3. Run the analysis live.
4. Explain the descriptors as computational outputs, not biological outcomes.
5. Show the limitations notice and explain what additional evidence would be needed for activity and safety assessment.
6. If the optional AI control is demonstrated, disclose whether a live request was actually completed and avoid presenting generated interpretation as experimental evidence.

## Provenance and status

- Screenshot and video were supplied by the project owner in the conversation on 2026-11-23.
- The screenshot metadata and video container metadata were inspected for this record.
- The screenshot content was visually reviewed.
- The recording duration is approximately 43.68 seconds; this metadata alone does not certify every action shown in the recording.
- No edits to the application code, no workflow reruns, no pull-request merge, and no repository-visibility change are part of this evidence-record update.
- Before final submission, place the original media files in the intended paths above and verify that both open from the GitHub repository.

## Reviewer-facing wording

**Permitted:** “The submitted screen capture demonstrates the current AMP-Trust Pharmacy research prototype displaying sequence-derived physicochemical descriptors and communicating its scientific limitations.”

**Not supported:** “The prototype proves that the peptide is effective, safe, or therapeutically viable.”
