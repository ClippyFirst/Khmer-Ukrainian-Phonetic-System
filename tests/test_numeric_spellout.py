import pytest

from khmer_ua import RuleBasedKhmerEngine, spellout_cardinal, expand_numeric_tokens, NumericContextRequired


def test_mixed_text_cardinal_tokens_expand_before_ipa():
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ 123")
    assert result["numeric_expansion"]["status"] == "EXPANDED"
    assert result["numeric_expansion"]["tokens"][0]["source"] == "123"
    assert result["numeric_expansion"]["tokens"][0]["spoken_form"] == "មួយ\u200bរយ\u200bម្ភៃ\u200bបី"
    assert result["input"] == "ខ្មែរ 123"


def test_mixed_text_date_is_not_guessed_as_a_cardinal():
    result = RuleBasedKhmerEngine().analyze("ខ្មែរ ២០២៦-១២-១៥")
    assert result["numeric_expansion"]["status"] == "CONTEXT_REQUIRED"
    assert result["status"] != "PROPOSED"


def test_currency_percentage_and_malformed_groups_require_context():
    source = "price $12 and 20% and 12,34"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert [item["status"] for item in records] == ["CONTEXT_REQUIRED", "CONTEXT_REQUIRED", "INVALID"]


def test_valid_grouped_decimal_expands_as_one_number():
    expanded, records = expand_numeric_tokens("sum 1,234.56")
    assert "ពាន់" in expanded
    assert records[0]["source"] == "1,234.56"


def test_urls_identifiers_ordinals_units_and_math_require_context():
    source = "price $12 and 20% and 12,34 #7 1st 5kg 3+4 USD 10 https://x.test/9 user123@example.com @user123"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert len(records) == 11
    assert all(item["status"] in {"CONTEXT_REQUIRED", "INVALID"} for item in records)


def test_all_ten_khmer_digit_graphemes_have_spellout_forms():
    expected = ["សូន្យ", "មួយ", "ពីរ", "បី", "បួន", "ប្រាំ", "ប្រាំមួយ", "ប្រាំពីរ", "ប្រាំបី", "ប្រាំបួន"]
    assert [spellout_cardinal(str(i)) for i in range(10)] == expected
    native = "".join(chr(0x17E0 + i) for i in range(10))
    assert [spellout_cardinal(ch) for ch in native] == expected


def test_foreign_or_mixed_digit_scripts_are_not_silently_reinterpreted():
    for token in ("١٢", "1១", "²"):
        with pytest.raises(NumericContextRequired):
            spellout_cardinal(token)


def test_khmer_and_ascii_digits_share_cardinal_rules():
    assert spellout_cardinal("១២៣") == "មួយ\u200bរយ\u200bម្ភៃ\u200bបី"
    assert spellout_cardinal("123") == "មួយ\u200bរយ\u200bម្ភៃ\u200bបី"


def test_place_value_and_compound_digit_words():
    assert spellout_cardinal("២០២៦") == "ពីរ\u200bពាន់\u200bម្ភៃ\u200bប្រាំមួយ"
    assert spellout_cardinal("៦") == "ប្រាំមួយ"


def test_decimal_digits_are_spelled_individually_after_decimal_marker():
    assert spellout_cardinal("១.០៥") == "មួយ\u200bចុច\u200bសូន្យ\u200bប្រាំ"


def test_negative_number_uses_locale_word():
    assert spellout_cardinal("-១២") == "ដក\u200bដប់\u200bពីរ"


def test_date_like_token_requires_context_instead_of_guessing_cardinal():
    with pytest.raises(NumericContextRequired):
        spellout_cardinal("២០២៦-១២-១៥")


def test_invalid_grouping_is_rejected():
    with pytest.raises(ValueError):
        spellout_cardinal("12,34")


def test_numeric_input_enters_the_normal_ipa_first_analysis_pipeline():
    result = RuleBasedKhmerEngine().analyze("១២៣")
    assert result["numeric_expansion"]["spoken_form"] == "មួយ\u200bរយ\u200bម្ភៃ\u200bបី"
    assert result["input"] == "១២៣"
    assert result["units"]
    assert "ipa" in result


def test_date_like_input_is_not_silently_treated_as_cardinal():
    result = RuleBasedKhmerEngine().analyze("២០២៦-១២-១៥")
    assert result["numeric_expansion"]["status"] == "CONTEXT_REQUIRED_OR_INVALID"
    assert result["ipa"] == "⟦NUMERIC_CONTEXT_REQUIRED⟧"


def test_segmentation_benchmark_can_disable_numeric_pronunciation_expansion():
    source = "123"
    result = RuleBasedKhmerEngine().analyze(source, expand_numbers=False)
    reconstructed = "".join(
        unit["source"] for unit in result["units"] if unit["source"] != " "
    )
    assert reconstructed == source
    assert "numeric_expansion" not in result


def test_numeric_prefix_hyphenated_identifier_is_not_spelled_out():
    source = "123-ABC and ABC-123"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert records[0]["status"] == "CONTEXT_REQUIRED"
    assert records[0]["reason"] == "hyphenated_identifier"


def test_spaced_date_and_range_are_not_spelled_as_separate_cardinals():
    source = "date 12 / 15 / 2026 and range 3 - 4"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert [item["status"] for item in records] == ["CONTEXT_REQUIRED", "CONTEXT_REQUIRED"]


def test_cldr_place_value_boundaries():
    cases = {
        "10": "ដប់",
        "11": "ដប់\\u200bមួយ",
        "20": "ម្ភៃ",
        "21": "ម្ភៃ\\u200bមួយ",
        "30": "សាមសិប",
        "99": "កៅសិប\\u200bប្រាំបួន",
        "100": "មួយ\\u200bរយ",
        "101": "មួយ\\u200bរយ\\u200bមួយ",
        "1000": "មួយ\\u200bពាន់",
        "1001": "មួយ\\u200bពាន់\\u200bមួយ",
        "10000": "មួយ\\u200bម៉ឺន",
        "100000": "មួយ\\u200bសែន",
        "1000000": "មួយ\\u200bលាន",
        "10000000000": "មួយ\\u200bពាន់\\u200bកោដិ",
    }
    for source, expected in cases.items():
        assert spellout_cardinal(source) == expected
