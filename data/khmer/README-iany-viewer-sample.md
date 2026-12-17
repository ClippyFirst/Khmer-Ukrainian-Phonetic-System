# iAny Khmer Voice — viewer sample of repeated orthographic /r/ candidate prompts

This is a bounded, manually transcribed-from-viewer metadata extract, not a copy of the corpus audio or full metadata. It records 32 rows visible in the public Hugging Face Dataset Viewer pages p=0, p=1 and p=56, covering 13 repeated prompt IDs: `coverage-03`, `school-09`, `coverage-01`, `news-03`, `daily-01`, `nature-03`, `family-05`, `greet-07`, `nature-01`, `greet-03`, `news-06`, `numbers-04` and `school-01`. Each selected prompt appears for at least two anonymous per-device IDs in the inspected pages. This is a selected viewer sample, not a full metadata export or a representative sample.

Attribution: iAny Khmer Voice, E-KHMER Technology Co., Ltd. Dataset card: https://huggingface.co/datasets/sengtha/iany-khmer-voice. Viewer: https://huggingface.co/datasets/sengtha/iany-khmer-voice/viewer/default/train. License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). This extracted sample is shared under CC BY-SA 4.0.

Interpretation limits:
- Khmer strings are preserved as shown in the viewer; no IPA, phonemic analysis, coda analysis or pronunciation label is supplied.
- `orthographic_ra_char_count` counts the Khmer character រ only. It is a search cue, not a count of phonetic /r/ tokens; subscript/cluster structure and actual realization require manual linguistic annotation.
- `duration_ms` is the viewer metadata duration, not an acoustic measurement of /r/.
- `source_speaker_id` is an alias for the source metadata field `speaker`, which the dataset README describes as a random anonymous per-device ID. It is a device-level grouping key, not a verified one-person identity. Use it only for within-dataset device × item grouping unless one-to-one speaker semantics are independently confirmed; do not attempt re-identification.
- `region_raw` preserves source strings exactly, including missing values and inconsistent abbreviations. Do not normalize without retaining the raw value.
- `audio_file_resolved=false` because the inspected viewer preview does not expose the underlying clip filename.
- The 32 rows are selected examples from pages 0, 1 and 56, not a complete inventory. The source dataset card reports 5,629 clips / 79 anonymous per-device IDs / 5.3 hours; the public storage bucket separately lists 5,633 files / 611 MB. The metadata/audio payload has not been downloaded, and the inventory discrepancy has not been resolved.
- No controlled colloquial-style contrast is documented. These rows can support a device × item read-speech candidate queue only. They become speaker × item observations only if one-to-one device-to-person semantics are independently verified.

Purpose: preserve repeated prompt/device metadata for future manual audio resolution and /r/ annotation. The sample does not supply /r/ realization rates, vowel/coda measurements, phonetic labels or IPA gold.
