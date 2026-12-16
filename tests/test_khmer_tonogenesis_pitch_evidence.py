import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "tonogenesis-pitch-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-tonogenesis-pitch-evidence.schema.json"
SOURCES = ROOT / "data" / "khmer" / "sources.json"


def load_register():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    return data


def test_mam2025_pitch_evidence_preserves_phnom_penh_and_standard_profiles():
    data = load_register()
    source_ids = {item["id"] for item in json.loads(SOURCES.read_text(encoding="utf-8"))}

    assert data["source"]["source_id"] == "mam2025-ppk-tonogenesis"
    assert data["source"]["source_id"] in source_ids
    assert data["study_scope"]["participants"] == 5
    assert data["study_scope"]["sex_counts"] == {"male": 2, "female": 3}
    assert data["study_scope"]["age_range_years"] == "20–25"
    assert data["study_scope"]["target_words"] == 50
    assert data["study_scope"]["repetitions_per_word_per_variety"] == 3
    assert data["study_scope"]["varieties"] == ["PPK", "SK"]
    assert data["study_scope"]["onset_types"] == ["r>h", "voiced", "voiceless", "nasal"]


def test_mam2025_pitch_effects_keep_syllable_and_variety_interactions():
    data = load_register()
    effects = data["reported_effects"]

    assert effects["fpca_pc1_variance_percent"] == 81
    assert effects["fpca_pc2_additional_variance_percent"] == 14
    assert effects["cluster_vs_disyllable_pc1_mean_difference"] == 5.75
    assert effects["ppk_voiceless_vs_voiced_disyllable_pc1_mean_difference"] == 9.51
    assert effects["sk_voiceless_vs_voiced_disyllable_pc1_mean_difference"] == 3.83
    assert effects["ppk_voiceless_vs_nasal_pc1_mean_difference"] == 5.15
    assert effects["ppk_voiced_vs_nasal_is_significant"] is False
    assert effects["r_to_h_cluster_vs_disyllable_is_significant"] is False
    assert "possible" in data["interpretation"].lower()


def test_mam2025_wordlist_examples_remain_source_notation_not_project_ipa():
    data = load_register()
    examples = data["wordlist_examples"]

    assert len(examples) == 8
    assert any(x["sk_form"] == "[krɔːn]" and x["ppk_form"] == "[kʰoːŋ]" for x in examples)
    assert any(x["sk_form"] == "[prɔ.kaː]" and x["ppk_form"] == "[pʔkaː]" for x in examples)
    assert all("ipa" not in x and "ukrainian_adaptation" not in x for x in examples)
    assert data["runtime_policy"]["automatic_pitch_tone_assignment"] is False
    assert data["runtime_policy"]["project_ipa_gold"] is False
    assert data["runtime_policy"]["ukrainian_mapping"] is False
    assert data["license"]["status"] == "NOT_STATED_IN_PAPER"
    assert data["license"]["audio_redistribution"] == "NOT_REDISTRIBUTED"
