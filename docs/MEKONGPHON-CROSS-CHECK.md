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

This is a Khmer-specific adapter to the pinned `byumatrixlab/khmer-ipa` checkpoint. It is not evidence of Burmese competence. Exact-head CI passed on `2d1207da7f8a47baf669bf7587560f42de315dda`: Quality #50100136035, browser #50100136142, IPA benchmark #50100136216, khPOS #50100136068 and Rust comparison #50100136246. These are engineering/segmentation checks, not independent phonetic adjudication. Independent adjudicated Khmer IPA gold remains absent; no accuracy claim or promotion is made.
