## Current continuation: deterministic neural-distilled Khmer IPA engine — 2026-11-25

**Current integration branch:** `feat/deterministic-neural-distillation-20261125`  
**Draft PR:** [#582](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/582)  
**Base:** current `main` at `8838a1f33b03aa1bad7c045c216305bb3e60e3f9`  
**Branch head at this documentation update:** `9bec26c75ac82380ac6c45680a446afc71131eb4`  
**Default branch remains unchanged. No merge or deployment has been performed.**

### Decision and runtime architecture

The production goal is a **local deterministic engine developed from an offline neural teacher**, not a neural model running in every visitor's browser.

1. The source lexicon is pinned to Google `language-resources` revision `a90601024f07ab7e96c911243324e0adeb16da96`. It contains 62,179 Khmer rows: 62,118 non-empty phonemic transcriptions, 61 empty rows, 62,114 unique spellings and four multi-pronunciation spellings.
2. The pinned Google Festvox inventory defines 56 phones; all 54 tokens observed in non-empty lexical rows occur in that inventory. The phone inventory is not an IPA conversion table.
3. The dedicated `GOOGLE_PHONEMIC → typed IPA` adapter preserves syllable boundaries and length, tracks token mapping status and fails closed on unknown/non-lexical tokens. The six R12A screening cases match; the separate source-attested lexical diagnostic has 3/7 exact matches and four explicit conflicts. Neither result is a gold accuracy score.
4. A project-owned neural teacher is trained offline with a word-disjoint split and atomic phone-token targets. On the held-out Google source-label split it achieved 84.18% exact word match, 4.33% phone-token error rate and 100% source-label coverage. These metrics measure reproduction of Google labels, not independent contemporary Phnom Penh pronunciation accuracy.
5. Distillation produced 2,532 deterministic OOV syllable candidates. The held-out composition diagnostic achieved 63.86% exact match, 14.19% token error rate and 98.4% candidate coverage. These are teacher/student source-label diagnostics, not IPA accuracy.
6. The Pages build regenerates the distilled static JSON. The browser loads only that same-origin data table in Super-soft mode; it does not download model weights, run ONNX Runtime or send Khmer text to a server. If the Worker cannot start, the local fallback uses the same static table.
7. The previous standalone MekongPhon model panel and ONNX/WASM deployment have been removed from the proposed public UI/build. Its merged research implementation and archived outputs remain available for comparison, not as primary production output.

### Actual output-tier contract

- **Strict:** only source-located tier-B proposals; no unadjudicated Google lexical hits, onset-only previews, archived provider snapshots or neural-distilled OOV candidates.
- **Soft:** adds exact Google phonemic lexical candidates and partial onset IPA hints, all typed and marked `PROVISIONAL`.
- **Super-soft:** adds static neural-distilled OOV syllable candidates. It returns a non-empty display for every linguistic input unit by using explicit unresolved markers where no candidate exists. This is **100% non-empty display coverage**, not 100% full IPA coverage.
- BGN/PCGN orthographic fallback remains in a separate panel and is never used as the Ukrainian output of the IPA pipeline.
- Archived Khmer Phonemizer/MekongPhon/Epitran outputs are diagnostic-only and cannot replace the local deterministic engine's output.

### Task ledger

| Task | Status | Evidence / acceptance condition |
|---|---|---|
| Pin Google source TSV and phonology inventory with attribution | DONE_VERIFIED | Source revision, hashes, CC BY 4.0, 62,118 non-empty rows and 54/56 inventory coverage validated |
| Implement typed Google phonemic → IPA adapters in Python and JS | DONE_VERIFIED / pending exact-head rerun | Dedicated token map and parser; 6/6 R12A screening matches; unknown tokens fail closed; lexical conflicts retained |
| Generate and integrate 62,118-row static lexical shards | DONE_VERIFIED / pending exact-head rerun | Eight deterministic shards, 61 blank rows preserved, four ambiguous spellings retained, schema and parity tests |
| Train project-owned neural teacher | DONE_VERIFIED | Exact CI teacher job and saved artifact from run [45653367069](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45653367069); 84.18% exact, 4.33% PER, 100% source-label coverage |
| Distill teacher into OOV syllable candidates | DONE_VERIFIED as research artifact | Same run artifact inspected: 2,532 candidates, 63.86% exact, 14.19% PER, 98.4% composition coverage |
| Integrate Strict / Soft / Super-soft into browser output | PARTIAL | Engine, Worker, UI and regression tests changed; exact-head Quality/Chromium still required |
| Generate and publish static table in Pages build | PARTIAL | Workflow now caches offline teacher checkpoint and stages only distilled JSON; Pages deployment not yet run |
| Remove standalone model inference from production UI | PARTIAL | UI, CSP, Pages workflow and tests updated; exact-head checks pending |
| Independent IPA accuracy and profile equivalence | BLOCKED | Independent adjudicated IPA gold count remains 0; Google phonemic labels do not establish target-profile equivalence |
| Broader OOV/contextual phonology beyond the distilled syllable inventory | PARTIAL / evidence-limited | 2,532 candidates do not cover every Khmer syllable/context; no guessing or promotion from teacher agreement alone |

### Verification state and open blockers

- Previous teacher/distillation CI run [45653367069](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45653367069) completed successfully and its aggregate metrics/artifact were inspected.
- The code head `5007b8d0f6d28dac4f93aab8b3066f5ac24f1e43` triggered Quality run [45663895838](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45663895838), but GitHub Actions still reports it queued. The latest commits after that code head update documentation only; rerun exact-head checks if needed.
- Browser, pinned Rust, khPOS and shared held-out benchmark runs from this continuation were also queued at last inspection. Do not claim they passed until their exact run conclusions are available.
- Pages workflow has not run on this branch because deployment is triggered from `main`. The draft PR must be reviewed and merged before a production deployment can verify the staged static table.
- Open PR #519 is an older dual-transcription UI branch based on stale base `fe870f1b6d138d39bc271362cdda4165c1e3517e`; it is not reused or modified here. PR #578's MekongPhon browser port is already merged on main, but its standalone model UI/runtime is intentionally removed by this proposed continuation.
- No independent gold, pronunciation accuracy, or 100% full-IPA coverage is claimed.

---

## Browser-local MekongPhon port — 2026-11-25

- User requirement: the IPA-producing neural engine must execute on the public site, not only through a Python/provider integration. Branch: feat/browser-local-mekongphon-ipa-20261125; PR #578.
- Implemented a user-triggered, lazy browser-local model path: Khmer input → pinned ByteLevel BPE tokenizer → ONNX encoder/decoder → provisional IPA → existing typed IPA parser → Ukrainian practical adapter. Raw IPA is rendered before target mapping, so adapter limitations cannot hide the model candidate.
- Upstream model artifact: byumatrixlab/khmer-ipa at immutable revision 20e069d384b240da76320e1569958568c12a54bc; model card declares Apache-2.0. The training corpus is not redistributed; corpus rights remain unresolved.
- Export: FP32 encoder/decoder graphs are validation-only and removed before packaging; dynamically quantized INT8 pair is deployed (~35 MB). ONNX Runtime Web 1.23.2 (MIT) is integrity-pinned and vendored; WASM executes in a dedicated Web Worker. One-beam greedy decode, max output length 64 tokens, to keep browser latency bounded.
- Privacy: no inference backend, telemetry or external model API. Only same-origin static model/runtime assets are fetched after explicit click; the Khmer input is passed to a local worker and never sent over the network. CSP permits connect-src 'self' and wasm-unsafe-eval only as required for local assets/WASM.
- Export evidence: FP32 ONNX vs pinned Transformers generation is gated at ≤5% CER on three diagnostic probes; INT8 vs FP32 is gated at ≤5%. For the reported phrase, FP32 ONNX CER is 3.03%; INT8 matches FP32 exactly. These are export parity checks, not pronunciation accuracy.
- Browser tokenizer parity: all pinned encoder/decoder token ID probes match Transformers. Model-enabled production build Chromium: 46/46 Playwright tests passed, including real local inference and no-external-request assertion.
- Model output remains PROVISIONAL, profile match UNVERIFIED, not gold and never overrides canonical deterministic/lexical results. Independent adjudicated IPA gold remains 0; accuracy remains NOT_ASSESSED.
- Model assets are generated in CI and Pages build, not committed to git. The FP32 graphs are deleted before packaging. CI uploads the built model asset from dist/models/mekongphon.
- Remaining blockers: independent expert-adjudicated target-profile IPA gold; rights clarification for upstream training corpus; browser performance/coverage evaluation on longer, diverse inputs. The browser port itself is DONE_VERIFIED once final CI/Pages deployment checks pass.

---
## Final merge and deployment closeout — 2026-11-25

- Implementation PR [#576](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/576) was merged by squash into main as `ecbae0fa6b3a44433c5d787ba0877613caf05834`.
- Final implementation Quality [45610176769](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45610176769): SUCCESS — 524 Python tests + 70 subtests, npm web checks, structural/lexical/rule/segmentation parity, deterministic benchmarks and Vite build.
- Final implementation Chromium [45610176751](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45610176751): SUCCESS — 45/45 Playwright tests.
- Production Pages deployment [45610398273](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45610398273): SUCCESS — production Chromium, deployment and deployed-site/runtime-asset smoke test all passed.
- Public app: https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System/ .
- This closeout only records the completed merge/deployment; it does not broaden the linguistic acceptance boundary. Source-attested examples remain unadjudicated, full phrase IPA is compositional, independent gold remains 0, and pronunciation accuracy remains NOT_ASSESSED.

---
## Current continuation: source-backed coverage for the reported Khmer assembly phrase — 2026-11-25

- Base: current default main at 64c7dcacdf40e182b6d72876820c20fcd6e9c5f3; branch fix/romanization-ipa-entry-20261125; PR [#576](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/576).
- Regression was first added RED. Quality run [45609529222](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45609529222) failed at the intended assertion and reproduced the exact browser-engine result /s/??? /t/??? /ɓ/??? /kam.pu.ciə/ for សភាតំណាងប្រជាជនកម្ពុជា.
- Added source-located lexical span សភាតំណាង with /saʔ.pʰiə tɑm.naːŋ/, extracted only from the first two components of the archived Wiktionary compound entry សភាតំណាងរាស្ត្រ; added ប្រជាជន with /prɑː.ciə.cŭən/; reused the existing កម្ពុជា fixture /kam.pu.ciə/. All are PROPOSED / source-attested but not independently adjudicated.
- Added U+016D ŭ → Ukrainian у to the shared target policy. The source breve remains in displayed IPA; Ukrainian practical spelling does not encode this quantity distinction. Python and browser target-adapter tests cover it.
- Resulting browser IPA: /saʔ.pʰiə tɑm.naːŋ/ /prɑː.ciə.cŭən/ /kam.pu.ciə/; IPA-derived Ukrainian candidate: сап'іє тамнанг пратьієтьуен кампутьіє. The complete user phrase is compositional and is not itself directly source-attested; no gold/accuracy claim is made.
- Exact-head Quality [45609962020](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45609962020) SUCCESS: 524 Python tests + 70 subtests; npm run check, Python↔JS structural/lexical/rule/segmentation parity, deterministic engine/tokenizer benchmarks and Vite build all completed.
- Chromium [45609869453](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45609869453) SUCCESS: 45/45 Playwright tests, including the new reported-phrase UI assertion. Browser run code head bfdccc121d6f1bbd9af892b42bd3b2d091be33e0; subsequent change before final Quality head only lower-cased proposal markers in fixture notes.
- Task ledger: specific phrase lexical coverage and target adaptation DONE_VERIFIED; whole phrase's direct phrase-level source attestation PARTIAL (compositional); broad contextual G2P and open-vocabulary vowel/coda coverage remain PARTIAL/evidence-limited; independent expert IPA gold remains 0 and pronunciation accuracy NOT_ASSESSED. Public browser remains static and does not call external Python providers.

---
# Master execution plan and chat handoff — 2026-11-25

## Current continuation: NCKL Khmer-script respelling benchmark integration — 2026-11-25

- Integration branch: `integrate/nckl-respelling-benchmark-20261125`, based on the post-#572 `main` commit `747e9388e0d68b16f2cc29113b9fdea648d2d7b2`; source PR [#573](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/573) was non-mergeable after #572 because both branches changed the master handoff and linguistic completion register. The seven-file change is being ported without overwriting the #572 updates.
- PR [#572](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/572) is merged as `747e9388e0d68b16f2cc29113b9fdea648d2d7b2`. Its exact-head Quality, Chromium, khPOS, pinned Rust and shared IPA benchmark workflows passed.
- NCKL benchmark files: `scripts/benchmark_nckl_respelling.py`, `tests/test_benchmark_nckl_respelling.py`, `.github/workflows/optional-nckl-respelling-benchmark.yml`, and `docs/research/NCKL-RESPelling-BENCHMARK-2026-11-25.md`. Dataset and model revisions are pinned; inference uses MIT-licensed `khmer-g2p==0.1.0`; CI retains aggregate metrics only.
- Verified NCKL test results: 1,888 unique words, 100% output coverage, 83.16% exact match, 4.16% code-point CER, 93.06% syllable-count accuracy. This is Khmer-script respelling, not IPA; it does not measure or improve IPA accuracy.
- Rights gate remains BLOCKED for commercial use and redistribution pending direct NCKL terms clarification. No dataset rows, source words, references, predictions or per-word errors are committed or retained in CI artifacts.
- Public static service: existing Pages workflow builds/tests the site and deploys on pushes to `main`; deployment after this integration must be verified by its Actions run and live smoke step. No backend or live neural inference is added.
- Linguistic limits remain: independent adjudicated IPA gold = 0; pronunciation accuracy = NOT_ASSESSED; broad contextual Khmer phonology = PARTIAL; production neural inference = separately deferred pending rights, profile, privacy and runtime decisions.

---


## Current continuation: contextual romanization-mediated IPA — 2026-11-25

- Owner approved `docs/superpowers/specs/2026-11-25-romanization-mediated-ipa-design.md`; implementation plan: [2026-11-25-romanization-mediated-ipa.md](superpowers/plans/2026-11-25-romanization-mediated-ipa.md).
- Base main: `e972cd503f3670d08a2fbf0812efdc701513a810`.
- Working branch: `feat/romanization-mediated-ipa-20261125`; PR [#572](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/572), merged by squash as `747e9388e0d68b16f2cc29113b9fdea648d2d7b2`.
- Latest branch head: `f471e3a16a84e248f954ebcf720ccbdbc5cb4016`.
- Implemented: `data/khmer/romanization_ipa_onsets.json` (source-registered PCGN onset classes plus six exact series/vowel exemplars); official source ID `bgn-pcgn-khmer-1972`; JS adapter `src/khmer-romanization-ipa.js`; Python adapter `src/khmer_ua/romanization_ipa.py`; UI in `src/main.js` displays provisional IPA candidate/status. Orthographic romanization remains separate and explicitly labelled “не вимова”.
- Behavior: longest leading PCGN token is cross-checked against original Khmer base consonant and registered onset IPA. Six exact vowel fixtures require both full Khmer spelling and ASCII romanization: `ក`→`ka`→`kɑː`; `គ`→`ko`→`kɔː`; `កី`→`kei`→`kəj`; `គី`→`ki`→`kiː`; `កា`→`ka`→`kaː`; `គា`→`kea`→`kiə`. The `ka` collision is disambiguated by retaining source spelling. BA b/p abstains. Every candidate remains PROVISIONAL and uses the existing IPA-only Ukrainian target adapter.
- Further evidence gate: the 54 R12a reference-mapping observations in `data/khmer/vowel-context-register.json` are all explicitly `runtime_eligible=false` / `SPECIALIST_REFERENCE_MAPPING_NOT_LEXICAL_TOKEN`. They are not promoted to executable rules. Added 26 negative regression contexts for observed PCGN vowel spellings and two wrong source/romanization pairs; they remain onset-only with unknown vowel tails.
- Explicit limit: general dependent vowels, codas, coeng/syllable-position rules, tone, stress and dialect detail remain PARTIAL / evidence-limited. No canonical IPA or pronunciation-accuracy claim changes.
- Tests: `tests/romanization-ipa.test.mjs`, `tests/test_romanization_ipa.py`, `tests/romanization-ipa-parity.test.mjs`, `scripts/export_romanization_ipa_parity.py`, and `tests/browser/site.spec.js`. Cross-runtime parity covers all registered onsets, six exact vowel fixtures, 26 negative vowel contexts and mismatch abstentions.
- Quality [45585936089](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45585936089): SUCCESS — 516 Python tests, 70 subtests, JS checks, structural/lexical/rule/segmentation parity, deterministic benchmarks and Vite build.
- Chromium [45585936078](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45585936078): SUCCESS.
- External khPOS [45585936092](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45585936092), shared Khmer IPA benchmark [45585936171](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45585936171), and pinned upstream Rust comparison [45585936083](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45585936083): SUCCESS.
- Local tests were not run because no local clone/runtime was available; GitHub Actions is the verification environment.
- Task ledger: bounded onset + six exact vowel adapter DONE_VERIFIED; browser integration DONE_VERIFIED; general contextual vowel/coda/syllable coverage PARTIAL / evidence-limited; independent expert-adjudicated IPA gold remains 0, deferred for public beta per issue #104, and pronunciation accuracy NOT_ASSESSED. PR #572 remains draft and unmerged pending review.


## Current continuation: shared Khmer IPA engine benchmark — 2026-11-25

- Current default-branch base: `de158a3fd47bc151b6f952b2a89c4e67360174fe` (includes merged PR #569).
- Benchmark branch: `bench/khmer-cross-engine-mekongphon-20261125`.
- PR [#570](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/570) merged by squash as `4d928ae9010967c137f65044770523f8cef49c5a`; current `main` at closeout starts from this commit.
- Initial 100-word benchmark code head: `84830e3e8d2fe0c30e555ddef868ac864915fa52`; final two-source benchmark code/test head: `7a9f081795bcfcc5bc4c0b7d55179828cbe2a898` (subsequent PR commits are documentation/register updates only).
- Initial four-engine 100-word MekongPhon run [45499595763](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45499595763): SUCCESS; aggregate-only artifact [14970916634](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45499595763/artifacts/14970916634).
- Final two-source/four-engine run [45500823688](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45500823688): SUCCESS; aggregate-only artifact [14971017765](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45500823688/artifacts/14971017765). Exact-head Quality [45500823635](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45500823635) and Chromium [45500823563](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45500823563): SUCCESS.
- Exact-head project Quality run [45499595556](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45499595556): SUCCESS (Python, JS/web, parity, engine/tokenizer benchmarks, production build).
- Same 100 MekongPhon inputs: project rules 95% non-empty / 94 partial / 74.61% CER; Khmer Phonemizer 100% / 25.71%; Epitran 100% / 114.73%; MekongPhon neural 100% / 12.54%. On 1,509 IPA-Dict forms filtered against visible MekongPhon train/eval files: project rules 58.38% coverage / 858 partial / 83.41% CER; Khmer Phonemizer 100% / 33.40%; Epitran 100% / 114.50%; MekongPhon neural 100% / 14.52%. Neural exact matches drop from 64% on the small MekongPhon set to 14.45% on IPA-Dict. These are source-attested diagnostics, **not accuracy**; independent adjudicated IPA gold remains 0.
- Full methodology and findings: [KHMER-CROSS-ENGINE-BENCHMARK-2026-11-25.md](research/KHMER-CROSS-ENGINE-BENCHMARK-2026-11-25.md).
- Key interpretation: the deterministic engine's low score is driven by 94 onset-only/partial outputs, not 94 full but wrong canonical pronunciations. It is evidence of insufficient productive vowel/coda coverage and an overly restrictive only-output path. MekongPhon is the strongest fallback candidate on this small sample; profile equivalence and rights remain unresolved.
- NCKL/PhonSobon 38,629-pair pronunciation-respelling corpus is identified as a separate third benchmark source, but its targets are Khmer-script respellings rather than IPA and must be evaluated separately. IPA-Dict's 3,286-row Khmer list is the second IPA source; 1,509 words remained after filtering visible MekongPhon overlaps.
- Benchmark harness, report and updated master/register are merged to `main` in `4d928ae9010967c137f65044770523f8cef49c5a`. The exact source/test head `7a9f081795bcfcc5bc4c0b7d55179828cbe2a898` passed Python/JS quality, browser smoke and both dataset benchmark runs before the final documentation-only commits.
- Production neural fallback remains BLOCKED: the static Pages app has no inference backend and browser CSP blocks network calls. The candidate model has 33.6M float32 parameters and no hosted inference provider; a browser-local quantized build or an explicitly approved backend/privacy design is required. Do not silently add a server, transmit user text or bundle unreviewed weights. Next acceptance gate: profile-matched expert pilot, source/model rights review, and explicit runtime/privacy design.


## Previous task record (historical): Lao engine architecture alignment — 2026-11-24

- Repository: `ClippyFirst/Khmer-Ukrainian-Phonetic-System`.
- Starting `main`: `1b8649c4b874fbf34a66012d7e02aa1da04fb6da`.
- Working branch: `feat/khmer-lao-engine-contract-parity-20261124`.
- PR [#568](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/568) was merged by squash as `50d22708a0bda8d47edfd476ae3ff3ed848d18f6`; PR #569 subsequently added the visible orthographic Ukrainian result and was merged as current base `de158a3fd47bc151b6f952b2a89c4e67360174fe`.
- Reference architecture: `ClippyFirst/Lao-Ukrainian-Phonetic-System`, especially `docs/lao-grapheme-ipa-preview.md`.
- Final source/test head: `f579e1444fbda2b186fdf8a04dc9f52f7ebc044e`. Subsequent commits through `3584ce714202c475f3e8f58cc69fe1f34530f9f0` update documentation, benchmark evidence, replica artifacts and handoff registers only. This final handoff refresh is documentation-only; the source/test head remains unchanged.
- Local clone was unavailable because the container could not resolve `github.com`. Repository edits were made directly on this isolated GitHub branch. No local test pass is claimed.
- The #568 implementation and #569 result-card fix are on main; #569's Chromium verification passed. No formal release tag or external setting change was performed.

### Implemented architecture

1. Added `TypedPhoneticResult` and `PhoneticSegment` without replacing the existing public `PhoneticResult` envelope.
2. Added typed statuses `SUPPORTED`, `UNCERTAIN`, `PROVISIONAL`, `UNRESOLVED`; current Khmer lexical proposals remain `UNCERTAIN`, not promoted to `SUPPORTED`.
3. Added source-independent IPA tokenization preserving segment sequence, syllable boundaries, length marks, tone symbols, certainty, provenance and uncertainty.
4. Added one IPA-only Ukrainian target adapter for complete and provisional phonetic results. It does not read Khmer graphemes or romanization.
5. Provisional onset IPA remains `PROVISIONAL`, carries `phonemic_ipa=null`, and always retains one explicit unknown tail; the adapter maps the known run and returns `???` for the remainder.
6. Valid IPA with no Ukrainian target correspondence remains valid IPA; the target value is withheld instead of guessed.
7. Preserved the separate `ORTHOGRAPHIC_ROMANIZATION_FALLBACK` candidate and the opt-in, non-canonical external-provider contract.
8. Integrated Python engine, JavaScript core, Worker output, CLI, UI unit details and `schemas/phonetic-result.schema.json`.
9. Added replica-skill recon, feature matrix, architecture, test plan, bug log and build log under `replica/`.

### Verification ledger

| Check | State | Evidence |
|---|---|---|
| Test-first RED for typed IPA model | DONE_VERIFIED | Initial PR-head Quality failure was the expected missing-module failure |
| Test-first RED for CLI contract | DONE_VERIFIED | Initial CLI tests failed because CLI still called structural parser only |
| Python suite | DONE_VERIFIED | 503 passed + 70 subtests in exact PR-head Quality run [45491600216](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45491600216) |
| Browser deterministic checks | DONE_VERIFIED | Exact PR-head Quality run [45491600216](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45491600216); web engine, runtime, Worker, typed IPA adapter and CLI tests passed |
| Python/JavaScript parity | DONE_VERIFIED | 129 structural, 38 lexical, 46 consonant/rule and 6 segmentation fixtures passed; typed IPA fields are included in rule-output parity |
| Benchmarks and Vite build | DONE_VERIFIED | Exact PR-head Quality run [45491600216](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45491600216) |
| Exact-head Chromium smoke | DONE_VERIFIED | [45491600082](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45491600082) passed 42/42 Playwright tests, including typed IPA detail disclosure |
| Exact-head pinned Rust comparison | DONE_VERIFIED | [45491600143](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45491600143) passed |
| External khPOS comparison | DONE_VERIFIED | [45491600273](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45491600273) passed |
| Linguistic accuracy | NOT_ASSESSED | Independent adjudicated IPA gold corpus remains empty |

### Task ledger

| Task | Status | Acceptance boundary |
|---|---|---|
| `KHM-LAO-ENGINE-CONTRACT-001` | DONE_VERIFIED | Typed result model, shared adapter, Python/JS parity, CLI, schema and uncertainty output; no language-rule transfer |
| `KHM-PROVISIONAL-OUTPUT-001` | DONE_VERIFIED on prior main | Existing onset-first primary output and separate orthographic fallback preserved |
| `KHM-PHON-CONTEXT-001` | PARTIAL | Full contextual vowel/coda/series/length matrix remains incomplete |
| `KHM-IPA-GOLD-001` | BLOCKED | Independent gold has 0 entries; two annotators and adjudicator still required |
| Pronunciation accuracy | NOT_ASSESSED | No gold denominator |
| Manual accessibility audit | DEFERRED | Outside this architecture change |

### PR and branch reconciliation

- PR #568 is historical and merged; it is no longer an open continuation branch. Its exact-head automated workflows passed before merge.
- PR #519 remains open and untouched. It is a separate, diverged hybrid-inference change (73 commits ahead / 200 behind, reported non-mergeable); do not merge blindly.
- Historical branches were not deleted or rewritten.
- No public deployment or formal release was requested or performed.

---

## Prior task record — provisional output and benchmark (historical)

- Repository: `ClippyFirst/Khmer-Ukrainian-Phonetic-System`
- Starting `main` for the provisional-output task: `422023d03283648bea9ca59ef0ea01caedf41698`.
- Final `main`: `fff886dfaca8979387dc6cacbd7417a89020a407`.
- Implementation branch: `feat/khmer-provisional-output-benchmarks-20261124`.
- [PR #566](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/566) merged by squash; final merge commit above.
- Hosting: [GitHub Pages public service](https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System/).
- Methodology: [system page](https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System/system.html).
- No formal release tag was created.

## User-requested outcome: non-blocking output

The primary browser output no longer needs to suppress all useful material when full canonical IPA is unavailable.

1. If the source registry supports the onset, display an onset-only IPA-derived Ukrainian hint followed by `???`.
2. If no onset IPA hint is available but a BGN/PCGN-derived orthographic candidate exists, display that candidate followed by `???`, explicitly typed as `ORTHOGRAPHIC_ROMANIZATION_FALLBACK`.
3. If neither candidate exists, display `???`.

The browser visibly distinguishes `IPA_DERIVED_PARTIAL` from `ORTHOGRAPHIC_ROMANIZATION_FALLBACK`; the latter is explicitly **not IPA and not a pronunciation claim**. `display_status=PROVISIONAL` is separate from canonical `status`, `canonical_ipa`, and `canonical_ua`. The separate romanization mode remains separate. Unknown material is not silently deleted or guessed.

The Python reference engine preserves source-registered onset-only previews on withheld lexical fixtures and marks these as partial. It does not turn an orthographic fallback into IPA. Python/JavaScript parity tests cover shared onset fallback fixtures.

## Verified engineering benchmark

Quality run [45474564623](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45474564623), PR code head `ccb40414d85fde0a0d9b7c6ef9de285f9f7d5f2a):

| Measure | JavaScript core | Python engine |
|---|---:|---:|
| Runtime | Node v24.22.3 | Python 3.12.16 |
| Unique NFC inputs | 39 | 39 |
| Warm-up / measured batches | 5 / 25 | 5 / 25 |
| Median batch latency | 1.3028 ms | 5.2737 ms |
| Throughput | 29,934.7 inputs/s | 7,395.16 inputs/s |
| Complete / partial / unresolved | 37 / 2 / 0 | 37 / 2 / 0 |

Observed Node/Python ratio: 4.05× in this CI environment. This is not a browser-device latency guarantee or a pronunciation-accuracy score.

Tokenizer stress: 8,000 code points, 61,980 dictionary entries, 7.65 ms median, 1,046,065 code points/s, source preservation PASS. The external khPOS and pinned upstream Rust comparisons passed. These assess segmentation only.

Full benchmark and limitations: [KHMER-ENGINE-BENCHMARK-2026-11-24.md](research/KHMER-ENGINE-BENCHMARK-2026-11-24.md).

## Exact final-main verification

All workflows below completed successfully on final main commit `fff886dfaca8979387dc6cacbd7417a89020a407`:

- [Quality checks — 45474856164](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45474856164): Python suite, web checks, structural/lexical/consonant/segmentation parity, engine benchmark, tokenizer benchmark and production build.
- [Chromium browser smoke — 45474855979](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45474855979): PASS.
- [External khPOS segmentation benchmark — 45474855939](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45474855939): PASS.
- [Pinned upstream Rust comparison — 45474856176](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45474856176): PASS.
- [GitHub Pages deployment and live smoke test — 45474855848](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45474855848): PASS. The workflow fetched the deployed home page, methodology page, JavaScript and CSS assets successfully and exercised the production site in Chromium.

Local tests were not run in this session because the local clone/network route was unavailable; GitHub Actions executed the listed checks.

## Task ledger

| Task | Status | Boundary |
|---|---|---|
| `KHM-PROVISIONAL-OUTPUT-001` | DONE_VERIFIED | Main browser UI exposes onset-first partial output, then typed orthographic fallback, then `???`; Chromium passed |
| `KHM-ENGINE-BENCHMARK-001` | DONE_VERIFIED | Shared 39-input Python/Node benchmark, runtime versions, throughput and output coverage recorded |
| Tokenizer stress benchmark | DONE_VERIFIED | 8,000-code-point stress case; source preserved |
| External segmentation comparisons | DONE_VERIFIED | khPOS and pinned upstream Rust comparisons passed |
| `KHM-PHON-CONTEXT-001` | PARTIAL | Full profile × consonant series × vowel × coda × syllable type × length × tone/stress coverage is not established |
| `KHM-IPA-GOLD-001` | BLOCKED | Independent adjudicated IPA gold corpus has 0 entries; issue #104 requires two annotators and an adjudicator |
| Pronunciation accuracy | NOT_ASSESSED | No gold denominator exists; benchmark coverage is not accuracy |
| Manual accessibility audit | DEFERRED | Retained as previously scoped |

## PR and branch reconciliation

- PR #566 was reviewed against current main, had no merge conflicts or review-blocking comments, passed all four PR-head workflows, and was squash-merged.
- PR #519 remains open and untouched. It is a separate hybrid-inference change, currently diverged and reported non-mergeable; do not merge blindly. Reconcile its diff against current main before any future reuse.
- Historical branches were not deleted or rewritten.
- No formal release was created.

## Next genuine research blockers

1. Build a profile-compatible lexical/audio cross-product across consonant series, vowels, codas, syllable shape, length and tone/prosody.
2. Curate independent IPA gold with two annotators and a third adjudicator under issue #104; only then measure held-out pronunciation accuracy.
3. Continue specialist review of the provisional phonological rules and Ukrainian adaptation. Never promote romanization candidates to IPA or infer unsupported vowel/coda/tone values.

**Release assessment:** public beta is deployed and the engineering path is verified. This remains a research-ready partial prototype, not a linguistically validated G2P product.


### Final exact-head verification update — 2026-11-24 21:34 UTC

The pinned upstream Rust comparison has now completed successfully on the final PR head `3ecbbbdbe4ffefbb02c0c7e7c55fd017c2ee8443`.

| Required check | Final exact-head result |
|---|---|
| Quality / Python | PASS — 503 tests + 70 subtests |
| Browser / Chromium | PASS |
| External khPOS benchmark | PASS |
| Pinned upstream Rust comparison | PASS |
| GitHub commit check-runs | 5/5 successful |
| PR mergeability | mergeable=true |
| PR review threads | 0 |
| PR state | OPEN, non-draft; not merged |
| Main branch | unchanged at `1b8649c4b874fbf34a66012d7e02aa1da04fb6da` |

Exact workflow runs:
- [Quality checks](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45492207753)
- [Browser smoke](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45492207565)
- [External khPOS benchmark](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45492207569)
- [Pinned upstream Rust comparison](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45492207566)

The external benchmark pins upstream `Alujack/khmer-tokenizer` at `f38eae5924d4e41a46fd2204cf6951cdb0dc8908`, uses its 61,980-entry dictionary, and scores 1,000 corpus sentences / 10,778 gold tokens. The corpus is CC BY-NC-SA 4.0 and was downloaded temporarily by CI; it was not copied into the repository. The benchmark evaluates tokenization/segmentation, not phonetic transcription. Therefore it is valid external segmentation evidence but must not be cited as Khmer IPA accuracy.

The PR now meets its engineering acceptance criteria. It remains unmerged because no explicit merge instruction was given. The only remaining work for this branch is owner review/merge; linguistic research tasks remain as previously recorded (independent IPA gold = 0; pronunciation accuracy NOT_ASSESSED; full contextual phonology PARTIAL).


## Final continuation — romanization-mediated IPA fallback (2026-11-25)

**Owner decision:** the approved design is implemented on a dedicated branch. The implementation intentionally remains conservative: direct IPA is still preferred; the romanization mode may derive a typed PROVISIONAL IPA candidate from the original Khmer spelling plus its BGN/PCGN-derived ASCII romanization; every Ukrainian pronunciation output is passed through the existing IPA-only target adapter. The separate orthographic romanization card remains visible and explicitly says it is not pronunciation.

### Implementation and evidence boundary

- Branch: `feat/romanization-mediated-ipa-20261125`
- PR: [#572 — Add conservative romanization-mediated IPA fallback](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/572)
- Exact final head: `20b860c01965ea2ea49cca439c26ab57ef351a8e`
- Base: `main` at `e972cd503f3670d08a2fbf0812efdc701513a810`
- 17 changed files; Python and JavaScript implementations; browser integration; source inventory, parity and negative tests.
- Registered Khmer onset tokens are checked against original Khmer consonants and source IPA. The BA b/p ambiguity abstains.
- Only six exact, source-aligned series/vowel syllable fixtures produce a full provisional IPA candidate, and only when both original Khmer spelling and ASCII romanization match.
- Twenty-six other observed PCGN vowel spellings and two deliberately mismatched fixtures are negative cases: they retain an onset-only PROVISIONAL candidate and an explicit unknown vowel tail. No unsupported vowel is inferred.
- A review of 54 R12a reference mappings found all are `runtime_eligible=false` / `SPECIALIST_REFERENCE_MAPPING_NOT_LEXICAL_TOKEN`; they are not executable lexical rules.
- No candidate is promoted to SUPPORTED or canonical IPA. No neural model, remote service, or new runtime dependency was introduced.

### Exact-head verification

All six GitHub commit checks on the exact head completed successfully:

| Check | Result | Evidence |
|---|---|---|
| Quality / Python + JS + parity + deterministic benchmarks + Vite build | PASS — 516 Python tests and 70 subtests; shared browser-runtime register contract passed | [45586289529](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45586289529) |
| Chromium | PASS — 44 Playwright tests | [45586289504](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45586289504) |
| External khPOS comparison | PASS | [45586289526](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45586289526) |
| Shared IPA engine held-out benchmark | PASS | [45586289507](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45586289507) |
| Pinned upstream Rust comparison | PASS | [45586289555](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45586289555) |
| Additional Quality workflow | PASS | Exact-head check run above |

Local execution was not available in this session; verification was performed by GitHub Actions. No claim of locally run tests is made.

### Current task ledger

| Task | Status | Acceptance / remaining work |
|---|---|---|
| `KHM-ROM-IPA-ADAPTER-001` | DONE_VERIFIED | Bounded source-checked onset inventory, six exact syllable fixtures, explicit abstention and 26 negative vowel cases; Python/JS semantic parity passed. |
| `KHM-ROM-IPA-UI-001` | DONE_VERIFIED | Romanization mode displays the IPA-mediated provisional lane; orthographic romanization remains separate and marked “не вимова”; Chromium 44/44. |
| `KHM-ROM-IPA-CONTEXT-001` | PARTIAL / evidence-limited | General vowel-series × dependent-vowel × coda × coeng/syllable-position rules, register harmony, stress/tone and dialect remain open. Requires profile-compatible lexical/audio evidence and specialist review; do not extrapolate from six fixtures or 54 reference mappings. |
| `KHM-IPA-GOLD-001` | DEFERRED for public beta | Per owner decision in [issue #104](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/issues/104), expert-adjudicated gold remains 0 and accuracy remains NOT_ASSESSED. It is still mandatory before expert-validated or production linguistic claims. Acceptance: versioned IPA convention, two independent annotators, third adjudicator and curator, private blind intake, rights-checked items and 30-item pilot. |
| Pronunciation accuracy | NOT_ASSESSED | No independent gold denominator; engineering/segmentation benchmarks are not pronunciation accuracy. |
| Production model/provider integration | DEFERRED / separately gated | No model or service was added; rights, profile, privacy, runtime and deployment requirements remain separate decisions. |

### PR and release state

- PR #572 was merged by squash as `747e9388e0d68b16f2cc29113b9fdea648d2d7b2`; its exact-head checks passed and it had no review threads.
- PR #519 remains separate and untouched; it is a divergent hybrid-inference proposal and must be reconciled independently.
- PR #572 was merged; Pages deployment is triggered by the subsequent `main` update and must be verified independently. No formal release tag was created.
- Assessment: the romanization-mediated fallback is engineering-verified within its narrow inventory. The repository remains a research-ready partial prototype, not a linguistically validated Khmer G2P product.


## Browser-local neural IPA engine port — final closeout (2026-11-25)

**Owner request:** make an IPA-producing engine available in the public website instead of stopping at unresolved markers. The implementation is merged and deployed.

- PR: [#578 — Port MekongPhon IPA inference into the browser](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/578), merged by repository owner.
- PR #578 merge commit: `520a1592345ccabbf859bc88f024485631306f73`.
- PR #579 documentation closeout merged as `a23412eb5ec17568d49d65fd86a1d69a94dcce65`; latest main SHA at this handoff: `a23412eb5ec17568d49d65fd86a1d69a94dcce65`.
- Branch used: `feat/browser-local-mekongphon-ipa-20261125`.
- Public service: https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System/
- Model: `byumatrixlab/khmer-ipa`, revision `20e069d384b240da76320e1569958568c12a54bc`; pinned model-card metadata declares Apache-2.0. The upstream training/evaluation corpus is not copied or redistributed; its rights remain unresolved.

### Delivered behavior

- The canonical deterministic engine remains the primary source-backed path.
- The reported phrase `សភាតំណាងប្រជាជនកម្ពុជា` now has source-located lexical components and a direct IPA → Ukrainian result: `/saʔ.pʰiə tɑm.naːŋ/ /prɑː.ciə.cŭən/ /kam.pu.ciə/` → `сап'іє тамнанг пратьієтьуен кампутьіє`. These fixtures are PROPOSED / secondary lexical evidence, not independent expert gold.
- A separate “Запустити локальну модель” action runs MekongPhon in a dedicated browser Worker. It lazy-loads about 35 MB of same-origin INT8 ONNX model weights only after the user asks; input text remains in the browser and no inference endpoint is used.
- Browser ByteLevel BPE tokenizers are checked against the pinned Transformers tokenizers. The model's raw IPA is shown separately as PROVISIONAL and passed through the existing typed IPA → Ukrainian adapter; it never silently overwrites canonical deterministic output.
- For the reported phrase the ONNX candidate is `saʔpʰiedɑmnaaŋprɑciecʊənkampucie`. FP32 ONNX differs from pinned Transformers by 3.03% CER on this probe; INT8 matches FP32 exactly. This is port parity, not phonetic accuracy.
- ONNX Runtime Web 1.23.2 is vendored with verified npm integrity and MIT notice. The model training corpus is excluded.

### Exact verification evidence

| Gate | Status | Evidence |
|---|---|---|
| Python tests, web checks, parity suites, deterministic benchmarks and Vite build on merged main | DONE_VERIFIED | Quality [45625848740](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45625848740) SUCCESS |
| Pinned model export and tokenizer parity | DONE_VERIFIED | Main Pages workflow [45625848945](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45625848945): export and tokenizer parity passed |
| Browser-local inference | DONE_VERIFIED | Model-enabled Chromium test passed 46/46 in exact PR Quality [45624434366](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45624434366), including the reported phrase and no-external-request assertion |
| PR browser smoke | DONE_VERIFIED | [45624453942](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45624453942) SUCCESS |
| Main browser smoke | DONE_VERIFIED | [45625848767](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45625848767) SUCCESS |
| GitHub Pages deployment and deployed asset smoke | DONE_VERIFIED | [45625848945](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45625848945) SUCCESS; manifest revision, encoder/decoder ONNX files and WASM runtime were fetched successfully |
| Independent pronunciation accuracy | BLOCKED / NOT_ASSESSED | Independent adjudicated Phnom Penh IPA gold remains 0; MekongPhon profile match remains UNVERIFIED; model outputs remain PROVISIONAL |

### Remaining genuine blockers

1. **Linguistic validation:** establish a licensed, split-independent, expert-adjudicated Phnom Penh IPA gold corpus, dialect/profile protocol and annotator agreement. Until then do not claim model accuracy or promote model output to canonical SUPPORTED IPA.
2. **Training-corpus rights:** upstream model artifact license does not license the training corpus. Keep the corpus out of the repository, build and runtime assets until rights are independently clarified.
3. **General coverage:** this model improves fallback availability but does not prove complete contextual Khmer phonology, tone, register, syllabification or dialect handling for arbitrary input.

The engineering port and public deployment are DONE_VERIFIED. The product remains a research-ready public beta, not an expert-validated or production-linguistically-validated Khmer G2P system. No formal release tag was created.

## Deterministic neural-distilled Khmer IPA engine — current continuation (PR #582)

### Starting point and architecture decision

The requested target is a **local deterministic engine developed from an offline neural teacher**, not a neural model that runs on the website.

`pinned licensed phonemic source → offline neural teacher → evidence-gated static distillation → deterministic local engine → typed IPA → Ukrainian IPA adapter`.

The website does not load neural weights, ONNX Runtime or call a remote inference API. It runs the existing structural/rule engine, the local phonemic lexicon and a static candidate table generated offline. All Ukrainian phonetic output passes through the shared IPA adapter.

### Delivered implementation

- Pinned Google `language-resources` Khmer pronunciation lexicon at commit `a90601024f07ab7e96c911243324e0adeb16da96`; the TSV itself declares CC BY 4.0. The companion Festvox phonology JSON has unresolved file-license scope and is not copied or redistributed. The 54-token runtime map is validated directly against the licensed TSV.
- Added explicit Google phonemic-token → typed IPA adapter. Source tokens, syllable boundaries, vowel length, provenance and mapping uncertainty are preserved. Unknown tokens fail closed.
- Generated eight reproducible lexical shards covering 62,118 non-empty Khmer phonemic rows; four multi-pronunciation spellings remain multi-candidate, and 61 blank rows remain unresolved.
- Integrated exact-form lookup into Python and browser engines without promoting unadjudicated Google candidates into Strict.
- Trained a project-owned offline neural teacher with word-disjoint train/dev/test splits and atomic phoneme-token targets.
- Distilled 2,532 OOV orthographic syllable candidates into a static table. Browser Super-soft reads this same-origin JSON table; no model inference runs in the browser.
- Integrated the deterministic tiers into the local Web Worker and local fallback. The production interface no longer presents a standalone neural-model button.
- Fixed the status notice so local Google dictionary candidates and offline neural-distilled candidates are not mislabeled as external provider results.

### Evidence and limitations

- Prior complete Quality/teacher/distillation workflow [45653367069](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45653367069) passed on its exact head.
- Teacher held-out source-label metrics: 84.18% word exact, 4.33% phoneme-token error rate, 100% source-label coverage. These are not independent IPA accuracy.
- Distillation composition diagnostic: 2,532 candidates; 63.86% exact, 14.19% token error rate, 98.4% composition coverage under a syllable-count alignment assumption. Teacher agreement does not promote rules to SUPPORTED.
- Preliminary Google phonemic-to-IPA concordance: 6/6 R12A vowel-context examples; 3/7 overlapping source-attested lexical examples exact, with four conflicts preserved. This is not a gold benchmark.
- Independent adjudicated IPA gold remains 0. Google source profile equivalence to `khmer-pph-careful-citation-v1` remains UNVERIFIED. Accuracy is NOT_ASSESSED.
- Strict > Soft > Super-soft accuracy ordering cannot be demonstrated without independent gold. Soft coverage is designed to exceed Strict; Super-soft guarantees non-empty display output, but that does **not** mean 100% complete IPA or 100% known pronunciation.

### Current verification state

- Browser smoke failed on older heads due to stale test expectations about canonical unresolved markers and provenance, then exposed a real status-notice bug. Tests were updated to reflect the typed contract and the notice bug was fixed in `755a89c695e93594adb3c980f2cc87adde80f6fd`.
- External khPOS and pinned upstream Rust comparisons passed on the preceding head `12b2675fc44eecd0c12e5caf5a8409d91aabbf67`.
- Latest exact-head Quality/browser/benchmark reruns after `755a89c` and documentation updates remain pending at this handoff. Do not report release readiness yet.
- Container has no repository checkout and DNS to github.com fails; no local test commands were executed. GitHub Actions exact-head runs are the verification source.

### Current task ledger

| Work item | Status | Acceptance / blocker |
|---|---|---|
| MekongPhon direct IPA source-matrix diagnostic | DONE_VERIFIED as a failed promotion gate | 0/6 exact, 44.44% CER in greedy and beam-4; not selected as teacher |
| NCKL respelling → phonemizer bridge | DONE_VERIFIED as negative control | Split 8/12 exact; whole-string and spaced-string each 7/12 exact; all bridge variants 6.93% CER vs direct phonemizer 11/12 exact, 0.99% CER; not integrated |
| Google source inventory, token map and typed IPA adapter | DONE_VERIFIED on prior successful Quality run; exact latest head pending | Source hashes, inventory and six-case screening checked; four lexical conflicts remain |
| Google deterministic lexicon and cross-runtime lookup | DONE_VERIFIED on prior successful Quality run; exact latest head pending | Eight shards, ambiguity and blank rows preserved |
| Project-owned neural teacher | DONE_VERIFIED on prior teacher workflow | Current-head rerun pending; metrics are source-label prediction only |
| Static neural-distilled OOV table | DONE_VERIFIED as provisional research artifact | 2,532 candidates; zero promoted to SUPPORTED |
| Browser/Python deterministic tier integration | PARTIAL | Code exists; exact-head Quality/Chromium and whole-branch review pending |
| GitHub Pages deployment of this branch | DEFERRED until integration | Pages deploys from main only; this branch has not been deployed |
| Independent IPA accuracy/profile equivalence | BLOCKED | Gold count 0; target profile equivalence UNVERIFIED |
| Final release readiness | TODO | Requires one final green SHA, code review, artifact drift and clean build |

### Branch and PR reconciliation

- PR #582 remains draft on `feat/deterministic-neural-distillation-20261125`; no merge or deployment has been performed.
- PR #519 remains open and untouched because it is a divergent earlier provider/hybrid proposal.
- Earlier MekongPhon browser port is retained as historical research/diagnostic, not the primary deterministic engine.
- No user branch was deleted, no release was published, and no external settings or license choices were changed.

### Next genuine acceptance gates

1. Complete exact-head Quality and browser smoke; fix every real failure with regression tests.
2. Inspect current-head teacher/distillation artifacts and confirm deterministic regeneration.
3. Run Python suite, JS checks, cross-runtime parity, lexicon generator drift check, benchmarks, Vite build and Chromium production tests on one final SHA.
4. Review all PR #582 changes against main and reconcile the open divergent PR without blind merging.
5. Update this handoff and the audit with final commit and actual run links.
6. Keep independent accuracy/profile equivalence blocked until adjudicated IPA gold exists. Only then decide whether PR #582 is ready for integration and Pages deployment.


## Superseding execution status — 2026-11-25 (exact head 686a9f5)

This section supersedes earlier pending/queued statements above for the exact head `686a9f5dcdcdf6ffd08c934e45f95a48a3e18e61`. Base `main` remained `8838a1f33b03aa1bad7c045c216305bb3e60e3f9` during verification.

### Verified implementation and checks

- Quality workflow [45690493937](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45690493937): **success**. Python suite: 564 passed plus 70 subtests. Google teacher completed all 12/12 epochs; its held-out Google-source-label test reported 84.175% word exact match, 4.331% phone-token error rate and 100% output coverage. These are source-label prediction metrics, not independent IPA accuracy.
- The same run's deterministic distillation reported 2,532 accepted candidates and 89 rejected internal-boundary candidates from 2,621 OOV syllable candidates; 63.855% held-out composition exact match, 14.194% phone-token error rate and 98.419% composition coverage under the count-only assumption that orthographic syllable count equals Google phonological dot count. No rules were promoted. Accuracy is null / `NOT_ASSESSED_NO_INDEPENDENT_IPA_GOLD`; profile equivalence remains `UNVERIFIED`.
- The generated teacher artifact is attached to run 45690493937 (artifact 15059945245). Source is pinned at revision `a90601024f07ab7e96c911243324e0adeb16da96`, SHA-256 `b3f2e700d07d6c01a4c8cac5aa2f13b9a66885668ac482cc0c513f73c56495e5`, CC BY 4.0, 62,179 source rows, 62,118 non-empty rows and 61,214 unique spellings with pronunciation.
- The exact-head Pages build-check in run 45690493937: **success**; it staged the actual generated candidate table, built the Pages site and ran Chromium against that staged artifact. Pages-specific browser suite: **49 passed**, including the real static-table execution, same-origin worker, no external network requests for Khmer input, local fallback, latest-input race guard and no standalone neural model in production.
- Exact-head generic Chromium smoke [45690493765](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45690493765): **success, 48 passed**.
- Exact-head shared Khmer IPA engine benchmark [45690493847](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45690493847): **success**; external khPOS benchmark [45690493805](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45690493805): **success**; pinned upstream Rust comparison [45690494064](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45690494064): **success**.
- Earlier fixed-count expectations were removed. CI and browser assertions now validate the accounting invariant `accepted + rejected == OOV candidate inventory`, because teacher outputs may legitimately change the accepted/rejected split while preserving complete accounting.

### Final task ledger at this head

| Work item | Status | Evidence / remaining acceptance |
|---|---|---|
| Pinned Google source inventory, attribution and typed phonemic → IPA adapter | DONE_VERIFIED | Exact-head Quality success; no claim that source phonemic labels are independent IPA gold |
| Deterministic lexical shards and Python/browser parity | DONE_VERIFIED | Exact-head Quality success |
| Offline neural teacher and reproducible static OOV distillation | DONE_VERIFIED as provisional research pipeline | 12 epochs; artifact 15059945245; 2,532 accepted / 89 rejected; zero rules promoted |
| Browser worker, local fallback and deterministic tier integration | DONE_VERIFIED for implemented contract | Exact-head generic Chromium 48/48 and Pages artifact Chromium 49/49 |
| Production build with actual generated static table | DONE_VERIFIED | Exact-head `pages-build-check` success; this is a build check, not a deployment |
| Strict > Soft > Super-soft empirical accuracy ordering | BLOCKED | Requires independent adjudicated IPA gold; none exists |
| Independent pronunciation accuracy and Google target-profile equivalence | BLOCKED | IPA gold count 0; profile equivalence `UNVERIFIED` |
| Live GitHub Pages deployment | TODO pending PR integration | PR #582 is still a draft and has not been merged; after merge verify the main-branch Pages deployment and live URL/assets |

### Branch and integration state

- PR #582 remains the active implementation PR on `feat/deterministic-neural-distillation-20261125`; verified code head is `686a9f5dcdcdf6ffd08c934e45f95a48a3e18e61`. It was mergeable/clean against unchanged main when checked; integration and deployment have not yet occurred.
- PR #519 remains untouched because it is a divergent earlier provider/hybrid proposal. PR #572 is already merged. PR #573 remains closed/unmerged due unresolved licensing/data scope. No user branch was deleted, no force push was used, and no release was published.
- The implementation is now **build-verified and ready for integration review**, but it is not a linguistically validated production release: independent IPA accuracy and profile equivalence remain evidence-blocked. A successful Pages build-check must not be described as a live deployment.
- No local commands are claimed: the working container has no repository checkout and could not resolve GitHub DNS. All stated checks above are remote GitHub Actions results.


## Final superseding status — exact head 77e5ee4 (2026-11-25)

This entry supersedes the prior metrics and pending-status entries for this continuation. Verified branch head: `77e5ee43266a622978dd37e92cf54231a1921860`; base `main`: `8838a1f33b03aa1bad7c045c216305bb3e60e3f9`.

### Final exact-head verification

- Quality workflow [45697903503](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45697903503): **success**. Python tests: 564 passed plus 70 subtests; lexicon/schema/parity and web checks passed; teacher, distillation, source matrix and NCKL diagnostic jobs succeeded. The browser-model export job was correctly skipped for this architecture.
- Generic Chromium smoke [45697903507](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45697903507): **success, 48 passed**. Shared engine benchmark [45697903476](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45697903476), external khPOS benchmark [45697903391](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45697903391), and pinned upstream Rust comparison [45697903367](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45697903367): **all success**.
- Exact-head Pages build-check: **success**. It downloaded teacher artifact 15061573629, staged the generated table into `public/data`, verified staged/build artifact identity, built the Pages site and executed Chromium against the real static table: **49 passed**. This remains a build-check, not a live deployment.
- Teacher artifact source pin remains revision `a90601024f07ab7e96c911243324e0adeb16da96`, source TSV SHA-256 `b3f2e700d07d6c01a4c8cac5aa2f13b9a66885668ac482cc0c513f73c56495e5`, CC BY 4.0; 62,179 source rows, 62,118 non-empty rows, 61,214 unique spellings with pronunciation.

### Exact-head teacher and distillation metrics

- Teacher training completed 8 of 12 requested epochs. Held-out Google-source-label prediction: 82.7772% word exact match, 4.7722% phone-token error rate, 100% output coverage. These are source-label prediction metrics, not independent IPA accuracy.
- Distillation: 2,539 accepted provisional candidates + 82 rejected internal-boundary candidates = 2,621 OOV syllable candidates. Held-out composition diagnostic: 63.9279% word exact match, 13.2874% phone-token error rate, 98.6166% coverage and 100% syllable-boundary-count agreement under the count-only orthographic-syllable-count/Google-dot-count assumption. No rules were promoted.
- Checkpoint SHA-256: `96ecb67d06293cd1c9ead51911d7e842d2310412c7174d96281993cbb627590b`. Accuracy remains null / `NOT_ASSESSED_NO_INDEPENDENT_IPA_GOLD`; profile equivalence remains `UNVERIFIED`; IPA gold count remains 0. Metrics must not be described as independent phonetic accuracy.

### Provenance correction

The artifact stores its checkpoint digest at `artifact.teacher.checkpoint_sha256`, not at the artifact root or individual candidate rows. Both browser loading paths (Worker and local fallback) now propagate that digest into each candidate's `teacher_checkpoint_sha256` field. The engine result's `neural_teacher_checkpoint_sha256` therefore carries the actual checkpoint provenance instead of null. The worker contract test asserts propagation in both paths. This correction is in the verified exact head.

### Final ledger and integration state

| Item | Status | Evidence / remaining acceptance |
|---|---|---|
| Google source pin, attribution, typed phonemic → IPA adapter, deterministic lexicon and parity | DONE_VERIFIED | Exact-head Quality success |
| Offline teacher and static deterministic OOV table | DONE_VERIFIED as provisional research pipeline | Artifact 15061573629; metrics and limits above; zero rules promoted |
| Strict/Soft/Super-soft browser engine, same-origin worker, local fallback, provenance | DONE_VERIFIED for implemented contract | Exact-head 48/48 generic and 49/49 Pages-artifact Chromium tests |
| Production Pages build with real generated table | DONE_VERIFIED | Exact-head Pages build-check success; no live deploy yet |
| Empirical accuracy ordering Strict > Soft > Super-soft | BLOCKED | Requires independent adjudicated IPA gold |
| Independent pronunciation accuracy / target-profile equivalence | BLOCKED | IPA gold count 0; profile equivalence UNVERIFIED |
| Live GitHub Pages deployment | TODO pending PR merge | After merge verify main-branch deployment and live URL/assets |

PR #582 is marked ready for review, open, and mergeable against unchanged `main`; it has not yet been merged. PR #519 remains untouched as a divergent earlier provider/hybrid proposal; PR #572 is already merged; PR #573 remains closed/unmerged due unresolved licensing/data scope. No branches were deleted, no force push was used, and no release was published. The implementation is build-verified and integration-ready, but not a linguistically validated production release until independent IPA gold and target-profile evidence exist.


## Post-merge and live deployment verification — 2026-11-25

This is the final superseding deployment note. The implementation PR #582 was squash-merged to `main` as `62492f06c0b36a55427424dd017215679f2038d6` (parent: `8838a1f33b03aa1bad7c045c216305bb3e60e3f9`). The main-branch Quality workflow `45701433046` completed successfully. Main-branch Pages deployment workflow `45701432971` completed successfully: teacher artifact generation/distillation and validation, static-table staging, web checks, production build, production Chromium exercise, Pages configuration, and artifact upload all succeeded. The Pages deployment job itself concluded success.

**Live site:** https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System/ . A fresh live fetch returned the public beta application. Its built HTML references `assets/service-CqLRfFnl.js`, `assets/main-CuKGjaI7.js`, and `assets/main-D59EhEYu.css`. The deployed service bundle contains the local `khmer-engine.worker-Hh2spuQ0.js` Worker reference and fetches `../data/google-neural-distilled-syllables.json`; both the hashed Worker bundle and static JSON artifact were served successfully from the same GitHub Pages origin. A live browser interaction using `ខ្មែរ` in Strict rendered `/kʰmae/` and Ukrainian `к'мае`, romanization `Khmer`, with no reported browser console or network errors. This is a runtime smoke check on one lexical fixture, not a broad pronunciation accuracy test. A further live OOV/Super-soft interaction timed out and is **not** counted as verified; the exact-head CI Pages Chromium run remains the comprehensive build-time evidence (49 passed).

**Final teacher artifact evidence** (Quality PR run `45699114121`, artifact `15061573629`): teacher 12/12 epochs, 84.18% held-out Google-source-label word exact match, 4.33% phone-token error rate, 100% output coverage. Distillation yielded 2,532 accepted candidates + 89 rejected internal-boundary candidates = 2,621 OOV syllable candidates; held-out composition diagnostic 63.86% exact match, 14.19% phone-token error rate, 98.42% coverage. These are source-label prediction and composition diagnostics only, not independent IPA accuracy. No rules were promoted; independent adjudicated IPA gold remains 0 and target-profile equivalence remains UNVERIFIED. Do not carry forward earlier artifact metrics (2,539 + 82; 82.78% teacher exact match) as the final merged artifact metrics.

**Final disposition:** the deterministic engine is merged and deployed as a public research beta; implementation/build/runtime smoke gates are passed. It is not a linguistically validated production release. Strict/Soft/Super-soft empirical accuracy ordering, pronunciation accuracy, and target-profile equivalence remain evidence-blocked until an independent expert-adjudicated IPA gold corpus and explicit profile adjudication exist. The Super-soft 100% promise is display coverage with explicit unresolved markers, not 100% verified pronunciation accuracy.


## 2026-11-25 follow-up: generalize Soft Khmer → IPA and remove false unknown tails (PR #583)

**Status at this checkpoint: PARTIAL — implementation and regression tests are in PR #583; exact-head CI and Pages verification are pending.** This entry supersedes earlier statements that the neural-distilled candidate table is only consumed by Super-soft.

### New evidence from the reported failing input

The four syllables shown in the user reproduction were already present in the pinned Google phonemic source lexicon; no words were added to the dictionary:

| Khmer | Existing source phonemic row | Typed IPA candidate | Ukrainian adapter output |
|---|---|---|---|
| រុង | `r u ŋ` (row 45018) | `/ruŋ/` | рунг |
| ឡឺត | `l əə t` (row 60848) | `/ləːt/` | лет |
| ឡាវ | `l aa w` (row 60741) | `/laːw/` | лав |
| ឌី | `ɗ ii` (row 22023) | `/ɗiː/` | ді |

The neural teacher independently produced the same four source-token sequences from the orthographic input. The previous display added a trailing `???` to complete phonemic candidates, confusing profile uncertainty with a genuinely missing phoneme. The canonical Ukrainian IPA adapter maps consonantal `/w/` to `в`, not `у`; the legacy `compatibility_ru: у` value is not the default. Keep `/aw/` (a diphthong) distinct from `/aːw/` (long vowel plus consonant): the former maps to `ау`, while the latter maps to `ав`. The adapter must preserve `ː` until longest-match segmentation, then render long-vowel quantity without a separate Ukrainian mark. The separate BGN/PCGN orthographic route remains distinct.

### Implementation in PR #583

- Complete Google phonemic candidates now pass through the typed Google-phonemic → IPA → Ukrainian adapter without a fabricated `???` suffix. They remain explicitly `PROVISIONAL` because the selected pronunciation profile has not been independently adjudicated.
- The offline teacher's static artifact is being expanded from lexicon-derived OOV syllables to generated CV and CVC patterns using the pinned source vocabulary. This is a pattern-derived candidate space, not a patch adding the reported words to a dictionary.
- Soft consumes only generated CV/CVC candidates plus existing exact source-backed candidates. Super-soft additionally sees the broader exploratory OOV candidate inventory and orthographic fallbacks. Strict continues to exclude unadjudicated model candidates.
- All model-generated rows remain `PROVISIONAL`; no phonological rule is promoted to verified.

### Verification state

- Local inference using the saved teacher checkpoint produced `r u ŋ`, `l əə t`, `l aa w`, and `ɗ ii` for the four reported forms.
- The four source lexicon rows were independently located in the pinned eight-shard data.
- Regression tests now cover the four exact source-backed forms and the generated OOV CV form `កិ`; the latter is a test probe, not a lexical addition.
- An early regression exposed a real adapter bug: `/aːw/` was reduced to `/aw/` before longest-match segmentation, so the long vowel plus consonantal `/w/` was incorrectly rendered as `лау`. PR #585 fixed the adapter by preserving `ː` through matching; `/aw/ → ау`, `/aːw/ → ав`, `/laːw/ → лав`. The initial 48-test run is historical and superseded by exact-head checks on PR #585 and the subsequent Pages deployment.
- No independent adjudicated IPA gold was added. Accuracy, target-profile equivalence, and the empirical Strict > Soft > Super-soft accuracy ordering remain unverified.


## 2026-11-26 follow-up: Pages deployment validator fix (PR #586)

- PR #585 has now been squash-merged to main as `08b3ef4dcd77f9631d14682cd7e66878a90638e6`. It preserves `ː` through longest-match IPA mapping: `/aw/ → ау`, `/aːw/ → ав`; the reported phrase now renders `рунг лет лав ді` in the browser test. The fix is merged but awaits the next successful Pages deployment.
- The remaining deployment blocker is PR #586: `scripts/validate_google_distilled_syllables.py` now adds the repository `src` directory before importing `khmer_ua`, and a subprocess regression test removes `PYTHONPATH` to prove the validator is self-contained. CI is configured to run the offline teacher and Pages build-check on this branch. PR #586 remains open pending exact-head Quality, Chromium and Pages artifact verification.
- Do not claim the live Pages site contains PR #583 or PR #585 until the main deployment workflow succeeds and live app, Worker, static JSON artifact and the reported phrase are smoke-tested.


## 2026-11-26 final deployment and /w/ correction

- PR #583 merged as `58691bdc80c2c83882e765aa89ebcfb28a86f509`; it adds generated CV/CVC candidate generalization to Soft and removes fabricated `???` suffixes from complete source-backed phonemic candidates.
- PR #585 merged as `08b3ef4dcd77f9631d14682cd7e66878a90638e6`; it fixes the Ukrainian IPA adapter so consonantal `/w/` is `в`, not `у`, and preserves vowel length while matching. The exact reported phrase is `រុងឡឺត ឡាវឌី` → IPA `/ruŋ/ /ləːt/ /laːw/ /ɗiː/` → Ukrainian `рунг лет лав ді`. The separate short diphthong `/aw/` maps to `ау`; `/aːw/` maps to `ав`.
- PR #586 merged as `d2c37994245a3eaf4941cbbcdeb79fd0c60a1789`; it fixes the Pages validator's source-layout import and adds a subprocess regression check with `PYTHONPATH` removed.
- PR #586 exact-head Quality [45776759424](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45776759424), Chromium [45776759171](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45776759171), teacher/distillation and production Pages build-check all succeeded. The main deployment for `d2c37994245a3eaf4941cbbcdeb79fd0c60a1789` succeeded in [45778308083](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45778308083); its post-deploy smoke test passed. Main Chromium [45778308101](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45778308101) passed all 50 tests, including the exact reported phrase; the build-time artifact test was not skipped on the deployment build and passed.
- Live public site: https://clippyfirst.github.io/Khmer-Ukrainian-Phonetic-System/. The current main branch and Pages deployment include the generalized deterministic Soft/Super-soft candidate table and the corrected `/w/ → в` adapter.
- Remaining linguistic limitation: all newly generated/model-derived candidates remain `PROVISIONAL`; independent expert-adjudicated IPA gold is still 0. The implementation is deployed and browser/build verified, but pronunciation accuracy and target-profile equivalence are not established.


## 2026-11-26 continuation: structural Khmer G2P coverage and independent IPA gold

**Research branch:** `research/phonological-structure-coverage-ipa-gold-20261126`  
**Base main:** `efc101626bce56dd26c2d4c97b3fe62558b8998a`  
**Branch implementation so far:** source/evidence audit and corpus registry; no production phonology rule has been guessed or added.

- New audit: `docs/audits/current/KHMER-PHONOLOGICAL-STRUCTURE-COVERAGE-AND-INDEPENDENT-GOLD-PLAN-2026-11-26.md`.
- Updated `data/khmer/sources.json` with Edinburgh DataShare cluster audio, OpenSLR SLR42 and MekongPhon evidence records.
- Existing baseline measured from main: 14 source-indexed vowel/register lexical cases (12 source-attested-not-gold, 2 conflicting) and only three dependent vowel signs represented; 32 dependent-vowel × series cells are expected. Most cells remain not established.
- Independent IPA gold currently has 0 records: gold.tsv contains only its header; annotations.jsonl, records.jsonl and splits.jsonl are empty.
- Strongest new gold-pilot source: Edinburgh DataShare DOI 10.7488/ds/2454, with 10 Phnom Penh speakers, 79 cluster items, repeated tokens at two speech rates and segmented TextGrids. Its end-user licence was inspected as CC BY 4.0. It still requires independent phonemic/narrow-phonetic IPA annotation and adjudication.
- OpenSLR SLR42 is CC BY-SA 4.0 audio + text, but detailed speaker/dialect/style coverage is not yet audited. MekongPhon is a useful external source-concordance reference but not independent gold for this project until training lineage and provenance are resolved.
- /w/ is already fixed on main as Ukrainian в; /aw/ and /aːw/ remain distinct diphthong vs long-vowel-plus-consonant mappings. Do not regress to у.
- Existing PR #584 remains open for a Pages validator self-contained import fix; unrelated to this linguistic research branch. PR #519 remains open/stale and untouched.
- Next executable tasks: inspect Edinburgh archive and TextGrid metadata; derive a speaker/item/rate/cluster manifest; create double-annotation pilot rows; then expand compositional rules only where the evidence supports them. No independent gold or accuracy claim is made yet.


- Additional source located and registered: UNESCO 2016 *Khmer Pronouncing Dictionary: Standard Khmer and Phnom Penh Dialect* (339 pages). Potential independent lexical/profile cross-check, but not audio gold; notation, exact coverage and copyright permissions remain unverified. No entries copied.


- Google/Sodimana et al. 2018 TTS corpus is another potential audio annotation source: paper reports 17 female speakers, 2,906 recordings, 3:58h, plus a separate 70,671-entry phonemic lexicon; CC BY 4.0 unless otherwise noted. The project teacher already uses the Google lexicon, so those labels cannot be treated as independent gold. Audio could be independently reannotated only after archive lineage, speaker metadata, dialect and file-level rights are verified.
- Exact-head PR #587 Quality run [45812080747](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45812080747) SUCCESS (Python tests and web checks); Chromium browser smoke [45812080707](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45812080707) SUCCESS. Documentation/evidence changes only; no runtime phonology changed.


- Extracted Minegishi 1985's complete 28-row two-series vowel-sign value table (§1.2, printed pp.45–46) to `data/khmer/source-extracts/minegishi-1985-vowel-sign-values.json`. Values remain the source's bracketed phonetic notation, not normalized IPA; unclear row-label diacritics are flagged and no Unicode mapping or engine rule is inferred. New regression test enforces these boundaries.


- UNESCO dictionary PDF preface was inspected: its authors define “Standard” as formal/institutional usage (universities, schools, administration, media) and question whether one uniform standard pronunciation had been clearly established. Treat it as a lexical profile reference, not an unquestioned homogeneous speech norm.
- Exact-head PR #587 verification on commit `441b46b4a84f7d28c3c9ac1d6a7ce04ec7dedf88`: Quality [45812970684](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45812970684) SUCCESS (**566 Python tests + 70 subtests; web checks PASS**); Chromium [45812970861](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/45812970861) SUCCESS (**49 passed, 1 Pages-build-only test skipped**). The new Minegishi source-table regression passed. No production G2P code changed in this research PR.


## 2026-11-26 algorithmic correction: every /w/ → Ukrainian в

The owner clarified that IPA /w/ must map to Ukrainian **в in all contexts**. This supersedes the earlier target-policy distinction that rendered /aw/ as ау. The executable data/ukrainian/practical-policy.json policy is now version 2026-11-26.1: standalone /w/ remains в and the sequence /aw/ now maps to ав. Since Ukrainian practical spelling does not encode vowel length, /aw/ and /aːw/ both render ав; their IPA inputs remain distinct and preserve length. The Russian compatibility comparator's legacy /w/ → у is separate and is not used by the Ukrainian target adapter.

TDD evidence: added Python whole-IPA tests and JavaScript typed-IPA adapter tests for /w/, /wa/, /aw/, /aːw/ and /laːw/. Exact-head browser CI on the test-only commit 446bdf5521ff7b08b48d9d776ecac5774d8fa002 failed as expected: /aw/ returned ау instead of ав. The policy fix is on commit b70e0ed64e95d997f8dd36d51ef5ad50d54f7cc0; final CI is running and must be checked before claiming completion.

The broader structural work remains PARTIAL/BLOCKED: Minegishi's 28 source labels are still not crosswalked to Khmer Unicode; source audio archive download/inspection is still blocked by environment network access; independent adjudicated IPA gold remains 0. Do not infer a codepoint crosswalk or promote a rule without direct source evidence.


### Verification closure for universal /w/ mapping — 2026-11-26

Exact-head commit a6d0cd399379bf98d0088412a9e0f3001590eb97 passed Quality workflow 45816118423: 567 Python tests, 70 subtests, generated lexicon checks, web checks, structural parity (129 cases), lexical fixture parity (40 fixtures), consonant/rule parity (46 cases), segmentation candidate parity (6 fixtures), engine/tokenizer benchmarks and production build all succeeded. Chromium workflow 45816118516 passed 49 tests with 1 expected Pages-build-only skip. The first RED browser run specifically showed /aw/ → ау; the corrected policy and updated existing web contract now pass. No production site deployment was triggered by this research branch; the branch remains a draft PR.


## Adversarial stress-test continuation — 2026-12-14

- Added `docs/audits/current/ADVERSARIAL-STRESS-TEST-DIAGNOSIS-2026-12-14.md` with code-path findings, exact unresolved areas, existing test coverage, PR reconciliation and acceptance criteria.
- No unsupported phonological rules were added. The observed unresolved markers are evidence-gated; see the diagnosis for the specific parser/phonology/adapter boundary and next acceptance requirement.
- No local tests were executed in this connector-only pass. Existing workflow results are distinguished from local execution; no new pass is claimed.

## Adversarial Khmer-output follow-up — 2026-12-14

- Starting `main`: `3233fd6f0657d1bdde68b3db5d98a968df4f8e14`. Dedicated branch: `fix/khmer-best-effort-default-20261214`; draft PR [#589](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/589). Exact code/test head: `53f2a18eb06d0e3d834d161c9221cff517fd0d1e`.
- The observed `???` spans arise where the strict/Soft path has no usable syllable candidate. The repository already has a static, build-time distilled OOV syllable table; the previous default Soft mode did not expose its full exploratory tier.
- Usability correction: the default is now Super-soft / exploratory consistently across the HTML selector, main UI, Worker, local fallback and direct engine API. This exposes the existing neural-distilled OOV candidates by default. They remain explicitly `PROVISIONAL`; Strict and Soft remain selectable. Uncovered units retain uncertainty markers. No new Khmer IPA rules or lexical entries were invented.
- Evidence review: the existing Khmer research reports did not provide additional word-level orthography–IPA entries with exact source locators and reusable rights for safe lexical expansion. The known coeng/register/vowel-series gaps therefore remain evidence-limited.
- Exact-head Quality [49298851319 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49298851319): 567 Python tests + 70 subtests passed. Khmer browser smoke [49298851346 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49298851346): 49 tests passed. External khPOS segmentation benchmark [49298851544 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49298851544). Conditional teacher/export/Pages/NCKL/distillation jobs were skipped and are not claimed as passed.
- Status: Super-soft default wiring and disclosure DONE_VERIFIED; general Khmer phonological coverage remains PARTIAL / evidence-limited. Candidate coverage is not a claim of pronunciation accuracy.


## Final merge verification — 2026-12-14

- Super-soft default merged by PR [#589](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/589); code merge commit: `4110e407fe381b6a4838250980f95dfdc594f6a0`.
- Independent-vowel candidate guard merged by PR [#590](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/590); code merge commit: `cb8a983223d9021bdb0c6cd2b977eabedff6fe96`.
- Post-merge Quality checks [49303480598](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49303480598) passed: 567 Python tests + 70 subtests. Khmer browser smoke [49303480346](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49303480346) passed: 49 tests. External khPOS benchmark [49303480497](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49303480497) passed.
- Production GitHub Pages deployment [49303480975](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49303480975) succeeded, including exported neural-distilled candidate data and Chromium verification. The standalone independent-vowel abstention regression passed in production.
- Final status: Super-soft candidate visibility and independent-vowel guard DONE_VERIFIED. General COENG/register/vowel-series coverage remains PARTIAL / evidence-limited; provisional candidates remain explicitly provisional and unsupported units retain uncertainty markers.


## Live main reconciliation — 2026-12-14 20:31 UTC+2

- Verified default branch \`main\` at \`e0cb9eceb092e4eba22dc0e834a2035f16b21e92\`. Exact-main Quality [49305130819](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49305130819), browser smoke [49305130847](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49305130847), and Pages deployment [49305130916](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49305130916) all completed successfully. No local tests are claimed in this connector-only pass.
- PR [#519](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/519) closed unmerged as superseded: current main already has the visible IPA/romanization method switch, separate routes, typed provisional candidates, Khmer Phonemizer/MekongPhon adapters and regression tests. The 73-ahead / 227-behind branch was not merged or deleted. Its additional optional Epitran adapter remains DEFERRED: profile match is UNVERIFIED and it adds no independent gold evidence.
- COENG/register/vowel-series combinations, contextual phonology and connected-text word segmentation remain PARTIAL / evidence-limited. Undermind's completed source review did not identify additional item-level Khmer orthography–standard-IPA fixtures meeting stable-locator, rights and adapter-audit requirements. Do not infer Unicode mappings from romanized labels or promote model labels to gold. Independent adjudicated Khmer IPA gold remains 0.
- \`main\` branch protection was reported disabled by GitHub; no repository settings were changed. Preserve this as a release-control risk.


## Phonetic IPA coverage expansion — 2026-12-15

- New evidence and task ledger appended to `docs/audits/current/KHMER-PHONOLOGICAL-STRUCTURE-COVERAGE-AND-INDEPENDENT-GOLD-PLAN-2026-11-26.md`. Key addition: Chem 2026 thesis on Central Khmer segment/syllable/word reduction, with style/prosodic/grammatical conditioning (Chem 2026 thesis, https://kups.ub.uni-koeln.de/81756/); plus profile-limited /CrV/ changes [Kir14, Kir14b] and cluster-transition evidence [Kir15, But14].
- Current code intentionally returns a series label, not a guessed IPA vowel, for inherent-vowel resolution. Typed IPA keeps profile/provenance/uncertainty; null tone fields remain correct for Standard Khmer unless a colloquial PPH profile supports a specific F0 contrast.
- Status: register/shifter structural layer DONE_VERIFIED; vowel × register × coda realization PARTIAL; /CrV/ and cluster-transition realization PARTIAL/profile-limited; connected-speech reduction and breathiness/devoicing TODO; Standard vs colloquial F0 profile separation PARTIAL; independent Khmer IPA gold BLOCKED (0 adjudicated records).
- Verification in this research pass: main Quality checks 49370742758 SUCCESS, Khmer browser smoke 49370742219 SUCCESS and Pages deploy 49370742364 SUCCESS on `887e2836195cd85b92dd3b78aecd268785ef4f32`. No local tests were run; runtime behaviour/data were not changed.

- Full-text Mam et al. (2025) review: five Phnom Penh-area speakers produced 50 items in both PPK and SK, three repetitions; the reported pitch grouping is production-only and in normalized FPCA units, with no perception test. Treat emerging PPK F0 as a profile-limited hypothesis, never as Standard Khmer lexical tone. Exact locators and acceptance boundaries are in the audit addendum.

- CI orchestration note: the first workflow attempt for the full-text addendum was cancelled during successive documentation commits; the cancellation was not a test failure. The final branch head below is left stable for a fresh exact-head verification.

- Source registry reconciliation: Chem's 2026 Central Khmer reduction thesis is now registered in data/khmer/sources.json with profile, method and rights-review limits; it is not yet an executable pronunciation source.


## Final IPA coverage audit closeout — 2026-12-15

- Evidence-gated Central Khmer IPA audit and source-registry update merged by PR [#593](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/593) as main commit `29054d125821bab072dd2207386f8172ae8b67d1`; starting main was `887e2836195cd85b92dd3b78aecd268785ef4f32`.
- Exact PR-head Quality [49410298945](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49410298945) and browser smoke [49410298898](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49410298898) both SUCCESS. Post-merge Quality [49410690463](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49410690463) and browser smoke [49410690418](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49410690418) both SUCCESS. Post-merge Pages build [49410690495](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49410690495) was still IN_PROGRESS at closeout; do not claim deployment completion.
- Chem's 2026 Central Khmer reduction thesis is registered in `data/khmer/sources.json` with source/profile/rights limits. Mam et al. (2025) remains profile-specific production evidence only; no general Standard Khmer tone rule is introduced.
- No local tests were run in this connector-only pass. No runtime code or IPA targets were changed. The genuine blockers are page-level review and rights assessment of the Chem thesis resources, independent multi-speaker broad/narrow IPA adjudication, and profile-separated connected-speech evidence.


## Numeric spellout → IPA extension (2026-12-15)

This section supersedes the earlier closeout sentence saying that no runtime code was changed; that sentence accurately described the prior research-only pass.

### Task ledger

- **PARTIAL — CLDR cardinal spellout:** locale-specific number spellout modules added for Lao (`lo`), Burmese (`my`) and Khmer (`km`), pinned to Unicode CLDR commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. Native-script and ASCII digits, cardinal integers, locale-specific decimal tails (Lao/Khmer digit-by-digit; Burmese cardinal fractional tail), negatives, valid comma grouping and invalid grouping rejection are covered by new tests.
- **PARTIAL — IPA pipeline integration:** standalone and mixed-text numeric tokens now expand to source-language spoken orthography and enters the existing IPA-first engine. Original numeric input, spoken form, token status and source spans are retained in `numeric_expansion` metadata. This does not claim every resulting syllable has established IPA.
- **PARTIAL — context-sensitive numeric forms:** date/time/range/identifier-like tokens are withheld with an explicit context-required status rather than silently read as cardinals.
- **PARTIAL — mixed text:** standalone numeric tokens inside ordinary phrases expand when bounded by punctuation/whitespace. Attached forms such as `word123`, `ABC-123`, and ambiguous digit runs remain unresolved rather than guessed.
- **TODO — numeric modes:** date, time, year, currency, percentage, ordinal, phone/identifier digit-by-digit and mathematical-expression reading modes need explicit rules and tests.
- **PARTIAL — browser parity:** browser JavaScript mirrors the locale spellout and mixed-text expansion; browser tests are included. Python offsets count Unicode code points while JavaScript offsets count UTF-16 code units; a common offset contract remains TODO.
- **TODO — full grapheme coverage:** this numeric work does not complete the consonant/vowel/sign/conjunct × syllable-position × context matrix. All unsupported or ambiguous combinations still need explicit typed status and source-grounded IPA coverage.
- **DEFERRED — independent phonetic gold:** CLDR supplies orthographic number spellout, not acoustic IPA. Existing language-specific unresolved phonology remains unresolved; no gold IPA was fabricated.

### Implementation and verification trail

- Feature branch: `feat/cldr-numeric-spellout-ipa-2026-12-15`.
- PRs: Lao #293, Burmese #212, Khmer #596.
- TDD RED was confirmed before implementation: the new test modules failed collection because the numeric modules did not yet exist. After implementation, Lao's first run exposed a model-field placement error and Burmese's first run exposed a mistaken expected linker in the test; the model was corrected and the Burmese expectation was aligned to CLDR's 1001 rule.
- CLDR RBNF sources are pinned, not fetched dynamically at runtime. Official source paths: `common/rbnf/lo.xml`, `my.xml`, `km.xml` at the pinned revision.
- The implementation is not ready to merge until the exact latest PR heads pass all required CI, including browser smoke tests and the existing repository regression suites. Do not infer success from earlier commits or from tests merely existing.


## Owner scope decision and exact-head numeric continuation — 2026-12-15

- **User-directed scope:** independent IPA gold collection, audio submission, outside adjudication and independent-expert review are explicitly **DEFERRED / OUT OF SCOPE** for this continuation. They are not current execution blockers and no request for those materials is outstanding. Do not acquire, annotate or claim independent gold. Existing counts/accuracy statements remain historical factual disclosures only; no accuracy claim is introduced.
- **Work retained in scope:** continue using already registered, rights-checked public sources and existing code/tests to improve deterministic orthographic structure, source-phonology rules, typed IPA boundaries, Ukrainian IPA adaptation, numeric preprocessing, Python/browser parity, and fail-closed handling. Only add IPA values where existing source evidence gives an exact, applicable environment; unsupported combinations stay explicit.
- **Numeric continuation branch:** `feat/cldr-numeric-spellout-ipa-2026-12-15`, PR #596, exact head `896c62845b325dcf94069fdb9959b03ce93c0c99`. The latest exact-head workflows are all complete: Quality #8827 (run 49538026709) SUCCESS; browser smoke #2417 (run 49538026400) SUCCESS; khPOS #597 (run 49538026401) SUCCESS; Rust segmentation #511 (run 49538026651) SUCCESS; shared IPA benchmark #316 (run 49538026696) SUCCESS; phonemizer diagnostic #261 (run 49538026416) SUCCESS.
- **Verified fixes on this head:** protected numeric-leading hyphenated identifiers and spaced date/range separators from accidental cardinal expansion; Khmer structural segmentation benchmarks can disable pronunciation-number expansion so their source-reconstruction contract remains orthographic. Regression tests are included in the branch.
- **Numeric acceptance status:** cardinal spellout and the tested protected contexts are implemented; explicit date/time/year/currency/percentage/ordinal/phone reading modes remain TODO rather than being guessed. Python source spans are Unicode code-point offsets; browser source spans are UTF-16 code-unit offsets and carry an explicit unit label. This runtime-specific contract remains documented; no false parity claim is made.
- **Remaining phonological work:** existing profile-specific structural/context matrices remain PARTIAL/TODO and should be advanced from already available source-located evidence. Do not promote dictionary/model agreement, CLDR spellout, or parser coverage into pronunciation evidence. Preserve unresolved/provisional statuses and source provenance.
- **Local verification:** not run in this connector-only environment (the prior local clone attempt failed because github.com DNS was unavailable). Hosted exact-head CI above is the verification evidence; it does not replace unrun local commands or establish linguistic accuracy.


## Owner-directed one-pass continuation — 2026-12-15

- **Scope decision:** independent IPA-gold collection, audio acquisition/submission, outside annotator recruitment and independent adjudication are **DEFERRED / OUT OF SCOPE** for this continuation. Do not request these materials, acquire audio, or describe their absence as a current execution blocker. Existing zero-gold/accuracy disclosures remain factual; no accuracy claim is introduced.
- **In-scope work:** improve deterministic source orthography parsing, documented source-language phonology, typed IPA boundary, Ukrainian IPA adaptation, numeric preprocessing, mixed-script/punctuation handling, cross-runtime parity, regression coverage and evidence/documentation using already available, rights-checked sources. Never infer pronunciation from Unicode structure alone or promote orthographic coverage, dictionary/model agreement or number spellout into IPA evidence.
- **Task ledger at continuation start:** numeric cardinal spellout is implemented on the open PR branch #596 (exact head `919f8d51569b1d84aa5a987d271144097d45eb9f`); it is **PARTIAL pending merge and exact post-merge verification**, not mainline-complete. Exact-head hosted workflows: [49540280938](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49540280938) SUCCESS; [49540280899](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49540280899) SUCCESS; [49540280831](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49540280831) SUCCESS; [49540280746](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49540280746) SUCCESS; [49540280733](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49540280733) SUCCESS; [49540280669](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49540280669) SUCCESS. The PR changes numeric preprocessing only; it does not complete phonological coverage.
- **Language coverage ledger:** Khmer: vowel × register/series × coda realization remains partial; /CrV/ and cluster transitions remain profile-limited; connected-speech reduction and profile-separated prosody remain TODO/evidence-limited. Existing typed IPA, register separation and unresolved markers are preserved.
- **Verification boundary:** the current session uses the GitHub connector; no local shell/test command is claimed. Hosted run results are cited only for the exact PR heads above. Run the repository's full local commands when a checked-out runtime is available, and verify generated artifacts and exact post-merge main independently.
- **Method:** apply the Karpathy and Unlazy practices added to `AGENTS.md`; reuse this canonical handoff and the existing audit/completion registers. Do not create another plan, install Unlazy runtime machinery, or duplicate the numeric PR already in flight.


## Current-main numeric integration closeout — 2026-12-15

- **Current integration PR:** [#598](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/598) on branch `agent/integrate-khmer-numeric-spellout-2026-12-15`, based on the latest `main`. The earlier numeric PR [#596](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/596) is stale/non-mergeable after the separate Karpathy/Unlazy guidance merge and is superseded by this clean current-main port. Preserve both branches; close the old PR only after the replacement passes exact-head checks.
- **Code head before this handoff sync:** `5da249edf7c77297302b2dc6f18e9fd00aa743f5`. Exact-head checks: Quality [49579485955 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49579485955); browser smoke [49579486186 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49579486186); khPOS [49579485946 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49579485946); phonemizer diagnostic [49579486311 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49579486311); Rust comparison [49579485972 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49579485972); shared IPA benchmark [49579486056 IN PROGRESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49579486056).
- **Verification qualification:** All core tests and browser smoke passed on this exact code head; the shared IPA benchmark was still running before this final handoff synchronization. Fresh runs are required on the resulting handoff commit.
- **Implementation status:** CLDR RBNF numeric cardinal spellout is **PARTIAL pending merge and post-merge verification**. It handles supported locale/native and ASCII digits, integers, locale-specific decimal semantics, negatives and valid thousands grouping, then sends the spoken source-language orthography through the existing IPA-first engine. Dates, times, identifiers, currencies, percentages, ordinals, measurements, math expressions and unsupported digit scripts remain context-required/withheld, not guessed.
- **Evidence and licensing:** one consolidated source-registry record per locale references CLDR RBNF at pinned commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. The registry records Unicode License v3 (SPDX Unicode-3.0) and the additional UTS #35/CLDR notice present in the pinned LICENSE. This is orthographic number data, not IPA evidence.
- **Owner scope:** independent IPA gold, audio acquisition and external adjudication remain **DEFERRED / OUT OF SCOPE**, not blockers. Existing phonological coverage gaps remain language-specific PARTIAL/TODO; no accuracy or full-IPA claim is introduced.
- **Local verification:** not run in this connector-only session. Hosted checks are the only test evidence claimed.


## Post-merge verification — CLDR numeric spellout — 2026-12-15

- [PR #598](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/598) merged to main as `2264634b0dd579da3ccc82b5c4f511b3ab1f2e2d`.
- Exact PR-head checks on `d64da7ad11d7a6e5d25aaccb38b284d3d4751a55`: Quality [49580093097 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580093097), browser [49580093074 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580093074), shared IPA benchmark [49580093184 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580093184), Rust comparison [49580093133 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580093133), khPOS [49580093125 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580093125), phonemizer diagnostic [49580093233 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580093233).
- Post-merge main checks on the exact merge commit: Quality [49580832071 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832071), browser [49580832064 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832064), khPOS [49580832025 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832025), Pages [49580831972 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580831972), phonemizer [49580832152 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832152), Rust comparison [49580832108 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49580832108).
- **DONE_VERIFIED:** deterministic Khmer cardinal number expansion for supported ASCII/Khmer digits, decimal and negative forms, and place-value boundaries; browser/Python regression checks, source registry, and IPA-first integration are merged and verified. Context-dependent dates, times, identifiers, currency, ordinal and measurement readings remain withheld.
- This verifies numeric preprocessing, not full Khmer IPA coverage or pronunciation accuracy. Independent IPA gold remains DEFERRED / OUT OF SCOPE.
- Local shell commands were not run in this connector-only session; the cited hosted checks are the verification evidence.


## Unicode 18 full-inventory orthographic regression — 2026-12-15

- PR [#600](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/600) merged as `de56b2af3eee688591e0d96a2cfd7ce819fd50b3`.
- Added exhaustive Python and Node tests over 33 basic consonants, 15 independent-vowel bases and 16 dependent-vowel signs: 48 base forms, 768 B+V forms, and 2,304 B+COENG+S forms (48 × 48 subscript targets). These 3,120 structural inputs test Unicode grammar recognition and source reconstruction only.
- Exact PR-head Quality [49591956147 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49591956147) and browser smoke [49591955970 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49591955970). Exact post-merge main Quality [49593020395 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49593020395), browser smoke [49593020884 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49593020884), and Pages build/deploy [49593020569 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49593020569).
- **DONE_VERIFIED:** exhaustive structural parser coverage for the declared Unicode 18 basic base/vowel/COENG inventory across Python and browser implementations. Parse ambiguity is retained; no Cartesian product is asserted as phonologically legal, no pronunciation or IPA is generated by these tests.
- Existing Khmer vowel × register × coda and cluster phonetic coverage remains PARTIAL; this test does not promote any IPA mapping. Independent IPA gold/audio adjudication remains DEFERRED / OUT OF SCOPE.


### ROBAT positional coverage expansion — 2026-12-15

The same Python/Node inventory suite now also covers ROBAT in all 48 base contexts and both structural positions after COENG-subscript sequences across all 48 subscript targets (2,304 combinations). It tests initial ROBAT, ROBAT after a subscript, and initial ROBAT followed by a subscript. Where Unicode §16.4 permits multiple grammar roles, the test requires the parse forest to preserve ambiguity rather than choose one. This adds structural regression coverage only; no phonetic /r/ or other realization is asserted.


## Source-located Khmer COENG onset candidates — 2026-12-15

- Added ten exact base+COENG+subscript onset pairs from Richard Ishida's Khmer Orthography Notes: ក្ដ /kɗ/, ឆ្ក /cʰk/, ធ្ម /tʰm/, ផ្ស /pʰs/, ក្រ /kr/, ក្ប /kɓ/, ភ្ល /pʰl/, ឆ្វ /cʰʋ/, ក្ល /kʰl/ and ច្រ /cr/. The registry preserves the full cited example and exact source locator; only the onset portion is used.
- Python and browser fallback paths expose these as typed PROVISIONAL onset-cluster hints. The target adapter receives only that provisional IPA and an explicit unresolved tail; vowels, codas, complete syllable IPA and profile accuracy are not inferred.
- Unregistered pairs remain at the existing base-onset-only preview. This is not a Unicode 18 Cartesian-product phonology table and does not assert every structurally valid COENG pair is a legal onset.
- Added a strict JSON schema, registry validation, ten positive cases and negative controls for unregistered pairs.
- PR [#602](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/602) merged as 9f7ffd622b4775651234e8e22063ff17742b26bf. Exact-head Quality [49605365401 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49605365401), browser [49605365348 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49605365348), shared IPA benchmark [49605365623 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49605365623), khPOS [49605365566 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49605365566), Rust comparison [49605365496 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49605365496). Post-merge main Quality [49606647472 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49606647472), browser [49606647361 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49606647361), khPOS [49606647401 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49606647401), Rust comparison [49606647935 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49606647935), Pages [49606647418 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49606647418).
- Full Khmer vowel × register × coda and cluster phonology remains PARTIAL. Independent IPA gold/audio adjudication remains DEFERRED / OUT OF SCOPE.


### COENG onset rule registry follow-up — 2026-12-15

PR [#603](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/603) adds the already-implemented KHMER-PREVIEW-COENG-ONSET-IPA-V1 rule to data/khmer/rules.json and links it to the ten-entry source registry with an integrity test. Runtime behavior is unchanged. Exact-head Quality/browser checks are pending.


## COENG onset rule registry follow-up verification — 2026-12-15

- PR [#603](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/603) merged as `4c4c73731be717553ebf4ed3d7ecdc234029cd0f`.
- The first Quality run exposed one vocabulary mismatch: `PROVISIONAL` was not a permitted rule-registry status. The rule now uses `ANALYSIS_DEPENDENT`, and the integrity test asserts that canonical status.
- Exact PR-head Quality [49615675022 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49615675022) and browser smoke [49615675061 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49615675061).
- Post-merge main Quality/test [49616102499 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49616102499), browser [49616106108 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49616106108), build [49616102483 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49616102483), and Pages deployment [49616102483 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49616102483).
- **DONE_VERIFIED:** the COENG onset preview rule is registered against the canonical status vocabulary, linked to the ten-entry source registry and guarded by the integrity test. Runtime scope remains provisional onset-cluster hints only; full COENG phonology, vowels, register, codas and pronunciation accuracy remain PARTIAL / NOT_ASSESSED. Independent IPA gold/audio adjudication remains DEFERRED / OUT OF SCOPE.


## Current-main closeout — 2026-12-15 (follow-up)

- Current main: `94a34827ac644ed2e21c289af3c96efb6c8c2824` (PR #604 merged).
- Exact post-merge main Quality/tests [49617197549 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49617197549), browser smoke [49617197546 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49617197546), Pages deployment [49617197453 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49617197453).
- **DONE_VERIFIED:** Unicode 18 structural parsing and ROBAT combinatorial tests, ten exact source-located COENG onset candidates, canonical rule-registry linkage, schema/integrity checks and Python/browser parity for the bounded provisional preview path.
- **PARTIAL:** full consonant-series × vowel × register × coda × syllable-context phonology, lexical segmentation and profile-specific /r/-loss remain incomplete. COENG candidates remain onset-only hints; no complete syllable IPA is inferred.
- **DEFERRED / OUT OF SCOPE:** independent IPA gold/audio adjudication. Gold remains empty; no empirical accuracy claim.
- Readiness: engineering-verified research prototype, not linguistically release-ready.


## COENG subscript register implementation closeout — 2026-12-15

- Current main at documentation refresh: `e52af6033b4f1af4f90ee9fd0b7ef5b36ae5f8ef` (PR #606 merged).
- PR [#606](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/606) adds source-scoped COENG vowel-register selection in Python and browser analyzers: a single subscript normally controls the following vowel series, with the eight R12A exceptions retaining the first consonant's register. Multiple-subscript register remains evidence-limited. This returns a register series only; it does not synthesize vowel IPA, complete syllable IPA, coda realization, or Ukrainian output.
- Exact PR-head checks: Python tests, web checks, structural/lexical/rule/segmentation cross-runtime parity, deterministic-engine benchmarks, tokenizer benchmark, build, browser smoke, shared held-out benchmark, external khPOS benchmark and pinned Rust comparison all SUCCESS. No empirical pronunciation accuracy is claimed.
- **DONE_VERIFIED:** one-subscript register selection, eight exceptions, source provenance, multi-subscript withholding, Python/browser parity and rule-registry validation.
- **PARTIAL:** full vowel × register × coda × syllable-context realization, lexical segmentation, and Phnom Penh /r/-loss remain incomplete.
- **DEFERRED / OUT OF SCOPE:** independent IPA gold and audio adjudication. Gold remains empty; empirical accuracy remains null.
- Post-merge main checks were still running when this note was prepared; do not mark them passed until the exact-main workflow runs complete.
- Readiness: engineering-verified research prototype, not linguistically release-ready.

## Continuation — vowel/register, lexical segmentation and colloquial /r/-loss (2026-12-16)

- Starting main: d61186690e9093f61acb98feee31fbcfc5528bd6; branch: research/phonology-coverage-2026-12-16.
- Added analyze_r_loss_candidate as a profile-scoped diagnostic for explicit /Cr/ onset sequences. In colloquial_phnom_penh it records retained vs reduced/lost /r/ as alternatives and lists reported co-varying cues (VOT/aspiration, voice quality, F0 and vowel quality); it deliberately returns surface_ipa=null. It is not applied to careful Standard Khmer and does not delete /r/ or synthesize phonation/F0.
- Added tests for profile gating, non-/r/ controls and rejection of unspecified profiles. Exact-head CI pending PR creation.
- Existing 61,980-entry Google pronunciation/frequency Viterbi segmenter is preserved as a dictionary candidate system; its output is not an adjudicated segmentation benchmark (accuracy remains null). The separate evidence-container API continues to require adjudicated boundaries before selecting them.
- Remaining PARTIAL/TODO: 16 dependent vowel signs × 2 series are not fully source-attested as a surface-IPA matrix; coda × nucleus × syllable-context cells remain incomplete; lexical segmentation convention and independent evaluation require compatible annotated data; /r/-loss needs token/speaker/style-specific evidence before any surface form can be selected; multisubscript and minor-syllable cases remain evidence-limited.
- No audio/IPA gold or universal Khmer tone system was fabricated. Readiness remains partial research prototype.

## Post-merge verification — 2026-12-16

- PR #608 merged as 14aa7c68714b7fd32cd8fe67d11c302997342df5. Exact PR-head Quality checks, pinned upstream Rust comparison, external khPOS benchmark, shared Khmer IPA engine benchmark and browser smoke all completed SUCCESS.
- Exact merged-main Quality checks run 49736671348 SUCCESS; pinned upstream Rust comparison 49736671372 SUCCESS; external khPOS benchmark 49736671439 SUCCESS; browser smoke 49736671390 SUCCESS; Pages deployment 49736671416 SUCCESS.
- Test evidence from the quality job: 597 pytest tests + 70 subtests passed; shared register-shifter/COENG-register browser contract passed. The /r/-loss helper remains a profile-scoped candidate diagnostic, not a surface transcription rule.
- Final main SHA for this continuation: 14aa7c68714b7fd32cd8fe67d11c302997342df5. No open PRs remain in this repository.


## Exact-current-main reconciliation — 2026-12-16

- Repository default branch was re-read after the PR #608 closeout. Current `main` is `583ad9183de47cb1b2ac9285986ec7cf8d7e92e9` (PR #609 documentation-only exact-main verification); the earlier `14aa7c68714b7fd32cd8fe67d11c302997342df5` remains the implementation merge for PR #608, not the current branch head.
- Exact current-main push workflows: Quality [49737902071 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49737902071), browser smoke [49737901953 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49737901953), Pages deployment [49737902002 SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49737902002). The exact-main Quality result is consistent with the recorded 597 pytest tests + 70 subtests; browser smoke passed.
- This reconciles the handoff SHA only; no phonological rule, lexical record, IPA value, or runtime output was changed. The #608 profile-scoped /r/-loss candidate remains diagnostic and must not select/delete a surface /r/.
- Remaining linguistic work: source-attested dependent-vowel × series surface values, coda × nucleus × syllable-context interactions, multisubscript/minor-syllable cases, and token/speaker/style-specific /r/-loss evidence. Keep unestablished cells unresolved. Independent IPA gold/audio adjudication remains DEFERRED / OUT OF SCOPE under the recorded owner decision.
- No open PRs were reported at the current-main inspection. This connector-only session did not provide a local checkout; no local shell/test result is claimed.


## Khmer structural-status propagation — 2026-12-16

- Implementation PR [#611](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/611) merged as `197bf0b79202e493307ea708d905d104dc51c6f4`.
- The orthographic component scanner's `EVIDENCE_LIMITED` and `INVALID_OR_UNSUPPORTED` states now propagate into serialized syllable status and confidence, aggregate `AnalysisResult.status`, and aggregate confidence. A component-level ambiguity can no longer be hidden by a permissive syllable parse.
- Python rule-engine abstention now exposes `EVIDENCE_LIMITED` for a single structurally ambiguous unit while preserving `NOT_ESTABLISHED` for multi-syllable units whose canonical IPA remains unavailable. JS parse/convert status is aligned with Python.
- Regression coverage includes ambiguous adjacent bases (`សង្គ្រាម`), Unicode 18 subscript independent-vowel structure (`ផ្ឯម`), rule-engine propagation and Python↔JavaScript parity.
- Exact PR-head checks: Quality [49810867554 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867554); browser/Chromium [49810867565 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867565); external khPOS [49810867452 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867452); pinned upstream Rust comparison [49810867394 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49810867394). Quality included Python tests, generated-data verification, web checks, structural/lexical/consonant/segmentation parity, deterministic engine benchmarks and browser-tokenizer benchmark.
- No Khmer phonological rule, vowel value, coda value, IPA gold or Ukrainian mapping was added. Full vowel-series × coda × nucleus × context coverage and profile adjudication remain PARTIAL.


## Continuation — Khmer /r/-loss item × speaker evidence (2026-12-16)

- Starting main: `a8bc94960de9fa5d4a26a65613599cec02ebcc46`; working branch: `research/khmer-kirby-r-loss-item-speaker-matrix-2026-12-16`.
- Inspected Kirby (2014) peer-reviewed author manuscript, including §3.1 and §§3.3.1–3.3.7, Tables 2–4, and perception study §4.
- Added a source-scoped machine-readable evidence register with ten lexical item realization rates, sixteen speaker realization rates, study/sample limits, reported retained-/r/ realization categories and acoustic/prosodic findings. Added JSON Schema and tests.
- This closes only the evidence-register engineering task. The diagnostic remains profile-gated and surface-IPA-null. No runtime deletion, aspiration, breathiness, F0 or vowel-quality rule; no gold labels or Ukrainian mapping.
- Local test execution is unavailable in this connector-only session. Exact-head hosted CI is required before merge.
- Remaining: full Khmer vowel × series × coda × syllable-context matrix; token-level /r/-loss realization and speaker/style/lexeme adjudication; independent IPA gold remains DEFERRED / OUT OF SCOPE.

## Chem (2020) — closed-vowel and coda-conditioned evidence — 2026-12-16

- Added one bounded context dimension (`PPH-CTX-014`) and two source-located lexical examples to the existing `data/khmer/vowel-context-register.json`: កាពិ /kaːpiʔ/ ‘cheese’ and ជន /cɔn/ ‘people’. These are stored as Chem's author phonological transcriptions, with project `ipa=null` and Ukrainian adaptation null.
- Chem reports /i/, /ɛ/ and /ɔ/ in closed Phnom Penh syllables and states that coda/final consonants can affect vowel-nucleus quality and length. The study began with 21 speakers in casual/formal observation, selected four Phnom Penh informants, and recorded 61 lexical items three times in a formal frame sentence. The journal landing page declares CC BY 4.0; attribution and license link are retained.
- Scope caution: the article does not provide a balanced series × vowel-sign × coda-identity cross-product or a reusable token-level audio corpus. Its notation is not normalized here, and its selected-speaker 'speaking clearly' profile must not be treated as the whole Phnom Penh population or all Standard Khmer.
- Updated the canonical/public generated coverage reports and regression expectations. No runtime IPA, Ukrainian mapping, vowel rule or gold label was added. Full vowel × series × coda × positional-context coverage remains PARTIAL.

## Chem (2020) closed-vowel/coda evidence — merge verification — 2026-12-16

- PR [#616](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/616) merged by squash as `f85ae5d3ccd2a6e4819e4c1558c27d01e8f44c96`.
- Exact PR-head Quality [49824083669 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49824083669) and browser smoke [49824083695 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49824083695). The run included 602 Python tests + 70 subtests; generated coverage report parity, Python/JS structural and lexical parity, benchmarks, production build and Chromium visible-results checks all passed.
- The new context dimension and two lexical source transcriptions are DONE_VERIFIED as evidence engineering only. Full vowel × series × coda × syllable-position coverage remains PARTIAL; no runtime IPA or Ukrainian mapping changed.

## Kirby (2014) Table 4 — speaker-level retained-/r/ realization counts — 2026-12-16

- Added all 16 speaker rows from Table 4 to `data/khmer/r-loss-evidence.json`: voiced/voiceless /r/ taps or trills, approximants, voiced fricatives and voiceless fricatives. Schema and tests verify speaker alignment and column totals.
- Table 4 totals: 350 voiced /r/, 53 voiceless /r/, 59 approximants, 57 voiced fricatives and 8 voiceless fricatives. The paper's prose on p.27 reports 7 voiceless fricatives; the register preserves both counts and explicitly marks the discrepancy rather than silently correcting it.
- This extends the reading-condition retained-/r/ realization breakdown only. It does not provide colloquial token-level /r/-loss rates by speaker × lexical item × style, and it does not enable a runtime selector, IPA gold or Ukrainian mapping.


## 2026-12-16 — Kirby (2014) /r/ realization register merge verification

- PR [#619](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/619) merged as `30add4cb127e32e11029b7e9cfd6fff3b03f3362`.
- Exact-head Quality [49833906592 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49833906592) after rerunning the cancelled setup attempt. Post-merge main Quality [49835910438 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49835910438), browser smoke [49835910425 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49835910425), and Pages deployment [49835910408 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49835910408).
- The source register preserves 16 speaker-specific realization rows and the source-internal count discrepancy (Table 4 sum 8 vs p.27 prose 7). This is not a speaker × lexeme × style /r/-loss predictor. No runtime rule, IPA gold, aspiration/phonation insertion, F0/vowel-quality rule or Ukrainian mapping was enabled.
- The broader Khmer vowel-series × coda × positional-context matrix and predictive /r/-loss profile remain PARTIAL/TODO pending source-matched lexical coverage, audio/token adjudication and specialist review.


## Exact-current-main reconciliation — 2026-12-16 (Chem spelling correction)

- PR [#621](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/621) merged by squash as `c5ef4c54457bb89c451fd34c337c23717c5949d5`. The source row `KHV-LEX-021` now preserves Chem (2020), printed p.103, spelling `កាភី`; author transcription `/kaːpiʔ/` is unchanged, project IPA and Ukrainian adaptation remain null. This is a source-fidelity correction only.
- Exact PR-head Quality [49888903385 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49888903385) and browser smoke [49888903727 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49888903727). Exact merged-main Quality [49892011713 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49892011713), browser smoke [49892011653 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49892011653), and Pages deployment [49892011650 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49892011650). A duplicate main Quality run [49892327283] also completed SUCCESS.
- `KHM-PHON-001` remains PARTIAL / evidence-limited: the full vowel × series × coda × positional-context matrix is incomplete. `KHM-R-LOSS-001` remains PARTIAL: no token-level speaker/style selector. `KHM-GOLD-001` remains DEFERRED / OUT OF SCOPE under the existing owner decision.
- Main engineering verification is complete for this correction; this does not establish independent Khmer pronunciation accuracy or release readiness.


## Khmer source evidence: Mam et al. (2024, 2025) — 2026-12-16

- Added `mam2024-coda-palatalization` and `mam2025-ppk-tonogenesis` source records plus two schema-backed evidence registers; PR [#624](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/624).
- **Mam et al. (2024):** five Phnom Penh-variety speakers, velar nasal coda /N/ after front vowels; model palatal classifications 53%, 53%, 93%, 98%, 67% by speaker (three gradient, two categorical). Does not test /k/ despite the introduction discussing velar stops.
- **Mam et al. (2025):** 50 cluster/disyllabic words across PPK/SK, five greater-Phnom-Penh speakers. Lower PPK pitch group includes `r>h` forms and voiced/nasal onsets in disyllables; voiceless disyllables pattern higher. Authors suggest possible phonologization but do not provide perception validation.
- Both registers preserve source notation and aggregate findings only; no project IPA, lexical tone assignment, Ukrainian mapping or runtime rule is enabled. Neither source states an explicit reuse license; no audio/raw measurements redistributed.
- Full vowel × series × coda × position remains PARTIAL; independent IPA gold remains DEFERRED.


## Hosted verification closeout — 2026-12-16

- Current `main` after documentation PR #622: `39581fcf5c7812037f5571f208e8a3d334fa8a8a`; Quality [49904047848 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49904047848), browser smoke [49904047829 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49904047829), Pages [49904047841 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49904047841).
- Evidence PR [#624](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/pull/624), head `509f4a6dea741241bf3d7b3a1f63c03051926ad6`: Quality [49905477065 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49905477065), **609 passed + 70 subtests**; browser smoke [49905476975 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49905476975), **52 passed**.
- Earlier un-reconciled PR #623 was closed as superseded by #624; its branch was preserved. PR #624 is open and mergeable; no merge was performed.


## Chem (2026) Central Khmer dissertation — source access and next evidence gate

- The existing primary source record `chem-vatho-2026-central-khmer-reduction` now includes the exact 46-MB published PDF URL: [Phonetic reduction in Central Khmer](http://kups.ub.uni-koeln.de/81756/1/Vatho_Chem_Phonetic_reduction_in_Central_Khmer_Dissertation_KUPS.pdf).
- The repository marks the item Open Access; this is not treated as a data-reuse license. `rights_status=OPEN_ACCESS_LABEL_LICENSE_UNVERIFIED`; no audio or corpus annotations are redistributed.
- The abstract confirms Central Khmer/Phnom Penh and surrounding provinces, lab/spontaneous/news corpora, /r/ lenition/loss, devoicing/breathy phonation, vowel reduction, and weak-syllable reduction. Exact speaker/style /r/ rates, token counts and lexical locators remain unextracted; no item-level IPA is inferred.
- This is the next high-value Khmer evidence task: page- and table-level extraction of /r/ variants and connected-speech reduction with speaker/style metadata, then rights review before any corpus data reuse.


## Chem et al. (2023) SEALS 32 preliminary reduction abstract — 2026-12-17

- Added a separate source record for the SEALS 32 abstract book, printed p. 81 (PDF page 82), by Vatho Chem, Martine Grice, T. Mark Ellison and Francesco Cangemi. This is a preliminary conference abstract and is distinct from the 2026 dissertation source profile.
- The abstract compares canonical forms from a laboratory setting/reading task involving 20 informants with casual speech from two social-media influencers; it reports 3,995 words. Target domains include function-word consonant reduction (with trills in first and second syllable-onset positions) and unstressed-syllable reduction in infixed/prefixed words.
- The abstract only says reduction was rampant across the compared styles. It does not provide numeric /r/ realization rates, item-level or speaker-level tables, style-specific token denominators, a complete wordlist, acoustic measurements or audio. The 20 informants and two influencers are not established as matched within-speaker participants.
- Added a schema-backed evidence record and regression tests. This supports a preliminary style-sensitive research lead only; it does not replace Chem (2026) item-level extraction or Kirby (2014) speaker/item rates. No IPA gold, orthographic form, Ukrainian mapping or runtime rule is inferred. Reuse license is not stated in the inspected abstract book.


## SEALS 32 preliminary Chem reduction evidence verification — 2026-12-17

- Evidence/test head: `efbd73e4976eff6896817c995d353a1900bdd16d`; exact Quality run [49926303720 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49926303720) and browser smoke [49926303774 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49926303774).
- Quality includes Python tests, JSON Schema validation, source-registry checks and build/parity checks. Browser smoke includes deterministic web checks, production build and visible Chromium results.
- No runtime code, generated pronunciation output, IPA gold or Ukrainian mapping changed. These checks verify the evidence registry and existing application, not completeness of Khmer /r/ or vowel/coda phonology.
- Final PR branch remains open and unmerged; no release or deployment was performed.


## Kirby (2018) bounded Khmer onset/F0 evidence — 2026-12-17

- Added source kirby2018-onset-pitch-perturbation and schema-backed evidence data/khmer/kirby2018-onset-f0-evidence.json.
- The study covers 14 Phnom Penh-recruited Standard Khmer speakers, ten syllable-name stimuli, five onset categories, two vowel/orthographic-register sets, isolation and controlled carrier conditions, VOT and onset-F0 trajectories.
- The main article reports aggregate VOT means/SDs and qualitative/approximate F0 effects; it does not supply a complete numeric Khmer onset-by-time F0 table in the main text. Supplementary data/code would be needed for exact speaker/timepoint values.
- No audio or supplementary data is redistributed; the paper does not state a reuse license. Runtime pitch assignment, project IPA gold and Ukrainian mapping remain false.


## Kirby (2018) onset/F0 evidence verification closeout — 2026-12-17

- Evidence/test head: afd214bbd593a994aa3e07d351f05636a28c3f89.
- Quality [49997453776 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49997453776): 614 Python tests + 70 subtests, JSON Schema/source-registry validation and build/parity checks.
- Browser smoke [49997453740 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49997453740): deterministic web checks, production build and visible Chromium checks.
- These checks verify the source record, bounded acoustic evidence, schema and tests. They do not complete the vowel-series × coda × position matrix or authorize a pitch-to-tone rule.
- PR #624 remains open and unmerged. No deployment was performed.


## Kirby (2018) supplementary data source discovery — 2026-12-17

- Discovered the official Edinburgh DataShare supplementary dataset, DOI 10.7488/ds/2418, linked from the article. Its indexed record describes a 7.73 MB ZIP with CSV data and R analysis code, plus a 1.54 MB PDF with supplementary plots and post-hoc comparisons.
- Added a separate source record and a schema-backed supplementary_data metadata object. This does not yet mean the CSV or R code has been inspected.
- **BLOCKED / EVIDENCE-LIMITED:** DataShare item page and archive bytes could not be retrieved in this session; the index does not expose the internal file layout, Khmer-specific data fields or a dataset-specific license. No raw data or derived measurements are added. The article manuscript's CC BY-NC-ND notice is not treated as a license for the separate dataset.
- Next acceptance: inspect the DataShare item metadata and archive manifest; identify Khmer-specific files/columns; verify rights; then extract only reproducible aggregate/speaker/timepoint statistics with exact CSV row/column provenance.


## Kirby (2018) supplementary-data discovery verification closeout — 2026-12-17

- Evidence/test head: 76155b60cb05e2515c7a0040651519060cec6421.
- Quality [49998773273 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49998773273): 614 Python tests + 70 subtests; JSON Schema/source-registry validation; Python↔JavaScript lexical parity (40 fixtures), consonant/rule parity (46 cases), segmentation parity (6 fixtures), and production build.
- Browser smoke [49998773155 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/49998773155): deterministic web checks, production build and visible Chromium checks.
- This verifies the metadata-only supplementary dataset record and explicit archive/license gates. It does not verify the ZIP contents, Khmer-specific CSV columns, raw measurements or rights to reuse the dataset.
- PR #624 remains open and unmerged. No raw data or audio was redistributed; no runtime code or pronunciation output changed.


## Continuation — Kirby (2018) supplementary PDF inspected — 2026-12-17

- **New verified access:** the public DataShare bitstream for `cf0_jphon_supplement.pdf` is text-accessible at https://datashare.ed.ac.uk/server/api/core/bitstreams/9544ed07-9b6f-4454-859b-a9a5cd1ae555/content. It is a 29-page supplementary PDF. The official DataShare item metadata lists this file (1.54 MB) and the separate `cf0_jphon_data.zip` (7.73 MB).
- **PDF findings:** Khmer Figure 1 contains VOT histograms for 14 speaker IDs, split by isolation/carrier and /d, t, tʰ/; Tables 1–3 in the CF0 section cover five onsets × two vowel sets × two contexts × 0/50/100 ms; Figures 4–6 show H1*-H2* voice-quality trajectories in dB, including speaker-specific plots for 14 speakers in both contexts.
- **Evidence caution:** the extracted captions for the CF0-section tables label the statistic “h1h2c (in semitones)”, which conflicts with the section heading CF0 and the distinct H1*-H2* section in dB. The table numbers are therefore not normalized or copied into the evidence register until the rendered PDF and ZIP CSV can be checked. H1*-H2* is not F0.
- **Still blocked:** the 7.73 MB ZIP bytes and manifest, Khmer-specific CSV names/columns, raw row-level measurements and dataset-specific license. Local network acquisition failed with DNS resolution error; the connected browser extraction service reported insufficient credits. The manuscript's CC BY-NC-ND notice is not treated as a dataset license.
- **Acceptance criterion:** acquire the ZIP, inspect its manifest and R scripts, identify Khmer-specific tables/columns, resolve the CF0 table label against the original source, verify dataset rights, then extract reproducible statistics with exact source-row/column locators. No runtime, IPA gold or Ukrainian rule changes are authorized by the PDF inspection alone.


## Verification closeout — Kirby supplementary PDF inspection — 2026-12-17

- Evidence commit: `8bea10e726b173fee5db963246f20d3907d3379f`.
- Quality checks: [run 50009054301 — SUCCESS, attempt 2](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50009054301). The test job reports **615 passed, 70 subtests passed**; schema validation, Python tests, generated Google lexicon verification, web checks, Python/JavaScript parity checks, benchmarks and production build completed successfully.
- Browser smoke: [run 50009066091 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50009066091), **52 browser tests passed**.
- The initial Quality workflow attempt was cancelled during job setup; rerunning that job completed successfully. The successful result is attempt 2 on the same evidence commit.
- No runtime, generated pronunciation output, IPA gold, Ukrainian mapping, audio or raw supplementary dataset files changed.
- The ZIP and its license remain blocked; the PDF inspection is a bounded evidence improvement, not completion of the full Khmer vowel-series × coda × position matrix.


### 2026-12-17 — Khmer acoustic and /r/ data-access update
- Chem (2020) was re-audited from full text: four retained Phnom Penh speakers, 61 lexical items, three planned formal-reading repetitions; F1/F2/duration, but only aggregate results and no published word list or speaker×item×coda measurement rows. Closed-syllable and coda effects are qualitative/aggregate only. Status remains PARTIAL.
- Chem (2026) thesis is a high-value open-access lead for /r/ lenition/loss, vowel reduction and style/prosodic conditioning across laboratory, spontaneous and broadcast corpora. Only repository abstract/metadata were inspected; 46 MB full text and corpus rights/assets remain unverified. Do not infer measurements from the abstract.
- Kirby (2014) supplement DOI 10.7488/ds/319: DataShare confirms CC BY 4.0 and 10 files including `dur.csv`, `f11.csv`, `produc.R`. Published Table 2 and Table 3 are separate marginals; joint speaker×item×style rates remain NOT_EXTRACTED pending file acquisition and schema inspection.


### 2026-12-17 — exact-head verification closeout
- Khmer PR #624 branch head tested: `f4b01b5f802aad72d670837c1f4c211b67dfaf66` (49 commits ahead of main, 0 behind at verification).
- Quality [50012665510 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50012665510): 618 tests + 70 subtests passed. An earlier attempt failed only because an existing test expected the previous Chem (2026) rights-status literal; corrected without removing the established thesis-rights gate.
- Browser [50012665731 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50012665731): 52 passed, one Pages-specific case skipped by workflow condition.
- Remaining blockers: Kirby 2014 production CSV acquisition/schema inspection for joint speaker×item×style rates; Chem 2020 missing lexical list/token rows and coda-specific acoustic estimates; Chem 2026 46 MB full text/corpus rights and token tables not inspected. No runtime changes or data redistribution.


### 2026-12-17 — audit of Chem et al. (2026) associated acoustic-model repository
- README claims: 137.01 hours, 149,566 audio files, 1,353,799 word tokens, 17,996 unique words and 29,204 IPA dictionary entries.
- Actual public repository tree: six-entry sample dictionary only; two sample WAVs; three TextGrids (one manual); models directory contains only README. No full corpus, full dictionary or model archive was present in the inspected tree.
- README says dictionary CC BY-SA 4.0 and code MIT, but the full dictionary is absent and corpus recording rights are not stated. The README flags vowel reduction/diphthong, glottal-stop, coda-alignment and fast-speech weaknesses.
- Classification: metadata-only repository lead, not an acquired or inspectable corpus. It does not supply the requested lexical × vowel × coda acoustic matrix or speaker × item × style /r/ rates.


### 2026-12-17 — Khmer repository-inventory verification closeout
- Exact evidence/test head: `ec8e4d254acd9e5ac79d9c7090febea97fd978f4` (59 ahead / 0 behind).
- Quality [50014446817 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50014446817): 620 tests + 70 subtests passed, including the new Chem 2026 repository inventory schema and tests.
- Browser [50014446627 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50014446627): 52 passed.
- Remaining research blockers unchanged: acquire/inspect Kirby (2014) CSV/R files for joint /r/ rates; obtain lexical and token-level vowel×coda measurements; inspect the full Chem (2026) thesis and recording-data rights. The MFA GitHub repository is metadata-only, not the claimed full 137-hour corpus or 29,204-entry dictionary.
- No runtime code, IPA gold, Ukrainian mapping, generated pronunciation data or raw audio changed.


### 2026-12-17 — Kirby audio archive discovery
- Added linked audio dataset DOI 10.7488/ds/321: CC BY 4.0, 461.93 MB `items.zip`, provider MD5 `8688e68e76e8269b8bbf5d19020a230b`, 24-bit/44.1 kHz WAV, 16 Phnom Penh speakers, segmented Praat TextGrids and Pitch/Formant/PointProcess files.
- Paper design: 20 recruited, 16 analyzed after excluding four consistent /r/-retainers; 41 read items and 15 colloquial items, three repetitions each. The archive's 16 subject folders are not yet mapped to the 16 analyzed subjects.
- The archive download endpoint could not be accessed in this environment. No raw audio/TextGrids copied. Acceptance is to inspect the archive, map tiers/IDs, derive speaker×item×style rates and reconcile with published marginals. The sample does not fill a complete vowel×coda matrix.


### 2026-12-17 — Kirby (2014) 41-item lexical list
- Recovered all 41 romanized forms and glosses from Appendix A (printed p.48) and added them to the schema-backed Khmer vowel/coda evidence record as uninterpreted source notation.
- Study design reports 41 read items × 3 repetitions and 15 colloquial targets × 3 repetitions; 20 recruited speakers (3,360 planned total tokens), with some missed trials and four /r/-retainers excluded from subsequent analysis.
- The 41-item list was not balanced for segmental content or syllable shape. The exact 15-item colloquial subset is not explicitly identified in Appendix A. No IPA, Khmer orthography, coda class, or acoustic value was inferred from the romanized forms.
- This provides a bounded lexical list to match against the DataShare WAV/TextGrid archive, not the full vowel×coda inventory.


### 2026-12-17 — Kirby (2014) token-count correction
The paper explicitly reports 2,664 isolated/segmented tokens and a 2,099-token obstruent-onset analysis subset (excluding /r/- and /sr/-initial pairs); four consistent /r/-retaining speakers were excluded from later analysis. It also describes five segmentation labels and 11 equally spaced nuclear-vowel measurement points. The previous wording that the actual token count was unreported is superseded: the count is reported, but the speaker denominator and archive-to-analysis mapping remain unverified. This makes the CC BY 4.0 DataShare CSV/TextGrid archives the concrete next acquisition target.


### 2026-12-17 — Kirby denominator reconciliation
The paper's 2,664 segmented tokens are consistent with the 16-speaker analyzed sample after four /r/-retaining speakers were excluded: 16 × 168 planned = 2,688, so 24 trials were missed. The paper reports 2,099 obstruent-onset tokens after excluding /r/- and /sr/-initial pairs. The DataShare archive also lists 16 speakers; this count matches, but the subject-ID mapping has not been inspected. This replaces the earlier ambiguity about whether the 2,664 total preceded the four-speaker exclusion.


### 2026-12-17 — final Khmer evidence closeout
- Exact tested code/data head: `69263d427b180506aac5e66594c49bef6107394c`.
- Quality [50016786596 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50016786596): 628 tests + 70 subtests passed.
- Browser [50016786607 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50016786607): 52 passed.
- The tests validate: Chem (2020) four-speaker/61-item aggregate-only evidence; Kirby (2014) Appendix A 41-item raw romanization; 2,664 segmented tokens and 2,099 obstruent-onset subset; 16 analyzed speakers and 24 missed trials from a 2,688 planned sample; 10 supplementary DataShare files and CC BY 4.0; linked 16-speaker audio archive metadata; Chem (2026) README-vs-actual repository inventory.
- Remaining research blockers: download and inspect the Kirby CSV/R and WAV/TextGrid archives; verify speaker IDs, item/style keys and token denominators; extract coda-conditioned vowel measures only for source-attested items; obtain the full Chem (2026) thesis/corpus and recording rights. No runtime or generated pronunciation changes.
- A documentation-only closeout commit follows this tested code/data head; no code/data changed after the tested head.


### 2026-12-17 — Kirby (2014) DataShare manifest and licence re-verification

- Re-opened the official DataShare records, not only DOI metadata. Production supplement: [DOI 10.7488/ds/319](https://datashare.ed.ac.uk/items/9a9fa51d-ce4f-4685-9e39-af3fd0a436d3). The item page enumerates 10 files: kuu.zip (21.39 KB), kaa.zip (35.86 KB), kuu.csv (207.89 KB), kaa.csv (274.57 KB), kruuRespBySubject.pdf (517.92 KB), kraaRespBySubject.pdf (524.07 KB), dur.csv (277.05 KB), f11.csv (8.43 MB), percep.R (20.39 KB), and produc.R (40.09 KB). The item description explicitly identifies anonymised production/perception CSV data and R analysis code.
- Opened the supplement's linked End-user Licence: it is the Creative Commons Attribution 4.0 International Public License. The audio record's full metadata independently states CC BY 4.0. Audio archive: [DOI 10.7488/ds/321](https://datashare.ed.ac.uk/items/fe218489-ad49-4986-b175-721cb9959500/full), one items.zip of 461.93 MB, MD5 8688e68e76e8269b8bbf5d19020a230b; metadata describes 16 speaker directories with WAV, TextGrid, Pitch, Formant and PointProcess files.
- Exact source links were resolved for dur.csv, f11.csv, produc.R, and items.zip; however, this execution environment could not retrieve binary bitstreams: the container has no outbound DNS/network, the web reader rejects the binary download endpoints, and the connected Firecrawl account returned an insufficient-credit error. This is an acquisition/tooling blocker, not an access-control or licensing restriction. No CSV columns, R logic, TextGrid tiers or subject-ID mapping are claimed inspected.
- Research status remains PARTIAL. Next acceptance gate: acquire the CC BY 4.0 supplement and audio bundle; inspect actual CSV headers/rows and R join keys; enumerate archive folders and TextGrid tiers; map IDs and item/style codes; reconcile counts with 2,664 segmented tokens / 2,099 obstruent-onset subset; then derive observed speaker × item × style rates without imputing missing trials. Do not promote marginal Tables 2–3 to joint rates.
- User/owner confirms the research project has the necessary rights to use the materials. This is recorded separately from the source-published CC BY 4.0 terms; attribution and any applicable third-party/personality rights remain part of the data-handling record.


### 2026-12-17 — Kirby (2014) cluster-transition supplementary dataset registered

- Reconciled the already registered Kirby cluster audio record (DOI 10.7488/ds/2454) with its separate DataShare supplementary production dataset (DOI 10.7488/ds/320). The supplementary record lists production segment-duration CSV (785 KB), spectral-measurement CSV (320 KB), and license_text (17 KB); DataGov Scotland identifies CC BY 4.0. The audio archive is ISSP2014WavGrid.zip (477.8 MB; MD5 a8efcd0cda1cc44fa400fd118d59c396), with 10 Phnom Penh speakers (3 female), 79 lexical items, three repetitions at two speech rates, and segmented Praat TextGrids.
- The 2014 paper analyzes 61 onset-cluster items across 35 cluster types; it also describes eight CəC/CəN comparison monosyllables. It reports 3,640 cluster tokens, while 10 × 61 × 3 × 2 = 3,660 nominal cluster productions, a 20-token discrepancy that must be reconciled from the raw files.
- This is a related but distinct evidence stream: it studies transitional-vocoid presence/duration and onset-cluster timing by speech rate, not categorical /r/-retention/deletion rates. Slow/careful vs rapid reading in a carrier sentence must not be relabeled as reading vs colloquial style. It may support a separate /r/-cluster acoustic review after exact item/speaker/rate rows are recovered.
- Registered as kirby2015-cluster-transitions-supplementary in sources.json. CSV/R/audio payloads remain unacquired and uninspected in this environment; no row-level schema, speaker/item/rate join, or /r/ variant frequency is claimed.


### 2026-12-17 — DDD Khmer ASR Cultural Dataset candidate

- Registered a distinct Hugging Face dataset candidate: Digital Divide Data, Khmer ASR Cultural Dataset (arXiv:2406.10118; CC BY-SA 4.0). Its current README reports 727.94 h, 12 native Cambodian speakers (5F/7M), 61 topics, 1,749 subtopics, ~8 s per recording and 495.9 GB. The sample schema exposes speaker_id, sentence_id, transcript, audio and duration; the README says speaker metadata includes gender, age band and origin city.
- This is read speech from manually generated topic prompts, not a balanced vowel × coda experiment. No IPA, syllable, segment, formant or coda annotations are supplied. It is a potential source for later manual sampling, not direct evidence that any coda cell is covered.
- Kept separate from the already registered Mozilla Data Collective DDD v3 Part 1 record (134.6 h, 8 speakers); their version/lineage relationship has not been established. The full 495.9 GB corpus and full metadata were not downloaded or inspected. Share-alike obligations must be preserved for derived annotations.


**Identifier correction (2026-12-17):** arXiv:2406.10118 / DOI 10.48550/arXiv.2406.10118 identifies the SEACrowd paper linked by the dataset card, not the Digital Divide Data dataset itself. The source registry now stores it as related-paper metadata; no dataset DOI is claimed.


### 2026-12-17 — iAny Khmer Voice community corpus candidate

- Registered iAny Khmer Voice as a distinct open candidate: 5,629 clips, 79 anonymous per-device speaker IDs, 5.3 h, 16 kHz mono WAV, 611 MB, CC BY-SA 4.0. Dataset card exposes sentence, sentence_id, speaker, gender, age_band, region and duration_ms; short sentences are read aloud through an opt-in contribution page. The consent page requires parental/guardian permission for under-18 contributors.
- This is potentially useful for a broader multi-speaker /r/ sample and exploratory vowel/coda coverage, but it has no IPA, phonetic, syllable, coda, F1/F2 or prosodic annotation. No controlled reading-versus-colloquial contrast is documented; region values may be missing and sentence coverage may be unbalanced. Candidate only until full metadata and audio are inspected and a balanced manually annotated subset is created.
- Preserve anonymous per-device IDs; do not use optional credit names for speaker identification or attempt re-identification. Derived annotations must follow CC BY-SA 4.0 share-alike/attribution.


## 2026-12-17 one-pass research continuation closeout

### Branch and verification

- Repository: ClippyFirst/Khmer-Ukrainian-Phonetic-System; existing PR #624; branch research/khmer-mam2024-coda-palatalization-evidence-2026-12-16-reconciled.
- Evidence/test head before this closeout-only documentation append: 456568d5cbf9c91aca2aff281add51dbb3b830a8; base main was 39581fcf5c; comparison reported 135 commits ahead / 0 behind and mergeable. No merge or release was performed.
- Hosted Quality checks run 50021768702: SUCCESS. Python test suite: 632 passed, 70 subtests passed. Web checks, Python/JavaScript structural parity, lexical fixture parity, consonant output parity, segmentation parity, deterministic-engine benchmark, browser-tokenizer benchmark and site build all completed successfully.
- Hosted browser smoke run 50021768548: SUCCESS. Deterministic web checks, production build and Chromium visible-results check passed.
- Manual source-registry verification: 86 records, unique IDs; new Kirby cluster-transition supplementary, DDD Cultural Khmer ASR and iAny Khmer Voice records present. JSON parsing and schema/metadata boundary assertions passed in the audit harness. Full project tests above are the authoritative hosted verification.

### Research outcomes

- Khmer /r/: verified Kirby (2014) production supplement DOI 10.7488/ds/319 file inventory and CC BY 4.0 End-user Licence; verified audio DOI 10.7488/ds/321 manifest, 16 speaker directories, asset types and CC BY 4.0. Registered separate Kirby cluster-transition supplement DOI 10.7488/ds/320 and its related audio DOI 10.7488/ds/2454; this is transitional-vocoid/speech-rate evidence, not direct /r/-deletion labeling.
- Khmer vowel × coda: registered DDD Khmer ASR Cultural Dataset (727.94 h, 12 speakers, CC BY-SA 4.0) and iAny Khmer Voice (5,629 clips, 79 anonymous speakers, 5.3 h, CC BY-SA 4.0) as candidates only. Neither provides phonetic/coda gold or a balanced vowel × coda elicitation matrix.
- All new datasets remain PARTIAL/CANDIDATE until their payloads are acquired, metadata and IDs inspected, and manually verified acoustic annotations produced. No missing cells were imputed; no IPA gold, runtime phonology, Ukrainian mapping or generated output was changed.

### Exact acquisition blocker and next acceptance criteria

- No archive or audio bytes were acquired in this session. The container cannot resolve datashare.ed.ac.uk (curl DNS failure); the web reader cannot consume DataShare binary bitstreams; the Firecrawl connector refused retrieval because its credits were exhausted. This is a tool/network limitation, not a source access restriction or a lack of project rights.
- Next: obtain the listed DataShare files and candidate corpus metadata/audio in a network-enabled environment or through owner-provided files; verify checksums; inspect CSV schemas and R joins; enumerate WAV/TextGrid tiers and speaker/item/style/rate keys; reconcile Kirby 2014 counts (2,664/2,099) and cluster-study counts (3,640 vs 3,660 nominal); then derive only observed speaker × item × style/rate counts and manually annotate balanced vowel × coda samples. Preserve missingness and CC BY 4.0 / CC BY-SA 4.0 attribution/share-alike obligations.
- Overall status remains PARTIAL research prototype, not release-ready. Existing PR #624 remains open; Burmese PRs #237 and #238 remain untouched and open; no branches were deleted, no PRs merged, no release published.


## 2026-12-17 continuation: expanded Khmer corpus acquisition map

- Public iAny distribution is now confirmed through both the Hugging Face dataset card (sengtha/iany-khmer-voice, 5,629 train rows) and a Hugging Face storage bucket inventory (5,633 files, 611 MB; metadata.csv 1.15 MB; clips/<speaker>/<id>.wav). This resolves the previous uncertainty about whether a public full-payload location is documented. It does not mean the bytes have been acquired or inspected: files_downloaded=false, full CSV values and audio remain unverified. The 5,629 rows versus 5,633 files are kept as separate counts until reconciled.
- Newly registered official DDD-Cambodia / Mozilla Data Collective Khmer ASR Cultural Dataset Version 3 releases: Part 2 (92.53 h; 12 reported speakers; 34.07 GB), Part 3 (81.18 h; 12 speakers; 30.80 GB), Part 5 (87.11 h; 12 speakers; 33.14 GB), Part 6 (45.22 h; 12 speakers; 17.57 GB), Part 7 (81.01 h; 12 speakers; 29.93 GB). Part 1 was already registered separately (134.60 h; 8 speakers; 45.10 GB). Each part is registered as its own release; do not sum or merge speaker counts, assume common participants, or conflate with the separate 727.94-hour Hugging Face corpus. Part 4 is visible in MDC search listings (25.05 GB) but was not added as a source record because its direct dataset page/ID and detailed description were not recovered in this pass.
- Registered the newly released Common Voice Scripted Speech 28.0 Khmer dataset (MDC ID cmxnvimhd00aj07o0dwucu751, 20.42 MB, CC0-1.0, release 2026-12-14). The currently indexed page does not establish speaker/clip counts or dialect composition. Common Voice's no-speaker-identification, no-voice-cloning/imitating, and no-rehosting restrictions are recorded.
- Added regression coverage requiring unique source IDs and ensuring the new corpus records remain CANDIDATE_AUDIO_RESOURCE_NOT_PHONETIC_GOLD, with files_downloaded=false and phonetic_annotation_status=NONE_REPORTED.
- New source registry count: 92 unique records. These additions improve the acquisition map only; they do not fill a phonological or acoustic matrix.
- Acceptance remains: acquire official archives/metadata; inspect hashes, full manifests and speaker-linked records; quantify orthographic contexts; manually annotate a balanced subset with verified syllable/vowel/coda boundaries and acoustic measurements. Preserve share-alike obligations for DDD/iAny and Common Voice no-rehosting/privacy conditions.


## 2026-12-17 iAny Dataset Viewer sample inspection: speaker × item potential

Direct public Hugging Face Dataset Viewer previews were inspected for pages p=0, 1, 2 and 56. The visible rows expose sentence, anonymous per-device speaker ID, sentence_id, gender, age_band, region and duration_ms. Across those sampled pages, at least six anonymous speaker IDs appear; repeated sentence_id prompts are visible across speakers (including coverage-03, greet-03 and daily-05). Region strings include PP, Phnom Penh, Phnom penh and Takeo, alongside null values. This means a speaker × item read-speech table is a plausible analysis target after full metadata acquisition and manual /r/ acoustic annotation; preserve raw region strings and nulls before normalization. It does not establish full-corpus region coverage, complete repeated-item distribution, /r/ realization, or a controlled colloquial-style contrast. The registry records these viewer observations and a regression test now protects their bounded interpretation. iAny remains candidate-only and no acoustic cell is complete.


## 2026-12-17 iAny orthographic /r/ annotation queue created

Created data/khmer/iany_viewer_r_candidate_preview.csv from eight explicitly inspected Hugging Face Dataset Viewer rows on pages 0, 1 and 56. The rows form four repeated sentence_id prompts × two anonymous speakers each, selected because the visible Khmer sentence contains orthographic រ. The file preserves source speaker IDs, raw region values (including blanks), gender/age-band, viewer duration_ms and page locator. It counts the grapheme រ only; it does not label phonetic /r/, syllable position, coda, IPA, or realization. No audio filename was resolved. A companion README attributes iAny / E-KHMER Technology Co., Ltd. and applies CC BY-SA 4.0 with share-alike and no-reidentification constraints. A regression test verifies the four two-speaker prompt pairs, orthographic-only status, exact character counts, and attribution. This is a concrete annotation queue for read-speech speaker × item work, not completed /r/ evidence; no colloquial style or phonetic rate is inferred.


## Final hosted verification and iAny annotation queue — 2026-12-17

- Latest evidence/test head before this handoff append: 01cb8bfce3ad2643e9e665338375c39a29eee86e; PR #624 is mergeable, 155 ahead / 0 behind.
- Hosted Quality run 50042389974: SUCCESS — 634 Python tests + 70 subtests; web checks, build and parity/benchmark checks passed.
- Hosted browser smoke run 50042389921: SUCCESS — deterministic web checks, production build and 52 Chromium visible-result tests passed.
- New bounded iAny sample extract: data/khmer/iany_viewer_r_candidate_preview.csv, eight viewer rows, four repeated sentence IDs × two anonymous speakers. It is orthographic រ search material only; no phonetic /r/ labels, IPA, coda analysis, audio file resolution or colloquial style. Companion README records CC BY-SA 4.0 attribution/share-alike and no-reidentification conditions. Regression test checks row counts, repeated IDs, exact grapheme counts and limits.
- Khmer source registry contains 92 unique IDs. iAny dataset card plus public bucket inventory and viewer previews establish a practical speaker × item read-speech annotation path, not completed rates. DDD V3 Parts 2, 3, 5, 6, 7 and Common Voice 28.0 remain candidate corpora; Part 4 remains unregistered pending a stable direct record.
- No raw corpus archive was downloaded; no research matrix cell was promoted to DONE. Khmer vowel × coda and /r/ remain PARTIAL.


## Verification correction after iAny preview regression test

The latest handoff head tested was 3e1ee698a72c8b1867cb2c5d4f3c5519aeb81c14. Quality run 50043124904 passed 635 Python tests + 70 subtests, including the new eight-row iAny preview extract checks. Browser run 50043124958 passed 52 Chromium tests. Both workflows concluded SUCCESS. PR #624 remains mergeable, 156 commits ahead / 0 behind. The earlier 634-test count above belongs to the immediately preceding head and is superseded by this verification.


## iAny identifier-semantics correction

Correction to the viewer-sample interpretation: the iAny README defines its anonymous speaker field as a random per-device ID. The eight-row extract therefore demonstrates four repeated sentence_id prompts across two per-device identifiers each, not verified human-speaker pairs. The CSV column is now named source_speaker_id; source metadata and README explicitly state that it is a device-level grouping key. Until a one-to-one device-to-person mapping is verified, analyses must report device × item counts only, not speaker × item rates. No contributor re-identification is permitted. The regression test now checks this conservative interpretation.


## Common Voice 28 Khmer — dataset-card coverage correction

The official MDC dataset card was inspected beyond the initial listing. The release contains 744 MP3 clips / 0.99 h total, 16 reported speakers, but only 0.25 h and 192 clips are validated; 33 clips are invalidated and 519 remain in the 'other' unresolved bucket. The text corpus has 4,971 sentences, only 364 validated (4,588 pending, 19 rejected). Age is declared for 7/16 speakers, gender for none; accent metadata is sparse. TSV exposes hashed client_id, sentence_id, sentence, domain, votes and demographic/accent/variant fields. This is a small, partly unresolved candidate, not 0.99 h of verified phonetic material or a balanced coda corpus. Added exact coverage stats to sources.json and a regression test; no matrix cell promoted. Respect the Common Voice no-identification, no-voice-cloning and no-rehosting conditions.


## Final verification after Common Voice 28 and iAny per-device corrections

Latest tested code/data head: 67090deadf01dacbfdb691f2a6f7b78c5c2a8aa5. Quality run 50045541068: SUCCESS — 636 Python tests + 70 subtests, generated-shard validation, web checks, Python/JavaScript parity suites, benchmarks and site build passed. Browser smoke run 50045540917: SUCCESS — 52 Chromium tests. This supersedes the earlier 635-test count. The iAny sample is explicitly device × item, not verified human-speaker × item; Common Voice 28 remains a candidate with only 192 validated clips of 744 and no phonetic gold. PR #624 remains open/mergeable; branch 176 ahead / 0 behind at tested code head. No merge or release.

---

## 2026-12-17 continuation: expanded iAny device × item sample and acquisition check

- Extended `data/khmer/iany_viewer_r_candidate_preview.csv` from 8 to 32 manually transcribed Dataset Viewer rows, covering 13 repeated `sentence_id` prompts across at least two anonymous per-device IDs each. Inspected viewer pages p=0, p=1 and p=56; the selected prompts are `coverage-03`, `school-09`, `coverage-01`, `news-03`, `daily-01`, `nature-03`, `family-05`, `greet-07`, `nature-01`, `greet-03`, `news-06`, `numbers-04` and `school-01`.
- Updated the iAny source record, attribution/limitations README, Khmer vowel/coda evidence matrix and completion register. Added `tests/test_iany_viewer_r_candidate_preview.py` to check 32 rows, 13 prompt IDs, repeated device IDs, exact orthographic រ counts, raw region values, and explicit unresolved audio/phonetic status.
- Interpretation remains strictly `device × item`. The source field is per-device, not verified person identity. The grapheme count is not a phonetic /r/ token count; durations are corpus metadata, not segmental acoustic measurements. No audio filename, IPA, syllable/coda label or style contrast was obtained. The 32 rows are a selected viewer sample, not a complete or representative corpus subset.
- Attempted alternate acquisition paths. Public Hugging Face viewer metadata is readable, but the direct metadata download failed in this container; the container cannot resolve GitHub for a local clone, and the connected Firecrawl service is out of credits until its daily reset. Edinburgh DataShare binary retrieval remains unavailable through the current web reader. No raw metadata/audio/archive bytes were acquired or inspected in this continuation.
- Acceptance remains: acquire complete iAny metadata/audio and Kirby DataShare archives in a network-enabled environment; verify checksums and schemas; resolve audio paths; inspect TextGrid tiers and CSV/R joins; determine whether per-device IDs map one-to-one to people without re-identification; then manually annotate /r/ variants and vowel/coda acoustic tokens. Do not claim speaker-level rates or fill acoustic matrix cells before that work.
- Exact-head hosted verification subsequently completed successfully; see the final verification section below. No runtime phonology, IPA gold, Ukrainian mapping, generated pronunciation data or raw audio was modified.
- Burmese remains unchanged in this continuation. PR #237 and #238 were inspected and left untouched; their independent Ni (2025) and Mooney (2021) evidence must remain separate. Khmer PR #624 remains the working branch; no PR was merged and no release was published.

## Exact-head verification — expanded iAny preview — 2026-12-17

- Evidence/test head: `03d6c4c5aa9651a40c3666448fdf45f23caabda1`.
- Quality run [50047922120](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50047922120): SUCCESS — 638 Python tests + 70 subtests; generated Google phonemic lexicon shard validation, web checks, Python/JavaScript structural, lexical, consonant and segmentation parity, deterministic engine and browser-tokenizer benchmarks, and site build all passed.
- Browser smoke run [50047922180](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50047922180): SUCCESS — 52 Chromium tests passed; deterministic web checks and production build also passed.
- The iAny preview regression coverage includes 32 rows / 13 prompt IDs, repeated per-device IDs, exact orthographic រ counts, source region values, and explicit unresolved audio/phonetic status. This remains device × item metadata, not speaker-level /r/ evidence.
- A final documentation-only handoff synchronization follows this tested evidence head. It does not change code, data, tests, runtime output or generated artifacts.
- PR #624 remains open, mergeable and unmerged. No release or deployment was performed.


## 2026-12-17 — Use of existing Khmer evidence only (no new corpus access)

- Linked the ten Kirby (2014) Table 2 item × style /r/-realization marginals to Appendix A item IDs using normalized source glosses: \`data/khmer/kirby2014-appendix-item-rate-crosswalk.csv\`. This is a 10/41 lexical crosswalk; source forms remain verbatim and unparsed.
- Derived unweighted means from published marginals: ten items 90.3% reading vs 29.9% colloquial (60.4 percentage points); 16 speakers 91.3125% vs 31.0625% (60.25 pp), with speaker colloquial range 0–97%. These are not pooled token rates; joint speaker × item × style remains NOT_EXTRACTED.
- Added \`docs/research/KIRBY2014-EXISTING-MARGINALS-CROSSWALK-2026-12-17.md\` and regression tests for the source-gloss join and descriptive means.
- Extracted Chem (2020)'s existing aggregate duration means: short/long monophthongs 76/204 ms; short/long diphthongs 130/215 ms. Derived category differences are 128 ms and 85 ms respectively; these are not coda-specific or token-level effects. Added \`docs/research/CHEM2020-AVAILABLE-ACOUSTIC-AGGREGATES-2026-12-17.md\` and regression assertions.
- No new access, raw audio, new IPA, lexical Khmer spelling, coda parse, runtime rule or Ukrainian mapping was used or added. Vowel × coda and /r/ acceptance remain PARTIAL.
- Exact evidence/test HEAD: `3b300387f3c4e9d0e9d39b4be81a881fda802c27`. Quality [50052373995](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50052373995) SUCCESS, including Python tests, schema/data checks, IPA-gold structure, Python/JS parity, deterministic benchmarks and site build. Browser smoke [50052373965](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50052373965) SUCCESS, including Chromium visible-result checks. No runtime code or generated pronunciation output changed.
