import json
from pathlib import Path

import jsonschema

from khmer_ua.data import COENG_ONSET_CANDIDATES
from khmer_ua.parser import analyze as analyze_structure
from khmer_ua.rule_engine import RuleBasedKhmerEngine, _provisional_preview
from khmer_ua import HybridKhmerEngine, create_hybrid_engine


def test_lexical_fixture_uses_fixed_ipa_and_ukrainian_policy():
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ")
    assert result["ipa"] == "kʰmae"
    assert result["ukrainian"] == "к'мае"
    assert result["deterministic"] is True
    assert result["engine"] == "khmer-deterministic-rules-v1"


def test_known_negative_fixture_withholds_ipa():
    result = RuleBasedKhmerEngine().analyze("ស៊៉ា")
    assert result["ipa"] is None
    assert result["status"] == "EVIDENCE_LIMITED"


def test_rule_fallback_is_repeatable_and_explicitly_proposed():
    engine = RuleBasedKhmerEngine()
    first = engine.analyze("ឆ")
    second = engine.analyze("ឆ")
    assert first == second
    assert first["ipa"] == "cʰɑː"
    assert first["status"] == "PROPOSED"
    assert "KHMER_REGISTER_SERIES_INHERENT_VOWEL" in first["rule_trace"]


def test_unknown_mixed_material_is_isolated_without_erasing_supported_neighbor():
    result = RuleBasedKhmerEngine().analyze("កx")
    assert result["ipa"] == "kɑː⟦INVALID_OR_UNSUPPORTED⟧"
    assert result["ukrainian"] == "ка⟦НЕПІДТРИМУЄТЬСЯ⟧"
    assert result["status"] == "EVIDENCE_LIMITED"
    assert [unit["source"] for unit in result["units"]] == ["ក", "x"]


def test_hybrid_wrapper_preserves_rule_engine_as_final_authority():
    expected = RuleBasedKhmerEngine().analyze("ខ្មែរ")
    actual = HybridKhmerEngine().analyze("ខ្មែរ")
    assert actual["engine"] == expected["engine"]
    assert actual["ipa"] == expected["ipa"]
    assert actual["ukrainian"] == expected["ukrainian"]
    assert actual["external_candidates"] == []


def test_hybrid_factory_accepts_only_typed_provider_candidates():
    provider = lambda _: {
        "ipa": "kʰmae",
        "profile": "khmer-pph-careful-citation-v1",
        "kind": "PHONETIC_BROAD",
        "status": "PARTIAL",
        "uncertainty": ["not independently adjudicated"],
    }
    result = create_hybrid_engine({"external-model": provider}).analyze("ខ្មែរ")
    assert result["external_candidates"][0]["provider"] == "external-model"
    assert result["ipa"] == RuleBasedKhmerEngine().analyze("ខ្មែរ")["ipa"]


def test_mixed_input_preserves_supported_units_and_marks_only_unresolved_units():
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ ☃")

    assert result["ipa"] == "kʰmae ⟦INVALID_OR_UNSUPPORTED⟧"
    assert result["ukrainian"] == "к'мае ⟦НЕПІДТРИМУЄТЬСЯ⟧"
    assert result["status"] == "EVIDENCE_LIMITED"
    assert result["complete"] is False
    assert result["partial"] is True

    typed = result["phonetic_result"]
    assert typed["schema"] == "khmer-phonetic-result/v1"
    assert typed["partial"] is True
    assert typed["units"][0]["ipa"] == "kʰmae"
    assert typed["units"][0]["ipa_kind"] == "PHONEMIC"
    assert typed["units"][0]["rule_trace"] == ["KHMER_LEXICAL_FIXTURE", "IPA_TO_UKRAINIAN_LONGEST_MATCH"]
    assert typed["units"][0]["provenance"]["phonology"] == ["wiktionary:khmae"]
    assert typed["units"][0]["provenance"]["target_policy"] == ["data/ukrainian/practical-policy.json"]
    assert typed["units"][1]["status"] == "PUNCTUATION"
    assert typed["units"][1]["ipa_kind"] == "NOT_APPLICABLE"
    assert typed["units"][2]["status"] == "INVALID_OR_UNSUPPORTED"
    assert typed["units"][2]["ipa_kind"] == "UNRESOLVED"
    assert typed["units"][2]["uncertainty"][0]["status"] == "INVALID_OR_UNSUPPORTED"


def test_reported_khmer_spelling_is_structural_not_phonetically_established():
    result = RuleBasedKhmerEngine().analyze("ព្រះរាជាណាចក្រ")

    assert result["complete"] is False
    assert result["ipa"].count("⟦NOT_ESTABLISHED⟧") >= 1
    assert all(unit["status"] != "INVALID_OR_UNSUPPORTED" for unit in result["units"])


def test_python_engine_preserves_punctuation_and_source_order():
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ, ☃!")

    assert result["units"][0]["source"] == "ខ្មែរ"
    assert result["units"][1]["source"] == ","
    assert result["units"][2]["source"] == " "
    assert result["units"][3]["source"] == "☃"
    assert result["units"][4]["source"] == "!"
    assert result["ipa"] == "kʰmae, ⟦INVALID_OR_UNSUPPORTED⟧!"


def test_typed_phonetic_result_matches_published_json_schema_shape():
    import json
    from pathlib import Path

    schema = json.loads(Path("schemas/phonetic-result.schema.json").read_text(encoding="utf-8"))
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ ☃")["phonetic_result"]
    assert result["schema"] == schema["properties"]["schema"]["const"]
    assert result["pipeline"] == schema["properties"]["pipeline"]["const"]
    assert set(schema["required"]).issubset(result)
    assert result["units"]
    unit_schema = schema["$defs"]["unit"]
    for unit in result["units"]:
        assert set(unit_schema["required"]).issubset(unit)
        assert set(unit) == set(unit_schema["properties"])
        assert set(unit["provenance"]) == {"structure", "phonology", "target_policy"}
        assert isinstance(unit["rule_trace"], list)
        assert isinstance(unit["uncertainty"], list)
        for uncertainty in unit["uncertainty"]:
            assert set(unit_schema["properties"]["uncertainty"]["items"]["required"]).issubset(uncertainty)




def test_onset_only_preview_counts_as_partial_not_total_abstention():
    result = RuleBasedKhmerEngine().analyze("ក្ក")

    assert result["complete"] is False
    assert result["partial"] is True
    assert result["status"] == "NOT_ESTABLISHED"
    assert result["provisional_ipa"] == "k"
    assert result["provisional_ukrainian"] == "к???"
    assert result["phonetic_result"]["complete"] is False
    assert result["phonetic_result"]["partial"] is True

def test_internal_ipa_kind_stays_explicitly_unresolved_until_convention_approval():
    result = RuleBasedKhmerEngine().analyze("ឆ")
    assert result["ipa"] == "cʰɑː"
    assert result["status"] == "PROPOSED"
    unit = result["phonetic_result"]["units"][0]
    assert unit["ipa_kind"] == "UNRESOLVED"
    assert unit["profile"] == "khmer-pph-careful-citation-v1"


def test_shared_onset_fallback_fixture_preserves_canonical_abstention():
    import json
    from pathlib import Path

    fixture_path = Path("data/tests/khmer-onset-fallback-fixtures.json")
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
    assert fixture["schema"] == "khmer-onset-fallback-fixtures/v1"

    for case in fixture["cases"]:
        result = RuleBasedKhmerEngine().analyze(case["source"])
        assert result["status"] == case["canonical_status"]
        assert result["ipa"] == case["canonical_ipa_python"]
        assert result["ukrainian"] == case["canonical_ukrainian_python"]
        assert result["fallback_status"] == case["fallback_status"]
        assert result["provisional_ipa"] == case["provisional_ipa"]
        assert result["provisional_ukrainian"] == case["provisional_ukrainian"]
        trace = result["fallback_trace"]
        assert len(trace) == 1
        assert trace[0]["position"] == case["position"]
        assert trace[0]["rule_id"] == case["rule_id"]
        assert trace[0]["status"] == "PROVISIONAL"



def test_source_traceable_proposed_ipa_requires_registered_exact_locator():
    engine = RuleBasedKhmerEngine()
    for source in ("ក", "គ", "ខ្មែរ", "ភាសា", "ភ្នំពេញ", "កម្ពុជា", "ខ្ញុំ", "ជាខ្មែរ", "ល្ងាច"):
        result = engine.analyze(source)
        assert result["confidence_tier"] == "B", source
        assert result["units"][0]["confidence_tier"] == "B", source
        assert result["units"][0]["source_locator"], source
        assert result["units"][0]["lexical_mapping_agrees"] is True, source

    # R12A contains an internal register-class conflict for this character;
    # a source ID without a resolved, exact locator must not produce B.
    series = engine.analyze("ឆ")
    assert series["status"] == "PROPOSED"
    assert series["confidence_tier"] == "C"
    assert "r12a-orthography" in series["evidence"]

    # The phrase is composed from separately cited words, not a direct phrase entry.
    phrase = engine.analyze("ភាសាខ្មែរ")
    assert phrase["confidence_tier"] == "C"

    # A separate Wiktionary entry supplies direct phrase-level IPA for ជាខ្មែរ.
    sourced_phrase = engine.analyze("ជាខ្មែរ")
    assert sourced_phrase["confidence_tier"] == "B"
    assert sourced_phrase["units"][0]["source_locator"]
    assert sourced_phrase["units"][0]["lexical_mapping_agrees"] is True
    assert sourced_phrase["ipa"] == "ciə ˈkʰmae"
    assert sourced_phrase["ukrainian"] == "тьіє к\'мае"

    cluster_word = engine.analyze("ល្ងាច")
    assert cluster_word["confidence_tier"] == "B"
    assert cluster_word["ipa"] == "lŋiəc"
    assert cluster_word["ukrainian"] == "лнгієть"

    # These four representative open-syllable examples now have exact
    # registered R12A locators. They remain PROPOSED, not expert gold.
    for source in ("កី", "គី", "កា", "គា"):
        result = engine.analyze(source)
        assert result["status"] == "PROPOSED", source
        assert result["confidence_tier"] == "B", source
        assert result["units"][0]["confidence_tier"] == "B", source
        assert "r12a-orthography" in result["evidence"], source
        assert result["units"][0]["source_locator"], source
        assert result["units"][0]["lexical_mapping_agrees"] is True, source

    unsupported = engine.analyze("☃")
    assert unsupported["confidence_tier"] == "D"


def test_subscript_independent_vowel_sequence_does_not_receive_inherent_vowel_guess():
    result = RuleBasedKhmerEngine().analyze("ផ្ឯម")
    assert result["units"][0]["source"] == "ផ្ឯម"
    assert result["units"][0]["status"] == "EVIDENCE_LIMITED"
    assert result["units"][0]["ipa"] is None
    assert result["units"][0].get("provisional_ipa") is not None


def test_coeng_onset_candidate_registry_is_schema_valid_source_linked_and_non_promoting():
    root = Path(__file__).resolve().parents[1]
    registry = COENG_ONSET_CANDIDATES
    schema = json.loads((root / "schemas" / "khmer-coeng-onset-candidates.schema.json").read_text(encoding="utf-8"))
    jsonschema.validate(registry, schema)
    assert registry["source_id"] == "r12a-orthography"
    assert registry["source_license"] == "CC-BY-4.0"
    assert registry["allowed_use"] == "PROVISIONAL_ONSET_CLUSTER_ONLY"
    assert len(registry["entries"]) == 10
    assert len({entry["entry_id"] for entry in registry["entries"]}) == 10
    assert len({(entry["base"], entry["subscript"]) for entry in registry["entries"]}) == 10


def test_exact_coeng_cluster_pairs_expose_only_source_linked_onset_previews():
    for entry in COENG_ONSET_CANDIDATES["entries"]:
        source = entry["base"] + "្" + entry["subscript"]
        preview = _provisional_preview(analyze_structure(source), source)
        assert preview["status"] == "PROVISIONAL"
        assert preview["ipa_preview"] == entry["onset_ipa"]
        item = preview["syllables"][0]
        assert item["ipa"] == entry["onset_ipa"]
        assert item["position"] == "onset_cluster"
        assert item["rule_id"] == "KHMER-PREVIEW-COENG-ONSET-IPA-V1"
        assert item["candidate_id"] == entry["entry_id"]
        assert item["source_locator"] == entry["source_locator"]
        assert item["evidence"] == ["r12a-orthography"]
        assert item["typed_ipa"]["status"] == "PROVISIONAL"
        assert item["unresolved_graphemes"] == ["UNKNOWN_REMAINDER"]


def test_unregistered_coeng_pairs_keep_only_the_existing_base_onset_hint():
    source = "ក្ឋ"
    preview = _provisional_preview(analyze_structure(source), source)
    item = preview["syllables"][0]
    assert item["ipa"] == "k"
    assert item["rule_id"] == "KHMER-PREVIEW-ONSET-IPA-V1"
    assert item["position"] == "onset"
    assert "candidate_id" not in item
