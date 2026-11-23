"""Optional Cent AI integration for non-clinical descriptor explanations."""
import os

from openai import OpenAI

BASE_URL = "https://api.cent-ai.dev/v1"


def _secret(name: str) -> str:
    value = os.getenv(name, "").strip()
    if value:
        return value
    try:
        import streamlit as st
        return str(st.secrets.get(name, "")).strip()
    except Exception:
        return ""


def explain_descriptors(sequence_length: int, descriptors: dict[str, float]) -> tuple[str, str | None]:
    """Explain descriptors without transmitting the raw peptide sequence."""
    api_key = _secret("CENT_AI_API_KEY")
    model = _secret("CENT_AI_MODEL")
    if not api_key:
        raise RuntimeError("CENT_AI_API_KEY is not configured.")
    if not model:
        raise RuntimeError("CENT_AI_MODEL is not configured. Set it to an ID returned by GET /v1/models.")

    client = OpenAI(base_url=BASE_URL, api_key=api_key, timeout=30.0, max_retries=0)
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        max_tokens=350,
        messages=[
            {"role": "system", "content": (
                "You assist a computational peptide research prototype. Explain only the supplied "
                "sequence length and physicochemical descriptors. Do not predict antimicrobial activity, "
                "toxicity, clinical efficacy, or safety. Do not invent thresholds, literature, or findings. "
                "State that descriptors alone cannot establish biological activity or safety. "
                "Answer concisely in Arabic with scientific caution."
            )},
            {"role": "user", "content": (
                f"Sequence length (amino-acid residues): {sequence_length}\nDescriptors: {descriptors}\n"
                "Provide a cautious, non-clinical interpretation."
            )},
        ],
    )
    answer = response.choices[0].message.content or ""
    usage = getattr(response, "usage", None)
    cost_value = getattr(usage, "cost", None) if usage is not None else None
    if not answer.strip():
        raise RuntimeError("Cent AI returned an empty response.")
    return answer.strip(), str(cost_value) if cost_value is not None else None
