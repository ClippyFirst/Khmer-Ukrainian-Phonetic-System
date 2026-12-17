import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "r-loss-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-r-loss-evidence.schema.json"


def load_register():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    return data


def test_kirby_r_loss_register_conforms_to_schema_and_preserves_item_speaker_variation():
    data = load_register()
    assert data["schema"] == "khmer-r-loss-evidence/v1"
    assert data["source"]["source_id"] == "kirby2014"
    assert data["study_scope"]["participants_recruited"] == 20
    assert data["study_scope"]["participants_excluded_from_acoustic_analysis"] == 4
    assert data["study_scope"]["participants_in_item_and_speaker_rate_tables"] == 16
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
    data = load_register()
    policy = data["runtime_policy"]
    assert policy["automatic_r_deletion"] is False
    assert policy["automatic_aspiration_or_phonation_insertion"] is False
    assert policy["automatic_f0_or_vowel_quality_change"] is False
    assert policy["project_ipa_gold"] is False
    assert policy["ukrainian_mapping"] is False
    assert data["status"] == "SOURCE_SCOPED_EVIDENCE_NOT_RUNTIME_RULE"
    assert all("speaker" not in row for row in data["item_rates"])


def test_kirby_table_four_preserves_speaker_specific_r_realization_types_and_source_discrepancy():
    data = load_register()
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


def test_kirby_supplementary_dataset_is_license_verified_but_joint_rates_remain_unextracted():
    data = load_register()
    supplement = data["supplementary_dataset"]
    assert supplement["doi"] == "10.7488/ds/319"
    assert supplement["license"] == "CC BY 4.0"
    assert len(supplement["file_inventory"]) == 10
    assert {"dur.csv", "f11.csv", "produc.R"} <= set(supplement["production_file_candidates"])
    assert supplement["files_downloaded"] is False
    assert supplement["internal_csv_schema_inspected"] is False
    assert supplement["joint_rates_status"] == "NOT_EXTRACTED"
    marginals = {row["table"]: row for row in supplement["published_marginals"]}
    assert marginals["Table 2"]["grain"] == "item × style"
    assert marginals["Table 3"]["grain"] == "speaker × style"
    assert "speaker × item × style" in supplement["acceptance_criteria"]


def test_kirby_audio_archive_is_licensed_but_not_yet_inspected():
    data = load_register()
    audio = data["related_audio_dataset"]
    assert audio["doi"] == "10.7488/ds/321"
    assert audio["license"] == "CC BY 4.0"
    assert audio["speakers_reported"] == 16
    assert audio["sample_rate_hz"] == 44100
    assert audio["bit_depth"] == 24
    assert audio["paper_design"]["read_items"] == 41
    assert audio["paper_design"]["colloquial_items"] == 15
    assert audio["files_downloaded"] is False
    assert audio["folder_mapping_to_analyzed_sample"] == "UNVERIFIED"
    assert "speaker × item × style" in audio["acceptance_criteria"]


def test_kirby_paper_token_counts_and_segmentation_scope_are_recorded():
    audio = load_register()["related_audio_dataset"]
    design = audio["paper_design"]
    assert design["recorded_tokens_segmented"] == 2664
    assert design["obstruent_onset_subset_tokens"] == 2099
    assert design["nuclear_vowel_measurement_timepoints"] == 11
    assert {"onset", "excrescent vocalism", "rime nucleus", "coda"} <= set(design["segment_labels_reported"])
    assert "four consistent /r/-retaining participants" in design["token_count_scope_note"]


def test_kirby_analyzed_sample_count_matches_archive_speaker_count_as_a_planned_total_only():
    design = load_register()["related_audio_dataset"]["paper_design"]
    assert design["analyzed_speakers"] == 16
    assert design["planned_total_for_analyzed_sample"] == 16 * 168
    assert design["recorded_tokens_segmented"] == 2664
    assert design["missing_trials_vs_reported_total"] == 24
    assert "archive-folder mapping is not verified" in load_register()["related_audio_dataset"]["acceptance_criteria"]


def test_kirby_cluster_transition_supplement_is_registered_as_separate_non_r_loss_evidence():
    sources = json.loads((ROOT / "data" / "khmer" / "sources.json").read_text(encoding="utf-8"))
    row = next(x for x in sources if x["id"] == "kirby2015-cluster-transitions-supplementary")
    assert row["doi"] == "10.7488/ds/320"
    assert row["related_audio_source_id"] == "kirby2018-cluster-audio"
    assert row["license"].endswith("CC BY 4.0)")
    assert {x["format"] for x in row["file_inventory"]} == {"CSV", "TXT"}
    assert row["audio_archive"]["speakers"] == 10
    assert row["audio_archive"]["lexical_items_in_archive"] == 79
    assert row["audio_archive"]["speech_rates"] == ["slow", "fast"]
    assert "not a direct categorical /r/-retention" in row["acoustic_scope"]
    assert row["files_downloaded"] is False
    assert row["internal_csv_schema_inspected"] is False
