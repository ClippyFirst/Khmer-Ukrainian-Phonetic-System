from khmer_ua.parser import analyze, decompose_khmer_syllable
from khmer_ua.phonology import resolve_register


def test_shared_resolver_applies_muusikatoan_to_second_series():
    syllable = decompose_khmer_syllable("ង៉")
    result = analyze("ង៉")
    assert syllable.register == "first"
    assert resolve_register(syllable) == "first"
    assert result.syllables[0]["register"] == resolve_register(syllable)
    assert result.syllables[0]["phonology"]["register_shifter"] == "MUUSIKATOAN"


def test_shared_resolver_preserves_ba_to_pa_exception():
    syllable = decompose_khmer_syllable("ប៉")
    result = analyze("ប៉")
    assert syllable.register == "first"
    assert resolve_register(syllable) == "first"
    assert result.syllables[0]["phonology"]["onset_ipa"] == "p"
    assert result.syllables[0]["phonology"]["register_shifter"] == "BA_TO_PA_EXCEPTION"


def test_invalid_shifter_does_not_change_register():
    syllable = decompose_khmer_syllable("ក៉")
    result = analyze("ក៉")
    assert resolve_register(syllable) == "first"
    assert result.syllables[0]["register"] == "first"
    assert result.syllables[0]["status"] == "EVIDENCE_LIMITED"


def test_single_coeng_subscript_supplies_vowel_register_when_classes_differ():
    first_base_second_sub = decompose_khmer_syllable("ក្គ")
    second_base_first_sub = decompose_khmer_syllable("គ្ក")
    assert first_base_second_sub.register == "second"
    assert first_base_second_sub.phonology["register_context_rule"] == "COENG_SUBSCRIPT_REGISTER"
    assert second_base_first_sub.register == "first"
    assert second_base_first_sub.phonology["register_context_rule"] == "COENG_SUBSCRIPT_REGISTER"
    assert "r12a-orthography" in first_base_second_sub.sources


def test_eight_documented_subscript_exceptions_keep_first_consonant_register():
    for subscript in "ងញនមយរលវ":
        syllable = decompose_khmer_syllable("ក្" + subscript)
        assert syllable.register == "first", subscript
        assert syllable.phonology["register_context_rule"] == "COENG_SUBSCRIPT_BASE_REGISTER_EXCEPTION"


def test_multiple_coeng_subscripts_do_not_guess_vowel_register():
    syllable = decompose_khmer_syllable("កន្ត្រៃ")
    assert syllable.register == "first"
    assert syllable.status == "EVIDENCE_LIMITED"
    assert syllable.phonology["register_context_rule"] == "MULTIPLE_COENG_REGISTER_UNRESOLVED"



def test_phnom_penh_r_loss_is_a_profile_scoped_candidate_not_a_surface_rule():
    import pytest
    from khmer_ua.phonology import analyze_r_loss_candidate

    candidate = analyze_r_loss_candidate(("p", "r"), "colloquial_phnom_penh")
    assert candidate["status"] == "PROFILE_SCOPED_VARIANT_CANDIDATE"
    assert candidate["underlying_onset_ipa"] == "pr"
    assert candidate["surface_ipa"] is None
    assert candidate["candidate_variants"] == ["r_retained", "r_reduced_or_lost"]
    assert set(candidate["evidence"]) == {"wayland-guion2005", "kirby2014"}
    assert analyze_r_loss_candidate(("p", "r"), "careful_standard") is None
    assert analyze_r_loss_candidate(("p", "l"), "colloquial_phnom_penh") is None
    with pytest.raises(ValueError):
        analyze_r_loss_candidate(("p", "r"), "unspecified")
