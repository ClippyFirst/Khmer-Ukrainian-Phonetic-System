# iAny Khmer Voice — viewer sample of repeated orthographic /r/ candidate prompts

This is a small, manually transcribed-from-viewer metadata extract, not a copy of the corpus audio or full metadata. It records eight rows visible in the public Hugging Face Dataset Viewer pages p=0, p=1 and p=56 for four repeated prompt IDs: coverage-03, school-09, coverage-01 and news-03.

Attribution: iAny Khmer Voice, E-KHMER Technology Co., Ltd. Dataset card: https://huggingface.co/datasets/sengtha/iany-khmer-voice. Viewer: https://huggingface.co/datasets/sengtha/iany-khmer-voice/viewer/default/train. License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). This extracted sample is shared under CC BY-SA 4.0.

Interpretation limits:
- Khmer strings are preserved as shown in the viewer; no IPA, phonemic analysis, coda analysis or pronunciation label is supplied.
- orthographic_ra_char_count counts the Khmer character រ only. It is a search cue, not a count of phonetic /r/ tokens; subscript/cluster structure and actual realization require manual linguistic annotation.
- duration_ms is the viewer metadata duration, not an acoustic measurement of /r/.
- source_speaker_id is an alias for the source metadata field speaker, which the dataset README describes as a random anonymous per-device ID. It is a device-level grouping key, not a verified one-person identity. Use it only for within-dataset device × item grouping unless one-to-one speaker semantics are independently confirmed; do not attempt re-identification.
- region_raw preserves source strings exactly, including missing values and inconsistent abbreviations. Do not normalize without retaining the raw value.
- audio_file_resolved=false because the viewer sample does not expose the underlying clip filename in the inspected preview.
- These eight rows are selected viewer examples, not a representative sample or complete inventory. The source dataset remains 5,629 clips / 79 anonymous speakers / 5.3 hours per its card; full payload and metadata are not yet acquired.

Purpose: demonstrate that some sentence_id prompts recur across per-device IDs, creating a device × item read-speech subset. It becomes a speaker × item sample only if the source ID is confirmed to map one-to-one to a person. It does not supply a colloquial-style contrast or complete /r/ rates.
