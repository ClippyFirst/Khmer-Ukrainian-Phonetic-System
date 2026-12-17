import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "chem-vatho-2026-repo-inventory.json"
SCHEMA = ROOT / "schemas" / "khmer-chem-vatho-2026-repo-inventory.schema.json"
SOURCES = ROOT / "data" / "khmer" / "sources.json"


def test_readme_claims_are_not_confused_with_available_corpus_assets():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    source_ids = {row["id"] for row in json.loads(SOURCES.read_text(encoding="utf-8"))}

    assert data["source"]["source_id"] in source_ids
    assert data["readme_claims"]["total_duration_hours"] == 137.01
    assert data["readme_claims"]["dictionary_entries"] == 29204
    inventory = data["actual_repository_inventory"]
    assert inventory["sample_dictionary_entries"] == 6
    assert inventory["full_dictionary_present"] is False
    assert inventory["full_corpus_audio_present"] is False
    assert inventory["pretrained_model_archive_present"] is False


def test_repository_inventory_does_not_claim_vowel_coda_or_rhotic_measurements():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    acoustic = data["acoustic_evidence"]
    assert acoustic["token_level_f1_f2_duration_present"] is False
    assert acoustic["vowel_series_by_coda_matrix_present"] is False
    assert acoustic["speaker_item_style_rhotic_rates_present"] is False
    assert data["source"]["full_dictionary_license_independently_verified"] is False
    assert data["source"]["corpus_recording_rights"] == "NOT_STATED"
    assert all(value is False for value in data["runtime_policy"].values())
