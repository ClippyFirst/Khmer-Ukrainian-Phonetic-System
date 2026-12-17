from dataclasses import FrozenInstanceError

import pytest

from khmer_ua.ipa_result import (
    TypedPhoneticResult,
    from_ipa,
    from_provisional_ipa,
    from_provisional_full_ipa,
    from_unknown_source_unit,
)
from khmer_ua.ipa_target import adapt_phonetic_result
from khmer_ua.rule_engine import RuleBasedKhmerEngine


def test_full_ipa_is_segmented_and_adapted_through_typed_boundary():
    result = from_ipa(
        "kʰmae",
        status="UNCERTAIN",
        provenance=("wiktionary:khmae",),
        uncertainty=("profile not independently adjudicated",),
    )

    assert isinstance(result, TypedPhoneticResult)
    assert result.status == "UNCERTAIN"
    assert result.phonemic_ipa == "kʰmae"
    assert [segment.ipa for segment in result.segments] == ["kʰ", "m", "a", "e"]
    assert all(segment.certainty == "UNCERTAIN" for segment in result.segments)
    assert adapt_phonetic_result(result, allow_uncertain=True) == "к'мае"
    assert result.status == "UNCERTAIN"


def test_provisional_ipa_always_has_an_unknown_tail_even_without_source_positions():
    result = from_provisional_ipa("k")

    assert result.status == "PROVISIONAL"
    assert [segment.ipa for segment in result.segments] == ["k", "?"]
    assert adapt_phonetic_result(result) == "к???"


def test_provisional_ipa_keeps_known_onset_and_one_unknown_region():
    result = from_provisional_ipa(
        "k",
        unresolved_graphemes=("្", "ក"),
        provenance=("KHMER-PREVIEW-ONSET-IPA-V1",),
        uncertainty=("VOWEL_CODA_AND_SYLLABLE_NOT_ESTABLISHED",),
    )

    assert result.status == "PROVISIONAL"
    assert result.phonemic_ipa is None
    assert [segment.ipa for segment in result.segments] == ["k", "?"]
    assert [segment.certainty for segment in result.segments] == ["PROVISIONAL", "PROVISIONAL"]
    assert adapt_phonetic_result(result) == "к???"


def test_syllable_boundaries_are_preserved_without_becoming_source_graphemes():
    result = from_ipa("a.ja", status="SUPPORTED")

    assert [segment.ipa for segment in result.segments] == ["a", ".", "j", "a"]
    assert result.syllable_boundaries == (0, 1, 2, 4)


def test_affricate_tie_bar_and_length_are_preserved_as_ipa_features():
    affricate = from_ipa("t͡s", status="SUPPORTED")
    long_vowel = from_ipa("ɑː", status="UNCERTAIN")

    assert [segment.ipa for segment in affricate.segments] == ["t͡s"]
    assert [segment.ipa for segment in long_vowel.segments] == ["ɑ", "ː"]
    assert long_vowel.vowel_length == "long"
    assert long_vowel.tone_category is None


def test_tone_marks_are_retained_without_inference_or_target_guessing():
    result = from_ipa("k˥", status="UNCERTAIN")

    assert [segment.kind for segment in result.segments] == ["consonant", "tone"]
    assert result.tone_category is None
    assert result.tone_contour_ipa is None
    assert adapt_phonetic_result(result, allow_uncertain=True) is None


def test_unknown_source_unit_is_explicit_and_renders_three_question_marks():
    result = from_unknown_source_unit(
        "☃",
        provenance=("KHMER_UNICODE_VALIDATION_FAILED",),
    )

    assert result.status == "UNRESOLVED"
    assert result.phonemic_ipa is None
    assert len(result.segments) == 1
    assert result.segments[0].kind == "unknown"
    assert adapt_phonetic_result(result) == "???"


def test_target_adapter_does_not_read_source_graphemes_or_romanization():
    import inspect

    source = inspect.getsource(adapt_phonetic_result).lower()
    assert "grapheme" not in source
    assert "romanization" not in source


def test_adapter_rejects_untyped_strings():
    with pytest.raises(TypeError, match="TypedPhoneticResult"):
        adapt_phonetic_result("kʰmae")


def test_typed_result_never_infers_tone_or_promotes_provisional_segments():
    result = from_provisional_ipa(
        "s",
        unresolved_graphemes=("៊", "៉"),
        provenance=("KHMER-PREVIEW-ONSET-IPA-V1",),
    )

    assert result.tone_category is None
    assert result.tone_contour_ipa is None
    assert all(segment.certainty == "PROVISIONAL" for segment in result.segments)
    with pytest.raises((FrozenInstanceError, AttributeError)):
        result.status = "SUPPORTED"




def test_typed_ipa_preserves_phonemic_kind_and_target_profile():
    result = from_ipa(
        "kɑː",
        status="UNCERTAIN",
        kind="PHONEMIC",
        profile="khmer-pph-careful-citation-v1",
        provenance=("GOOGLE-PHONEMIC-IPA-MAP-V1",),
    )

    assert result.ipa_kind == "PHONEMIC"
    assert result.profile == "khmer-pph-careful-citation-v1"
    assert result.to_dict()["ipa_kind"] == "PHONEMIC"
    assert result.to_dict()["profile"] == "khmer-pph-careful-citation-v1"


def test_complete_provisional_ipa_retains_full_ipa_and_kind():
    result = from_provisional_full_ipa(
        "pʰiə.saː",
        kind="PHONEMIC",
        provenance=("GOOGLE-PHONEMIC-IPA-MAP-V1",),
        uncertainty=("TARGET_PROFILE_EQUIVALENCE_UNVERIFIED",),
    )

    assert result.status == "PROVISIONAL"
    assert result.ipa_kind == "PHONEMIC"
    assert result.profile == "khmer-pph-careful-citation-v1"
    assert result.phonemic_ipa == "pʰiə.saː"
    assert all(segment.certainty == "PROVISIONAL" for segment in result.segments)
    assert isinstance(adapt_phonetic_result(result), str)


def test_engine_exposes_typed_ipa_result_for_canonical_and_provisional_units():
    engine = RuleBasedKhmerEngine()
    canonical = engine.analyze("ខ្មែរ")["phonetic_result"]["units"][0]
    provisional = engine.analyze("ក្ក")["phonetic_result"]["units"][0]

    assert canonical["typed_ipa"]["status"] == "UNCERTAIN"
    assert canonical["typed_ipa"]["ipa_kind"] == "PHONEMIC"
    assert canonical["ipa_kind"] == "PHONEMIC"
    assert canonical["typed_ipa"]["phonemic_ipa"] == "kʰmae"
    assert canonical["ukrainian_kind"] == "IPA_DERIVED"
    assert provisional["typed_ipa"]["status"] == "PROVISIONAL"
    assert provisional["typed_ipa"]["ipa_kind"] == "PHONETIC_BROAD"
    assert provisional["ipa_kind"] == "PHONETIC_BROAD"
    assert provisional["typed_ipa"]["phonemic_ipa"] is None
    assert provisional["ukrainian"] == "к???"
    assert provisional["ukrainian_kind"] == "IPA_DERIVED_PROVISIONAL"


def test_lexical_fixture_target_mapping_uses_typed_ipa_adapter(monkeypatch):
    import khmer_ua.rule_engine as rule_engine

    def forbidden_raw_mapping(*args, **kwargs):
        raise AssertionError("lexical IPA must pass through the typed IPA adapter")

    monkeypatch.setattr(rule_engine, "map_ipa_string", forbidden_raw_mapping)
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ")
    unit = result["phonetic_result"]["units"][0]
    assert unit["typed_ipa"]["phonemic_ipa"] == "kʰmae"
    assert unit["ukrainian"] == "к'мае"


def test_register_series_candidate_target_mapping_uses_typed_ipa_adapter(monkeypatch):
    import khmer_ua.rule_engine as rule_engine

    def forbidden_raw_mapping(*args, **kwargs):
        raise AssertionError("register-series IPA must pass through the typed IPA adapter")

    monkeypatch.setattr(rule_engine, "map_ipa_string", forbidden_raw_mapping)
    result = RuleBasedKhmerEngine().analyze("ក")
    unit = result["phonetic_result"]["units"][0]
    assert unit["ipa"] is not None
    assert unit["ukrainian"] is not None
