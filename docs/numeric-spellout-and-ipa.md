# Numeric input → Khmer words → IPA

**Status:** PARTIAL; numeric normalization is implemented in Python and browser JavaScript. It is not a complete number-reading system.

## Supported behavior

The Khmer numeric adapter expands standalone and embedded cardinal tokens bounded by non-letter boundaries. It accepts Khmer digits U+17E0–U+17E9 and ASCII digits, signed integers, CLDR decimal forms, and valid comma-grouped integers. It preserves the original source token, source span, spoken Khmer form, token status, ruleset, and pinned CLDR revision. Browser offsets are UTF-16 code units; Python offsets are Unicode code points.

The locale RBNF includes compound digit words (including 6–9), compound tens, hundreds, thousands, ten-thousands, hundred-thousands, millions, ten-billion, negative forms, and decimal forms. The spoken Khmer orthography is passed through orthographic syllable analysis → phonology → typed IPA → Ukrainian adaptation. The adapter does not infer missing vowel × register × coda combinations, contextual reduction, or an emerging pitch contrast.

## Evidence and licensing

Source: [CLDR Khmer RBNF](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/km.xml), pinned commit dcd3a6bf709b98824148aac44e2417e3fc12ce94. The same-revision [CLDR LICENSE](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/LICENSE) identifies Unicode License v3 / SPDX Unicode-3.0. The source is registered as cldr-rbnf-km-2026 in data/khmer/sources.json.

## Explicitly withheld forms

Dates, times, ranges, phone-like strings, currency and percentage expressions, URLs, email addresses, handles, hashtags, ordinals, measurement expressions, mathematical expressions, malformed grouping, unsupported digit scripts, and attached/alphanumeric identifiers are not guessed as cardinals. They receive context-required/invalid metadata and retain their source text. Dedicated modes are required before these forms can be pronounced deterministically.

## Remaining work

- Add explicit, separately tested reading modes for dates, times, years, currencies, percentages, ordinals, phone numbers, identifiers, and mathematical expressions.
- Unify Python code-point and JavaScript UTF-16 span contracts, or make offset units explicit in every consumer.
- Extend exhaustive digit-token property tests across long inputs, signs, decimals, grouping, mixed scripts, and all protected contexts.
- Complete the orthographic syllable × vowel × register × coda matrix and connected-speech evidence separately from numeric spellout.
