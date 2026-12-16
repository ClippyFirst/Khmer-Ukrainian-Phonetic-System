import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "coda-palatalization-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-coda-palatalization-evidence.schema.json"
SOURCES = ROOT / "data" / "khmer" / "sources.json"


def load_register():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    return data


def test_mam2024_coda_palatalization_register_preserves_study_scope_and_source():
    data = load_register()
    source_ids = {item["id"] for item in json.loads(SOURCES.read_text(encoding="utf-8"))}

    assert data["schema"] == "khmer-coda-palatalization-evidence/v1"
    assert data["source"]["source_id"] == "mam2024-coda-palatalization"
    assert data["source"]["source_id"] in source_ids
    assert "38th Pacific Asia Conference on Language, Information and Computation" in data["source"]["citation"]
    assert data["study_scope"]["participants"] == 5
    assert data["study_scope"]["phnom_penh_variety_speakers"] == 5
    assert data["study_scope"]["phnom_penh_locality_counts"] == {"Phnom Penh": 2, "Takhmao": 3}
    assert data["study_scope"]["true_velar_palatal_baseline_unique_words"] == 16
    assert data["study_scope"]["palatalized_velar_unique_words"] == 10
    assert data["study_scope"]["repetitions_per_palatalized_word"] == 10
    assert data["study_scope"]["recording_sample_rate_hz"] == 44100


def test_mam2024_speaker_results_preserve_categorical_and_gradient_variation():
    data = load_register()
    rows = data["speaker_results"]

    assert len(rows) == 5
    assert [row["speaker"] for row in rows] == ["SP1", "SP2", "SP3", "SP4", "SP5"]
    assert [row["palatal_classified_percent"] for row in rows] == [53, 53, 93, 98, 67]
    assert [row["velar_classified_percent"] for row in rows] == [47, 47, 7, 2, 33]
    assert all(row["palatal_classified_percent"] + row["velar_classified_percent"] == 100 for row in rows)
    assert [row["pattern"] for row in rows] == ["gradient", "gradient", "categorical", "categorical", "gradient"]


def test_mam2024_keeps_source_notation_and_model_classification_out_of_ipa_gold():
    data = load_register()
    assert data["table_1_examples"] == [
        {"column": "palatal", "source_form": "bañ", "gloss": "to shoot"},
        {"column": "velar", "source_form": "baN", "gloss": "to cover"},
        {"column": "palatalized_velar", "source_form": "wE:N", "gloss": "to be long"},
    ]
    assert data["transcription_policy"]["source_notation_is_preserved"] is True
    assert data["transcription_policy"]["project_ipa_gold"] is False
    assert data["transcription_policy"]["ukrainian_adaptation"] is False
    assert data["runtime_policy"]["automatic_coda_palatalization"] is False
    assert data["runtime_policy"]["automatic_ipa_or_ukrainian_output"] is False
    assert data["license"]["status"] == "NOT_STATED"
    assert "model classification" in data["model_evaluation"]["prediction_interpretation"].lower()


def test_chem2026_dissertation_fulltext_pointer_does_not_imply_reuse_license():
    sources = {item["id"]: item for item in json.loads(SOURCES.read_text(encoding="utf-8"))}
    chem = sources["chem-vatho-2026-central-khmer-reduction"]

    assert chem["full_text_url"] == "http://kups.ub.uni-koeln.de/81756/1/Vatho_Chem_Phonetic_reduction_in_Central_Khmer_Dissertation_KUPS.pdf"
    assert chem["full_text_size_mb"] == 46
    assert chem["full_text_review_status"] == "AVAILABLE_PDF_ITEM_LEVEL_EXTRACTION_INCOMPLETE"
    assert chem["rights_status"] == "OPEN_ACCESS_LABEL_LICENSE_UNVERIFIED"
    assert "no item-level IPA values are inferred" in chem["limitations"].lower()
