from __future__ import annotations

import hashlib
import json
from pathlib import Path

from streamlit.testing.v1 import AppTest


VALID_EVIDENCE_CSV = (Path(__file__).resolve().parents[1] / "examples/amp_trust_smoke_test.csv").read_bytes()


def test_streamlit_sequence_and_evidence_audit_user_flow():
    """Exercise the rendered Streamlit UI, not only the underlying Python functions."""
    app = AppTest.from_file("../app.py").run(timeout=30)
    assert not app.exception
    assert app.title[0].value == "الثقة في الببتيدات | AMP-Trust Pharmacy"

    app.text_area(key="sequence_input").set_value("GIGKFLHSAKKFGKAFVGEIMNS")
    app.form_submit_button[0].click().run(timeout=30)

    assert not app.exception
    expected_metrics = {
        "Molecular weight",
        "Theoretical pI",
        "Aromaticity",
        "Instability index",
        "GRAVY",
    }
    assert expected_metrics.issubset({metric.label for metric in app.metric})
    assert any("اكتمل سير التحليل الحسابي الأساسي" in item.value for item in app.success)

    passport_buttons = [button.label for button in app.get("download_button")]
    assert "تنزيل جواز الأدلة JSON" in passport_buttons
    passport_section = "\n".join(item.value for item in app.info)
    assert "لا يتضمن التسلسل الخام" in passport_section

    app.file_uploader(key="evidence_table_upload").upload(
        "amp_trust_smoke_test.csv",
        VALID_EVIDENCE_CSV,
        "text/csv",
    ).run(timeout=30)

    assert not app.exception
    assert app.json, "The evidence audit JSON summary should be visible after upload."
    audit_payload = app.json[-1].value
    audit_report = json.loads(audit_payload) if isinstance(audit_payload, str) else audit_payload
    assert audit_report["row_count"] == 1
    assert audit_report["rows_needing_review"] == 0
    assert audit_report["preview_rows"][0]["mic_raw"] == ">32"
    assert audit_report["preview_rows"][0]["mic_operator"] == ">"
    assert audit_report["sha256"] == hashlib.sha256(VALID_EVIDENCE_CSV).hexdigest()
    assert any(
        item.label == "تنزيل تقرير تدقيق الملف JSON"
        for item in app.get("download_button")
    )
