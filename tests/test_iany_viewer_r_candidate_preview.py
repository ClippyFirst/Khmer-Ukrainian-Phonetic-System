import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "data/khmer/iany_viewer_r_candidate_preview.csv"


def test_iany_viewer_preview_is_a_bounded_device_item_candidate_queue():
    with PREVIEW.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 32
    assert {row["viewer_page"] for row in rows} == {"0", "1", "56"}
    assert len({row["sentence_id"] for row in rows}) == 13

    seen = set()
    by_item = defaultdict(list)
    for row in rows:
        key = (row["sentence_id"], row["source_speaker_id"])
        assert key not in seen, key
        seen.add(key)
        by_item[row["sentence_id"]].append(row)

        assert row["source_speaker_id"].startswith("s-")
        assert row["sentence"]
        assert "រ" in row["sentence"]
        assert int(row["orthographic_ra_char_count"]) == row["sentence"].count("រ")
        assert row["phonetic_annotation_status"] == "UNANNOTATED_ORTHOGRAPHIC_CANDIDATE"
        assert row["audio_file_resolved"] == "false"
        assert row["region_raw"] in {"", "PP", "Phnom Penh", "Phnom penh", "Takeo"}

    for sentence_id, item_rows in by_item.items():
        assert len({row["source_speaker_id"] for row in item_rows}) >= 2, sentence_id
        assert len({row["sentence"] for row in item_rows}) == 1, sentence_id


def test_iany_viewer_preview_does_not_promote_device_ids_to_people_or_ra_graphemes_to_r_tokens():
    with PREVIEW.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert all("source_speaker_id" in row for row in rows)
    assert all(row["audio_file_resolved"] == "false" for row in rows)
    assert all(row["phonetic_annotation_status"] == "UNANNOTATED_ORTHOGRAPHIC_CANDIDATE" for row in rows)
