# Khmer — quantitative use of the existing acoustic aggregates

Date: 2026-12-17

This note derives simple descriptive contrasts from Chem (2020)'s aggregate duration values already recorded in `data/khmer/vowel-coda-acoustic-evidence.json`. It does not add measurements or imply coda-specific estimates.

## Source-reported sample and inventory

- 21 native Phnom Penh speakers were screened; four (two women) were retained for acoustic analysis.
- The acoustic set contains 61 lexical items and three planned formal-reading repetitions per item: 732 planned target productions. The paper does not report the actual analyzed token count.
- The paper reports 21 monophthong categories (10 long, 11 short) and 13 diphthong categories (10 long, 3 short). The article's inventory is source-reported; the exact 61-item word-to-vowel/register/coda mapping is not published.
- /i/ is discussed as omitted from the acoustic sample because reliable sample words were difficult to find, although it also appears in the Methods inventory. This internal source inconsistency remains explicit.

## Category-level duration values and derived contrasts

| Category | Source-reported mean duration |
|---|---:|
| Short monophthong | 76 ms |
| Long monophthong | 204 ms |
| Short diphthong | 130 ms |
| Long diphthong | 215 ms |

Descriptive differences calculated directly from those four category means:

- Long minus short monophthong: **128 ms**; ratio **2.68×**.
- Long minus short diphthong: **85 ms**; ratio **1.65×**.
- Long diphthong minus long monophthong: **11 ms**.
- Short diphthong minus short monophthong: **54 ms**.

These are comparisons of the paper's category-level aggregate means only. They are not paired speaker/item contrasts, confidence intervals, coda effects, or phonemic length evidence. The paper separately states that closed syllables are generally shorter and that final consonants can affect vowel-nucleus quality and length, but it does not provide per-coda estimates or the underlying token rows needed to estimate those effects.

## Coda and profile limits

- /h/, /k/ and /ʔ/ are mentioned in the paper's discussion of short-diphthong distribution in closed syllables; this does not provide an exhaustive coda × vowel × series matrix.
- The study distinguishes its Phnom Penh sample from an undefined single homogeneous "Standard Khmer" target. Its dialect-sensitive examples include contrasts maintained in a broader Standard Khmer analysis but neutralized in the studied Phnom Penh variety.
- The 61-item acoustic sample is not a complete lexical list, and unfamiliar-word substitutions are reported without a count or item mapping.
- No per-token F1/F2/duration rows or speaker × item × coda values are published in the inspected article.

## Use in the project

Keep these values as source-reported acoustic aggregates for the Phnom Penh profile. They may guide annotation priorities and prevent unsupported assumptions about quantity, but they must not be converted into:
- a universal short/long vowel rule;
- a coda-conditioned duration predictor;
- a full Standard Khmer inventory;
- project IPA gold or Ukrainian adaptation.

**Status:** useful aggregate evidence is extracted and quantified; the vowel × coda lexical/acoustic cross-product remains PARTIAL.
