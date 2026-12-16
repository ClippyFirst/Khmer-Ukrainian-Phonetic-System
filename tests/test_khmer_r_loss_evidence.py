import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "r-loss-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-r-loss-evidence.schema.json"


def test_kirby_r_loss_register_preserves_item_and_speaker_variation():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert data["schema"] == schema["properties"]["schema"]["const"]
    assert data["source"]["source_id"] == "kirby2014"
    assert data["study_scope"]["participants_recruited"] == 20
    assert data["study_scope"]["participants_excluded_from_acoustic_analysis"] == 4
    assert len(data["speaker_rates"]) == 16
    assert len(data["item_rates"]) == 10
    assert len({x["speaker"] for x in data["speaker_rates"]}) == 16
    assert len({x["item"] for x in data["item_rates"]}) == 10
    assert all(0 <= x["reading_r_realization"] <= 1 for x in data["item_rates"])
    assert all(0 <= x["colloquial_r_realization"] <= 1 for x in data["item_rates"])
    assert any(x["colloquial_r_realization"] == 0 for x in data["speaker_rates"])
    assert any(x["colloquial_r_realization"] > 0.9 for x in data["speaker_rates"])
    assert any(x["colloquial_r_realization"] > 0.5 for x in data["item_rates"])
    assert "speaker and lexical-item variation" in data["study_scope"]["generalization_limit"].lower()


def test_kirby_r_loss_evidence_never_promotes_a_surface_rule():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    policy = data["runtime_policy"]
    assert policy["automatic_r_deletion"] is False
    assert policy["automatic_aspiration_or_phonation_insertion"] is False
    assert policy["automatic_f0_or_vowel_quality_change"] is False
    assert policy["project_ipa_gold"] is False
    assert policy["ukrainian_mapping"] is False
    assert data["status"] == "SOURCE_SCOPED_EVIDENCE_NOT_RUNTIME_RULE"
    assert all("speaker" not in row for row in data["item_rates"])
