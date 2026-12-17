import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "kirby2018-onset-f0-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-kirby2018-onset-f0-evidence.schema.json"
SOURCES = ROOT / "data" / "khmer" / "sources.json"


def load_evidence():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    return data


def test_kirby2018_onset_f0_evidence_is_source_linked_and_bounded():
    data = load_evidence()
    source_ids = {row["id"] for row in json.loads(SOURCES.read_text(encoding="utf-8"))}
    assert data["source"]["source_id"] in source_ids
    assert data["supplementary_data"]["source_id"] in source_ids
    assert data["study_scope"]["participants"] == 14
    assert data["study_scope"]["female_speakers"] == 5
    assert len(data["study_scope"]["target_syllables"]) == 10
    assert data["study_scope"]["target_utterances_per_speaker"] == 60
    assert data["study_scope"]["conditions"] == ["isolation", "controlled alternative-question carrier phrase"]


def test_kirby2018_vot_and_f0_values_preserve_source_scope():
    data = load_evidence()
    vot = data["measurements"]["vot_means_ms"]
    assert vot["/d/"] == {"isolation": -69, "carrier": -79}
    assert vot["/t/"] == {"isolation": 12, "carrier": 11}
    assert vot["/tʰ/"] == {"isolation": 87, "carrier": 88}
    assert "1–2 semitones" in " ".join(data["measurements"]["f0_reported_effects"])
    assert "no general attenuation" in data["measurements"]["carrier_vs_isolation"]
    assert data["runtime_policy"] == {
        "automatic_pitch_tone_assignment": False,
        "project_ipa_gold": False,
        "ukrainian_mapping": False,
        "runtime_rule": False,
    }
    assert data["license"]["status"] == "NOT_STATED_IN_PAPER"
    supplementary = data["supplementary_data"]
    assert supplementary["access_status"] == "METADATA_DISCOVERED_ARCHIVE_NOT_ACQUIRED"
    assert [file["name"] for file in supplementary["files"]] == ["cf0_jphon_data.zip", "cf0_jphon_supplement.pdf"]
    assert supplementary["license_status"] == "NOT_STATED_IN_SEARCH_METADATA"
    assert "not redistributed" in supplementary["reuse_policy"].lower()
