# Khmer positional onset evidence registry

Status: `PARTIAL_SPECIALIST_REFERENCE_REGISTER`.

The machine-readable register at `data/khmer-positional-onset-evidence.json` records the 33 existing consonant onset hints already present in `data/khmer/consonants.json`. Each entry identifies its Unicode character, onset-only position, current IPA hint, fallback rule ID, specialist-reference locator, and review/profile status.

## Evidence scope

The current source is Richard Ishida's *Khmer (Cambodian) Orthography Notes*, specifically the **Basic consonants** table and the row for each character. This is a specialist descriptive reference, not a primary acoustic study and not independent adjudication for the project's Phnom Penh careful-citation profile. The registry therefore explicitly marks every entry `NOT_INDEPENDENTLY_REVIEWED` and `NOT_ADJUDICATED_FOR_PROJECT_PPH_PROFILE`.

The register mirrors existing inventory values; it does not introduce or independently validate any IPA value. It is not consumed by the runtime. Tests enforce exact parity with `consonants.json` so the evidence record cannot silently drift from the current onset inventory.

## Strict use boundary

- Allowed use: the existing separate `PROVISIONAL_ONSET_PREVIEW_ONLY` path.
- Not allowed: canonical IPA/Ukrainian promotion, accuracy or supported-coverage scoring, coda/cluster realization, vowel or tone inference, or complete-syllable output.
- This source does not establish the pronunciation of subscripts, COENG clusters, codas, vowels, or tone.
- A primary phonetic source, qualified target-profile review, and independent adjudication remain required before promotion or expansion.

## Acceptance status

- Registry and schema: implemented.
- Inventory parity and non-promotion contract tests: implemented.
- Primary phonetic evidence and target-profile adjudication: outstanding.
- Broader vowel/subscript/COENG fallback: still blocked.

This closes only the evidence-container portion of the previously TODO positional registry. The overall positional evidence task remains PARTIAL, not DONE_VERIFIED.

## Exact-locator confidence gate — 2026-11-21

The browser and Python confidence tiers now require an exact per-unit source locator plus an evidence ID registered in `data/khmer/sources.json` with a pronunciation-capable status. The R12A examples for U+1780 `ក` /kɑː/ and U+1782 `គ` /kɔː/ are locatable at §Consonant registers, lines 237–243, and §Inherent vowels, lines 258–266. These two examples can reach B as provisional outputs; this does not promote the full 33-row consonant registry.

The R12A page has an internal class-list conflict for `ឆ`: the Onsets table places it in the ɑ-class (lines 1158–1160), while Basic consonants places it in the ɔ-class (lines 1181–1187). The existing `ឆ` inherent-vowel fallback remains C and is not used as a B example pending reconciliation. The broader positional onset registry remains PARTIAL.


## Bounded COENG cluster-onset extension — 2026-12-15

The registry above remains the 33-character basic-onset inventory. A separate machine-readable registry, data/khmer/coeng-onset-candidates.json, now records ten exact base+COENG+subscript onset pairs shown with IPA-oriented transcriptions in Richard Ishida's Khmer Orthography Notes: ក្ដ, ឆ្ក, ធ្ម, ផ្ស, ក្រ, ក្ប, ភ្ល, ឆ្វ, ក្ល and ច្រ. The registry records the complete cited example, the onset portion extracted from it, an exact source locator and the source's CC-BY-4.0 status.

Python and browser fallback paths consume these pairs only as PROVISIONAL onset-cluster previews. They do not infer a vowel, coda, complete syllable, lexical stress or profile-specific realization. The canonical IPA field remains unresolved; typed IPA carries the unresolved tail and source provenance. Unregistered pairs retain the existing base-onset-only preview. The registry is deliberately not a Cartesian rule over all Unicode 18 subscript targets.

Acceptance update:
- Exact source-located cluster-pair registry, schema, Python/browser parity and negative controls: DONE_VERIFIED by PR #602; exact-head and post-merge main Quality, browser, shared IPA, khPOS and Rust comparison checks passed. Post-merge Pages build/deploy also passed.
- General COENG/subscript phonology, cluster-conditioned vowel/register behavior, codas and complete profile-matched IPA: PARTIAL / TODO.
- No independent pronunciation accuracy or gold claim is introduced.


## COENG subscript register resolution — 2026-12-15

Richard Ishida's “Stacks and registers” section states that when a base consonant and subscript belong to different registers, the following vowel normally takes the subscript's register. Eight explicit exceptions retain the first consonant's register: ង, ញ, ន, ម, យ, រ, ល, វ (source lines 1053–1058; source URL: https://r12a.github.io/scripts/khmr/km.html).

The Python and browser structural analyzers now implement this as a register-series rule for exactly one consonant subscript and no register shifter. This resolves only the first/second series used by later vowel interpretation; it does not assign vowel IPA, complete syllable IPA, coda realization, or Ukrainian output. Multi-subscript clusters remain EVIDENCE_LIMITED with the base register retained rather than guessing which stack element controls the vowel. Source provenance is attached as r12a-orthography.

- R-COENG-SUBSCRIPT-REGISTER: ANALYSIS_DEPENDENT (source-scoped contextual rule).
- Positive cross-register probes: synthetic ក្គ and គ្ក verify the general subscript rule without asserting lexical attestation.
- Exception probes: all eight source-listed exceptions are covered.
- Negative/uncertainty probe: កន្ត្រៃ remains unresolved for multiple-subscript register.
- Python and JavaScript parity is covered through the structural parity fixture and direct contract tests.

This closes the previously missing one-subscript register-selection behavior, not the full Khmer vowel × register × coda matrix. Independent IPA gold/audio adjudication remains deferred/out of scope.
