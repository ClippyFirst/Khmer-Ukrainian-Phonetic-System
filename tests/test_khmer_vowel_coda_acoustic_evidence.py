import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "khmer" / "vowel-coda-acoustic-evidence.json"
SCHEMA = ROOT / "schemas" / "khmer-vowel-coda-acoustic-evidence.schema.json"
SOURCES = ROOT / "data" / "khmer" / "sources.json"
R_LOSS = ROOT / "data" / "khmer" / "r-loss-evidence.json"


def load_evidence():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validate(data, schema, format_checker=FormatChecker())
    return data


def test_chem2020_acoustic_scope_is_exact_and_source_linked():
    data = load_evidence()
    source_ids = {row["id"] for row in json.loads(SOURCES.read_text(encoding="utf-8"))}
    assert data["source"]["source_id"] == "chem2020"
    assert "chem2020" in source_ids
    assert data["design"]["initial_screening_speakers"] == 21
    assert data["design"]["acoustic_speakers"] == 4
    assert data["design"]["lexical_items"] == 61
    assert data["design"]["planned_target_productions"] == 732
    assert data["design"]["actual_analyzed_token_count_reported"] is False
    assert set(data["measurements"]["measures"]) == {"F1", "F2", "vowel duration"}


def test_chem2020_does_not_claim_item_level_or_coda_specific_measurements():
    data = load_evidence()
    assert data["coda_effect"]["general_effect_reported"] is True
    assert set(data["coda_effect"]["specific_coda_contexts"]) == {"/h/", "/k/", "/ʔ/"}
    assert data["coda_effect"]["per_coda_effect_estimates_published"] is False
    assert data["coda_effect"]["word_to_vowel_coda_mapping_published"] is False
    assert data["coda_effect"]["speaker_item_formant_rows_published"] is False
    assert data["coda_effect"]["speaker_item_duration_rows_published"] is False
    assert data["data_quality"]["substitution_for_missing_data_reported"] is True
    assert data["runtime_policy"]["coda_specific_vowel_rule"] is False
    assert data["runtime_policy"]["project_ipa_gold"] is False


def test_kirby2014_appendix_wordlist_is_preserved_as_uninterpreted_source_notation():
    data = load_evidence()
    sources = {row["id"] for row in json.loads(SOURCES.read_text(encoding="utf-8"))}
    wordlist = data["related_kirby2014_wordlist"]
    assert wordlist["source_id"] == "kirby2014"
    assert wordlist["source_id"] in sources
    assert wordlist["item_count"] == 41
    assert [row["item_id"] for row in wordlist["items"]] == list(range(1, 42))
    assert wordlist["phonological_parse_status"] == "UNINTERPRETED_SOURCE_ROMANIZATION"
    assert all(row["phonological_parse_status"] == "UNINTERPRETED" for row in wordlist["items"])
    assert wordlist["coda_labels_assigned"] is False
    assert wordlist["acoustic_measurements_linked_to_items"] is False


def test_kirby2014_planned_and_actual_token_counts_are_distinguished():
    design = load_evidence()["related_kirby2014_wordlist"]["design"]
    assert design["read_items"] == 41
    assert design["read_repetitions_per_item"] == 3
    assert design["colloquial_target_count"] == 15
    assert design["colloquial_repetitions_per_item"] == 3
    assert design["planned_items_per_speaker"] == 168
    assert design["planned_total_across_recruited_speakers"] == 3360
    assert design["actual_recorded_token_count_reported"] is True
    assert design["actual_tokens_segmented"] == 2664
    assert design["obstruent_onset_subset_tokens"] == 2099


def test_kirby2014_table2_item_glosses_are_present_in_appendix_a_wordlist():
    data = load_evidence()
    wordlist_glosses = {
        " ".join(row["source_gloss"].casefold().replace(";", ",").replace(",", " ").split())
        for row in data["related_kirby2014_wordlist"]["items"]
    }
    r_loss = json.loads(R_LOSS.read_text(encoding="utf-8"))
    table2_glosses = {
        " ".join(row["gloss"].casefold().replace(";", ",").replace(",", " ").split())
        for row in r_loss["item_rates"]
    }
    assert len(r_loss["item_rates"]) == 10
    assert table2_glosses <= wordlist_glosses


def test_kirby2014_segmented_token_counts_preserve_analysis_scope():
    design = load_evidence()["related_kirby2014_wordlist"]["design"]
    assert design["actual_tokens_segmented"] == 2664
    assert design["obstruent_onset_subset_tokens"] == 2099
    assert "subset excludes /r/- and /sr/-initial pairs" in design["actual_recording_note"]
    assert "Exact participant IDs and archive-folder mapping remain unverified" in design["actual_recording_note"]


def test_kirby2014_2664_tokens_match_16_speaker_planned_design_with_24_missed_trials():
    design = load_evidence()["related_kirby2014_wordlist"]["design"]
    assert design["planned_total_for_analyzed_sample"] == 16 * 168
    assert design["planned_total_for_analyzed_sample"] == 2688
    assert design["actual_tokens_segmented"] == 2664
    assert design["missing_trials_vs_reported_total"] == 24
    assert "after stating that four consistent /r/-retaining participants were excluded" in design["actual_recording_note"]


def test_kirby2014_supplement_manifest_and_license_are_verified_without_claiming_payload_inspection():
    supplement = load_evidence()["related_kirby2014_wordlist"]["supplementary_data"]
    assert supplement["doi"] == "10.7488/ds/319"
    assert supplement["handle"] == "https://hdl.handle.net/10283/878"
    assert supplement["rights"] == "Creative Commons Attribution 4.0 International"
    assert supplement["license_status"] == "VERIFIED_FROM_LINKED_END_USER_LICENSE_AND_ITEM_METADATA"
    assert supplement["full_manifest_file_count"] == 10
    assert {row["name"] for row in supplement["production_files"]} == {"dur.csv", "f11.csv", "produc.R"}
    assert supplement["binary_acquisition_status"] == "NOT_ACQUIRED"
    assert supplement["file_schema_inspection_status"] == "NOT_INSPECTED"


def test_ddd_cultural_khmer_corpus_is_registered_as_candidate_not_phonetic_gold():
    sources = json.loads((ROOT / "data" / "khmer" / "sources.json").read_text(encoding="utf-8"))
    row = next(x for x in sources if x["id"] == "ddd-khmer-cultural-asr-dataset-2024")
    assert row["related_paper_url"] == "https://arxiv.org/abs/2406.10118"
    assert "not to this dataset" in row["provenance"]
    assert "doi" not in row
    assert row["license"].endswith("CC BY-SA 4.0)")
    assert "12 Cambodia-based native speakers" in row["scope"]
    assert "speaker_id" in row["scope"] and "sentence_id" in row["scope"]
    assert row["files_downloaded"] is False
    assert row["phonetic_annotation_status"] == "NONE_REPORTED"
    assert row["coda_coverage_status"] == "NOT_ESTABLISHED"
    assert "not a balanced vowel × coda elicitation set" in row["limitations"]


def test_iany_voice_is_registered_as_multi_speaker_candidate_not_phonetic_gold():
    sources = json.loads((ROOT / "data" / "khmer" / "sources.json").read_text(encoding="utf-8"))
    row = next(x for x in sources if x["id"] == "iany-khmer-voice-2026")
    assert row["license"].endswith("CC BY-SA 4.0)")
    assert "5,629 clips" in row["scope"] and "79 reported anonymous per-device IDs" in row["scope"]
    assert "human speaker one-to-one mapping unverified" in row["scope"]
    assert all(x in row["scope"] for x in ("speaker", "sentence_id", "gender", "age_band", "region", "duration_ms"))
    assert row["files_downloaded"] is False
    assert row["phonetic_annotation_status"] == "NONE_REPORTED"
    assert row["coda_coverage_status"] == "NOT_ESTABLISHED"
    assert row["style_coverage_status"] == "NO_CONTROLLED_STYLE_CONTRAST_REPORTED"
    assert "do not use names for speaker identification" in row["provenance"]


def test_chem2020_category_duration_aggregates_remain_non_coda_specific():
    data = load_evidence()
    duration = data["coda_effect"]["aggregate_duration_summary_ms"]
    assert duration == {
        "short_monophthong": 76,
        "long_monophthong": 204,
        "long_diphthong": 215,
        "short_diphthong": 130,
    }
    assert duration["long_monophthong"] - duration["short_monophthong"] == 128
    assert duration["long_diphthong"] - duration["short_diphthong"] == 85
    assert data["coda_effect"]["per_coda_effect_estimates_published"] is False
    assert data["measurements"]["per_token_measurements_published"] is False
