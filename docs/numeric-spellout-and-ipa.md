# Numeric input → Khmer words → IPA

**Status:** PARTIAL implementation; engineering tests are running on the feature branch.

## Supported behavior

`khmer_ua.spellout_cardinal()` expands unambiguous standalone cardinal tokens, including tokens embedded in mixed text when separated from letters by punctuation or whitespace written with Khmer digits U+17E0–U+17E9 or ASCII digits. It supports integers, decimal fractions (fractional digits read individually), negative values, and correctly grouped thousands. `RuleBasedKhmerEngine.analyze()` routes numeric-only input through the spellout and then through the ordinary Khmer structural analysis → IPA → Ukrainian adaptation pipeline. The result preserves the original input and a `numeric_expansion` record containing source spans, spoken Khmer forms, ruleset and pinned source revision. The browser runtime uses the same rules; its source offsets are marked as UTF-16 code units.

## Evidence and data provenance

The number-spelling rules are taken from Unicode CLDR Rule-Based Number Formatting, locale `km`, `common/rbnf/km.xml`, pinned at commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. Source: [CLDR RBNF file](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/km.xml). Khmer compound digit words (such as six through nine) and place-value forms follow the locale rules.

## Deliberate non-guesses

The mixed-text tokenizer also withholds dates, times, ranges and separator-based phone-like strings; currency symbols and a bounded set of currency codes; percentages; URLs, email addresses, social handles and hashtags; English ordinal suffixes; common measurement-unit suffixes; mathematical expressions; malformed thousands grouping; and digit scripts not supported by the locale. These are marked as context-required or invalid rather than assigned a guessed pronunciation. Punctuation and symbols remain structural/non-linguistic unless a dedicated reading mode is selected.

Date/time/range/identifier-like forms (for example `២០២៦-១២-១៥`) are marked `CONTEXT_REQUIRED` rather than read as cardinals. Currency, percentages, ordinals, telephone numbers, and alphanumeric identifiers or numbers attached to words (for example `ABC-123` or `word123`) are not expanded automatically. Punctuation is retained as structure and is not assigned a fake IPA segment.

## IPA limitations

Spellout produces Khmer orthography, not IPA. The spoken form enters the existing deterministic IPA-first engine. That engine may still withhold inherent vowels, coda realizations, register-conditioned vowels, connected-speech reduction or emerging pitch where the evidence is insufficient. Number normalization does not promote a candidate to independent gold or claim complete Khmer IPA coverage.

## Next acceptance work

- Add explicit modes for dates, times, currency, percentages, ordinals, and digit-by-digit identifiers; align Python code-point offsets with browser UTF-16 offsets.
- Add explicit date, time, currency, percentage, ordinal and digit-by-digit identifier modes.
- Exhaustively test Khmer and ASCII digit graphemes, decimal/grouping/sign boundaries and malformed forms.
- Complete the orthographic syllable × vowel × register × coda matrix separately from numeric spellout.
