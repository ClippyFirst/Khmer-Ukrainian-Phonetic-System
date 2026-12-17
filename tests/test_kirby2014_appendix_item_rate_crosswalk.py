import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CROSSWALK = ROOT / "data" / "khmer" / "kirby2014-appendix-item-rate-crosswalk.csv"


def test_kirby_table2_rates_join_to_appendix_a_items_by_source_gloss():
    with CROSSWALK.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    assert len(rows) == 10
    assert len({row["appendix_item_id"] for row in rows}) == 10
    assert {row["join_basis"] for row in rows} == {"NORMALIZED_SOURCE_GLOSS"}
    assert {row["phonological_parse_status"] for row in rows} == {
        "UNINTERPRETED_SOURCE_ROMANIZATION"
    }

    expected = {
        "33": ("krA:", "/krɑː/", "poor", "0.91", "0.19"),
        "6": ("priej", "/priej/", "spirit", "0.85", "0.19"),
        "27": ("crieN", "/crien/", "to sing", "0.89", "0.23"),
        "30": ("kru:", "/kruː/", "teacher", "0.85", "0.23"),
        "3": ("prap", "/prap/", "to inform", "0.88", "0.25"),
        "24": ("creh", "/creh/", "rust", "0.92", "0.27"),
        "21": ("cra:p", "/crap/", "to shudder", "0.83", "0.36"),
        "18": ("tra:", "/traː/", "seal; stamp", "1.0", "0.36"),
        "12": ("trap", "/trap/", "to imitate", "0.92", "0.4"),
        "15": ("trae", "/trae/", "trumpet", "0.98", "0.51"),
    }
    actual = {
        row["appendix_item_id"]: (
            row["appendix_raw_source_form"],
            row["kirby_table2_source_form"],
            row["source_gloss"],
            row["reading_r_realization"],
            row["colloquial_r_realization"],
        )
        for row in rows
    }
    assert actual == expected


def test_kirby_appendix_crosswalk_does_not_invent_phonological_or_token_level_data():
    with CROSSWALK.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        fields = set(reader.fieldnames or [])

    assert "phonological_coda" not in fields
    assert "project_ipa" not in fields
    assert "speaker_id" not in fields
    assert "token_count" not in fields
    assert all(row["token_level_measurements"] == "NOT_PUBLISHED_IN_REGISTER" for row in rows)
    assert all(row["speaker_item_style_joint_rate"] == "NOT_EXTRACTED" for row in rows)


def test_kirby_item_and_speaker_marginal_means_remain_unweighted_descriptive_summaries():
    import json

    crosswalk_rows = list(csv.DictReader(CROSSWALK.open(encoding="utf-8", newline="")))
    item_read = sum(float(row["reading_r_realization"]) for row in crosswalk_rows) / len(crosswalk_rows)
    item_colloquial = sum(float(row["colloquial_r_realization"]) for row in crosswalk_rows) / len(crosswalk_rows)
    assert round(item_read, 3) == 0.903
    assert round(item_colloquial, 3) == 0.299
    assert round(item_read - item_colloquial, 3) == 0.604

    evidence = json.loads((ROOT / "data" / "khmer" / "r-loss-evidence.json").read_text(encoding="utf-8"))
    speaker_rows = evidence["speaker_rates"]
    speaker_read = sum(row["reading_r_realization"] for row in speaker_rows) / len(speaker_rows)
    speaker_colloquial = sum(row["colloquial_r_realization"] for row in speaker_rows) / len(speaker_rows)
    assert round(speaker_read, 6) == 0.913125
    assert round(speaker_colloquial, 6) == 0.310625
    assert min(row["colloquial_r_realization"] for row in speaker_rows) == 0
    assert max(row["colloquial_r_realization"] for row in speaker_rows) == 0.97

    # These are means of published marginal proportions, not pooled token rates.
    assert evidence["supplementary_dataset"]["joint_rates_status"] == "NOT_EXTRACTED"
