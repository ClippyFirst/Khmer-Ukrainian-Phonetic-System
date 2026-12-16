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


def test_kirby_table_four_preserves_speaker_specific_r_realization_types_and_source_discrepancy():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rows = data["speaker_realization_counts"]
    assert len(rows) == 16
    assert {row["speaker"] for row in rows} == {row["speaker"] for row in data["speaker_rates"]}
    totals = {
        key: sum(row[key] for row in rows)
        for key in ("voiced_r", "voiceless_r", "approximant", "voiced_fricative", "voiceless_fricative")
    }
    assert totals == {
        "voiced_r": 350,
        "voiceless_r": 53,
        "approximant": 59,
        "voiced_fricative": 57,
        "voiceless_fricative": 8,
    }
    summary = data["realization_summary"]
    assert summary["voiced_fricatives"] == 57
    assert summary["speaker_table_voiceless_fricatives"] == 8
    assert summary["narrative_voiceless_fricatives"] == 7
    assert "Table 4" in summary["voiceless_fricative_discrepancy_note"]
    assert "p.27" in summary["voiceless_fricative_discrepancy_note"]
