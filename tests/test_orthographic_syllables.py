from khmer_ua.orthographic_syllables import parse_orthographic_syllables


def test_unicode_18_examples_parse_and_reconstruct():
    examples = {
        "ទេ": ["ទេ"],
        "ខ្ញុំ": ["ខ្ញុំ"],
        "ច្រើន": ["ច្រើ", "ន"],
        "សង្គ្រាម": ["ស", "ង្គ្រា", "ម"],
        "ហើ្យ": ["ហើ្យ"],
        "ហើយ": ["ហើ", "យ"],
        "សញ្ញា": ["ស", "ញ្ញា"],
        "ស៊ី": ["ស៊ី"],
        "ប៉ី": ["ប៉ី"],
        "អាយ៌": ["អា", "យ៌"],
        "ម៉្ងៃ": ["ម៉្ងៃ"],
        "ប‌៊ីយែរ": ["ប‌៊ី", "យែ", "រ"],
        "ពត៌មាន": ["ព", "ត៌", "មា", "ន"],
        "រាជរ្សី": ["រា", "ជ", "រ្សី"],
        "ម៊្ហែត": ["ម៊្ហែ", "ត"],
        "វ‌ិទូ": ["វ‌ិ", "ទូ"],
        "វ‍ិទូ": ["វ‍ិ", "ទូ"],
    }
    for source, expected in examples.items():
        result = parse_orthographic_syllables(source)
        assert result.status == "PARSED"
        assert [item.source_text for item in result.syllables] == expected
        assert "".join(item.source_text for item in result.syllables) == source
        assert all(item.source_text == source[item.start:item.end] for item in result.syllables)
        assert all(item.end > item.start for item in result.syllables)
        assert "not phonological syllables" in result.notes[0]


def test_unicode_18_textual_zwnj_before_shifter_exception_is_explicit():
    result = parse_orthographic_syllables("ប\u200c៊")
    assert result.status == "PARSED"
    assert result.syllables[0].grammar_extensions == (
        "U+200C-before-shifter (§16.4.1 textual exception)",
    )


def test_multiple_base_scanner_limit_is_resolved_by_bnf_boundaries():
    result = parse_orthographic_syllables("សង្គ្រាម")
    assert result.status == "PARSED"
    assert [item.source_text for item in result.syllables] == ["ស", "ង្គ្រា", "ម"]


def test_invalid_coeng_and_unknown_characters_fail_closed():
    assert parse_orthographic_syllables("ក្").status == "INVALID_OR_UNSUPPORTED"
    assert parse_orthographic_syllables("កx").status == "INVALID_OR_UNSUPPORTED"
    assert "UNMODELED_CHARACTER component" in parse_orthographic_syllables("កx").rejected_spans[0]["reason"]
    assert "MALFORMED_COENG component" in parse_orthographic_syllables("ក្").rejected_spans[0]["reason"]
    for unsupported in ("ឣ", "ឤ", "\u17B4", "\u17B5", "\u17D8"):
        assert parse_orthographic_syllables(unsupported).status == "INVALID_OR_UNSUPPORTED"


def test_known_but_nonconforming_component_order_is_evidence_limited():
    result = parse_orthographic_syllables("កេិ")
    assert result.status == "EVIDENCE_LIMITED"
    assert result.alternatives == ()
    assert result.rejected_spans == ({
        "start": 2,
        "end": 3,
        "reason": "VOWEL at this position prevents a complete Unicode 18 §16.4 component-order production.",
    },)


def test_offsets_are_exact_code_points_and_input_is_not_normalized():
    source = "ខ្ញុំ"
    result = parse_orthographic_syllables(source)
    assert result.syllables[0].start == 0
    assert result.syllables[0].end == len(source)
    assert result.source_text == source


def test_subscript_independent_vowel_example_preserves_role_ambiguity():
    result = parse_orthographic_syllables("ផ្ឯម")
    assert result.status == "AMBIGUOUS"
    assert result.to_dict()["parse_count"] == "2"
    assert result.to_dict()["segmentation_count"] == 1
    assert len(result.alternatives) == 1
    assert tuple(item.source_text for item in result.alternatives[0].syllables) == ("ផ្ឯ", "ម")
    assert {
        item.grammar_roles
        for item in result.alternatives[0].syllables[0].grammar_alternatives
    } == {
        ("BASE", "SUBSCRIPT_CLUSTER"),
        ("BASE", "TRAILING_SUBSCRIPT"),
    }


def test_bnf_component_role_ambiguity_is_preserved_as_two_parse_trees():
    result = parse_orthographic_syllables("ក្ក")
    assert result.status == "AMBIGUOUS"
    assert result.syllables is None
    assert result.to_dict()["parse_count"] == "2"
    assert result.to_dict()["segmentation_count"] == 1
    alternatives = {
        item.grammar_roles
        for item in result.alternatives[0].syllables[0].grammar_alternatives
    }
    assert alternatives == {
        ("BASE", "SUBSCRIPT_CLUSTER"),
        ("BASE", "TRAILING_SUBSCRIPT"),
    }


def test_packed_forest_avoids_cartesian_expansion_for_many_ambiguous_syllables():
    source = "ក្ក" * 20
    result = parse_orthographic_syllables(source)
    payload = result.to_dict()
    assert result.status == "AMBIGUOUS"
    assert payload["parse_count"] == str(2 ** 20)
    assert payload["segmentation_count"] == 1
    assert len(result.alternatives[0].syllables) == 20
    assert all(len(item.grammar_alternatives) == 2 for item in result.alternatives[0].syllables)


def test_component_roles_distinguish_cluster_and_trailing_subscript():
    cluster = parse_orthographic_syllables("ខ្ញុំ")
    assert cluster.syllables[0].grammar_roles == (
        "BASE", "SUBSCRIPT_CLUSTER", "DEPENDENT_VOWEL", "OTHER_SIGN"
    )
    trailing = parse_orthographic_syllables("ហើ្យ")
    assert trailing.syllables[0].grammar_roles == (
        "BASE", "DEPENDENT_VOWEL", "TRAILING_SUBSCRIPT"
    )


def test_schema_matches_serialized_parse_contract():
    import json
    from pathlib import Path

    schema = json.loads(Path("schemas/orthographic-syllables.schema.json").read_text(encoding="utf-8"))
    payload = parse_orthographic_syllables("ខ្ញុំ").to_dict()
    assert payload["schema"] == schema["properties"]["schema"]["const"]
    assert set(payload) == set(schema["required"])
    assert payload["rejected_spans"] == []
    assert payload["parse_count"] == "1"
    assert payload["segmentation_count"] == 1
    assert set(payload["syllables"][0]) == set(schema["$defs"]["syllable"]["required"])


def test_unicode_18_join_controls_and_robats_are_position_sensitive():
    assert parse_orthographic_syllables("ក\u200cេ").status == "PARSED"
    assert parse_orthographic_syllables("ក\u200dេ").status == "PARSED"
    assert parse_orthographic_syllables("ក\u200d៉").status == "EVIDENCE_LIMITED"
    assert parse_orthographic_syllables("ក៌៉").status == "EVIDENCE_LIMITED"
    assert parse_orthographic_syllables("ក្រ៌").status == "PARSED"


def test_unicode_18_subscript_independent_vowel_examples_preserve_parse_trees():
    for source in ("ឱ្យ", "ឱ្ម", "ហ្ឫទ័យ", "ប្រតឺងអ\u200c៊ឹះ", "ប្រតឺងអ៊ឹះ"):
        result = parse_orthographic_syllables(source)
        assert result.status == "AMBIGUOUS"
        assert result.to_dict()["parse_count"] == "2"
        assert result.to_dict()["segmentation_count"] == 1
        assert result.syllables is None
        assert any(
            any(
                "SUBSCRIPT_CLUSTER" in grammar_alt.grammar_roles
                or "TRAILING_SUBSCRIPT" in grammar_alt.grammar_roles
                for grammar_alt in item.grammar_alternatives
            )
            for item in result.alternatives[0].syllables
        )


def test_unicode_18_repetition_sign_is_rejected_with_exact_span():
    result = parse_orthographic_syllables("ម៊្ហែតៗ")
    assert result.status == "INVALID_OR_UNSUPPORTED"
    assert result.rejected_spans == ({
        "start": 6,
        "end": 7,
        "reason": "UNMODELED_CHARACTER component 'ៗ' at this position prevents a complete Unicode 18 §16.4 component-order production.",
    },)


def test_unicode_18_basic_base_vowel_and_coeng_inventory_is_exhaustively_structural():
    """Exercise the declared orthographic inventory without asserting phonology."""
    import json
    from pathlib import Path
    from khmer_ua.data import CONSONANTS, SIGNS

    consonants = [item["char"] for item in CONSONANTS]
    independent_vowels = [
        item["char"] for item in SIGNS if item.get("kind") == "independent_vowel"
    ]
    dependent_vowels = [
        item["char"] for item in SIGNS
        if item.get("kind") in {"dependent_vowel", "composite_vowel"}
    ]
    bases = consonants + independent_vowels
    assert len(consonants) == 33
    assert len(independent_vowels) > 0
    assert len(dependent_vowels) == 16

    # Every inventory base is recognized as a base; this says nothing about
    # its phonetic onset or inherent-vowel realization.
    for base in bases:
        parsed = parse_orthographic_syllables(base)
        assert parsed.status == "PARSED", f"base {base!r}: {parsed.to_dict()}"
        assert parsed.syllables[0].source_text == base
        assert parsed.syllables[0].components[0].role == "BASE"

    # Every dependent-vowel code point is accepted in the B + V structural
    # production. This deliberately avoids asserting any B×V pronunciation.
    for base in bases:
        for vowel in dependent_vowels:
            source = base + vowel
            parsed = parse_orthographic_syllables(source)
            assert parsed.status == "PARSED", f"B+V {source!r}: {parsed.to_dict()}"
            assert [item.source_text for item in parsed.syllables] == [source]
            assert [item.role for item in parsed.syllables[0].components] == ["BASE", "VOWEL"]

    # Unicode 18 permits COENG+consonant or COENG+independent-vowel as a
    # SUBSCRIPT component. BNF role ambiguity is retained, not guessed away.
    for base in bases:
        for subscript in consonants + independent_vowels:
            source = base + "្" + subscript
            parsed = parse_orthographic_syllables(source)
            assert parsed.status in {"PARSED", "AMBIGUOUS"}, (
                f"B+COENG+S {source!r}: {parsed.to_dict()}"
            )
            assert "".join(item.source_text for item in parsed.alternatives[0].syllables) == source
            roles = [item.role for item in parsed.alternatives[0].syllables[0].components]
            assert roles == ["BASE", "SUBSCRIPT"], (source, roles)

    # The serialized contract remains explicitly orthographic; no IPA is
    # attached by this grammar-level exhaustive regression.
    assert "ipa" not in parse_orthographic_syllables("ខ្ញុំ").to_dict()


def test_unicode_18_robat_initial_and_post_subscript_positions_cover_full_inventory():
    from khmer_ua.data import CONSONANTS, SIGNS

    consonants = [item["char"] for item in CONSONANTS]
    independent_vowels = [
        item["char"] for item in SIGNS if item.get("kind") == "independent_vowel"
    ]
    bases = consonants + independent_vowels
    subscript_targets = consonants + independent_vowels

    for base in bases:
        initial = parse_orthographic_syllables(base + "៌")
        assert initial.status == "PARSED", (base, initial.to_dict())
        alternatives = initial.alternatives[0].syllables[0].grammar_alternatives
        assert any("INITIAL_ROBAT" in item.grammar_roles for item in alternatives)

    for base in bases:
        for subscript in subscript_targets:
            post_subscript = parse_orthographic_syllables(base + "្" + subscript + "៌")
            assert post_subscript.status == "PARSED", (base, subscript, post_subscript.to_dict())
            roles = [
                role
                for alternative in post_subscript.alternatives[0].syllables[0].grammar_alternatives
                for role in alternative.grammar_roles
            ]
            assert "SUBSCRIPT_CLUSTER" in roles
            assert "ROBAT_AFTER_SUBSCRIPT" in roles

            initial_then_subscript = parse_orthographic_syllables(base + "៌្" + subscript)
            assert initial_then_subscript.status in {"PARSED", "AMBIGUOUS"}
            role_alternatives = [
                alternative.grammar_roles
                for parse_alternative in initial_then_subscript.alternatives
                for alternative in parse_alternative.syllables[0].grammar_alternatives
            ]
            assert any("INITIAL_ROBAT" in roles for roles in role_alternatives)
            assert any("SUBSCRIPT_CLUSTER" in roles for roles in role_alternatives)
