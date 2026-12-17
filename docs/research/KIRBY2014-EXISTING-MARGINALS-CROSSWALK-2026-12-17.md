# Kirby (2014) — use of the existing item and speaker marginals

Date: 2026-12-17

## What is newly linked from existing repository data

The repository already preserved:
- Kirby (2014) Appendix A: 41 romanized reading-item forms and glosses in `data/khmer/vowel-coda-acoustic-evidence.json`.
- Table 2: ten item-specific reading/colloquial /r/-realization proportions in `data/khmer/r-loss-evidence.json`.
- Table 3: sixteen speaker-specific reading/colloquial proportions in the same register.

A new CSV, `data/khmer/kirby2014-appendix-item-rate-crosswalk.csv`, links the ten Table 2 items to Appendix A item IDs by normalized source gloss. It does not normalize or reinterpret either transcription field. Differences such as `krA:` vs `/krɑː/`, `crieN` vs `/crien/`, and `cra:p` vs `/crap/` remain visible rather than being silently treated as a verified phonological conversion.

This produces a verified source-gloss join for 10 of the 41 Appendix A items. It does not identify the 15 colloquial elicitation targets as a separate complete list.

## Item-level descriptive summary

| Source item | Appendix A ID | Reading /r/ realization | Colloquial /r/ realization |
|---|---:|---:|---:|
| poor | 33 | 91% | 19% |
| spirit | 6 | 85% | 19% |
| to sing | 27 | 89% | 23% |
| teacher | 30 | 85% | 23% |
| to inform | 3 | 88% | 25% |
| rust | 24 | 92% | 27% |
| to shudder | 21 | 83% | 36% |
| seal; stamp | 18 | 100% | 36% |
| to imitate | 12 | 92% | 40% |
| trumpet | 15 | 98% | 51% |

Across these ten published item proportions only:
- unweighted mean reading realization = **90.3%**;
- unweighted mean colloquial realization = **29.9%**;
- mean difference = **60.4 percentage points**;
- colloquial item proportions range from **19% to 51%**.

These are unweighted means of ten source-reported item-level proportions. They are not pooled token rates; Table 2 denominators are not present in the repository register, and the ten words are not the full 41-item or 15-target inventory.

## Speaker-level descriptive summary

Across the sixteen published speaker proportions:
- unweighted mean reading realization = **91.3125%**;
- unweighted mean colloquial realization = **31.0625%**;
- mean difference = **60.25 percentage points**;
- colloquial speaker proportions range from **0% to 97%**.

The wide speaker range is important: the group-level style contrast does not support a deterministic /r/-deletion rule. These are unweighted means of speaker-level proportions, not token-weighted population estimates.

## Realization categories and preserved source discrepancy

The register reports 527 tokens with some /r/ realization and a broad breakdown of:
- 350 voiced taps/trills;
- 53 voiceless taps/trills;
- 59 approximants;
- 65 fricatives.

The 527 total is the sum of those four broad classes. Within the fricative class, the narrative reports 57 voiced and 7 voiceless, while Table 4 speaker counts sum to 57 voiced and 8 voiceless. The one-token discrepancy remains unresolved and is preserved as reported. The repository field name labels the 527 count as reading tokens; this snapshot does not independently reassign that label to another style or infer a denominator.

## What this does not complete

- No joint speaker × lexical item × style table exists.
- No per-item denominators or token-level measurements are recovered.
- No coda labels, vowel series, syllable parses or lexical Khmer spellings are inferred from the source romanization.
- The 41-item list is a bounded /CrV/ sample, not a full vowel × coda inventory.
- No project IPA gold, Ukrainian adaptation, runtime /r/ selection or deletion rule is added.

The crosswalk is therefore a useful and testable lexical join over existing published marginals, not a substitute for the CC BY 4.0 DataShare production CSV/audio archive. The archive remains unacquired; its schema and speaker/item/style keys remain uninspected.
