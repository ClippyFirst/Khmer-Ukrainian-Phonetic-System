# Khmer phonological-structure coverage and independent IPA gold plan

**Audit date:** 2026-11-26  
**Base:** main at efc101626bce56dd26c2d4c97b3fe62558b8998a  
**Purpose:** extend productive Khmer G2P by phonological structure, not isolated word additions; establish an independent, profile-controlled audio/IPA evaluation set.

## Executive finding

The deployed engine is a local deterministic runtime with offline neural-teacher distillation. Its generalization is broader than the earlier onset-only fallback, but its generated CV/CVC candidate inventory is not a complete Khmer phonology. The teacher reproduces source labels; it does not independently establish contemporary Phnom Penh pronunciation.

The source-indexed vowel/register register contains **14 lexical cases**: 12 SOURCE_ATTESTED_NOT_GOLD and 2 CONFLICTING_SOURCE_ANALYSES. They represent only three dependent-vowel signs in exact lexical cases. The generated coverage report expects 16 dependent-vowel signs × 2 consonant series = 32 cells; most remain NOT_ESTABLISHED. This is evidence coverage, not a score of the runtime's generated candidate table.

The independent project IPA-gold TSV currently contains only its header; annotation, record and split JSONL files are empty. Independent adjudicated gold = **0** and accuracy remains **NOT_ASSESSED**.

## Keep the layers separate

1. Unicode orthographic parsing identifies bases, shifters, robat, coeng/subscripts, vowels, signs and join controls. It does not decide phonetic syllables or word boundaries.
2. Phonological analysis infers a profile-conditioned onset, nucleus, coda, syllable type and phonological syllable sequence.
3. Phonetic realization preserves aspiration/VOT, vowel quality and quantity, diphthong trajectories, coda-conditioned shortening, glottal realization, and pitch/voice-quality cues where supported.
4. Typed IPA is the adapter boundary. Ukrainian output is generated only from that IPA result.
5. Orthographic romanization remains a separate non-pronunciation lane.

## Productive structure coverage matrix

This is a work specification, not a claim that every combination is legal or evidenced. Orthographic validity, phonological legality and surface pronunciation are separate fields. Do not generate a Cartesian product and treat it as valid Khmer syllables.

| Dimension | Required classes / interactions | Current state | Engine acceptance |
|---|---|---|---|
| Onset base and series | all 33 basic consonants; first/second series; shifter-adjusted series | inventory/series mostly structurally established; phonetic values have source/profile limits | resolve series from full orthographic unit; preserve onset identity, aspiration and implosion |
| Initial clusters | simple onset; coeng clusters; obstruent+/r/ and other licensed sequences; minor-syllable types | partial descriptive evidence; bounded acoustic cluster data exist | parse compositionally; no blanket /r/ deletion; distinguish major/minor syllables |
| Robat | initial and post-subscript positions; cluster and vowel interactions | orthographic structures parsed; phonological realization incomplete | typed structure and source-located rules; abstain on unsupported combinations |
| Dependent vowels | all 16 signs, multi-sign sequences, first/second series and shifter context | 32 base series cells expected; few exact source-located lexical examples | generate only from attested/context-supported rule families |
| Independent vowels | all independent vowel signs and glottal onset behaviour | orthographic inventory known; phonetic coverage partial | keep independent-vowel onset and nucleus distinct |
| Nucleus | monophthongs, diphthongs, short/long, reduced/minor-syllable nuclei | acoustic inventories exist, but no complete lexical cross-table | preserve length and diphthong identity; condition on series, coda, stress and syllable type |
| Coda | oral stops, nasals, lateral, glottal/h-related signs and sign-mediated codas | descriptive inventory exists; interactions incomplete | infer coda separately from trailing orthographic components; model nucleus+coda jointly |
| Nucleus × coda | vowel quality/length before /p,t,k,m,n,ɲ,ŋ,l,h,ʔ/ | partial acoustic evidence; no exhaustive cross-product | no universal vowel-sign lookup; add only supported context-conditioned rules |
| Phonetic syllabification | orthographic chaining vs one/two phonetic syllables; minor syllables | Unicode/phonological descriptions establish non-equivalence | explicit phonological boundaries; do not equate each orthographic unit with a phonetic syllable |
| Register and profile | careful Standard/PPH; colloquial Phnom Penh; speaker/style variation | profile-specific studies exist; coverage uneven | explicit profile input; retain alternatives; no universal colloquial rewrite |
| Prosody | stress, F0, possible pitch phonologization, voice quality | recent bounded PPK evidence; no broad lexical gold | separate phonemic and phonetic outputs; profile-conditioned prosody only |
| Ukrainian target | IPA phones, glides, long vowels, sequences | project target policy; not Khmer evidence | IPA-only mapping; /w/ → в in default Ukrainian mode; Russian compatibility remains separate |

### Anti-shortcut rules

- Do not add isolated words as a substitute for phonological coverage.
- Do not turn Google phonemic labels, teacher predictions, Wiktionary, IPA-Dict or external-engine outputs into adjudicated gold.
- 100% non-empty display coverage is not 100% IPA coverage.
- Orthographic syllable counts are not phonetic syllable counts.
- Keep careful Standard Khmer and colloquial Phnom Penh processes separate.
- Preserve length in the phonological/IPA representation, but apply the user's target rule uniformly: every /w/ is Ukrainian в, including the offglide in /aw/. Therefore both /aw/ and /aːw/ render as ав; vowel length remains inspectable in IPA but is not encoded in Ukrainian practical spelling.

## New source extraction: Minegishi (1985) vowel-sign × series table

The Undermind full-text extraction of Minegishi's unnumbered table 母音記号の音価 (§1.2, printed pp.45–46; PDF pp.5–6) provides 28 rows across two orthographic consonant series. The source uses its own phonetic notation and romanized vowel-sign labels; several label diacritics are unclear in the scan. A source-faithful machine-readable transcription now lives at `data/khmer/source-extracts/minegishi-1985-vowel-sign-values.json`.

| Source label | First-series column | Second-series column |
|---|---|---|
| i | [əi] | [i:] |
| e | [ɛ:] | [e:] |
| ae | [a·ɛ] | [ɛ:] |
| ia | [i·ə] | [i·ə] |
| ȳ (mark unclear) | [ə:] | [i:] |
| oe | [a·ə] | [ə:] |
| ā (mark unclear) | [a:] | [eə] ([i·ə]) |
| ya | [i·ə] | [i·ə] |
| ū (mark unclear) | [o:] | [u:] |
| o | [a·o] | [ɔ:] |
| a | [ɔ:] | [ɔ:] |
| ua | [u·o] | [u·o] |
| ār (mark unclear) | not used | [ɔ·ə] |
| ih | [əh] | [ih] |
| ec | [əc] | [ec] |
| eñ (final mark unclear) | [ən] | [en] |
| es | [ɛh] | [e:h] |
| eh | [ɛh] | [ɛh] |
| ai | [ai] | [ei] |
| y (mark unclear; distinct row) | [iʔ] | [əʔ] |
| au | [aʊ] | [iʊ] |
| uv (mark unclear) | [əʊ] | not used |
| ah | [ah] | [ɛah] |
| as (mark unclear) | [ah] | [ɔah] |
| u | [oʔ] | [uʔ] |
| oh | [oh] | [uoh] |
| um | [om] | [om] |
| am | [ɔm] | [ɔm] |

**Interpretation boundary:** these are the author's bracketed phonetic values, not normalized IPA, and the source labels are not Unicode grapheme identifiers. No row has been silently crosswalked to a Khmer code point or inserted into the runtime. The ā second-series cell explicitly varies: ordinary Phnom Penh speech [i·ə], formal/school pronunciation [ee]. The source also states that short i/y/u are checked vowels; without a written final consonant they receive glottal closure, and several spellings are analyzed with implicit final /y/ or /w/. Final r is silent; final s/h represent /h/; final m represents /m/ (§1.2, printed pp.45–46).

This is a meaningful expansion of source-indexed structural evidence, not independent gold. Exact Unicode crosswalk, modern-profile compatibility and phonemic/phonetic normalization remain separate research tasks. A Python regression test checks all 28 rows and ensures ambiguous labels remain un-crosswalked and source notation is not mislabeled as IPA.

## Independent audio and benchmark source triage

### A. Edinburgh DataShare — priority for an independent cluster pilot

James Kirby (2018), “Acoustic transitions in Khmer word-initial clusters: audio recordings, 2013.” DOI: https://doi.org/10.7488/ds/2454

- Dataset record: 24-bit/44.1 kHz audio from 10 Phnom Penh Khmer speakers (3 female), 79 lexical items, three repetitions at two self-selected speech rates; recorded in Phnom Penh in January 2013.
- Segmented Praat TextGrids are included.
- The end-user licence was inspected and is **CC BY 4.0**; attribution and indication of changes are required.
- High-value independent acoustic resource for onset-cluster and intrusive-transition coverage. It is not a complete Khmer pronunciation corpus and does not itself provide adjudicated narrow IPA labels.
- Next: inspect ZIP/TextGrids and item/speaker/rate coverage; annotate broad phonemic and narrow phonetic IPA independently with at least two annotators and adjudication.

### B. OpenSLR SLR42 — broader audio-backed pilot, subject to metadata audit

“High quality TTS data for Khmer,” OpenSLR SLR42.

- Resource page states CC BY-SA 4.0, WAV audio plus line_index.tsv transcriptions and speaker IDs in filenames; manually quality checked; collected by Google.
- The listed Khmer download is a male-speaker archive. Do not infer speaker count, dialect, task or balanced phonological coverage from the summary; inspect archive metadata.
- It contains orthographic transcripts, not IPA. Use for audio-based annotation only after speaker, dialect, style and rights provenance are verified.
- Review ShareAlike compatibility before redistributing derived annotations.

### G. Google open-source Khmer TTS corpus — audio annotation candidate with lineage caveat

Sodimana et al. (2018), “A Step-by-Step Process for Building TTS Voices Using Open Source Data and Frameworks,” DOI https://doi.org/10.21437/SLTU.2018-14.

- The paper reports a Khmer audio corpus of 17 female speakers, 2,906 files and 3 hours 58 minutes, paired with normalized orthographic transcripts. It separately reports a 70,671-entry Khmer pronunciation lexicon manually transcribed under linguist-designed phonemic guidelines and quality checked by native-speaker linguists.
- The paper says the datasets are released under CC BY 4.0 unless otherwise noted. File-level terms and exact lineage must still be checked against the specific archive before redistribution.
- Dialect/region is not specified, and the recordings are TTS/read-speech material. Do not label them as Phnom Penh without evidence.
- Important independence boundary: the project's teacher is already supervised by the Google phonemic lexicon. The lexicon labels are therefore not independent gold. Raw audio could support independent human annotation, but only with speaker/lexical split controls and a documented relationship between audio files and the teacher lexicon.
- The paper's audio counts differ from the SLR42 page's male-speaker download description. Verify archive lineage and metadata; do not assume they are the same corpus/archive.

### C. MekongPhon — external reference, not independent gold for this engine

Shurtz, Richardson & Richardson (2026), “MekongPhon: A Large-Scale Parallel IPA Corpus for Lao and Khmer,” LREC 2026. DOI: https://doi.org/10.63317/4bb9rvdshu4z

- Paper reports 1.3 million Khmer orthography–IPA pairs, aligned and verified, and public release of data, code and models.
- Existing project model/benchmark work already uses MekongPhon-related material. Held-out splits are useful source-concordance diagnostics, but must not be called independent project gold or independent of all model exposure without full lineage review.
- Audit exact revision, licence, source dictionaries, dialect/style metadata and train/evaluation lineage. Keep results as SOURCE_CONCORDANCE, not ADJUDICATED_GOLD.

### D. IPA-Dict Khmer — cross-source diagnostic only

The pinned Khmer IPA-Dict file is derived from the aakanee.com Khmer-English Dictionary and carries CC BY-NC-SA 4.0. It is useful as a cross-source diagnostic after overlap controls, but is neither audio-adjudicated nor gold for the selected careful Phnom Penh profile. Commercial redistribution remains blocked by its non-commercial licence.

### F. UNESCO Khmer Pronouncing Dictionary — independent lexical profile cross-check

**Filippi & Hiep (2016), Khmer pronouncing dictionary: Standard Khmer and Phnom Penh dialect**, UNESCO Office Phnom Penh / KAM éditions, document KH/2016/CLT/BK/72, 339 pages. [UNESCO record](https://unesdoc.unesco.org/ark:/48223/pf0000246360).

- The UNESCO catalogue confirms the dual profile scope (Standard Khmer and Phnom Penh dialect), trilingual publication and 339-page extent. The inspected preface says “Standard” refers to formal/institutional use (universities, schools, administration and media), and questions whether a uniform standard pronunciation had been clearly established; do not equate this label with one empirically homogeneous speaker variety.
- This is a promising independent lexical reference for comparing profile-specific pronunciation entries and identifying candidate structural contrasts.
- It is not an audio corpus, and it is not independent acoustic adjudication. The actual IPA/phonetic notation, lexical coverage and entry-level structure still need page-level inspection.
- Reuse rights were not established from the catalogue record. Do not bulk-copy entries or redistribute derived lexicon data until the publication's rights terms are verified.

### E. General ASR corpora — audio/transcript only

The Khmer ASR Cultural Dataset is advertised as 37.62 hours of speech-text pairs from 12 speakers. Potentially useful for additional annotation, but dialect, style, item coverage and redistribution rights must be verified from authoritative dataset metadata. ASR transcript alignment does not supply IPA.

## Gold collection protocol

1. Freeze the target profile before annotation. Define careful Phnom Penh/Standard citation as the primary profile; separate colloquial Phnom Penh and other varieties. Record speaker, region, task, rate, date and source where supplied.
2. Build a structure-stratified sample: onset/cluster family, consonant series, vowel sign/sequence, coda, open/closed syllable, major/minor type and relevant interactions. Mark unsupported combinations instead of fabricating examples.
3. Preserve audio and orthography provenance: stable audio URI/hash, time span, orthographic text, segmentation, source licence, attribution and annotation version.
4. Two trained annotators produce phonemic IPA and narrow phonetic IPA separately, with syllable boundaries, length, stress, uncertainty and audible variants. Adjudicate disagreements against audio; preserve raw annotations and adjudicated records.
5. Split before tuning. Hold out lexical items and, where possible, speakers. Keep all repetitions and rates of one lexical item in one split. Record dataset and annotation hashes.
6. Report exact IPA match, PER, CER, syllable-boundary accuracy, onset/nucleus/coda accuracy, length accuracy, coverage/abstention and Ukrainian adaptation separately, by profile and structural cell.
7. A new deterministic rule requires primary source locators or adjudicated audio evidence, positive/negative tests, Python/JavaScript parity and a held-out structural cell. Teacher agreement alone cannot promote a rule.

## Task ledger

| Task | Status | Acceptance evidence |
|---|---|---|
| Unicode orthographic parser and Python/JS parity | DONE_VERIFIED (structural layer only) | Unicode 18 grammar tests; does not establish phonetic syllabification |
| Google teacher and deterministic CV/CVC distillation | DONE_VERIFIED (source-label reproduction only) | Exact-head CI artifacts; metrics remain source-label diagnostics |
| Full vowel × series × coda × syllable-type evidence matrix | PARTIAL | Source-located cases for claimed cells; unresolved cells remain unresolved |
| Productive onset/coeng/robat phonology | PARTIAL | Profile-specific compositional rules, positive/negative tests and independent audio evidence |
| Independent cluster audio pilot | TODO | Edinburgh DataShare files inspected; two independent IPA annotations and adjudication; rights provenance retained |
| Broad independent IPA gold | BLOCKED / TODO | Multi-structure, multi-speaker, profile-controlled, split-independent adjudicated records; current count 0 |
| ASR corpus expansion | BLOCKED pending metadata/licence review | Dataset card, manifest, speaker/dialect metadata and licence verified |
| /w/ Ukrainian target mapping | DONE_VERIFIED | Main policy default /w/ → в; Python regression tests; Russian compatibility mapping separate |
| Empirical pronunciation accuracy and tier ordering | NOT_ASSESSED | Independent held-out adjudicated gold with structure-stratified metrics |

## Immediate next implementation batch

1. Inspect Edinburgh DataShare ZIP and TextGrid structure; derive a manifest of item IDs, speakers, repetitions, rates and cluster families without redistributing audio.
2. Build an annotation template and cluster-balanced pilot; do not auto-generate IPA labels from an existing engine.
3. Inspect SLR42 archive metadata and speaker IDs; retain only rights-cleared manifest statistics until dialect and scope are established.
4. Extend the machine-readable evidence register by structure/environment, not isolated word-to-IPA overrides.
5. Implement productive phonological rules only after annotation and source evidence support them.

**Conclusion:** the deterministic browser engine is deployed and its code path is tested, but the general Khmer phonological model remains a partial research prototype. The next credible advance is a structure-stratified, independently annotated audio gold pilot—not a larger dictionary.


## Algorithmic target correction — universal /w/ mapping (2026-11-26)

The owner clarified that IPA /w/ must render as Ukrainian **в in every context**, not only as a standalone consonant. The executable Ukrainian policy was updated accordingly: the segment entry remains /w/ → в and the sequence /aw/ now renders ав (not ау). The Russian compatibility comparator remains a separate output mode and does not control Ukrainian transcription. Long-vowel quantity remains in IPA; both /aw/ and /aːw/ therefore produce ав in Ukrainian practical spelling.

Regression coverage was added at both Python and typed-IPA JavaScript adapter boundaries for /w/, /wa/, /aw/, /aːw/ and /laːw/. The first browser CI run failed specifically on /aw/ (actual ау, expected ав), confirming the regression test caught the previous sequence override. The policy correction was then applied; final exact-head CI passed on commit a6d0cd399379bf98d0088412a9e0f3001590eb97: Quality checks succeeded (567 Python tests + 70 subtests; web checks, all four parity suites and build passed); Chromium browser smoke succeeded (49 passed, 1 Pages-build-only skip).


## Comprehensive phonetic IPA coverage expansion — 2026-12-15

**Profiles:** careful Standard/Phnom Penh citation and colloquial Phnom Penh must be separate profiles. Other Khmer varieties remain out of scope unless explicitly modelled.

### Newly consolidated source evidence

- Chem's 2026 doctoral thesis, [*Phonetic reduction in Central Khmer*](https://kups.ub.uni-koeln.de/81756/), is a high-value new source. It examines segmental, syllabic and word-level reduction in Phnom Penh/Central Khmer across laboratory recordings, spontaneous speech and news broadcast material. Reported processes include /r/ lenition/loss, devoicing, breathy phonation, vowel reduction, compression/deletion of weak first syllables and frequency-sensitive duration reduction. Effects depend on style, prosodic position, syllable structure and grammatical class. The full thesis and its data/rights terms still require page-level review; open access is not by itself a data-reuse licence.
- Kirby's work on incipient tonogenesis documents a restricted colloquial Phnom Penh pathway where loss of onset /r/ can correlate with aspiration, breathy voice, F0 changes and diphthongization. These are evolving, speaker-variable cues, not a universal tone system or a rule for careful Standard Khmer. [Kir14, Kir14b]
- Acoustic work on Khmer clusters reports transitional vocalic intervals that vary with speech rate but need not contain a distinct vowel target; some apparent minor syllables are transitions, while other forms are genuinely disyllabic. The IPA layer must distinguish transition, phonetic nucleus and lexical syllable. [Kir15, But14]
- Existing vowel studies provide preliminary Phnom Penh measurements but contain inconsistent inventories/transcriptions and limited samples. Do not promote disputed vowel symbols or duration values to runtime targets without checking original tables/data and obtaining independent measurements. [Vat20, Che20]
- Standard Khmer is not to be globally treated as a lexical tone language. Emerging F0 contrasts around historical /r/ loss are profile- and environment-specific; the typed `tone_category`/`tone_contour_ipa` fields remain null unless the selected profile has positive evidence. [Kir14, Pis13]

### Verified implementation comparison

- `resolve_inherent_vowel()` intentionally returns an orthographic series label rather than fabricating an IPA vowel; keep this boundary until full vowel/register/coda conditioning is evidenced.
- The typed result layer carries profile, segment, boundary, length, provenance and uncertainty fields. Its tone fields are currently null by default; that is appropriate for standard Khmer unless a narrow colloquial Phnom Penh profile explicitly supports a pitch category/contour.
- Existing Google/MekongPhon/model outputs are source-concordance or teacher diagnostics, not independent audio-adjudicated gold. Existing independent IPA-gold corpus remains empty (0 adjudicated records).

### Task ledger

| Work item | Status | Acceptance evidence |
|---|---|---|
| Orthographic register and shifter resolution | DONE_VERIFIED (structural layer only) | Existing parser/schema/tests; does not establish surface vowel IPA |
| Complete vowel × register × coda realization | PARTIAL | Full source-located interaction matrix and independent acoustic confirmation; disputed studies remain hypotheses |
| /CrV/ reduction and emerging phonetic cues | PARTIAL / profile-limited | Exact lexical environment, style/speaker metadata, multiple variants and audio adjudication; never globalize to Standard Khmer |
| Cluster transitions vs true minor syllables | PARTIAL | Annotated duration/spectral evidence and explicit syllabification decisions for each profile |
| Connected-speech reduction and weak-syllable deletion | TODO | Central Khmer thesis reviewed at page level; independent examples with style/prosodic/grammatical metadata |
| Breathiness, devoicing and /r/ lenition | TODO | Token-level acoustic evidence and profile-conditioned broad/narrow annotation |
| Standard Khmer prosody vs colloquial PPH F0 | PARTIAL / BLOCKED | Separate profile contracts; only promote F0 categories where lexical/perceptual evidence supports them |
| Independent Khmer IPA gold | BLOCKED | No independently adjudicated gold records; audio annotations, split controls and licence review required |

### Implementation policy

Maintain phonemic IPA, profile-conditioned broad phonetic IPA and audio-only narrow transcription as distinct levels. Keep orthographic register separate from vowel quality; do not derive an IPA vowel from series alone. Treat /r/-loss, aspiration, breathiness and F0 as co-varying, speaker/style-dependent cues in the relevant colloquial profile. Do not transcribe every cluster transition as /ə/ or as a syllable. Do not assign lexical tone to Standard Khmer. Preserve uncertainty and competing analyses in the typed IPA result.

**Next acceptance batch:** review Chem 2026 thesis methods/results and rights at page level; inspect Kirby cluster audio/TextGrids and speaker/rate manifest; compare vowel source tables against original scans; annotate a two-speaker, multi-style pilot with independent broad/narrow labels before implementing new rules.


### Full-text verification addendum — profile-limited Phnom Penh pitch evidence

Mam et al. (2025), *Phonologization of pitch in Phnom Penh and Standard Khmer for cluster and disyllabic words*, provides a controlled production comparison, not a perception-based proof of lexical tone:

- Five native Khmer speakers (two men, three women; ages 20–25), raised and educated in greater Phnom Penh, produced 50 words in both Phnom Penh Khmer (PPK) and Standard Khmer (SK), three repetitions per variety in a frame sentence.
- F0 was extracted every 1 ms from the rime of the stressed syllable, normalized by speaker and time-warped; the reported contrasts are FPCA PC1 units, not Hz or semitones.
- PPK showed a lower pitch grouping for /r/→[h] and some voiced/nasal disyllabic items, while voiceless-onset disyllables patterned higher. The authors say this suggests pitch may be phonologizing in PPK. The study contains no perception experiment and does not establish a language-wide lexical tone inventory. The authors explicitly request more Cr-onset words and further testing of the prosodic explanation.
- Therefore, any tone_category or tone_contour_ipa value must be tied to a colloquial PPK profile, exact lexical/environmental evidence and confidence; Standard Khmer must not inherit the PPK analysis. Exact locators: §2.1–2.3 and §3–4, PDF pp.2–4.

The 2026 Chem thesis is publicly available at [KUPS](https://kups.ub.uni-koeln.de/81756/); the repository audit still requires a page-level methods/results review and a separate rights assessment before using its recordings, corpus or annotations.


## Owner scope decision and exact-head numeric continuation — 2026-12-15

- **User-directed scope:** independent IPA gold collection, audio submission, outside adjudication and independent-expert review are explicitly **DEFERRED / OUT OF SCOPE** for this continuation. They are not current execution blockers and no request for those materials is outstanding. Do not acquire, annotate or claim independent gold. Existing counts/accuracy statements remain historical factual disclosures only; no accuracy claim is introduced.
- **Work retained in scope:** continue using already registered, rights-checked public sources and existing code/tests to improve deterministic orthographic structure, source-phonology rules, typed IPA boundaries, Ukrainian IPA adaptation, numeric preprocessing, Python/browser parity, and fail-closed handling. Only add IPA values where existing source evidence gives an exact, applicable environment; unsupported combinations stay explicit.
- **Numeric continuation branch:** `feat/cldr-numeric-spellout-ipa-2026-12-15`, PR #596, exact head `896c62845b325dcf94069fdb9959b03ce93c0c99`. The latest exact-head workflows are all complete: Quality #8827 (run 49538026709) SUCCESS; browser smoke #2417 (run 49538026400) SUCCESS; khPOS #597 (run 49538026401) SUCCESS; Rust segmentation #511 (run 49538026651) SUCCESS; shared IPA benchmark #316 (run 49538026696) SUCCESS; phonemizer diagnostic #261 (run 49538026416) SUCCESS.
- **Verified fixes on this head:** protected numeric-leading hyphenated identifiers and spaced date/range separators from accidental cardinal expansion; Khmer structural segmentation benchmarks can disable pronunciation-number expansion so their source-reconstruction contract remains orthographic. Regression tests are included in the branch.
- **Numeric acceptance status:** cardinal spellout and the tested protected contexts are implemented; explicit date/time/year/currency/percentage/ordinal/phone reading modes remain TODO rather than being guessed. Python source spans are Unicode code-point offsets; browser source spans are UTF-16 code-unit offsets and carry an explicit unit label. This runtime-specific contract remains documented; no false parity claim is made.
- **Remaining phonological work:** existing profile-specific structural/context matrices remain PARTIAL/TODO and should be advanced from already available source-located evidence. Do not promote dictionary/model agreement, CLDR spellout, or parser coverage into pronunciation evidence. Preserve unresolved/provisional statuses and source provenance.
- **Local verification:** not run in this connector-only environment (the prior local clone attempt failed because github.com DNS was unavailable). Hosted exact-head CI above is the verification evidence; it does not replace unrun local commands or establish linguistic accuracy.


## Owner-directed scope correction — 2026-12-15

This section supersedes the earlier gold-corpus status and any next-step wording that treated independent audio adjudication as a current prerequisite.

| Work item | Current status | In-scope acceptance |
|---|---|---|
| Independent Khmer IPA gold | **DEFERRED / OUT OF SCOPE** | No audio collection, annotator recruitment or independent adjudication in this continuation. Do not report its absence as a blocker. |
| Vowel × register/series × coda realization | PARTIAL | Extend structural and source-backed phonological cases; never derive an IPA vowel from orthographic series alone. |
| Productive onset/coeng/robat and cluster transitions | PARTIAL / profile-limited | Preserve profile-specific segmentation and typed uncertainty; do not treat every transitional interval as a lexical vowel or syllable. |
| Connected-speech reduction, weak-syllable deletion, breathiness and devoicing | TODO / evidence-limited | Implement only deterministic rules explicitly supported by already registered sources and exact style/prosodic environments; otherwise retain unresolved variants. |
| Standard Khmer vs colloquial Phnom Penh pitch | PARTIAL / profile-limited | Keep profiles separate; no global lexical-tone claim for Standard Khmer and no transfer of colloquial PPH F0 findings across profiles. |

**Current execution focus:** expand deterministic tests for Unicode grapheme sequences, register/series, coeng, robat, coda and syllable boundaries; preserve typed IPA provenance and uncertainty. No audio acquisition or independent IPA gold is part of the acceptance gate.


## Numeric preprocessing verification addendum — 2026-12-15

**DONE_VERIFIED:** CLDR Khmer cardinal spellout is integrated before the existing phonological/typed-IPA pipeline. PR [#598](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/598) merged as `2264634b0dd579da3ccc82b5c4f511b3ab1f2e2d`. Exact post-merge main checks all passed: Quality [49580832071](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832071), browser smoke [49580832064](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832064), external khPOS [49580832025](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832025), Pages [49580831972](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580831972), optional phonemizer diagnostic [49580832152](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832152), and pinned Rust comparison [49580832108](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832108). This is orthographic number expansion, not IPA gold or pronunciation-accuracy evidence. Independent IPA gold remains DEFERRED / OUT OF SCOPE.

## Implementation checkpoint — profile-scoped /r/-loss diagnostic (2026-12-16)

The runtime now exposes analyze_r_loss_candidate(onset_ipa, profile). For an explicitly selected colloquial_phnom_penh profile and an onset sequence ending in /r/, it returns a diagnostic with two alternatives (retention vs reduction/loss), the underlying onset, and the acoustic cue dimensions reported by the cited studies. It does not choose a surface form and sets surface_ipa to null. The careful_standard profile returns no candidate. This keeps the published speaker/style-variable pathway inspectable without turning it into a blanket /r/-deletion or tone rule.

Acceptance for actual phonetic realization remains token- and speaker-specific, requiring the inspected Kirby audio/TextGrid evidence and independent broad/narrow IPA annotation. The existing lexical Viterbi segmenter remains a candidate with no claimed accuracy; corpus convention, license/privacy and held-out evaluation gates are unchanged.
