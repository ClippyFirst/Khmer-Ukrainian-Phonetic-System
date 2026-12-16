"""Ensure component-scan ambiguity cannot be hidden by syllable parsing."""
from khmer_ua.parser import analyze


def test_ambiguous_unsubscripted_bases_downgrade_syllable_and_analysis_status():
    result = analyze("សង្គ្រាម")

    assert result.status == "EVIDENCE_LIMITED"
    assert result.syllables
    limited = [
        syllable for syllable in result.syllables
        if syllable["orthographic_structure_status"] == "EVIDENCE_LIMITED"
    ]
    assert limited
    assert all(syllable["status"] == "EVIDENCE_LIMITED" for syllable in limited)
    assert all(syllable["confidence"] <= 0.6 for syllable in limited)
