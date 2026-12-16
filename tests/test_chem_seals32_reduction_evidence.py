import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "chem-seals32-reduction-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-chem-reduction-abstract-evidence.schema.json"
SOURCES = ROOT / "data" / "khmer" / "sources.json"


def load_register():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    return data


def test_chem_seals32_abstract_preserves_sample_and_style_scope():
    data = load_register()
    sources = {item["id"]: item for item in json.loads(SOURCES.read_text(encoding="utf-8"))}

    assert data["source"]["source_id"] == "chem-vatho-seals32-reduction-2023"
    assert data["source"]["source_id"] in sources
    assert "printed p. 81 (PDF page 82)" in data["source"]["citation"]
    assert "PDF page 82 (printed p. 81)" in data["source"]["locators"]["participants_and_style"]
    assert sources[data["source"]["source_id"]]["status"] == "PRELIMINARY_CONFERENCE_ABSTRACT"
    assert sources[data["source"]["source_id"]]["license_status"] == "NOT_STATED_IN_INSPECTED_ABSTRACT"
    assert data["study_scope"]["laboratory_informants"] == 20
    assert data["study_scope"]["casual_speech_influencers"] == 2
    # The abstract reports a word total, not token-level annotations.
    assert data["study_scope"]["words_reported"] == 3995
    assert "word_tokens_compared" not in data["study_scope"]
    assert "laboratory" in data["study_scope"]["comparison_design"]
    assert "casual" in data["study_scope"]["comparison_design"]


def test_chem_seals32_abstract_does_not_invent_item_or_speaker_rates():
    data = load_register()
    text = " ".join(data["findings"] + [data["interpretation_limit"]]).lower()

    assert any("trills" in item.lower() for item in data["study_scope"]["target_domains"])
    assert "no per-speaker" in text
    assert "no numeric /r/ realization rate" in text
    assert data["transcription_policy"]["project_ipa_gold"] is False
    assert data["transcription_policy"]["ukrainian_adaptation"] is False
    assert data["runtime_policy"]["automatic_r_deletion"] is False
    assert data["runtime_policy"]["automatic_syllable_deletion"] is False
    assert data["runtime_policy"]["automatic_ipa_or_ukrainian_output"] is False
