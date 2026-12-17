import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_vowel_data_is_valid_and_nonempty():
    data = json.loads((ROOT / "data/khmer/vowels.json").read_text(encoding="utf-8"))
    assert data["inherent_vowels"]
    assert data["plain_vowels"]
    assert data["complex_vowels"]

def test_consonant_phonetic_claims_have_non_unicode_provenance():
    consonants = json.loads((ROOT / "data/khmer/consonants.json").read_text(encoding="utf-8"))
    for row in consonants:
        assert any(source != "unicode17-ch16" for source in row["evidence"]), row["char"]

def test_corpus_cases_are_provenance_bearing():
    cases = json.loads((ROOT / "data/tests/khmer_cases.json").read_text(encoding="utf-8"))
    assert len(cases) >= 8
    for case in cases:
        assert "id" in case
        assert "status" in case or "evidence" in case


def test_register_shifter_eligibility_is_explicit():
    data = json.loads((ROOT / "data/khmer/registers.json").read_text(encoding="utf-8"))
    eligibility = data["shifter_eligibility"]
    assert set(eligibility["muusikatoan"]) >= {"ង","ញ","ន","ម","យ","រ","ល","វ"}
    assert set(eligibility["triisap"]) >= {"ប","ស","ហ","អ"}


def test_shifter_eligibility_references_known_consonants():
    consonants = json.loads((ROOT / "data/khmer/consonants.json").read_text(encoding="utf-8"))
    known = {row["char"] for row in consonants}
    data = json.loads((ROOT / "data/khmer/registers.json").read_text(encoding="utf-8"))
    for shifter, chars in data["shifter_eligibility"].items():
        unknown = set(chars) - known
        assert not unknown, f"{shifter} references consonants absent from canonical inventory: {sorted(unknown)}"

def test_vowel_context_registry_is_provenance_bearing_and_conservative():
    registry = json.loads((ROOT / "data/khmer/vowel-context-register.json").read_text(encoding="utf-8"))
    assert registry["schema_version"]
    assert registry["cases"]
    sources = registry["sources"]
    required = {
        "id", "orthography", "grapheme_structure", "base_consonant_class",
        "register_condition", "phonological_interpretation", "ipa",
        "ipa_source", "ukrainian_adaptation", "ukrainian_status",
        "evidence_level", "status", "limitations",
    }
    ids = set()
    for row in registry["cases"]:
        assert required <= set(row), row.get("id")
        assert row["id"] not in ids
        ids.add(row["id"])
        assert row["ipa_source"] in sources, row["id"]
        assert row["limitations"], row["id"]
        if row["status"] in {"SOURCE_ATTESTED_NOT_GOLD", "CONFLICTING_SOURCE_ANALYSES"}:
            assert row["ukrainian_adaptation"] is None, row["id"]
            assert row["ukrainian_status"] == "NOT_ESTABLISHED", row["id"]
    conflict = next(row for row in registry["cases"] if row["id"] == "KHV-008")
    assert conflict["status"] == "CONFLICTING_SOURCE_ANALYSES"
    assert conflict["ipa"] is None
    assert len(conflict["alternatives"]) >= 2
    nikahit = next(row for row in registry["cases"] if row["id"] == "KHV-007")
    assert "NIKAHIT" in nikahit["grapheme_structure"]["coda"]
    assert nikahit["status"] == "CONFLICTING_SOURCE_ANALYSES"
    assert nikahit["ipa"] is None
    assert {item["source"] for item in nikahit["alternatives"]} == {"unicode17-ch16", "r12a-orthography"}
    assert {item["transcription"] for item in nikahit["alternatives"]} == {"/dɔm/", "/ɗɑm/"}

def test_lexical_examples_do_not_claim_gold_status_without_adjudication():
    corpus = json.loads((ROOT / "data/tests/verified-lexical-corpus.json").read_text(encoding="utf-8"))
    assert corpus
    for word, entry in corpus.items():
        assert entry["ipa_status"] != "WELL_SUPPORTED", word
        if word == "ភាសាខ្មែរ":
            assert entry["ipa_status"] == "PROPOSED_COMPOSITIONAL_NOT_SOURCE_ATTESTED"
            assert entry["evidence_status"] == "COMPOSITIONAL_HYPOTHESIS_NOT_SOURCE_ATTESTED"
            assert "not source-attested" in entry["evidence_note"].lower()
        else:
            assert entry["ipa_status"] == "SOURCE_ATTESTED_NOT_INDEPENDENTLY_ADJUDICATED", word
            assert entry["evidence_status"] == entry["ipa_status"], word
        assert entry["evidence_note"], word
        assert entry["sources"], word



def test_rule_registry_has_unique_ids_and_source_locators():
    rules = json.loads((ROOT / "data/khmer/rules.json").read_text(encoding="utf-8"))
    sources = json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    source_ids = {source["id"] for source in sources}
    rule_ids = set()
    assert rules
    for rule in rules:
        assert rule["rule_id"] not in rule_ids, rule["rule_id"]
        rule_ids.add(rule["rule_id"])
        assert rule["source"] in source_ids, rule["rule_id"]
        assert rule.get("source_locator", "").strip(), rule["rule_id"]
        assert "pending" not in rule["source_locator"].lower(), rule["rule_id"]


def test_external_pronunciation_sources_preserve_format_and_rights_boundaries():
    sources = {
        row["id"]: row
        for row in json.loads((ROOT / "data" / "khmer" / "sources.json").read_text(encoding="utf-8"))
    }

    ipa_dict = sources["open-dict-ipa-km-2026"]
    assert "3,286-line" in ipa_dict["scope"]
    assert "CC BY-NC-SA 4.0" in ipa_dict["license"]
    assert ipa_dict["status"] == "EXTERNAL_COMPARATOR_NONCOMMERCIAL_ONLY"
    assert "not project gold" in ipa_dict["limitations"].lower()

    khmer_g2p = sources["phonsobon-khmer-g2p-2026"]
    assert "38,629" in khmer_g2p["scope"]
    assert "not IPA" in khmer_g2p["scope"]
    assert khmer_g2p["status"] == "SOURCE_LOCATED_RIGHTS_UNRESOLVED_NOT_IPA"

    combined = sources["phonsobon-khmer-pronunciation-2026"]
    assert "39,110" in combined["scope"]
    assert "native-speaker confirmation" in combined["limitations"]
    assert combined["status"] == "RESEARCH_ONLY_RIGHTS_UNRESOLVED_NOT_IPA"

    acoustic = sources["chemvatho-khmer-acoustic-model-2026"]
    assert "29,204" in acoustic["scope"]
    assert "six-line" in acoustic["scope"]
    assert "CC BY-SA 4.0" in acoustic["scope"]
    assert "CC BY 4.0" in acoustic["scope"]
    assert acoustic["status"] == "BLOCKED_SOURCE_INCOMPLETE_RIGHTS_CONFLICT"


def test_directly_source_attested_phrase_is_distinct_from_compositional_phrase():
    sources = {row["id"]: row for row in json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))}
    source = sources["wiktionary:za-khmae"]
    assert source["status"] == "SECONDARY_LEXICAL_REFERENCE"
    assert "/ciə ˈkʰmae/" in source["scope"]
    assert "oldid=68806374" in source["url"]

    fixtures = json.loads((ROOT / "data/tests/web-fixtures.json").read_text(encoding="utf-8"))
    direct = fixtures["ជាខ្មែរ"]
    assert direct["ipa"] == "/ciə ˈkʰmae/"
    assert direct["source_locator"]
    assert "oldid=68806374" in direct["source_locator"]
    assert direct["orthographic_phonemic_transcription"] == "jāk̥ʰmaer"
    assert direct["wt_romanisation"] == "ciə khmae"
    assert "wiktionary:za-khmae" in direct["evidence"]

    corpus = json.loads((ROOT / "data/tests/verified-lexical-corpus.json").read_text(encoding="utf-8"))
    assert corpus["ជាខ្មែរ"]["ipa_status"] == "SOURCE_ATTESTED_NOT_INDEPENDENTLY_ADJUDICATED"
    assert "oldid=68806374" in corpus["ជាខ្មែរ"]["sources"][0]
    assert corpus["ភាសាខ្មែរ"]["ipa_status"] == "PROPOSED_COMPOSITIONAL_NOT_SOURCE_ATTESTED"
    cluster_source = sources["wiktionary:lngiac"]
    assert "oldid=68625783" in cluster_source["url"]
    assert "/lŋiəc/" in cluster_source["scope"]
    assert corpus["ល្ងាច"]["ipa"] == "/lŋiəc/"
    assert fixtures["ល្ងាច"]["orthographic_phonemic_transcription"] == "l̥ṅāc"
    assert fixtures["ល្ងាច"]["wt_romanisation"] == "lngiəc"
    assert corpus["ល្ងាច"]["orthographic_phonemic_transcription"] == "l̥ṅāc"
    assert corpus["ល្ងាច"]["wt_romanisation"] == "lngiəc"

def test_additional_wiktionary_lexical_fixtures_have_permanent_locators_and_distinct_notations():
    sources = {row["id"]: row for row in json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))}
    fixtures = json.loads((ROOT / "data/tests/web-fixtures.json").read_text(encoding="utf-8"))
    corpus = json.loads((ROOT / "data/tests/verified-lexical-corpus.json").read_text(encoding="utf-8"))
    cases = {
        "អក្សរខ្មែរ": ("wiktionary:aksar-khmae", "/ʔak.ˈsɑː kʰmae/", "87132823", "ʼk̥srk̥ʰmaer", "ʼaksɑɑ khmae"),
        "នគរខ្មែរ": ("wiktionary:nokor-khmae", "/nɔ.ˈkɔː kʰmae/", "84887163", "ngrk̥ʰmaer", "nɔkɔɔ khmae"),
        "អក្សរមូល": ("wiktionary:aksar-mul", "/ʔak.ˈsɑː muːl/", "63698235", "ʼk̥srmūl", "ʼaksɑɑ muul"),
    }
    for word, (source_id, ipa, oldid, orthographic, romanisation) in cases.items():
        source = sources[source_id]
        assert source["status"] == "SECONDARY_LEXICAL_REFERENCE"
        assert oldid in source["url"]
        assert ipa in source["scope"]
        assert fixtures[word]["ipa"] == ipa
        assert oldid in fixtures[word]["source_locator"]
        assert fixtures[word]["orthographic_phonemic_transcription"] == orthographic
        assert fixtures[word]["wt_romanisation"] == romanisation
        assert corpus[word]["ipa"] == ipa
        assert corpus[word]["ipa_status"] == "SOURCE_ATTESTED_NOT_INDEPENDENTLY_ADJUDICATED"
        assert oldid in corpus[word]["sources"][0]


def test_national_assembly_components_are_source_registered_and_not_gold():
    sources = {
        row["id"]: row
        for row in json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    }
    fixtures = json.loads((ROOT / "data/tests/web-fixtures.json").read_text(encoding="utf-8"))
    corpus = json.loads((ROOT / "data/tests/verified-lexical-corpus.json").read_text(encoding="utf-8"))
    expected = {
        "សភាតំណាង": ("wiktionary:spha-tamnang-ras", "/saʔ.pʰiə tɑm.naːŋ/"),
        "ប្រជាជន": ("wiktionary:prochachon", "/prɑː.ciə.cŭən/"),
    }
    for word, (source_id, ipa) in expected.items():
        source = sources[source_id]
        assert source["status"] == "SECONDARY_LEXICAL_REFERENCE"
        assert ipa in source["scope"]
        assert fixtures[word]["ipa"] == ipa
        assert fixtures[word]["status"] == "PROPOSED"
        assert source_id in fixtures[word]["evidence"]
        assert fixtures[word]["source_locator"]
        assert corpus[word]["ipa"] == ipa
        assert corpus[word]["ipa_status"] == "SOURCE_ATTESTED_NOT_INDEPENDENTLY_ADJUDICATED"
        assert corpus[word]["evidence_status"] == corpus[word]["ipa_status"]
        assert corpus[word]["sources"]


def test_mekongphon_browser_model_registry_pins_artifact_runtime_and_evidence_limits():
    sources = json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    model = next(row for row in sources if row["id"] == "byumatrixlab-khmer-ipa-model")
    runtime = model["browser_runtime"]
    assert model["status"] == "OPTIONAL_EXTERNAL_MODEL_CANDIDATE_BROWSER_LOCAL_PORTED"
    assert model["license"].startswith("Apache-2.0")
    assert runtime["model_revision"] == "20e069d384b240da76320e1569958568c12a54bc"
    assert runtime["model_artifact_license"] == "Apache-2.0"
    assert runtime["runtime"] == "onnxruntime-web@1.23.2"
    assert runtime["runtime_license"] == "MIT"
    assert runtime["runtime_tarball_integrity"].startswith("sha512-")
    assert runtime["model_weight_bytes"] == 35001440
    assert runtime["user_text_sent_to_server"] is False
    assert runtime["model_training_corpus_distributed"] is False
    assert runtime["profile_match"] == "UNVERIFIED"
    assert runtime["ipa_gold"] is False
    assert runtime["accuracy_claim"] is False
    assert runtime["phrase_probe"]["input"] == "សភាតំណាងប្រជាជនកម្ពុជា"
    assert runtime["phrase_probe"]["fp32_cer_vs_transformers"] == 0.030303030303030304
    assert runtime["phrase_probe"]["int8_cer_vs_fp32"] == 0


def test_coeng_onset_candidate_runtime_rule_is_registered_and_scoped():
    registry = json.loads((ROOT / "data/khmer/coeng-onset-candidates.json").read_text(encoding="utf-8"))
    rules = json.loads((ROOT / "data/khmer/rules.json").read_text(encoding="utf-8"))
    rule = next(row for row in rules if row["rule_id"] == "KHMER-PREVIEW-COENG-ONSET-IPA-V1")
    assert rule["source"] == registry["source_id"] == "r12a-orthography"
    assert rule["status"] == "ANALYSIS_DEPENDENT"
    assert "onset-cluster IPA only" in rule["output"]
    assert "unresolved" in rule["output"]
    assert len(registry["entries"]) == 10


def test_public_speech_corpus_registry_keeps_acquisition_and_phonetic_gold_separate():
    sources = json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    ids = [row["id"] for row in sources]
    assert len(ids) == len(set(ids))
    indexed = {row["id"]: row for row in sources}
    required = {
        "iany-khmer-voice-2026",
        "ddd-khmer-asr-cultural-v3-part2-2026",
        "ddd-khmer-asr-cultural-v3-part3-2026",
        "ddd-khmer-asr-cultural-v3-part5-2026",
        "ddd-khmer-asr-cultural-v3-part6-2026",
        "ddd-khmer-asr-cultural-v3-part7-2026",
        "common-voice-28-khmer-2026",
    }
    assert required <= set(indexed)
    for source_id in required:
        row = indexed[source_id]
        assert row["url"].startswith("https://")
        assert row["status"] == "CANDIDATE_AUDIO_RESOURCE_NOT_PHONETIC_GOLD"
        assert row["files_downloaded"] is False
        assert row["phonetic_annotation_status"] == "NONE_REPORTED"
        assert row["acceptance_criteria"]
        assert row["limitations"]
    iany = indexed["iany-khmer-voice-2026"]
    assert iany["public_bucket_inventory"]["files"] == 5633
    assert iany["public_bucket_inventory"]["metadata_file"] == "metadata.csv"
    assert "RAW_AUDIO_AND_METADATA_BYTES_NOT_ACQUIRED" in iany["access_status"]
    common_voice = indexed["common-voice-28-khmer-2026"]
    assert common_voice["license"] == "CC0-1.0"
    assert "re-hosting" in common_voice["limitations"]


def test_iany_viewer_evidence_supports_only_a_bounded_device_item_read_sample():
    sources = json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    source = next(row for row in sources if row["id"] == "iany-khmer-voice-2026")
    sample = source["public_viewer_sample_observations"]
    assert sample["pages"] == [0, 1, 2, 56]
    assert {"PP", "Phnom Penh", "Phnom penh", "Takeo", None} <= set(sample["observed_region_values"])
    assert {"coverage-03", "greet-03", "daily-05"} <= set(sample["observed_sentence_id_reuse_across_device_ids"])
    assert sample["observed_anonymous_device_ids_minimum"] >= 6
    assert "device × item" in sample["interpretation"]
    assert "controlled colloquial-style contrast" in source["limitations"]
    assert source["phonetic_annotation_status"] == "NONE_REPORTED"
    assert source["files_downloaded"] is False


def test_iany_viewer_r_candidate_preview_is_orthographic_only_and_sharealike_attributed():
    import csv
    path = ROOT / "data/khmer/iany_viewer_r_candidate_preview.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 32
    assert len({row["sentence_id"] for row in rows}) == 13
    sources = json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    iany = next(row for row in sources if row["id"] == "iany-khmer-voice-2026")
    assert "at least two anonymous per-device IDs" in iany["sample_extract_scope"]
    assert "two anonymous speakers each" not in iany["sample_extract_scope"]
    for row in rows:
        assert row["phonetic_annotation_status"] == "UNANNOTATED_ORTHOGRAPHIC_CANDIDATE"
        assert row["audio_file_resolved"] == "false"
        assert int(row["orthographic_ra_char_count"]) == row["sentence"].count("រ")
    for sentence_id in {row["sentence_id"] for row in rows}:
        device_ids = {row["source_speaker_id"] for row in rows if row["sentence_id"] == sentence_id}
        assert len(device_ids) >= 2, sentence_id  # per-device IDs, not verified person identities
    # Keep absent region values distinguishable from strings such as "PP".
    assert any(row["region_raw"] == "" for row in rows)
    assert any(row["region_raw"] == "PP" for row in rows)
    license_note = (ROOT / "data/khmer/README-iany-viewer-sample.md").read_text(encoding="utf-8")
    assert "CC BY-SA 4.0" in license_note
    assert "do not attempt re-identification" in license_note


def test_common_voice_28_khmer_candidate_records_validated_and_unresolved_coverage():
    sources = json.loads((ROOT / "data/khmer/sources.json").read_text(encoding="utf-8"))
    source = next(row for row in sources if row["id"] == "common-voice-28-khmer-2026")
    stats = source["dataset_stats"]
    assert stats["clips"] == 744
    assert stats["speakers_reported"] == 16
    assert stats["validated_clips"] == 192
    assert stats["invalidated_clips"] == 33
    assert stats["other_unresolved_clips"] == 519
    assert stats["validated_hours"] == 0.25
    assert stats["validated_sentences"] == 364
    assert stats["pending_sentences"] == 4588
    assert stats["gender_declared_speakers"] == 0
    assert source["license"] == "CC0-1.0"
    assert "re-hosting/redistribution" in source["limitations"]
    assert "speaker identification/re-identification" in source["limitations"]
    assert source["phonetic_annotation_status"] == "NONE_REPORTED"
    assert source["files_downloaded"] is False
