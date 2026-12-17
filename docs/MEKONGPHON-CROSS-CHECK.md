## Current language lock — 2026-12-17

- Khmer package `CrossCheckEngine` now accepts only `language="km"` and `verifier_language="km"`; it rejects Burmese `my` even when both supplied language fields match.
- Regression test `test_khmer_crosscheck_rejects_a_burmese_language_pair` verifies the boundary. On PR code head `d4e2b78ef73a2c7938ae5fd2d6f1622494ae3164`, Quality workflow [#50147713365 — SUCCESS](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System/actions/runs/50147713365): 618 Python tests +70 subtests. At this checkpoint, optional phonemizer [#50147713554], khPOS [#50147713385] and pinned Rust comparison [#50147713337] passed; browser smoke [#50147713351] and shared Khmer IPA benchmark [#50147713342] were still running.
- This is a language-isolation engineering guard, not additional Khmer pronunciation evidence. Independent profile-matched IPA gold remains absent; candidate output remains provisional. PR #626 remains open; no merge or production deployment.

## Historical diagnostic benchmark checkpoint — 2026-12-17

- Final code SHA before this documentation-only update: 85e26e7d8113bced56ba9e78b6a15925727b6825.
- Exact-head workflows all SUCCESS: Quality #50125609790 (617 tests +70 subtests); browser smoke #50125609735; shared Khmer IPA benchmark #50125609438; external khPOS #50125609371; pinned Rust comparison #50125609558; optional phonemizer diagnostic #50125609370.
- The shared held-out benchmark is diagnostic, not accuracy: independent adjudicated gold count = 0. On 100 MekongPhon-held-out lexical items, MekongPhon exact source-attested match 64.0%, codepoint CER 12.54%, output coverage 100%; project rules 0.0% exact / CER 74.29% / 95% coverage; Khmer Phonemizer 18.0% / CER 25.71%; Epitran 0.0% / CER 114.73%.
- On 1,509 IPA-Dict rows after deduplication and excluding 1,732 train-overlap plus 20 eval-overlap words, MekongPhon exact source-attested match 14.45%, CER 14.52%, coverage 100%; Khmer Phonemizer 5.37% / CER 33.40%; Epitran 0.0% / CER 114.50%; project rules 0.0% / CER 83.23% / 58.05% coverage. Source IPA-Dict is derived from aakanee.com, profile equivalence is not established, and its data terms are CC BY-NC-SA 4.0.
- These results support using MekongPhon as a provisional second view, not as a phonetic arbiter: no independent gold, profile mismatch is unresolved, tone is not evaluated, and CER is notation-sensitive. The CLI is implemented; browser inference remains unchanged.

# MekongPhon Cross-Check gate

The Python cross-check wrapper and CLI run the project's Khmer engine first and invoke the pinned Khmer MekongPhon provider only when the primary result carries an explicit uncertainty signal (missing/placeholder IPA, a C/D evidence tier, or a partial/unestablished layer status).

Usage:

```bash
pip install -e ".[mekongphon]"
khmer-ua crosscheck "ខ្មែរ"
```

The CLI command runs the same primary-first confidence gate. It loads the optional pinned model only if the primary result has C/D evidence tier or an explicit unresolved IPA, phonology, prosody, profile or Ukrainian-adaptation state. A/B evidence-tier `PROPOSED` output alone does not trigger a redundant model call.

Python API:

```python
from khmer_ua import RuleBasedKhmerEngine, make_mekongphon_backend
from khmer_ua.crosscheck import CrossCheckEngine

engine = CrossCheckEngine(
    RuleBasedKhmerEngine(),
    make_mekongphon_backend(),
    language="km",
    verifier_language="km",
)
result = engine.analyze("ខ្មែរ")
```

MekongPhon output remains a provisional diagnostic candidate with provenance. It never replaces the canonical IPA or Ukrainian result. A confident primary result skips the model call. The existing browser-local MekongPhon action remains user-triggered and provisional.

This is a Khmer-only adapter (`km`) to the pinned `byumatrixlab/khmer-ipa` checkpoint; Burmese `my` is rejected by this package. It is not evidence of Burmese competence. Exact-head CI passed on `2d1207da7f8a47baf669bf7587560f42de315dda`: Quality #50100136035, browser #50100136142, IPA benchmark #50100136216, khPOS #50100136068 and Rust comparison #50100136246. These are engineering/segmentation checks, not independent phonetic adjudication. Independent adjudicated Khmer IPA gold remains absent; no accuracy claim or promotion is made.
