# Khmer vowel × consonant-series × coda evidence matrix — 2026-11-01

**Profiles:** modern Standard Khmer is not treated as a single self-evident spoken variety. Phnom Penh acoustic evidence and specialist orthographic mapping are separate evidence layers. This is not an adjudicated lexical corpus.

## 1. Orthographic class and inherent-vowel matrix

Richard Ishida's specialist Khmer Orthography Notes (updated 27 April 2026) describe two consonant classes, ɑ-class and ɔ-class. Khmer is non-tonal; class determines vowel-sign selection, while stress, vowel harmony and register-shifter diacritics may also affect output.

| Orthographic input | ɑ-class output | ɔ-class output | Evidence / qualification |
|---|---|---|---|
| Inherent vowel | /ɑː/ | /ɔː/ | Ishida: ក /kɑː/ vs គ /kɔː/ |
| Base consonant + U+17B8 ី | /əj/ | /iː/ | Explicit Ishida class-comparison example |
| Base consonant + U+17B6 ា | /aː/ | /iə/ | Explicit Ishida class-comparison example |
| U+17B7 ិ | /e/ or /ə/ in specified a-class contexts | /i/; stressed syllables may show following glottal closure | Ishida plain-vowel mappings; context-sensitive |
| U+17B9 ឹ | /ə/ | /ɨ/ | Ishida plain-vowel mappings |
| U+17BA ឺ | /əɨ/ | /ɨː/ | Ishida plain-vowel and rhyme mappings |
| U+17C2 ែ | /ae/ | /ɛː/ | Ishida vowel mappings |
| U+17BC ូ | /ou/ | /uː/ | Ishida vowel mappings |
| U+17C4 ោ | /ao/ | /oː/ | Ishida vowel mappings |
| U+17D0 ័ | /a/ in listed a-class environment | coda-conditioned outcomes include /ɨj/ or /oə̆/ in listed o-class environments | Ishida diphthong/rhyme mappings; not one sign/one sound |

Reference: Richard Ishida, [Khmer Orthography Notes](https://r12a.github.io/scripts/khmr/km.html), sections “Consonant registers,” “Post-consonant vowels,” “Diphthongs and rhymes,” “Vowel length,” and “Codas.” The page explicitly identifies stress, vowel harmony and register shifters as additional factors.

## 2. Phnom Penh acoustic vowel inventory: source-reported, not gold

Chem Vatho (2020), “The Standard Khmer vowel system: An acoustic study,” Insight: Cambodia Journal of Basic and Applied Research 2(2), 93–121, [full text PDF](https://www.cjbar.rupp.edu.kh/index.php/cjbar/article/download/36/32), supplies a bounded acoustic dataset.

| Dimension | Reported result | Locator | Limitation |
|---|---|---|---|
| Monophthongs | 21 source-reported categories: 10 long and 11 short | pp. 103–109 | Lexical gaps; some categories omitted from sample |
| Diphthongs | 13 source-reported categories: 10 long and 3 short | pp. 98–105, 110–112 | Earlier analyses differ; retain author's transcription convention |
| Speaker selection | 21 native speakers screened; four selected for acoustic analysis (two female), ages 20–50 | pp. 104–105 | Four-speaker Phnom Penh sample |
| Lexical materials | 168 items in initial screening; final analysis used 61 items, three formal-reading repetitions | pp. 104–105 | Not all phonological contrasts/codas covered |
| Series/register | First-register vowels reported lower/more open and more diphthongized than second-register vowels | abstract and pp. 96–101 | Historical breathy/modal labels are not automatically current phonation |
| Coda effect | Final consonants may modify vowel quality and length; closed syllables generally shorter | pp. 108–112 | No complete coda × series × vowel × length cross-table |
| Short diphthongs | Reported especially in closed contexts such as /-h, -k, -ʔ/ | pp. 110–111 | Source-reported sample, not exhaustive legality rule |

The paper states that “Standard Khmer” has no clear-cut definition and distinguishes Standard Khmer from Phnom Penh speech (pp. 93–96). It reports an acoustic inventory, not a complete lexeme-by-lexeme series × coda matrix. Its IPA-like symbols are the authors' transcription, not project gold.

## 3. Coda inventory and nucleus interaction

| Coda/environment | Evidence-supported statement | State |
|---|---|---|
| Final oral stops /p,t,k/ | Common codas; final realization differs from onset and has no following inherent vowel | SOURCE_REPORTED |
| Final nasals /m,n,ɲ,ŋ/ | Common coda classes; exact preceding-vowel effects need lexical/acoustic rows | SOURCE_REPORTED / PARTIAL |
| Final lateral /l/ | Included among common coda consonants in Ishida's summary | SOURCE_REPORTED |
| U+17C6 ំ | Represents final /-m/ and affects the vowel nucleus | SOURCE_REPORTED |
| U+17C7 ះ | Represents final /-h/ and affects the vowel nucleus | SOURCE_REPORTED |
| U+17CB ់ | Shortens the preceding vowel in the described use | SOURCE_REPORTED |
| Short diphthongs before /-h,-k,-ʔ/ | Reported in Chem's Phnom Penh sample | ACOUSTIC_SAMPLE |
| Every coda × every series × every vowel | No exhaustive source-backed cross-product located | NOT_ESTABLISHED |

Unicode and Ishida describe orthographic representation and mapping logic; Chem supplies a small acoustic sample. Neither source licenses extrapolating all outcomes to every final consonant.

## 4. /r/-loss is a separate profile/style matrix

Wayland & Guion (2005), Mon-Khmer Studies 35:55–82, [full paper](https://rilca.mahidol.ac.th/documents/PublicationMultimedia/MonKhmer/Vol35/wayland2005sound.pdf), compare 20 obstruent+/r/ lexical items from two male Phnom Penh speakers, three repetitions per item in careful-reading and colloquial styles. They report /r/ loss in colloquial tokens, onset aspiration, falling–rising F0 and vowel changes. This supports a conditioned Phnom Penh colloquial pathway, not universal deletion.

Kirby (2014), [Journal of Phonetics DOI](https://doi.org/10.1016/j.wocn.2014.02.001), adds production/perception evidence involving f0, aspiration/VOT, voice quality and vowel quality. Keep cues separate.

## 5. Required future row fields

| Field | Meaning |
|---|---|
| profile | Standard/Phnom Penh/other named variety |
| base_consonant_class | ɑ-class or ɔ-class, including shifter state |
| vowel_sign_sequence | Exact normalized Unicode sequence |
| stress | stressed / unstressed / unknown |
| harmony_context | preceding/following syllable class and trigger |
| nucleus_phonemic | source-backed phonemic value |
| nucleus_phonetic | measured/transcribed surface realization |
| length | short/long and measurement where available |
| coda | phonological coda, distinct from written final grapheme |
| source_locator | page/table/word/audio ID |
| evidence_status | SOURCE_REPORTED, ACOUSTIC_SAMPLE, CONFLICTING, NOT_ESTABLISHED, ADJUDICATED_GOLD |

**Status:** PARTIAL. A class-to-vowel mapping baseline and bounded Phnom Penh acoustic inventory are available. Full contextual cross-table, multi-speaker lexical evidence and independently adjudicated IPA remain outstanding. No gold labels or unverified engine rules were added.


## 6. Dialect-sensitive contrast probes from Chem (2020)

The article provides concrete examples showing why a Phnom Penh matrix cannot be silently generalized to Standard Khmer:

| Contrast | Standard Khmer analysis reported by Chem | Phnom Penh realization reported | Consequence |
|---|---|---|---|
| /tiɜ/ vs /tiət/ | Two vowel distinctions are maintained | One /tiɜ/ realization in the studied PP variety | Profile-specific diphthong/rime mapping |
| /eː/ vs /ɛe/ | Distinct in the Standard Khmer analysis | No distinction in the studied PP variety; both realized /eː/ | Do not reuse PP output for every Standard Khmer lexical item |
| /i/ | Primarily Sanskrit/Pali loan vocabulary in the author's account | Omitted from the acoustic sample because reliable sample words were unavailable | Mark the cell as source-discussed but not acoustically sampled |

The paper also notes that the 61-item sample did not cover every nucleus/context and that some vowel samples were substituted from other words or sentences where lexical familiarity caused gaps (pp. 104–106). These limitations are material to any future training split or gold selection.


## 7. Chem (2020) source-transcribed inventory (verbatim notation)

The article's conclusion lists the following 21 monophthong categories and 13 diphthong categories (pp. 114–115). These are retained in the author's transcription, not normalized to a project IPA convention:

- **Monophthongs (21):** /iː, i, ɨː, ɨ̆, uː, ŭ, eː, e, ɛː, ɛ, aː, a, ɘː, ɘ, oː, o, ɔː, ɔ, ɒː, ɒ, ɜ/.
- **Diphthongs (13):** /iɜ, ɨɜ, uɜ, aɛ, aɜ, aɔ, oa, ɛe, oʊ, ɜɘ, ĭɜ, ŭɜ, ɛ̆a/.

The author classifies 10 long and 11 short monophthongs, and 10 long and 3 short diphthongs. The article also notes that /i/ is primarily associated with Sanskrit/Pali loan vocabulary and was not represented in the acoustic sample. This inventory is therefore SOURCE_REPORTED, while the actual acoustic sample coverage is narrower. It must not be copied into gold.tsv or treated as a universal Standard Khmer inventory without expert reconciliation.


## 8. Expanded Ishida phone-to-grapheme reference table

The following is a structured extraction of Ishida's “Vowel sounds mapped to characters” table (sections “Plain vowels” and “Diphthongs and rhymes,” source lines 501–945). IPA-like values are copied as Ishida's transcription; Unicode code points identify the written sequence. The table is a reference mapping, not a claim that every row is phonemic or acoustically validated in every dialect.

| Ishida transcription | Class | Grapheme sequence / context |
|---|---|---|
| /i/ | ɔ-class | U+17B7; followed by glottal stop in stressed syllables, not unstressed |
| /iː/ | ɔ-class | U+17B8 |
| /ɨ/ | ɔ-class | U+17B9; also independent-vowel forms; 17B9 has a before-1799 exception |
| /ɨː/ | ɔ-class | U+17BA |
| /u/ | ɔ-class | U+17BB; stressed syllables may have following glottal stop |
| /uː/ | ɔ-class | U+17BC |
| /e/ | ɑ-class | U+17B7; stressed syllables may have following glottal stop |
| /eː/ | ɔ-class | U+17C1; stressed syllables may have following glottal stop |
| /o/ | ɑ-class | U+17BB; stressed syllables may have following glottal stop |
| /oː/ | ɔ-class | U+17C4; stressed syllables may have following glottal stop |
| /ə/ | ɑ-class | U+17B7; U+17B9; U+17C1 before palatals |
| /əː/ | ɑ-class | U+17BE |
| /ɛː/ | ɔ-class | U+17C2 |
| /ɔː/ | ɔ-class | inherent vowel |
| /a/ | ɑ-class | U+17D0; or U+17B6 + U+25CC + U+17CB |
| /aː/ | ɑ-class | U+17B6 |
| /ɑ/ | ɑ-class | U+17CB after an inherent a-series vowel |
| /ɑː/ | ɑ-class | inherent vowel |
| /iə/ | ɔ-class; also both classes | U+17B6; or U+17C0 in a/ɔ-class environments |
| /ih/ | ɔ-class | U+17B7 + U+17C7; or U+17C1 + U+17C7 |
| /ɨə/ | both classes | U+17BF |
| /ɨj/ | ɔ-class | U+17D0 + U+1799; or U+17C3 |
| /ɨw/ | ɔ-class | U+17BC + U+179C; or U+17C5 |
| /uə/ | both classes | U+17BD |
| /uə̆/ | ɔ-class | U+17CB after inherent series-2 vowel, before a non-labial final |
| /uə̆h/ | ɔ-class | U+17C4 + U+17C7 |
| /uh/ | ɔ-class | U+17BB + U+17C7 |
| /um/ | ɔ-class | U+17BB + U+17C6; or U+17C6 |
| /ei/ | ɑ-class | U+17C1 |
| /eə̆/ | ɔ-class | U+17D0 before velar finals; or U+17B6 + U+25CC + U+17CB before velar finals |
| /eə̆ʔ/ | ɔ-class | U+17C0 |
| /eh/ | ɑ-class | U+17B7 + U+17C7; U+17C1 + U+17C7; or U+17C2 + U+17C7 |
| /eə̆h/ | ɔ-class | U+17C7 |
| /eə̆ŋ/ | ɔ-class | U+17B6 + U+17C6 + U+1784 |
| /ou/ | ɑ-class | U+17BC |
| /oə̆/ | ɔ-class | U+17D0 before non-velar finals; or U+17B6 + U+25CC + U+17CB before non-velar finals |
| /oə̆m/ | ɔ-class | U+17B6 + U+17C6 before non-velar finals |
| /oh/ | ɑ-class | U+17BB + U+17C7 |
| /om/ | ɑ-class | U+17BB + U+17C6 |
| /əɨ/ | ɑ-class | U+17BA |
| /əj/ | ɑ-class; also ɔ-class | U+17B8; or U+17B7 + U+1799; standalone U+17A5/U+17A6 |
| /əw/ | ɑ-class | U+17BC + U+179C; standalone U+17AA |
| /əh/ | ɑ-class | U+17B9 + U+17C7; or U+17BE + U+17C7 |
| /ɔə/ | ɔ-class | U+17D0 + U+179A |
| /ae/ | ɑ-class | U+17C2; standalone U+17AF |
| /aə/ | ɑ-class | U+17BE |
| /ao/ | ɑ-class | U+17C4; standalone U+17A7/U+17B1/U+17B2 |
| /aj/ | ɑ-class | U+17D0 + U+1799; U+17C3; standalone U+17B0 |
| /aw/ | ɑ-class | U+17C5; standalone U+17B3 |
| /aʔ/ | ɑ-class | U+17C0 |
| /ah/ | ɑ-class | U+17C4 + U+17C7; or U+17C7 |
| /am/ | ɑ-class | U+17B6 + U+17C6; or U+17C6 |
| /ɑm/ | ɑ-class | U+17C6 |
| /ɑŋ/ | ɑ-class | U+17B6 + U+17C6 + U+1784 |

### Interpretation rules and unresolved cells

- Stress is part of the mapping: Ishida explicitly notes following glottal closure for some vowels in stressed syllables but not unstressed syllables.
- Coda-conditioned sequences are not interchangeable: the table distinguishes velar vs non-velar finals, labial vs non-labial finals, and U+17C6 /m/ vs U+17C7 /h/.
- Vowel harmony and register-shifter state can change the expected series; conjunct stacks may cause the following vowel to be determined by the subscript consonant, with listed exceptions.
- The table is a specialist orthographic mapping. Chem's four-speaker Phnom Penh acoustic sample remains a separate evidence layer. No row is promoted to project gold or a deterministic engine rule until the lexical item, profile, coda, stress and source/audio evidence are independently adjudicated.

## 9. Phonotactic scope and prohibited-structure classification

The following claims must remain in separate evidence classes:

| Structure claim | Classification | Evidence | What must not be inferred |
|---|---|---|---|
| Major syllables have no coda clusters | Candidate phonological restriction | Nacaskul (1978), pp. 187–188 | Does not imply all written coeng sequences are onset clusters or that chained codas are absent |
| Short nuclei do not occur in open major syllables | Major-syllable distribution | Nacaskul (1978), pp. 185, 188–189 | Does not automatically apply to minor types or all contemporary profiles |
| Minor A: /r/ only in second cluster position; short /ə, ɔ/; no coda | Minor-type restriction | Nacaskul (1978), pp. 187–189 | Not a global ban on /r/ clusters or short vowels |
| Minor B: single onset; restricted short nucleus; nasal coda | Minor-type restriction | Nacaskul (1978), pp. 187–190 | Not a global coda inventory |
| Up to two coengs before the vowel | Orthographic encoding limit | Unicode L2/22-290, pp. 9–10 | Not a phonological maximum of two onset consonants |
| Coeng chaining can make orthographic units diverge from phonetic syllables | Orthographic/phonetic segmentation distinction | Unicode L2/22-290, pp. 9–10; Ding et al. (2018), pp. 181–183 | Do not treat each Unicode/visual unit as one phonetic syllable |
| PPK low-F0 group includes /r>h/ forms and voiced-onset disyllables | Profile-specific prosodic evidence | Mam et al. (2025), five speakers, 50 words | Not a universal Khmer tone rule and not evidence for a grapheme-to-tone mapping |

The Nacaskul restrictions are historical source reports, not yet independently confirmed for every current Phnom Penh careful-citation environment. The Sak-Humphry 2025 publisher preview is not used to settle codas because its excerpt contradicts itself about /r/. No new vowel/coda matrix cell is promoted to adjudicated gold.


## 10. Machine-checked evidence-register contract — 2026-11-20

The canonical source-indexed example register is `data/khmer/vowel-context-register.json`. Its structural contract is now defined in `schemas/khmer-vowel-context-register.schema.json` and exercised by `tests/test_khmer_vowel_context_schema.py`.

The test checks both schema conformance and cross-record invariants:

- each case ID is unique;
- each `ipa_source` and any explicit alternative source resolves to `sources`;
- `evidence_level` and `status` agree;
- no case is labelled `ADJUDICATED_GOLD`;
- conflicting source analyses keep `ipa` and Ukrainian adaptation null and retain `ukrainian_status = NOT_ESTABLISHED`.

This is a data-integrity gate only. It does not validate the correctness of a source transcription, infer missing vowel values, or promote any source-attested example to a runtime rule. The generated coverage report remains the narrower dependent-sign × consonant-series inventory. The full contextual matrix still needs independently source-located lexical rows for series × vowel sequence × coda × syllable type × length × stress/harmony/profile, specialist review, and eventually independent adjudication.


## 11. Exact-head schema verification — 2026-11-20

The contextual evidence-register schema and tests passed on PR head `45fc31321d3628aa5afb61892802a8f9f20b3eb1`:

- Quality [44721843510](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/44721843510): SUCCESS — 446 Python tests + 70 subtests, web checks and production build.
- Chromium [44721843530](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/44721843530): SUCCESS.

This closes the schema/integrity subtask only. The report still covers dependent vowel sign × consonant series, not the full contextual matrix. No source evidence, IPA value, lexical label or gold item was added. The canonical completion register records `KHMER-VOWEL-REGISTRY-SCHEMA-001 = DONE_VERIFIED`; the broader contextual matrix remains PARTIAL.


## 9. Machine-readable case-level contextual evidence — 2026-11-20

The generated `reports/khmer-coverage-audit.json` and byte-identical public report now include `contextual_vowel_evidence`, built directly from `data/khmer/vowel-context-register.json`. This adds a case-level view of exact dependent-vowel sequences, base consonant class, subscripts, register-shifter marker, orthographic coda marker, source transcription, source ID/role and explicit length marks.

This extension deliberately does **not** claim to complete the requested cross-product. Current registry rows do not consistently identify spoken profile, phonological syllable type, phonological coda identity, measured vowel duration, stress or harmony context. These remain explicit gaps. An absent IPA length mark is not interpreted as short; an orthographic final sign is not silently converted into a phonological coda; source transcription conventions are preserved verbatim. Conflicting source cases remain null at the single-value IPA field.

The report's `cross_product_assessment.status` is therefore `NOT_ESTABLISHED`. The next data-collection acceptance criterion is to add source-located rows only where the source directly records the relevant context, with source convention/profile and locator preserved. Do not populate cells by analogy. Tests assert these no-inference boundaries and generated-artifact parity.

## Latest mainline verification — 2026-11-20

The source-backed case inventory and dashboard remain integrated. Exact main HEAD `e5ea08e9bc0c9828b5da29cbd6ecb06d6e054ee0` passed Quality [44734864422](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/44734864422), browser smoke [44734864454](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/44734864454), and Pages/deploy [44734864513](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/44734864513). These checks validate engineering reproducibility and deployment, not phonological completeness or transcription accuracy.


## Contextual vowel research continuation — 2026-11-21

See docs/research/KHMER-CONTEXTUAL-VOWEL-AND-LEXICAL-SEGMENTATION-RESEARCH-UPDATE-2026-11-21.md. Chem's Phnom Penh acoustic sample, Minegishi's series/coda analysis, Kirby's cluster and laryngeal work, Mam et al.'s bounded five-speaker/50-word pitch study, Woźnica's geographically uneven 80-speaker sample, and Henderson's non-Phnom-Penh speaker are distinct evidence strata. They must not be collapsed into a single complete vowel inventory or a grapheme-to-tone rule. The contextual matrix remains PARTIAL until source-located lexical rows include profile, task, syllable type, coda, length, stress/harmony and acoustic context. No new IPA or runtime rule is added by this continuation.

## Tier-B source-locator gate — 2026-11-21

The runtime no longer treats any non-empty `evidence` array as sufficient for tier B. B requires a per-unit exact source locator, a registered pronunciation-capable source ID, successful IPA → Ukrainian adaptation and lexical-target agreement when a lexical Ukrainian reference is supplied. Current B units are `ក`, `គ`, `ខ្មែរ`, `ភាសា`, `ភ្នំពេញ`, `កម្ពុជា`, and `ខ្ញុំ`. The phrase `ភាសាខ្មែរ` remains a compositional hypothesis at C; `ឆ` remains C because the R12A page conflicts on its register class. This does not close the wider contextual vowel × series × coda matrix, which remains PARTIAL.

## Post-merge final verification — 2026-11-21

- **DONE_VERIFIED (main):** final runtime/evidence-gate commit `7c47d56b91d132a1ce1c26e8f46e23372a6f5cd2`, following merged PR #498 (exact registered source-locator gate) and PR #499 (Wiktionary historical-IPA and rights caveat correction).
- **DONE_VERIFIED (Quality):** main run `44936590289` SUCCESS — 448 Python tests + 70 subtests, including independent IPA gold-corpus structure validation, source-locator tier tests, Node web checks and site build.
- **DONE_VERIFIED (browser):** main Chromium run `44936590230` SUCCESS — 23 browser tests, including B-tier locator visibility and C-tier phrase/conflict cases.
- **DONE_VERIFIED (deployment):** Pages run `44936590276` SUCCESS — production build, Chromium exercise, GitHub Pages deploy and deployed runtime asset smoke test all passed. Public beta: https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System-/
- **DONE_VERIFIED (diagnostic only):** optional Phonemizer run `44936590367` SUCCESS — 6/6 outputs, 0 failed outputs, 2 strict source-string matches and 6 limited-notation-normalized matches. Independent gold count is 0 and accuracy is null; do not describe these counts as accuracy.
- **Current evidence boundary:** B applies to `ក`, `គ`, `ខ្មែរ`, `ភាសា`, `ភ្នំពេញ`, `កម្ពុជា`, and `ខ្ញុំ`, with exact source locators and adapter/lexical-reference agreement. `ភាសាខ្មែរ` remains C (compositional phrase without phrase-level source); `ឆ` remains C (R12A internal register-list conflict). No A-tier units or independent gold rows exist.
- **Remaining:** contextual vowel-series × coda coverage, lexical segmentation, independent Phnom Penh IPA convention/adjudication, and independent gold remain PARTIAL/DEFERRED. Accuracy is NOT_ASSESSED.


## 12. Contextual phonology evidence update — 2026-11-24

This section consolidates the current public-source and full-text review into context dimensions. It deliberately does not turn every finding into a runtime G2P rule. The corresponding machine-readable entries are in `data/khmer/vowel-context-register.json` under `context_dimensions` (PPH-CTX-001–010), validated by the schema and tests.

| Dimension | Evidence and exact scope | Evidence status | Runtime consequence |
|---|---|---|---|
| Consonant class/register × vowel sign | Ishida gives four explicit open-syllable examples: ក /kɑː/, គ /kɔː/, កី /kəj/, គី /kiː/, កា /kaː/, គា /kiə/ (Khmer Orthography Notes, §§Consonant registers/Inherent vowels, lines 235–266). Register shifters are separately described. | SOURCE_ATTESTED_NOT_GOLD; specialist synthesis, not a balanced PP acoustic experiment | Retain exact example fixtures and their source locators. No universal sign×series table is inferred from four examples. |
| Cross-syllable vowel harmony | In two-syllable words, second syllables beginning with ង ញ ណ ន ម យ ឡ ល រ វ may take the first syllable's vowel class; exceptions are explicitly noted (Ishida, §Vowel harmony, lines 247–257). | SOURCE_REPORTED_WITH_EXCEPTIONS | Harmony must be lexical/contextual. Do not permanently rewrite the underlying consonant class or treat the list as exception-free. |
| Stress and weak syllables | Ishida's mapping legend states that several vowels are followed by glottal closure in stressed syllables but not unstressed (lines 491–496 and individual entries 503–615). Many bisyllables have an unstressed first syllable realized as schwa in colloquial speech, but compounds may differ (§Phonetic syllables, lines 201–209). Chem's PP experiment deliberately placed words in a frame to reduce sentence-stress effects, but reports unnatural word stress and lexical gaps (2020, pp. 104–106). | SOURCE_REPORTED_NOT_EXPERIMENTALLY_VERIFIED for the broad rule; bounded PP method evidence | Stress and lexical/prosodic structure are required inputs for a surface-phonetic layer. Do not inject schwa or glottal closure from spelling alone. |
| Coda marks and coda place | U+17C6 / U+17C7 represent /-m/ and /-h/ and affect the nucleus; U+17CB shortens the preceding vowel (Ishida, §§Nikahit and reahmuk, lines 325–347). Some ɔ-class U+17D0 rhymes are explicitly split by velar vs non-velar finals (/eə̆/ vs /oə̆/, lines 777–826). | SOURCE_REPORTED_CONTEXT_DEPENDENT | Nucleus and coda must be analyzed jointly; these examples justify explicit context fields, not a complete coda×vowel cross-product. Added exact source-located but IPA-unresolved cases KHV-010–014: ពាម/ពាំ (17B6 with consonant coda vs NIKAHIT), ខាត/ខាត់ (BANTOC shortening), and ជ័រ (17D0 + final រ → ɔə). The cited passages do not give full word-level IPA for these examples, so their IPA and Ukrainian fields remain null. |
| Open vs closed syllable / duration | Chem (2020) reports 21 speakers screened, then four selected Phnom Penh speakers (two female), 61 lexical items, three formal-reading repetitions (pp. 104–105). Closed syllables are usually shorter; coda can modify vowel quality/length; short diphthongs are reported in closed /-h, -k, -ʔ/ contexts (pp. 108–112). | BOUNDED_ACOUSTIC_SAMPLE | Treat closure as a material conditioning factor. Do not create coda-specific deterministic outputs without item-level matched evidence. |
| Profile-specific vowel mergers | Chem reports Standard Khmer /tiɜ/ vs /tiət/ but a single /tiɜ/ in the sampled PP variety; likewise /eː/ vs /ɛe/ are reported merged as /eː/ in PP (2020, pp. 98–100, 114–115). The paper stresses that “Standard Khmer” is not sharply defined and PP speech varies. | BOUNDED_PROFILE_SPECIFIC_REPORT | Keep these as profile-specific lexical probes, not global phoneme mergers. |
| Colloquial /r/-loss and vowel cues (preliminary study) | Wayland & Guion (2005) report aspiration/VOT, F0 and vowel-quality differences for two male PP speakers. The accessible account does not establish the wordlist size, repetition count or matched /CV/ and /ChV/ controls; these details are intentionally left unspecified (Mon-Khmer Studies 35, pp. 55–82; DOI 10.15144/MKSJ-35.55). | BOUNDED_STYLE_SPECIFIC_ACOUSTIC_SAMPLE | Treat as preliminary /CrV/-only evidence. Do not generalize to all codas, vowels or careful speech.
| Colloquial /r/-loss acoustic and perceptual cues | Kirby (2014) studied 20 PP speakers; four who consistently retained /r/ were excluded from acoustic analysis. The production design used 41 reading items × 3 repetitions and 15 colloquial variants × 3, yielding 2,664 tokens, of which 2,099 obstruent-onset tokens were analyzed. Colloquial /CrV/ shows lower F0, increased VOT, spectral-balance differences and low-vowel diphthongization. Perception experiments found F0 sufficient, with aspiration/breathiness as reinforcing cues; F1/F2 changes were not a reliable lexical cue (Journal of Phonetics 43, pp. 69–85, §§3–5; DOI 10.1016/j.wocn.2014.02.001). | BOUNDED_ACOUSTIC_PERCEPTUAL_SAMPLE | Keep as a separate colloquial profile. Do not turn low-vowel diphthongization into a universal vowel rewrite or tone mark; it is an /r/-conditioned style effect and vowel-height manipulation was not a reliable perceptual cue. |
| Pitch and syllable structure | Mam, Pittayaporn & Maspong (2025) use 50 words, five native speakers (2M/3F, ages 20–25), three repetitions in PPK and SK. F0 is measured on the stressed rime. PPK shows a lower group for r>h onsets and voiced-onset disyllables; authors interpret the separation as possible phonologized high/low pitch (pp. 139–143, §§2–4; DOI 10.21437/TAI.2025-29). | RECENT_BOUNDED_PROSODIC_EVIDENCE | Keep F0/pitch in a separate prosodic profile layer. The study does not measure vowel formants or voice quality and does not license a general grapheme-to-tone rule. Its stressed disyllabic r>h items use a single [r] onset; the authors explicitly call for more cluster-onset words to test that environment (§4, p. 142). |
| Orthographic vs phonetic syllable/coda parse | Unicode L2/22-290 (§§Orthographic Syllable Structure/Coengs, pp. 9–10) describes coeng as onset cluster or syllable chaining; Ishida documents unmarked vowel absence and ambiguous parses (lines 1095–1115). | ORTHOGRAPHIC_STRUCTURE_ESTABLISHED_PHONETIC_PARSE_CONTEXTUAL | Resolve lexical segmentation and coda role before vowel realization. Ambiguous parses remain unresolved. |

### Source quality and conflict controls

- **Chem (2020) is useful but bounded.** Its abstract itself says Standard Khmer is not sharply defined (pp. 93–96); the four-speaker acoustic sample is small and selected, and the authors note unnatural stress, lexical familiarity gaps and substituted samples (pp. 104–106). Some reported duration values/units are internally inconsistent (pp. 111–115). We therefore use its reported context effects and dialect probes as source evidence, not gold labels or calibrated duration thresholds.
- **Do not collapse register, phonation and tone.** Ishida describes the consonant-class mechanism as vowel selection, not tone (lines 235–246). Chem reports first-register vowels as lower/more open and more diphthongized in its PP sample (pp. 114–115), but this is not an automatic instruction to add breathy-voice diacritics. Mam (2025) specifically measures F0 and finds pitch grouping; it does not measure vowel formants or voice quality.
- **Do not collapse PPK and Standard Khmer.** Chem's reported PP mergers are sample- and profile-specific. Wayland & Guion, Kirby and Mam address colloquial PPK effects with different methods and sample sizes; the engine's current selected profile is careful citation speech. A future colloquial profile must be versioned separately.
- **Do not transfer An Giang or Western Khmer rules.** The An Giang 2026 comparison and Western Khmer register studies are separate dialect evidence; they do not fill PPK cells.
- **IPA convention remains a separate decision.** Preserve source notation verbatim in evidence records. A source's /ɜ/, [ə], /iɜ/ or pitch notation must not be silently normalized into project phonemic IPA without a declared convention and profile.

### Ranked next engineering/research actions

1. Continue the source-indexed lexical register for the remaining 17C7 contexts, series-2 17D0 before velar vs non-velar codas, and stress-conditioned glottal closure. KHV-010–014 now record five exact coda/diacritic examples without inventing word-level IPA. Keep IPA null where the source gives only a rule description or contextual example without a complete token transcription.
2. Add positive and negative runtime tests for structure/context detection (coda identity, syllable type, stress unknown, harmony trigger/exception, careful vs colloquial profile) without enabling unsupported IPA output.
3. Only promote a context rule after at least one exact lexical source locator plus independent profile review; a single descriptive table is not enough for a universal rule.
4. Keep PPK F0/pitch as an explicit optional phonetic/prosodic annotation dimension. Before deterministic tonal output, require perception evidence and broader speaker/lexical coverage.
5. Build a future matched PP corpus across vowel × series × coda × syllable type × stress/style; record speaker metadata, token counts, raw audio locators and both phonemic and narrow phonetic transcription.

**Current status:** the contextual matrix is now more explicit and source-indexed (13 dimensions, 14 case records), but remains **PARTIAL**. This update improves evidence coverage and testability; it does not add any new deterministic vowel/coda/tone rule to the runtime, does not alter Ukrainian adaptation, and does not establish corpus-wide accuracy.


## Evidence expansion — REAHMUK, coda place and stress — 2026-11-24

### Newly source-indexed evidence

- **REAHMUK U+17C7 is nucleus-conditioned, not a detachable /h/ suffix.** Ishida's rhyme table records ɑ-class /eh/ for U+17B7+U+17C7, U+17C1+U+17C7 and U+17C2+U+17C7; /oh/ for U+17BB+U+17C7; and /ah/ for U+17C4+U+17C7 and bare U+17C7. For ɔ-class, the corresponding listed values include /ih/ for U+17B7+U+17C7 and U+17C1+U+17C7, /uə̆h/ for U+17C4+U+17C7, and /eə̆h/ for bare U+17C7. Exact source locator: *Khmer Orthography Notes*, vowel/rhyme mapping lines 721–804 and coda summary lines 1250–1265.
- **Coda place changes the listed ɔ-class rhyme for two specific spellings.** U+17D0 before velar finals is /eə̆/ and before non-velar finals /oə̆/; the same split is listed for U+17B6+U+17CB. U+17B6+U+17C6 before non-velar finals is separately listed as /oə̆m/. These are pattern-level mappings; the cited table does not provide a complete lexical cross-product or identify a balanced PP acoustic sample. Locator: lines 777–826.
- **Stress evidence has two distinct phenomena.** R12A marks several short-vowel correspondences as followed by glottal closure in stressed but not unstressed syllables (legend lines 491–496 and entries lines 503–615). It also says the first syllable of many bisyllabic words is typically unstressed and realized as schwa in colloquial speech, while compounds may differ (lines 201–209). These must not be collapsed into one blanket “unstressed = schwa” rule.
- **Acoustic scope check:** Chem (2020) studied four selected PP speakers and 61 lexical items × 3 in a formal carrier phrase. Open/closed duration and coda influence are described, but coda place/manner was not systematically modeled and stress was not an independent factor. Its reported /iɜ/ vs /iɜt/ example is bounded, not a general coda-place rule. Mam et al. (2025) measured F0 only in the stressed rime; it did not test REAHMUK, vowel quality, coda place, or stressed-vs-unstressed vowel differences.

### Implementation

- Added 15 pattern-level rows to `data/khmer/vowel-context-register.json` under `coda_pattern_observations`. They retain source IPA exactly, class and coda environment, source locators, profile limits, and null Ukrainian adaptation. These are not lexical words or gold rows.
- Added context dimensions PPH-CTX-011–013 for REAHMUK × class, U+17D0/BANTOC × coda place, and stress-conditioned glottal closure/weak-syllable reduction. Refined PPH-CTX-003 and PPH-CTX-004 with full-text limits.
- Extended the JSON schema, coverage generator and both generated report copies. The report exposes pattern observations separately from the 14 lexical case records; the 32-cell dependent-vowel × series matrix remains unchanged.
- Added schema and report regression tests for exact REAHMUK class contrasts, velar/non-velar differences, source resolution, and the prohibition on deriving Ukrainian output.

### Status

- `KHM-PHON-CONTEXT-EVIDENCE-001`: PARTIAL pending exact-head CI and review of generated report parity.
- `KHM-PHON-CONTEXT-001`: PARTIAL. These new pattern-level observations do not establish a full lexical cross-product or a runtime rule.
- No new deterministic IPA or Ukrainian runtime behavior was changed. No source pattern is promoted to independent gold or a Phnom Penh-specific acoustic fact.


## Lexical source examples — REAHMUK and coda-conditioned rhymes — 2026-11-24

- Added 20 source-located lexical examples to `lexical_coda_examples`: 12 from Huffman (1970), §VII.A.8, printed p.52 (including បះ /pah/, ប្រទះ /pratĕəh/, ជិះ /cih/, សេះ /seh/, នេះ /nih/, កោះ /kah/, គោះ /kŭəh/, ចង្កេះ /caŋkeh/), and eight from Ishida's *Khmer Block Notes* (including ពាក់ /pĕəʔ/, មាន់ /mŏən/, ល័ខ /lĕəʔ/, វ័ង /ʋŭəŋ/, ទ័ព /toə̆p/, ជ័រ /cɔə/).
- **Transcription boundary:** Huffman explicitly describe their own phonological transcription and the Standard Cambodian taught in schools/used by educated speakers; they explicitly distinguish Phnom Penh colloquial speech (printed pp.6–7). R12A's Block Notes state that transcription varies from broad to narrow phonetic and phonemic according to source availability. Therefore these source strings are stored as `source_phonological_transcription`, never copied into `ipa`; IPA and Ukrainian adaptation remain null pending convention/profile adjudication.
- The Huffman title page says its copyright claim ends in 1975 and the work thereafter enters the public domain; attribution is retained, and this project has not performed a separate legal rights opinion.
- Updated PPH-CTX-003, -011 and -012 with lexical source links and precise scope. The register now has 13 context dimensions, 15 pattern-level rhyme observations and 20 lexical source-transcription examples, while retaining the original 14 lexical case rows and 32-cell sign × series matrix.
- Schema, generator, both report copies and regression tests now expose the pattern and lexical layers separately. No runtime IPA or Ukrainian rule was promoted.


## Final evidence and verification update — 2026-11-24

### Source-attributed lexical evidence

- **20 lexical coda/REAHMUK examples** are now registered: 12 from Franklin E. Huffman's *Cambodian System of Writing and Beginning Reader* (1970; with assistance from Chhom-Rak Thong Lambert and Im Proum), plus 8 from Ishida's *Khmer Block Notes*. The earlier draft incorrectly named the 1970 source "Huffman & Jenner"; the attribution is corrected throughout the registry, reports, tests, handoff and PR.
- **3 lexical stress-marker examples** from Huffman 1970 are separately registered: ស្រៈ /sraq/, ធុរៈ /thureăq/, and គណៈរដ្ឋមន្ត្រី /konaq-rŏətmuəntrey/. These illustrate the U+17C8 spelling convention for stressed syllables/junctures; they are not acoustic measurements of stress.
- Huffman's transcription is explicitly stored as the author's phonological notation, not IPA. The source describes Standard Cambodian taught in schools/educated speech and explicitly distinguishes Phnom Penh colloquial speech (printed pp.6–7). R12A Block Notes state that its transcriptions vary from broad to narrow phonetic and phonemic according to available sources. Consequently all 23 source-transcription examples retain `ipa: null` and `ukrainian_adaptation: null`.
- The register now contains **13 context dimensions**, **15 source-attested rhyme-pattern observations**, **20 lexical coda examples**, **3 lexical stress examples**, the existing **14 lexical case observations**, and the unchanged **32-cell** dependent-vowel × series matrix.

### Engineering changes

- Extended the register schema for pattern-level rhyme observations and distinct lexical coda/stress evidence arrays.
- Extended the coverage generator and both canonical/public JSON reports; added tests for REAHMUK class contrasts, velar/non-velar environments, source transcription boundaries, stress marker examples, source attribution and report synchronization.
- No deterministic IPA or Ukrainian runtime rule was added. The new material is evidence-layer data only; the full context model remains PARTIAL.

### Exact-head verification

Code/data/test head `967a357333f31f605eecaed530dc0a0020c09fb3`:

- Quality: **484 passed + 70 subtests passed**; web checks, structural/lexical/consonant/segmentation parity, benchmarks and site build — PASS.
- Chromium: **39/39 — PASS**.
- External khPOS segmentation benchmark — PASS.
- Pinned upstream Rust Khmer segmentation comparison — PASS.
- Optional Khmer Phonemizer raw-output diagnostic — PASS; artifact ID `14908779235`, SHA-256 `5629e48f84037edb2df77917c7b5c7992681564d6b51f8cc4969e92455e3dc77`.
- During iteration, CI caught stale generated-report ordering and two overly broad test assumptions about source transcription/profile scope. The report serialization order was corrected, tests were made source-specific, and the final exact-head run above passed. No test was disabled or weakened to hide a failure.

### Status

- Source-backed pattern/lexical evidence expansion: DONE_VERIFIED.
- Runtime contextual phonology: PARTIAL; evidence is not yet sufficient for a full lexical cross-product or safe rule promotion.
- Independent gold corpus and manual accessibility audit: DEFERRED by user instruction, not blockers.
- Independent pronunciation accuracy: NOT_ASSESSED. Repository remains a research-ready partial prototype, not release-ready on linguistic accuracy grounds.
PR #557 and PR #558–#562 have since been merged; the public beta is hosted on GitHub Pages. No formal release tag was created.


## Structured Ishida reference mappings — 2026-11-24

The 54 rows in §8 are represented in `data/khmer/vowel-context-register.json` and both generated coverage reports. The source page footer explicitly states **CC BY 4.0**. The structured rows include the source attribution, license URL and a change notice; source transcriptions are retained verbatim as `source_transcription`, not normalized to project IPA. They remain specialist reference mappings, not lexical gold or deterministic runtime rules.


## Final verification — structured Ishida reference mappings — 2026-11-24

- PR #560 merged into `main` as `1f48334047c3cbadc6d9d4e0a9c9a3fcf419d989`.
- Exact PR-head Quality [45434765907](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45434765907) and Chromium [45434766063](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45434766063) passed; Chromium reported 40/40.
- Exact-main Quality [45435043181](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45435043181), Chromium [45435043196](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45435043196), and Pages build/deploy [45435043183](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45435043183) all passed.
- Live service and methodology pages returned HTTP 200. The deployed coverage report returned HTTP 200 and exposes all 54 `KHV-MAP-001`–`KHV-MAP-054` rows.
- Structured reference extraction: **DONE_VERIFIED**. Runtime contextual phonology remains **PARTIAL**; no IPA, Ukrainian adaptation, deterministic runtime rule, gold label or accuracy claim was added. The 32-cell sign × series status remains unchanged.


## Canonical register reconciliation — 2026-11-24

Current canonical registry counts: **14 case records**, **13 context dimensions**, **15 source-backed coda/rhyme pattern observations**, **20 lexical coda examples**, **3 lexical stress examples**, and **54 Ishida reference mappings**. These are different evidence layers and must not be conflated.

- `KHM-PHON-CONTEXT-EVIDENCE-001` (bounded source-register/schema/report/test implementation): **DONE_VERIFIED**. The exact-main Quality workflow [45435877079](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45435877079) passed, including schema validation, all Python tests, generated-report reproducibility, canonical/public report parity and cross-runtime checks. The deployed report exposes the evidence layers at HTTP 200.
- `KHM-PHON-CONTEXT-001` (complete contextual phonology and runtime rule coverage): **PARTIAL**. These counts do not complete the profile × series × vowel × phonological coda × syllable type × measured length × stress/harmony lexical cross-product. No rule is promoted by analogy.
- Independent IPA gold remains 0; pronunciation accuracy remains NOT_ASSESSED. Gold pilot remains DEFERRED/BLOCKED pending human roles and rights evidence. Manual accessibility remains DEFERRED under the earlier scope instruction.
- The 32-cell dependent-vowel × series matrix is still a first-order evidence view, not a complete phonological matrix.


## Source-rights correction — 2026-11-24

The 54-row machine-readable Ishida mapping mirror has been removed. `reference_mapping_inventory` now stores only the source ID, page locator, reported row count, rights status and explicit `data_values_copied=false`. No source transcriptions or mapping contexts are included in the generated JSON report. The existing Markdown table in §8 is a pre-existing third-party-derived content item and remains **BLOCKED_PENDING_RIGHTS_REVIEW**; do not treat its presence in this repository as a license grant.


## Source-rights correction — 2026-11-24 (supersedes the temporary blocker)

The first rights review missed the CC BY 4.0 license line in the source-page footer. Both the Khmer Orthography Notes page and Khmer Block Notes page display “Licence CC-By” and link to CC BY 4.0. The metadata-only correction was therefore superseded; the 54 rows are restored with attribution and change notice. The source table is licensed CC BY 4.0, but its source transcription conventions still vary and do not authorize IPA normalization or runtime rules.


## Final closeout — 2026-11-24

- **Final main:** `23ae0a75072c1d60cb3f5251d1b1bd630e33a2b8`.
- **PR #564:** restored 54 Ishida vowel/rhyme reference mappings under verified CC BY 4.0 after the temporary rights block was corrected. Both source page footers state CC BY 4.0; each structured row carries attribution, license URL and a change notice.
- **Exact PR-head verification:** Quality [45439887228](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45439887228) PASS (485 Python tests + 70 subtests, schema, report regeneration/parity, Python/JS parity, benchmarks and build); Chromium [45439886928](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45439886928) PASS.
- **Exact-main verification:** Chromium [45440207900](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45440207900) PASS; GitHub Pages build/deploy [45440208449](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45440208449) PASS.
- **Live verification:** service, methodology page and generated coverage report all HTTP 200; report exposes 54 reference rows and CC-BY-4.0 attribution. No source-rights blocker remains for the two Ishida pages.
- **KHM-REFERENCE-MAPPING-001 — DONE_VERIFIED:** 54 stable rows, strict schema, source resolution, attribution/license/change notices, report/registry parity, canonical/public parity, exact-head CI and live deployment. All rows remain `runtime_eligible=false`, with no project IPA or Ukrainian adaptation.
- **KHM-PHON-CONTEXT-EVIDENCE-001 — DONE_VERIFIED** for the bounded source-indexed register/schema/report engineering.
- **KHM-PHON-CONTEXT-001 — PARTIAL:** the full profile × consonant series × vowel × phonological coda × syllable type × measured length × stress/harmony lexical cross-product and runtime rule coverage remain incomplete. No pronunciation accuracy claim.
- **Remaining:** independent adjudicated IPA gold = 0; accuracy = NOT_ASSESSED; manual accessibility review = DEFERRED under the prior scope instruction. PR #519 remains open and unrelated. PRs #557–#564 are merged. Public beta hosted on GitHub Pages; no formal release tag.


## 2026-12-16 — structural ambiguity status propagation (Khmer)

- **DONE_VERIFIED (status-integrity guard):** PR [#611](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/611), merge SHA `197bf0b79202e493307ea708d905d104dc51c6f4`. Component-scanner ambiguity/unsupported status now constrains serialized syllable status, syllable confidence, aggregate status and aggregate confidence. Python and JavaScript parsers and rule-engine outputs remain in parity.
- Tests: ambiguous-base example `សង្គ្រាម`; Unicode 18 subscript independent-vowel example `ផ្ឯម`; explicit rule-engine status propagation; Python↔JavaScript structural parity.
- CI: Quality [49810867554 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867554); Chromium browser smoke [49810867565 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867565); external khPOS [49810867452 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867452); pinned Rust comparison [49810867394 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867394).
- **No status promotion:** Khmer vowel-series/coda/context phonology remains PARTIAL; independent IPA gold/profile adjudication remains DEFERRED.


## 2026-12-16 — Kirby (2014) item × speaker /r/-realization evidence

The full peer-reviewed author manuscript was inspected and its bounded /r/-realization results are now represented in `data/khmer/r-loss-evidence.json`, validated by `schemas/khmer-r-loss-evidence.schema.json` and `tests/test_khmer_r_loss_evidence.py`.

- Study scope: 20 native Phnom Penh participants; four participants who consistently retained /r/ in both conditions were excluded from the acoustic analysis, leaving 16 participants in the reported item/speaker-rate tables. The reading wordlist contained 41 items; 15 /CrV/ items were elicited colloquially. The paper reports 2,664 isolated tokens and focuses most subsequent analysis on 2,099 obstruent-onset tokens.
- Item layer: ten exact lexical items with source-reported /r/-realization rates in reading and colloquial conditions, plus the SBBIC frequency counts used by the paper. The colloquial realization rate varies from 0.19 to 0.51 across these ten items; it is not a word-level rule or a complete 15-item inventory.
- Speaker layer: sixteen pseudonymous participants show colloquial /r/-realization rates from 0.00 to 0.97. This is direct evidence against treating /r/-loss as categorical for all speakers or all colloquial tokens.
- Segment layer: the paper reports voiced and voiceless taps/trills, approximants and fricatives among retained /r/ realizations. These are source coding categories, not normalized project IPA.
- Acoustic/prosodic layer: VOT, F0, spectral balance/voice quality and vowel quality co-vary, but their magnitudes and contours depend on speaker, item and elicitation context. The paper explicitly notes uncertainty about lexical vs post-lexical F0 targets and phrase-context effects.

**Implementation consequence:** the existing `analyze_r_loss_candidate` remains a profile-gated diagnostic returning alternatives and `surface_ipa=null`. The new register is evidence-only; it does not select a surface variant, delete /r/, add aspiration/breathiness/F0, create IPA gold, or map Ukrainian output. The full /r/-loss realization task remains PARTIAL pending token-level audio access, profile-matched speaker/lexeme annotations and specialist adjudication. Source manuscript rights do not authorize redistributing its audio or supplementary recordings.

## Chem (2020) — Phnom Penh closed-vowel/coda evidence — 2026-12-16

Chem's *The Standard Khmer Vowel System: An Acoustic Study* adds a bounded modern Phnom Penh observation: /i/, /ɛ/ and /ɔ/ are reported in closed syllables, including កាពិ /kaːpiʔ/ ‘cheese’ and ជន /cɔn/ ‘people’ (printed p.103, PDF p.10). The article also states that coda/final consonants can affect vowel-nucleus quality and length (printed pp.109–110, PDF pp.16–17).

The study's scope is limited: 21 speakers were initially observed in casual/formal speech, four Phnom Penh informants were selected, and 61 lexical items were read three times in a formal frame sentence (printed pp.104–105, PDF pp.11–12). This is not a balanced consonant-series × vowel-sign × coda-identity design. The article's notation is preserved as the author's phonological transcription, not project IPA; the two lexical examples have `ipa: null` and `ukrainian_adaptation: null`. The journal landing page states CC BY 4.0, and attribution/license metadata are recorded.

The new `PPH-CTX-014` context dimension and two lexical examples are reflected in the canonical and public coverage reports. This does not resolve the 32-cell dependent-vowel × series first-order matrix or the larger coda × nucleus × syllable-context cross-product; no runtime rule is promoted.

## Chem (2020) coda evidence — merge verification — 2026-12-16

PR [#616](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/616) merged as `f85ae5d3ccd2a6e4819e4c1558c27d01e8f44c96`. Exact-head Quality [49824083669](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49824083669) and browser smoke [49824083695](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49824083695) passed. The two source lexical examples, schema, generated canonical/public coverage reports and regression tests are verified. They remain source-attested, not IPA gold; no runtime rule or Ukrainian adaptation was enabled. Full vowel × series × coda × positional-context coverage remains PARTIAL.

## Kirby (2014) Table 4 — speaker-level /r/ realization types — 2026-12-16

The /r/-loss evidence register now includes all 16 speaker-specific Table 4 counts for retained /r/ taps/trills, approximants, and voiced/voiceless fricatives. Totals are 350 voiced /r/, 53 voiceless /r/, 59 approximants, 57 voiced fricatives and 8 voiceless fricatives. The article's p.27 narrative states 7 voiceless fricatives; both the table-derived total and narrative value are retained as a source discrepancy. These counts are not a colloquial /r/-loss predictor or an IPA gold corpus. Runtime surface selection remains withheld.


## 2026-12-16 — Kirby (2014) /r/ realization register merge verification

- PR [#619](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/619) merged as `30add4cb127e32e11029b7e9cfd6fff3b03f3362`.
- Exact-head Quality [49833906592 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49833906592) after rerunning the cancelled setup attempt. Post-merge main Quality [49835910438 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49835910438), browser smoke [49835910425 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49835910425), and Pages deployment [49835910408 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49835910408).
- The source register preserves 16 speaker-specific realization rows and the source-internal count discrepancy (Table 4 sum 8 vs p.27 prose 7). This is not a speaker × lexeme × style /r/-loss predictor. No runtime rule, IPA gold, aspiration/phonation insertion, F0/vowel-quality rule or Ukrainian mapping was enabled.
- The broader Khmer vowel-series × coda × positional-context matrix and predictive /r/-loss profile remain PARTIAL/TODO pending source-matched lexical coverage, audio/token adjudication and specialist review.


## Mam, Burroni & Maspong (2024) — speaker-variable velar nasal coda palatalization

The full ACL Anthology paper, “Towards a token-by-token whole-spectrum approach to sound change using deep learning: A case study of Khmer coda palatalization,” *Proceedings of the 38th Pacific Asia Conference on Language, Information and Computation*, pp.1243–1250, is now recorded in `data/khmer/coda-palatalization-evidence.json` and `data/khmer/sources.json` (source ID `mam2024-coda-palatalization`).

- **Speakers:** five native Khmer speakers, all described as speaking the Phnom Penh variety; two from Phnom Penh and three from Takhmao; two men and three women, ages 20–30 (mean 23.8, SD 3.83); all literate in Standard Khmer.
- **Design:** per-speaker baseline of 16 words contrasting true velar /N/ and palatal /ñ/ after four non-front vowels, each repeated 20 times (320 tokens per speaker); target set of 10 velar-nasal words after five front vowels, each repeated 10 times (100 tokens per speaker). Read in a carrier sentence; 44.1-kHz recordings; nasal-final segmentation manually corrected by a phonetically trained native Khmer speaker. The palatalized targets were prompted with both pictures and orthography; the authors report no difference between prompt types.
- **Model result:** separate CNN baseline per speaker classified the true velar/palatal contrast with 100% accuracy. The front-vowel velar-nasal tokens were classified as palatal for SP1 53%, SP2 53%, SP3 93%, SP4 98%, SP5 67%. The authors classify SP3/SP4 as categorical and SP1/SP2/SP5 as gradient; they report no gender or locality effect in this five-person sample.
- **Scope:** this is model-derived classification of velar nasal coda /N/ only. The introduction discusses velar stops /k/, but the experimental target set does not test /k/. It does not provide coda-conditioned vowel formants/duration, a historical onset-series × coda cross-product, or connected-speech data.
- **Rights and output:** no explicit reuse license was identified in the inspected paper; no audio/model artifacts are redistributed. The source's romanized examples `bañ`, `baN`, `wE:N` and its /N/, /ñ/ notation are preserved as source notation, not normalized project IPA. No Khmer orthographic spellings or Ukrainian forms are inferred.

**Implementation consequence:** evidence-only, speaker-specific research data; automatic coda palatalization, project IPA gold and Ukrainian mapping remain disabled. The broader vowel × series × coda × position matrix remains PARTIAL.

## Mam, Pittayaporn & Maspong (2025) — PPK/SK pitch by onset and syllable structure

The full ISCA Archive paper, “Phonologization of Pitch in Phnom Penh and Standard Khmer for Cluster and Disyllabic Words,” *Proceedings of the Third International Conference on Tone and Intonation*, pp.139–143, DOI [10.21437/TAI.2025-29](https://doi.org/10.21437/TAI.2025-29), is now registered in `data/khmer/tonogenesis-pitch-evidence.json` and `data/khmer/sources.json` (source ID `mam2025-ppk-tonogenesis`).

- **Design:** 50 target words, four onset categories (`r>h`, voiced, voiceless, nasal), cluster and disyllabic structures; five native Khmer speakers (two men, three women), ages 20–25, born/raised and educated for twelve years in the greater Phnom Penh area, proficient in both PPK and SK. Each target was elicited three times in each variety; all stimuli were shown in Khmer orthography, PPK was recorded before SK.
- **Acoustic method:** F0 measured only in the final rime of the stressed syllable (vowel plus any sonorant coda), extracted with CREPE at 1-ms intervals. Low-confidence points (<70%) and >3-SD outliers were removed; trajectories were time-warped to 51 points, median-filtered, and z-scored by speaker. FPCA PC1 represents pitch height and explains 81% of variance; PC2 explains an additional 14%.
- **Results:** the cluster–disyllable PC1 difference is 5.75 units; PPK shows an additional 1.56-unit interaction. In PPK disyllables, voiceless versus voiced onset difference is 9.51 units (p<.001), compared with 3.83 in SK (p<.001). PPK voiceless versus nasal differs by 5.15 units (p<.001), while voiced versus nasal is not significant. The lower PPK pitch group includes `r>h` forms and voiced/nasal onsets in disyllables; voiceless disyllables pattern higher.
- **Interpretation boundary:** the authors suggest possible phonologization into a high/low pitch distinction, but do not present perceptual evidence that listeners use the cue. The stressed disyllabic `r>h` target is a single onset [r], not a complex Cr cluster; the paper itself calls for more words and further segmental analysis. These are aggregate experimental F0 results, not a completed lexical tone inventory, /r/-loss rate model, or project IPA gold.
- **Rights/output:** no explicit reuse license is stated in the paper; audio and raw measurements are not redistributed. Table 1's source phonetic forms are retained as source notation; no project IPA, Ukrainian adaptation or automatic tone assignment is created.

This study strengthens the source evidence for onset × syllable-structure pitch interactions in PPK and distinguishes those patterns from SK. It does not complete the vowel × series × coda × positional-context matrix or validate a deterministic word-level pitch/tone output.


## Chem et al. (2023) preliminary connected-speech reduction evidence

The SEALS 32 abstract book (printed p. 81, PDF page 82) reports a preliminary comparison of canonical laboratory/reading forms from 20 informants with casual speech from two social-media influencers, covering 3,995 words. It identifies function-word consonant reduction, including trills in first and second onset positions, and unstressed-syllable reduction in infixed/prefixed words. The abstract qualitatively calls both processes rampant.

**Evidence boundary:** this is an abstract-only, unbalanced between-group comparison. The 3,995-word total is not divided by speaker, style, target or token; no /r/ rate, item list, acoustic measurement, speaker table, audio or reuse license is provided. It is a style-sensitive research lead, not a replacement for Kirby's source-located /r/ rates or the pending Chem (2026) thesis extraction. No runtime /r/-deletion or syllable-deletion rule follows.


**Engineering verification:** the Chem SEALS 32 abstract evidence record, source link, JSON Schema and regression tests passed exact-head Quality [49926303720](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49926303720); browser smoke [49926303774](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49926303774) also passed on the same evidence/test head `efbd73e4976eff6896817c995d353a1900bdd16d`. This is engineering verification only; the full vowel-series-coda and /r/ speaker/style matrices remain PARTIAL.


## Kirby (2018) — Standard Khmer onset VOT and F0 perturbation — 2026-12-17

A source-scoped record now captures James P. Kirby's controlled acoustic comparison of Khmer onset categories.

- **Speakers/profile:** 14 native Standard Khmer speakers recruited in Phnom Penh; five women; ages 28–38. Recording was at the Buddhist Institute in Phnom Penh.
- **Materials:** ten syllable-name stimuli /dA:, tA:, thA:, lA:, nA:, dO:, tO:, thO:, lO:, nO:/, crossing five onsets (/d, t, tʰ, l, n/) with two vowel/orthographic-register sets. Each item was produced three times in isolation and three times in a controlled alternative-question carrier; 60 target utterances per speaker.
- **VOT:** pooled means (isolation / carrier) were /d/ −69 / −79 ms, /t/ 12 / 11 ms, and /tʰ/ 87 / 88 ms. The paper reports /d/ closure duration rather than VOT in carrier contexts where voicing continued from the preceding sonorant.
- **F0:** /t/ and /tʰ/ raise F0 relative to /d/ and sonorants; /tʰ/ is the strongest and most consistent raiser, roughly 1–2 semitones above comparison categories. /t/ is weaker and speaker-variable. The paper reports no general attenuation in the controlled carrier condition.
- **Boundary:** this is controlled read speech, not spontaneous conversation; the target set has only two vowel/orthographic-register sets and no coda, medial or complete vowel-series × coda coverage. The authors qualify the status of /tʰ/ relative to analyses treating it as /t/+ /h/. No explicit reuse license is stated.
- **Implementation:** evidence-only; no pitch-to-tone rule, IPA gold, Ukrainian mapping or runtime rule is enabled. See data/khmer/kirby2018-onset-f0-evidence.json.


## Kirby (2018) onset/F0 evidence verification closeout — 2026-12-17

- Evidence/test head: afd214bbd593a994aa3e07d351f05636a28c3f89.
- Quality [49997453776 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49997453776): 614 Python tests + 70 subtests, JSON Schema/source-registry validation and build/parity checks.
- Browser smoke [49997453740 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49997453740): deterministic web checks, production build and visible Chromium checks.
- These checks verify the source record, bounded acoustic evidence, schema and tests. They do not complete the vowel-series × coda × position matrix or authorize a pitch-to-tone rule.
- PR #624 remains open and unmerged. No deployment was performed.


## Kirby (2018) supplementary dataset discovery — 2026-12-17

The article's supplementary-data reference resolves to Edinburgh DataShare DOI 10.7488/ds/2418. The DataShare record lists cf0_jphon_data.zip (7.73 MB; CSV data and R analysis code) and cf0_jphon_supplement.pdf (1.54 MB; plots and post-hoc comparisons), available 2018-08-17.

**Current evidence gate:** the DataShare item metadata is identified, but the archive contents have not been acquired or inspected. Its description refers to supplementary materials for the multi-language Khmer/Central Thai/Northern Vietnamese study; Khmer-specific file names, columns, speaker-level rows and exact timepoint values remain unverified. The dataset-specific license was not present in the indexed metadata. Do not infer that the article manuscript's CC BY-NC-ND notice licenses the dataset. No archive bytes or measurements are redistributed.


## Kirby (2018) supplementary-data discovery verification closeout — 2026-12-17

- Evidence/test head: 76155b60cb05e2515c7a0040651519060cec6421.
- Quality [49998773273 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49998773273): 614 Python tests + 70 subtests; JSON Schema/source-registry validation; Python↔JavaScript lexical parity (40 fixtures), consonant/rule parity (46 cases), segmentation parity (6 fixtures), and production build.
- Browser smoke [49998773155 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49998773155): deterministic web checks, production build and visible Chromium checks.
- This verifies the metadata-only supplementary dataset record and explicit archive/license gates. It does not verify the ZIP contents, Khmer-specific CSV columns, raw measurements or rights to reuse the dataset.
- PR #624 remains open and unmerged. No raw data or audio was redistributed; no runtime code or pronunciation output changed.


## Kirby (2018) supplementary PDF — inspected evidence boundary — 2026-12-17

The DataShare supplementary PDF is now independently inspectable through its public bitstream URL: [cf0_jphon_supplement.pdf](https://datashare.ed.ac.uk/server/api/core/bitstreams/9544ed07-9b6f-4454-859b-a9a5cd1ae555/content). It is a 29-page PDF. This is a real advance beyond the previously indexed file metadata, but it does not mean the companion ZIP has been acquired.

- **VOT:** Figure 1 (PDF p.1) shows individual VOT histograms for 14 Khmer speakers (KF1–KF5, KM1–KM9), separating isolation and carrier contexts for /d, t, tʰ/.
- **CF0 section:** Tables 1–3 (PDF pp.4–6) are organized by five onset categories (/d, l, n, t, tʰ/), two vowel/orthographic-register sets (/ɑː/, /ɔː/), two contexts (isolation/carrier), and three timepoints (0, 50, 100 ms). The extracted table captions say “h1h2c (in semitones)” despite the enclosing section heading “2. CF0”. Because H1*-H2* is separately reported in dB in section 3, this label mismatch is not silently normalized: numeric table values are withheld pending visual inspection of the source tables and confirmation against the ZIP CSV.
- **Voice quality:** Figures 4–6 (PDF pp.13–15) show H1*-H2* (dB), with speaker-specific trajectories for all 14 Khmer speakers in isolation and carrier contexts; 95% confidence intervals are shown. These are voice-quality trajectories, not F0.
- **Limits:** the PDF contains plots and model-summary tables, not underlying CSV row/column data. The 7.73 MB ZIP and its Khmer-specific file/column layout remain uninspected. Dataset-specific reuse rights remain unestablished; the manuscript's CC BY-NC-ND license is not assumed to apply to the separate dataset.

Structured record: `data/khmer/kirby2018-onset-f0-evidence.json`. No raw data, plots, IPA gold, Ukrainian mapping or runtime rule is added.


### Verification closeout — supplementary PDF inspection — 2026-12-17

- Evidence commit `8bea10e726b173fee5db963246f20d3907d3379f): Quality [50009054301 — SUCCESS, attempt 2](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50009054301), 615 tests + 70 subtests; Browser smoke [50009066091 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50009066091), 52 tests.
- The new PDF-specific schema and regression checks passed. The exact PDF access/structure evidence is now source-linked and schema-validated.
- The ZIP manifest, Khmer-specific CSV fields, raw measurements and dataset rights remain unverified. No numeric values were committed from the CF0 tables because the extracted statistic label remains ambiguous.


## 2026-12-17 — Token-level availability audit

### Chem (2020): bounded acoustic sample, not a recoverable lexical × coda table

The full article confirms 21 speakers (12 women) in the initial 168-item screening, then four selected Phnom Penh speakers (two women, ages 20–50) for the acoustic task. The four read 61 lexical items three times in a formal-reading procedure (732 planned target productions; the paper does not report the actual analyzed token count). Praat 6.0.36 segmentation and automatic alignment are reported; F1, F2 and vowel duration are measured. However, the article does not publish the 61-word list, a word-to-vowel/series/coda/position mapping, per-speaker/per-item measurements, or a token-level exclusion/substitution list. It reports general coda effects and shorter closed syllables; short diphthongs are said to occur in /-h, -k, -ʔ/ contexts, but no coda-specific effect estimates are given. Unfamiliar words caused unnatural stress/duration or refusals, and some gaps were filled using the same vowel from other words/sentences. Accordingly this source is a bounded acoustic observation, not a complete lexical/acoustic cross-product. See printed pp.104–112, especially methods pp.104–107 and coda/duration pp.108–112.

### Chem (2026): high-value open-access thesis lead, not yet extracted

The University of Cologne repository abstract describes laboratory recordings, a spontaneous-speech corpus and a news-broadcast corpus, including /r/ lenition/loss, vowel reduction, breathy phonation, and style/prosodic conditioning. The thesis record offers a 46 MB open-access PDF, but only the abstract and metadata were inspected in this pass. No exact speaker/item/style rates, coda-conditioned formant/duration table, corpus file manifest, or recording-data license was verified. The thesis is now explicitly marked as an abstract-level source lead; no measurements are inferred from its abstract.

### Kirby (2014): supplementary production data located

Edinburgh DataShare DOI 10.7488/ds/319 confirms CC BY 4.0 and ten files, including anonymised production/perception CSV data and R analysis code. The named files include `dur.csv`, `f11.csv`, and `produc.R`, but their internal schemas have not yet been inspected. The published tables remain separate marginals: Table 2 is item × style and Table 3 is speaker × style. The requested speaker × item × style rates remain **NOT_EXTRACTED** until the production CSVs and script are acquired, parsed, and their computed marginals reconcile with the paper. No data rows have been fabricated or reconstructed from the marginal tables.


### Exact-head verification — 2026-12-17

- Final evidence/test head: `f4b01b5f802aad72d670837c1f4c211b67dfaf66`.
- Quality run [50012665510 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50012665510): 618 tests passed + 70 subtests passed. The first attempt on the prior head exposed one stale assertion expecting the old Chem (2026) `rights_status` literal; this was fixed by preserving the existing thesis rights status and adding a separate recording-corpus-rights field.
- Browser smoke [50012665731 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50012665731): 52 tests passed (one Pages-specific test skipped by its workflow condition).
- No runtime pronunciation code, generated outputs, IPA gold, Ukrainian mapping or audio assets changed. The new Chem (2020) and Kirby (2014) records are evidence-only and explicitly bounded.


### Chem et al. (2026) associated GitHub repository: README claims vs. actual files

Audited `chemvatho/Khmer-acoustic-model` directly. Its README claims a 137.01-hour corpus (149,566 audio files), 1,353,799 word tokens, 17,996 unique words and 29,204 IPA dictionary entries. The inspected public repository tree does **not** contain those full assets: `dictionary/` contains only `khmer_ipa_sample.dict` (six entries); `models/` contains only a README; `examples/` contains two sample WAVs and three TextGrids (one manually annotated); no full corpus audio or full dictionary file is present. The README states that the dictionary is CC BY-SA 4.0, while repository code is MIT, but the absent full dictionary and corpus recordings have no independently inspectable file-level rights in this tree. The README itself lists weak alignment areas exactly relevant here: vowel reductions/diphthongs, glottal stops, syllable coda alignment and fast speech. This repository is therefore registered as metadata-only, not as a downloadable lexical/acoustic corpus. No IPA gold, coda counts or /r/ rates are derived from its six sample entries.


### Exact-head verification — 2026-12-17 repository inventory update

- Evidence/test head: `ec8e4d254acd9e5ac79d9c7090febea97fd978f4` (59 commits ahead of main, 0 behind at verification).
- Quality [50014446817 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50014446817): 620 tests + 70 subtests passed.
- Browser smoke [50014446627 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50014446627): 52 passed.
- The new Chem et al. (2026) repository-inventory schema/test passed. It explicitly separates README corpus/dictionary claims from the six-entry sample dictionary, two sample WAVs and three TextGrids actually present in the inspected GitHub tree. No runtime or generated pronunciation data changed.


### Kirby (2015) audio archive — verified rights and file manifest, contents still uninspected

A second DataShare item directly linked to Kirby (2014) is now verified: DOI 10.7488/ds/321, CC BY 4.0, `items.zip` 461.93 MB (MD5 `8688e68e76e8269b8bbf5d19020a230b`). The item page describes 24-bit/44.1 kHz WAV recordings of 16 Phnom Penh Khmer speakers and subject folders `s1`, `s2`, etc., containing WAV, segmented Praat TextGrids, and Praat Pitch/Formant/PointProcess files. Kirby (2014) reports 20 recruited participants, 16 analyzed after excluding four consistent /r/-retainers, 41 careful/read items, 15 colloquial items, and three repetitions per item. The archive's 16-folder membership plausibly matches the analyzed sample, but this mapping is not yet verified. The archive download was attempted but the DataShare file endpoint is inaccessible in this environment; no bytes or internal tiers have been inspected. Once acquired, the TextGrids/audio can be checked against Table 2–4 marginals to derive speaker×item×style rates. The 41/15 item set is still only a bounded /CrV/ stimulus sample, not the full vowel×coda inventory.


### Kirby (2014) Appendix A lexical sample recovered

The article's Appendix A provides a 41-item wordlist (printed p.48). The exact romanized forms and glosses are now stored as source notation in `data/khmer/vowel-coda-acoustic-evidence.json`; no Khmer spelling, IPA, vowel, coda or phonological parse is inferred. The study reports 41 read items × three repetitions and 15 colloquial targets × three repetitions, with 20 recruited speakers (3,360 planned tokens across the recruited sample); actual recordings were slightly fewer for some participants due to missed trials, and four consistent /r/-retainers were excluded from subsequent analysis. The paper says the list was not perfectly balanced for segmental content or syllable shape. The exact mapping of the 15 colloquial targets to Appendix A items is not explicitly marked in the appendix. This improves lexical traceability but does not supply speaker×item×style rates or coda-specific acoustic measurements.


### Correction and additional methods detail — Kirby (2014)

The paper does report actual segmentation totals: **2,664 tokens** were isolated and segmented; the subsequent discussion focuses on **2,099 tokens with obstruent onsets**, excluding /r/- and /sr/-initial pairs. Four consistent /r/-retaining speakers were excluded from subsequent analysis. The exact speaker denominator underlying the 2,664 total and 2,099 subset is not reconstructed from the published marginal tables. The method labels five intervals (onset, excrescent vocalism, trill/tap with manner/voicing sublabels, rime nucleus and coda) and measures the nuclear vowel at 11 equally spaced timepoints. This is a stronger acquisition target than the table marginals alone, but still requires the actual CSV/TextGrid archive to derive speaker × item × style rates and coda-conditioned measurements.


### Token-count denominator clarification — Kirby (2014)

The 2,664 segmented tokens follow the paper's exclusion of four consistent /r/-retaining participants from subsequent analysis. The analyzed sample is therefore 16 speakers; at 168 planned items each, the planned total is 2,688, making the 2,664 observed tokens 24 short. This matches the paper's explanation that some participants missed self-paced trials. The 2,099-token obstruent-onset subset excludes /r/- and /sr/-initial pairs. The 16 folders in DataShare match the analyzed speaker count, but exact subject-ID correspondence remains unverified until the archive is inspected.


### Final exact-head verification — 2026-12-17

- Tested evidence/data head: `69263d427b180506aac5e66594c49bef6107394c`.
- Quality [50016786596 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50016786596): 628 tests + 70 subtests passed. This includes the Chem (2020) bounded vowel/coda evidence, Chem (2026) repository inventory, Kirby (2014) 41-item wordlist, 2,664/2,099 token-count reconciliation, supplementary CSV schema, audio archive metadata and cross-table consistency tests.
- Browser [50016786607 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50016786607): 52 passed.
- Earlier test attempts exposed only stale assertion wording while the source-scope records were refined; those assertions were corrected and the exact tested head passed. No runtime pronunciation code, generated data, IPA gold, Ukrainian mapping or raw audio changed. A documentation-only closeout commit follows this tested code/data head.


## 9. Kirby (2014) production/audio archive — manifest verified, payload not inspected

The official Edinburgh DataShare production supplement [DOI 10.7488/ds/319](https://datashare.ed.ac.uk/items/9a9fa51d-ce4f-4685-9e39-af3fd0a436d3) lists ten files. Relevant production materials are dur.csv (277.05 KB), f11.csv (8.43 MB), and produc.R (40.09 KB); the record describes anonymised production/perception CSVs and R analysis code. The linked End-user Licence was opened and identifies CC BY 4.0.

The separate [audio archive, DOI 10.7488/ds/321](https://datashare.ed.ac.uk/items/fe218489-ad49-4986-b175-721cb9959500/full), lists items.zip (461.93 MB; MD5 8688e68e76e8269b8bbf5d19020a230b). Its full metadata states CC BY 4.0 and describes 16 subject directories containing WAV recordings and Praat TextGrid, Pitch, Formant and PointProcess files.

**Evidence status:** MANIFEST_AND_LICENSE_VERIFIED; BINARY_PAYLOAD_NOT_ACQUIRED; CSV_SCHEMA_NOT_INSPECTED; TEXTGRID_TIERS_NOT_INSPECTED; SPEAKER_ID_MAPPING_NOT_VERIFIED. The current execution environment could not retrieve binary bitstreams (outbound DNS/network unavailable; web reader rejects the binary endpoints; Firecrawl request refused for insufficient credits). This does not indicate that the DataShare items are access-restricted.

**Acceptance gate:** acquire the two archives; inspect dur.csv, f11.csv, produc.R; verify subject IDs, item/style keys, repetitions and failed trials; reconcile observed rows with 2,664 segmented tokens and 2,099 obstruent-onset tokens; then compute joint speaker × item × style rates. No rates are inferred from published marginal tables.


## 10. Digital Divide Data Khmer ASR Cultural Dataset — candidate only

The Hugging Face README for Digital-Divide-Data/khmer-speech-dataset (arXiv:2406.10118) reports 727.94 hours of manually curated speech-text data from 12 Cambodia-based native speakers (5 female, 7 male), 61 topics, 1,749 subtopics, approximately 8 seconds per recording, and 495.9 GB total. Its sample schema exposes speaker_id, sentence_id, transcript, audio and duration; the README says gender, age group and origin city are available. Dataset metadata declares CC BY-SA 4.0.

**Evidence status:** CANDIDATE_AUDIO_RESOURCE_NOT_PHONETIC_GOLD. The data are read recordings of topic-generated sentences; no IPA, phoneme, syllable, vowel/coda or F1/F2 annotation is supplied. This is not a balanced vowel × coda elicitation set, and the README does not establish each speaker's phonological variety beyond origin-city metadata. The full audio/Parquet data and full metadata have not been acquired. The separately registered Mozilla Data Collective DDD v3 Part 1 item (134.6 h, 8 speakers) is not assumed to be the same release/version until lineage is verified.

**Acceptance gate:** inspect the full metadata and license notices; verify speaker/region fields; obtain a traceable audio/transcript sample; compute orthographic coda coverage by speaker/topic; then manually annotate a balanced sample for vowel/coda context and acoustic measures. Orthographic coda counts alone do not fill the acoustic matrix. Derived annotations must respect CC BY-SA 4.0 attribution/share-alike terms.


**Identifier correction (2026-12-17):** arXiv:2406.10118 / DOI 10.48550/arXiv.2406.10118 identifies the SEACrowd paper linked by the dataset card, not the Digital Divide Data dataset itself. The source registry now stores it as related-paper metadata; no dataset DOI is claimed.


## 11. iAny Khmer Voice — multi-speaker candidate, not phonetic gold

The Hugging Face dataset card reports 5,629 clips from 79 anonymous per-device speaker IDs, 5.3 hours, 16 kHz mono WAV, 611 MB and CC BY-SA 4.0. Fields include audio, sentence, speaker, sentence_id, gender, age_band, region and duration_ms. The iAny contribution page says speakers read short Khmer sentences and explicitly opt in to public release; parent/guardian permission is required for contributors under 18.

**Evidence status:** CANDIDATE_AUDIO_RESOURCE_NOT_PHONETIC_GOLD. No IPA, phoneme, syllable, vowel/coda, formant, tone/phonation or prosodic annotation is supplied. No controlled reading-versus-colloquial contrast is documented; sentence coverage may be unbalanced and region metadata may be null. This corpus can support a manually annotated multi-speaker sample but does not itself fill a vowel × coda cell or style-conditioned /r/ rate.

**Acceptance gate:** inspect full metadata and audio; verify per-speaker sentence coverage and region/gender/age missingness; stratify without re-identifying contributors; manually annotate balanced /r/ and vowel/coda samples; preserve missingness, consent provenance and CC BY-SA 4.0 share-alike/attribution.

### 11.1. Viewer-level repeated-item candidate queue — 2026-12-17

The public Dataset Viewer pages p=0, p=1 and p=56 support a manually transcribed 32-row candidate extract covering 13 repeated `sentence_id` prompts. Every selected sentence contains orthographic រ, and each prompt is represented by at least two anonymous per-device IDs in the inspected pages. The sample preserves raw region strings/missingness and viewer durations. It does **not** resolve audio filenames, identify human speakers, label phonetic /r/, or supply vowel/coda measurements or style contrasts. It supports device × item queue construction only; Khmer /r/ rates and vowel × coda remain PARTIAL.


## 2026-12-17 — Descriptive extraction from existing evidence (no new access)

### Kirby (2014) Appendix A × Table 2 crosswalk

The ten item-rate rows in Table 2 have been joined to ten of the 41 Appendix A reading items by normalized source gloss. The crosswalk is \`data/khmer/kirby2014-appendix-item-rate-crosswalk.csv\`; both source transcription strings remain verbatim, with no conversion to Khmer orthography, project IPA or coda labels.

The ten item marginals have unweighted means of 90.3% reading and 29.9% colloquial /r/ realization (60.4 percentage-point difference). Across the 16 speaker marginals, the unweighted means are 91.3125% and 31.0625% (60.25 pp); colloquial speaker values range from 0% to 97%. These are means of proportions, not pooled token rates. Joint speaker × item × style remains NOT_EXTRACTED.

See \`docs/research/KIRBY2014-EXISTING-MARGINALS-CROSSWALK-2026-12-17.md\`. The 41-item list remains an unparsed, bounded /CrV/ sample, not a full vowel × coda inventory.

### Chem (2020) aggregate durations

Source-reported category means: short monophthong 76 ms, long monophthong 204 ms, short diphthong 130 ms, long diphthong 215 ms. Derived category differences: 128 ms for long vs short monophthongs and 85 ms for long vs short diphthongs. These are aggregate category comparisons only; no per-coda estimates or per-token rows are published. See \`docs/research/CHEM2020-AVAILABLE-ACOUSTIC-AGGREGATES-2026-12-17.md\`.

No new contextual vowel × coda cell is promoted to gold or runtime behavior. The full lexical, profile, coda, stress/harmony and acoustic cross-product remains PARTIAL.
