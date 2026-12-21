import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "methodology.html").read_text(encoding="utf-8")


def test_every_section_three_table_exposes_khmer_graphemes():
    section = HTML.split('<h2 id="3-таблиці-основних-відповідників">', 1)[1].split(
        '<h2 id="4-позиційні-правила">', 1
    )[0]
    tables = re.findall(r"<table>(.*?)</table>", section, flags=re.DOTALL)
    assert len(tables) == 4
    for index, table in enumerate(tables, start=1):
        assert "Кмерська графема" in table, f"Section 3 table 3.{index} has no Khmer grapheme column"
        assert re.search(r"[\u1780-\u17FF]", table), f"Section 3 table 3.{index} has no Khmer characters"
        assert "<tr><tr>" not in table


def test_vowel_tables_show_contextual_khmer_examples():
    section = HTML.split('<h2 id="3-таблиці-основних-відповідників">', 1)[1].split(
        '<h2 id="4-позиційні-правила">', 1
    )[0]
    assert "គិ" in section and "កិ" in section
    assert "គា" in section and "កៀ" in section
    assert "ɔ-клас" in section and "ɑ-клас" in section


def test_section_eight_matches_runtime_output_levels_and_google_manifest():
    section = HTML.split('<h2 id="8-рушії-та-українські-адаптери">', 1)[1]
    assert "детермінований правилово-табличний рушій" in section
    assert "CV/CVC-кандидати з офлайнової дистиляції" in section
    assert "ширші OOV-складові кандидати" in section
    assert "62 179 рядків" in section
    assert "62 118 непорожніх фонемних записів" in section
    assert "60 667 записів зіставлення має статус PROVISIONAL" in section
    assert "1 451 запис має статус SOURCE_CORROBORATED" in section
    assert "GOOGLE_PRONUNCIATION_SAMPLE_ATTRIBUTION.md" in section
    assert "google-phonemic-source-lexicon.json" in section


def test_methodology_footer_does_not_link_to_missing_markdown():
    assert "docs/methodology.md" not in HTML
