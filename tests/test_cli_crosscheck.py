import json

from khmer_ua import cli


class FakeEngine:
    def __init__(self, result):
        self.result = result

    def analyze(self, text):
        return {**self.result, "input": text}


def test_crosscheck_cli_runs_mekongphon_only_for_uncertain_result(monkeypatch, capsys):
    calls = []
    monkeypatch.setattr(
        cli, "RuleBasedKhmerEngine",
        lambda: FakeEngine({"ipa": None, "ukrainian": "???", "status": "NOT_ESTABLISHED", "confidence_tier": "D"}),
    )
    monkeypatch.setattr(
        cli, "make_mekongphon_backend",
        lambda: lambda text: calls.append(text) or {
            "ipa": "kʰmae", "provenance": {"engine": "test-provider", "revision": "pinned-test"}
        },
    )

    cli.main(["crosscheck", "ខ្មែរ"])
    result = json.loads(capsys.readouterr().out)

    assert calls == ["ខ្មែរ"]
    assert result["crosscheck"]["status"] == "CANDIDATE_AVAILABLE"
    assert result["crosscheck"]["candidate"]["ipa_raw"] == "kʰmae"
    assert result["ipa"] is None
    assert result["ukrainian"] == "???"


def test_crosscheck_cli_skips_model_for_tier_b_proposal(monkeypatch, capsys):
    calls = []
    monkeypatch.setattr(
        cli, "RuleBasedKhmerEngine",
        lambda: FakeEngine({"ipa": "kʰmae", "ukrainian": "кхме", "status": "PROPOSED", "confidence_tier": "B"}),
    )
    monkeypatch.setattr(
        cli, "make_mekongphon_backend",
        lambda: lambda text: calls.append(text) or {},
    )

    cli.main(["crosscheck", "ខ្មែរ"])
    result = json.loads(capsys.readouterr().out)

    assert calls == []
    assert result["crosscheck"]["status"] == "SKIPPED_CONFIDENT"

def test_khmer_crosscheck_rejects_a_burmese_language_pair():
    import pytest
    from khmer_ua.crosscheck import CrossCheckEngine

    with pytest.raises(ValueError, match="Khmer.*km"):
        CrossCheckEngine(
            FakeEngine({}), lambda _text: {},
            language="my", verifier_language="my",
        )
