from types import SimpleNamespace

import cent_ai


def test_cent_ai_payload_contains_descriptors_and_length_but_not_raw_sequence(monkeypatch):
    captured = {}

    class FakeCompletions:
        def create(self, **kwargs):
            captured.update(kwargs)
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content="تفسير وصفي حذر."))],
                usage=None,
            )

    class FakeClient:
        def __init__(self, **kwargs):
            self.chat = SimpleNamespace(completions=FakeCompletions())

    monkeypatch.setenv("CENT_AI_API_KEY", "test-key-not-a-real-secret")
    monkeypatch.setenv("CENT_AI_MODEL", "test-model")
    monkeypatch.setattr(cent_ai, "OpenAI", FakeClient)

    raw_sequence = "GIGKFLHSAKKFGKAFVGEIMNS"
    answer, cost = cent_ai.explain_descriptors(
        len(raw_sequence),
        {"GRAVY": 0.083, "Theoretical pI": 10.001},
    )

    user_message = captured["messages"][1]["content"]
    assert answer == "تفسير وصفي حذر."
    assert cost is None
    assert "Sequence length (amino-acid residues): 23" in user_message
    assert "GRAVY" in user_message
    assert raw_sequence not in user_message
