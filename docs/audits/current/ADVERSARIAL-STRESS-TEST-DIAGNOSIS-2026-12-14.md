# Adversarial stress-test diagnosis — 2026-12-14

## Scope

Review of the Khmer paragraph and supplied IPA output. Common lexical forms receive partial phonetic candidates, while several COENG clusters remain as onset-only or unresolved fragments (shown as `/k/???`, `/knɑː/`, `/kŋɑː/`, etc.).

## Code-path findings

- `src/khmer_ua/parser.py` preserves COENG + subscript pairs, records base consonants, series/register, dependent vowels and malformed components. It separates orthographic units from phonetic syllabification.
- `src/khmer_ua/rule_engine.py` uses a canonical evidence-gated IPA path and a separate onset-only provisional preview. An onset preview is not a complete syllable pronunciation.
- `src/khmer_ua/ipa_target.py` adapts typed IPA only; it does not inspect Khmer graphemes or invent missing vowels.
- PR #587 was merged as `3233fd6f0657d1bdde68b3db5d98a968df4f8e14`. It adds a source-faithful Minegishi vowel-sign table, documents the 32-cell vowel-sign × series coverage gap, updates the linguistic completion register, and corrects Ukrainian /w/ adaptation with Python/JavaScript regression coverage. It does not infer a Unicode crosswalk or claim completed Khmer G2P.

## Disposition

- DONE_VERIFIED: COENG structural parsing and typed IPA-only Ukrainian adapter.
- DONE_VERIFIED: target-side /w/ correction and associated regression coverage from merged PR #587.
- PARTIAL: the stress paragraph's consonant-series × vowel × COENG × coda combinations exceed the currently source-indexed runtime evidence.
- BLOCKED: expand canonical phonology beyond the current evidence matrix. Acceptance: a source-located Unicode crosswalk for the Minegishi table, evidence for the exact Phnom Penh profile and relevant coda/register environments, and regression fixtures for every promoted rule. Do not convert romanized table labels to Khmer code points by guess.
- PARTIAL: word/syllable segmentation in connected text remains a separate uncertainty from individual COENG parsing.

## Existing PR reconciliation

PR #587 is merged. PR #584 (Pages validator) and #519 (dual transcription/hybrid candidates) remain open and non-mergeable; neither is required to explain the observed phonology gaps. They were left untouched.

## Verification

PR #587 exact-head Quality and Chromium workflows succeeded (runs 45816449927 and 45816449883). No post-merge mainline workflow or local suite was run in this pass; do not infer one from the PR-head result.
