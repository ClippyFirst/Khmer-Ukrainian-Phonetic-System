"""Deterministic Khmer → IPA → Ukrainian research engine.

The engine keeps structural parsing, pronunciation evidence, IPA and target
adaptation as separate lanes. It returns aligned per-unit results and never
lets one unsupported unit erase neighboring results.
"""
from __future__ import annotations

import json
import unicodedata
from pathlib import Path
from typing import Any

from .data import CONSONANTS, COENG_ONSET_CANDIDATES
from .normalize import normalize_khmer
from .parser import analyze as analyze_structure
from .numeric import NumericContextRequired, spellout_cardinal, expand_numeric_tokens
from .word_segmenter import describe_word_segmentation, segment_words
from .phonetic_result import PhoneticResult, PhoneticUnitResult, PhoneticUncertainty
from .ipa_result import from_ipa, from_provisional_ipa, from_provisional_full_ipa, from_unknown_source_unit
from .google_phonemic import load_google_phonemic_lexicon
from .ipa_target import adapt_phonetic_result
from .practical import map_ipa_string

ROOT = Path(__file__).resolve().parents[2]
_FIXTURE_PATH = ROOT / "data" / "tests" / "web-fixtures.json"
with _FIXTURE_PATH.open(encoding="utf-8") as _handle:
    _LEXICON: dict[str, dict[str, Any]] = json.load(_handle)
_SOURCE_REGISTRY_PATH = ROOT / "data" / "khmer" / "sources.json"
with _SOURCE_REGISTRY_PATH.open(encoding="utf-8") as _handle:
    _SOURCE_REGISTRY = json.load(_handle)
_CONSONANT_CHARS = {item["char"] for item in CONSONANTS}
_PRONUNCIATION_SOURCE_STATUSES = {
    "PRIMARY_PHONETIC_SOURCE", "SPECIALIST_REFERENCE", "SECONDARY_LEXICAL_REFERENCE",
}
_REGISTERED_PRONUNCIATION_SOURCE_IDS = {
    source["id"] for source in _SOURCE_REGISTRY
    if source.get("status") in _PRONUNCIATION_SOURCE_STATUSES
}

_PROFILE = "khmer-pph-careful-citation-v1"
_ENGINE = "khmer-deterministic-rules-v1"
_UNKNOWN_IPA = "⟦NOT_ESTABLISHED⟧"
_UNKNOWN_UKRAINIAN = "⟦НЕВСТАНОВЛЕНО⟧"


def _confidence_tier(unit: dict[str, Any]) -> str:
    """Evidence tier, not a calibrated probability or linguistic accuracy score."""
    status = unit.get("status")
    if status == "ADJUDICATED_GOLD" and unit.get("profile_adjudicated") is True:
        return "A"
    registered_phonology_source = any(
        evidence_id in _REGISTERED_PRONUNCIATION_SOURCE_IDS
        for evidence_id in unit.get("evidence", [])
    )
    if (
        status in {"PROPOSED", "PROVISIONAL"}
        and unit.get("ipa")
        and unit.get("ukrainian") is not None
        and unit.get("source_locator")
        and unit.get("lexical_mapping_agrees") is True
        and registered_phonology_source
    ):
        return "B"
    if unit.get("provisional_ipa") or unit.get("provisional_candidates") or status in {"EVIDENCE_LIMITED", "PROPOSED", "PROVISIONAL", "ANALYSIS_DEPENDENT"}:
        return "C"
    if status in {"PUNCTUATION", "NON_LINGUISTIC"}:
        return "N/A"
    return "D"


def _aggregate_confidence_tier(units: list[dict[str, Any]]) -> str:
    tiers = [_confidence_tier(unit) for unit in units if _confidence_tier(unit) != "N/A"]
    if not tiers:
        return "D"
    # Overall confidence is the weakest included linguistic unit; per-unit tiers remain visible.
    return max(tiers, key=lambda tier: {"A": 0, "B": 1, "C": 2, "D": 3}[tier])


def _map_ipa(ipa: str) -> tuple[str | None, str | None]:
    """Route every engine IPA mapping through the typed IPA-only adapter."""
    typed = from_ipa(
        ipa,
        status="UNCERTAIN",
        provenance=("KHMER-ENGINE-IPA",),
    )
    mapped = adapt_phonetic_result(typed, allow_uncertain=True)
    if mapped is not None:
        return mapped, None
    _, unsupported = map_ipa_string(ipa)
    return None, unsupported or ipa


def _is_separator(character: str | None) -> bool:
    return character is None or character.isspace() or unicodedata.category(character).startswith("P")


def _script_bucket(character: str) -> str:
    category = unicodedata.category(character)
    if category.startswith("N"):
        return "number"
    codepoint = ord(character)
    if 0x1780 <= codepoint <= 0x17FF:
        return "khmer"
    if category.startswith("L"):
        return "foreign"
    return "other"


def _contains_khmer(text: str) -> bool:
    return any(0x1780 <= ord(character) <= 0x17FF for character in text)


def _is_multicluster_fixture(word: str) -> bool:
    clusters = 0
    previous = ""
    for character in word:
        if 0x1780 <= ord(character) <= 0x17B3 and previous != "្":
            clusters += 1
        previous = character
    return clusters >= 2


def _tokenize_input(text: str) -> list[str]:
    """Prefer exact lexical fixtures, then segment Khmer runs with the provisional
    frequency-weighted dictionary/Viterbi candidate. Word boundaries are not gold;
    unknown runs, spaces and punctuation are retained.
    """
    characters = list(text)
    fixture_keys = sorted(_LEXICON, key=len, reverse=True)
    units: list[str] = []
    chunk: list[str] = []
    chunk_bucket: str | None = None

    def flush_chunk() -> None:
        nonlocal chunk_bucket
        if chunk:
            words = segment_words("".join(chunk))
            for index, word in enumerate(words):
                if index or (
                    chunk_bucket == "khmer"
                    and units and units[-1] != " " and _contains_khmer(units[-1])
                ):
                    units.append(" ")
                units.append(word.text)
            chunk.clear()
        chunk_bucket = None

    index = 0
    while index < len(characters):
        character = characters[index]
        if _is_separator(character):
            flush_chunk()
            units.append(character)
            index += 1
            continue

        remainder = "".join(characters[index:])
        fixture = None if index > 0 and characters[index - 1] == "្" else next(
            (
                key for key in fixture_keys
                if remainder.startswith(key)
                and _is_multicluster_fixture(key)
                and (
                    _is_separator(characters[index + len(key)] if index + len(key) < len(characters) else None)
                    or (
                        index + len(key) < len(characters)
                        and characters[index + len(key)] in _CONSONANT_CHARS
                    )
                )
            ),
            None,
        )
        if fixture is not None:
            flush_chunk()
            if units and _contains_khmer(units[-1]) and _contains_khmer(fixture):
                units.append(" ")
            units.append(fixture)
            index += len(fixture)
            continue

        bucket = _script_bucket(character)
        if chunk and chunk_bucket is not None and bucket != chunk_bucket:
            flush_chunk()
        if not chunk:
            chunk_bucket = bucket
        chunk.append(character)
        index += 1

    flush_chunk()
    return units


def _provisional_preview(structure: Any, source_text: str | None = None) -> dict[str, Any] | None:
    """Expose source-located onset hints; a COENG hint never fills a syllable."""
    syllables = structure.phonological_representation.get("syllables", [])
    consonant_by_char = {item.get("char"): item for item in CONSONANTS}
    if not syllables and source_text and source_text[0] in consonant_by_char:
        syllables = [{"raw_text": source_text, "base_consonant": source_text[0]}]
    if not syllables:
        return None
    cluster_by_pair = {
        (entry["base"], entry["subscript"]): entry
        for entry in COENG_ONSET_CANDIDATES["entries"]
    }
    previews = []
    for unit in syllables:
        raw_text = unit.get("raw_text", "")
        base = unit.get("base_consonant")
        if not raw_text and source_text and not previews:
            raw_text = source_text
        if not base and source_text and not previews and source_text[0] in consonant_by_char:
            base = source_text[0]
        if not base and raw_text and raw_text[0] in consonant_by_char:
            base = raw_text[0]
        subscripts = unit.get("subscripts") or []
        cluster_entry = (
            cluster_by_pair.get((base, subscripts[0]))
            if base and len(subscripts) == 1
            and unit.get("status") != "INVALID_OR_UNSUPPORTED"
            else None
        )
        onset = (
            cluster_entry["onset_ipa"] if cluster_entry
            else unit.get("phonology", {}).get("onset_ipa")
        )
        if not onset and base:
            onset = consonant_by_char.get(base, {}).get("onset_ipa")
        if not base or not onset:
            typed = from_unknown_source_unit(
                raw_text or source_text or "?",
                provenance=("KHMER-PREVIEW-UNRESOLVED-SOURCE",),
            )
            previews.append({
                "source": raw_text, "ipa": None,
                "ukrainian": adapt_phonetic_result(typed) or "???",
                "status": "UNRESOLVED", "position": None, "rule_id": None,
                "unresolved_graphemes": list(raw_text), "typed_ipa": typed.to_dict(),
            })
            continue
        if cluster_entry:
            unresolved_text = raw_text.replace("\u17D2" + subscripts[0], "", 1).replace(base, "", 1).replace("\u200c", "")
            unresolved = list(unresolved_text)
            typed = from_provisional_ipa(
                onset,
                unresolved_graphemes=tuple(unresolved) or ("UNKNOWN_REMAINDER",),
                provenance=("KHMER-PREVIEW-COENG-ONSET-IPA-V1", "r12a-orthography"),
                uncertainty=("COENG_ONSET_ONLY_PROFILE_UNVERIFIED",),
            )
            previews.append({
                "source": raw_text, "ipa": onset,
                "ukrainian": adapt_phonetic_result(typed) or "???",
                "status": "PROVISIONAL", "position": "onset_cluster",
                "rule_id": "KHMER-PREVIEW-COENG-ONSET-IPA-V1",
                "candidate_id": cluster_entry["entry_id"],
                "unresolved_graphemes": unresolved or ["UNKNOWN_REMAINDER"],
                "warnings": ["COENG_ONSET_ONLY", "VOWEL_CODA_NOT_INFERRED"],
                "evidence": ["r12a-orthography"],
                "source_locator": cluster_entry["source_locator"],
                "typed_ipa": typed.to_dict(),
            })
            continue
        unresolved = [
            ch for ch in raw_text
            if ch != base and ch not in {"\u200c"}
        ]
        typed = from_provisional_ipa(
            onset,
            unresolved_graphemes=tuple(unresolved) or ("UNKNOWN_REMAINDER",),
            provenance=("KHMER-PREVIEW-ONSET-IPA-V1", "r12a-orthography"),
            uncertainty=("CONSONANT_POSITION_OR_RIME_NOT_ESTABLISHED",),
        )
        previews.append({
            "source": raw_text, "ipa": onset,
            "ukrainian": adapt_phonetic_result(typed) or "???",
            "status": "PROVISIONAL", "position": "onset",
            "rule_id": "KHMER-PREVIEW-ONSET-IPA-V1",
            "unresolved_graphemes": unresolved or [base],
            "warnings": ["CONSONANT_POSITION_OR_RIME_NOT_ESTABLISHED"],
            "evidence": ["unicode17-ch16", "r12a-orthography"],
            "typed_ipa": typed.to_dict(),
        })
    if not previews:
        return None
    has_hint = any(item.get("ipa") for item in previews)
    return {
        "status": "PROVISIONAL" if has_hint else "UNKNOWN",
        "ipa_preview": " ".join(item["ipa"] or "?" for item in previews) if has_hint else None,
        "ukrainian_preview": " ".join(item["ukrainian"] for item in previews),
        "syllables": previews,
        "warnings": ["LOW_CONFIDENCE", "TONE_NOT_INFERRED"],
    }


def _analyze_unit(unit: str) -> dict[str, Any]:
    if unit and all(unicodedata.category(character).startswith("N") for character in unit):
        return {
            "source": unit, "ipa": unit, "ukrainian": unit,
            "status": "NON_LINGUISTIC",
            "rule_trace": ["NON_LINGUISTIC_NUMERAL_PASSTHROUGH"],
            "reason": "Numeric literal preserved without phonetic reading; number pronunciation is not established.",
            "evidence": [],
        }

    fixture = _LEXICON.get(unit)
    if fixture is not None:
        raw_ipa = fixture.get("ipa")
        if not raw_ipa:
            structure = analyze_structure(unit)
            preview = _provisional_preview(structure, unit)
            return {
                "source": unit, "ipa": None, "ukrainian": None,
                "status": fixture.get("status", "EVIDENCE_LIMITED"),
                "rule_trace": ["KHMER_LEXICAL_FIXTURE_WITHHELD"]
                    + (["PROVISIONAL_ONSET_IPA_PREVIEW"] if preview else []),
                "reason": fixture.get("note", "The lexical fixture has no established IPA value."),
                "evidence": fixture.get("evidence", []),
                "source_locator": fixture.get("source_locator"),
                "structure": structure.phonological_representation,
                "provisional_ipa": preview["ipa_preview"] if preview else None,
                "provisional_ukrainian": preview["ukrainian_preview"] if preview else None,
                "fallback_status": preview["status"] if preview else "UNKNOWN",
                "fallback_trace": preview["syllables"] if preview else [],
            }
        ipa = raw_ipa.strip().strip("/")
        ukrainian, unsupported = map_ipa_string(ipa)
        lexical_mapping_agrees = ukrainian is not None and ukrainian == fixture.get("ua")
        return {
            "source": unit, "ipa": ipa, "ukrainian": ukrainian,
            "status": fixture.get("status", "PROPOSED") if unsupported is None and lexical_mapping_agrees else "EVIDENCE_LIMITED" if unsupported is None else "NOT_ESTABLISHED",
            "rule_trace": ["KHMER_LEXICAL_FIXTURE", "IPA_TO_UKRAINIAN_LONGEST_MATCH"],
            "reason": fixture.get("note", "") if unsupported is None else f"Unsupported IPA sequence: {unsupported}",
            "evidence": fixture.get("evidence", []),
            "source_locator": fixture.get("source_locator"),
            "lexical_ua_reference": fixture.get("ua"),
            "lexical_mapping_agrees": lexical_mapping_agrees,
        }

    structure = analyze_structure(unit)
    if structure.status == "INVALID_OR_UNSUPPORTED":
        return {
            "source": unit, "ipa": None, "ukrainian": None,
            "status": "INVALID_OR_UNSUPPORTED",
            "rule_trace": ["KHMER_STRUCTURAL_VALIDATION_FAILED"],
            "reason": "Unsupported or malformed source code point/sequence; inspect the structural grapheme trace.",
            "provisional_ipa": None,
            "provisional_ukrainian": "???",
            "fallback_status": "UNKNOWN",
            "fallback_trace": [{
                "source": unit, "ipa": None, "ukrainian": "???", "status": "UNRESOLVED",
                "position": None, "rule_id": None, "unresolved_graphemes": list(unit),
            }],
            "evidence": [],
            "structure": structure.phonological_representation,
        }

    if len(structure.syllables) == 1:
        syllable = structure.syllables[0]
        if (
            syllable.get("status") == "ESTABLISHED_STRUCTURE"
            and syllable.get("base_consonant")
            and not syllable.get("subscripts")
            and not syllable.get("subscript_independent_vowels")
            and not syllable.get("vowel_signs")
            and not syllable.get("independent_vowel")
        ):
            onset = syllable.get("phonology", {}).get("onset_ipa")
            register = syllable.get("register")
            if onset and register in {"first", "second"}:
                vowel = "ɑː" if register == "first" else "ɔː"
                ipa = onset + vowel
                ukrainian, unsupported = map_ipa_string(ipa)
                consonant_evidence = next(
                    (item.get("evidence", []) for item in CONSONANTS if item.get("char") == syllable.get("base_consonant")),
                    [],
                )
                return {
                    "source": unit,
                    "ipa": ipa if unsupported is None else None,
                    "ukrainian": ukrainian,
                    "status": "PROPOSED" if unsupported is None else "NOT_ESTABLISHED",
                    "rule_trace": ["KHMER_REGISTER_SERIES_INHERENT_VOWEL", "IPA_TO_UKRAINIAN_LONGEST_MATCH"],
                    "ipa_kind": "UNRESOLVED",
                    "reason": "Conservative series-based inherent-vowel rule; source evidence is recorded, but the output remains proposed pending profile-matched adjudication.",
                    "evidence": list(consonant_evidence),
                    "structure": structure.phonological_representation,
                }

    preview = _provisional_preview(structure, unit)
    result = {
        "source": unit, "ipa": None, "ukrainian": None, "status": "EVIDENCE_LIMITED" if structure.status == "EVIDENCE_LIMITED" and len(structure.syllables) == 1 and structure.syllables[0].get("status") == "EVIDENCE_LIMITED" else "NOT_ESTABLISHED",
        "provisional_ipa": preview["ipa_preview"] if preview else None,
        "provisional_ukrainian": preview["ukrainian_preview"] if preview else None,
        "fallback_status": preview["status"] if preview else "UNKNOWN",
        "fallback_trace": preview["syllables"] if preview else [],
        "rule_trace": ["KHMER_UNSUPPORTED_PATTERN_WITHHELD"]
            + (["PROVISIONAL_ONSET_IPA_PREVIEW"] if preview else []),
        "reason": "Canonical IPA remains withheld. A separate low-confidence onset-only preview is offered where a registered consonant IPA is available; no vowel, coda or tone is inferred.",
        "structure": structure.phonological_representation,
    }
    # The Google source lexicon is auxiliary. It never overwrites the
    # deterministic engine's canonical abstention.
    google_candidates = load_google_phonemic_lexicon().lookup(unit)
    if google_candidates:
        result["provisional_candidates"] = [
            {
                "candidate_type": "GOOGLE_PHONEMIC_LEXICON",
                "ipa": candidate.parsed.ipa,
                "ipa_kind": candidate.parsed.ipa_kind,
                "ukrainian": (
                    adapt_phonetic_result(candidate.parsed.candidate, allow_uncertain=True)
                    if candidate.parsed.candidate is not None else None
                ),
                "status": "PROVISIONAL",
                "mapping_status": candidate.parsed.mapping_status,
                "profile": candidate.parsed.profile,
                "source_row": candidate.source_row,
                "source_label": candidate.source_label,
                "provenance": list(candidate.parsed.provenance) + [
                    f"GOOGLE_SOURCE_ROW:{candidate.source_row}"
                ],
                "uncertainty": list(candidate.parsed.uncertainty) + [
                    "AUXILIARY_CANDIDATE_DOES_NOT_REPLACE_CANONICAL_ENGINE_OUTPUT"
                ],
            }
            for candidate in google_candidates
        ]
    return result


def _combine_status(units: list[dict[str, Any]]) -> str:
    if not units:
        return "NOT_ESTABLISHED"
    statuses = {unit["status"] for unit in units}
    invalid = sum(unit["status"] == "INVALID_OR_UNSUPPORTED" for unit in units)
    if invalid and invalid == len(units):
        return "INVALID_OR_UNSUPPORTED"
    if invalid or "EVIDENCE_LIMITED" in statuses:
        return "EVIDENCE_LIMITED"
    if "NOT_ESTABLISHED" in statuses:
        return "NOT_ESTABLISHED"
    if "PROVISIONAL" in statuses:
        return "PROVISIONAL"
    if "PROPOSED" in statuses:
        return "PROPOSED"
    return "ESTABLISHED_STRUCTURE"


class RuleBasedKhmerEngine:
    """Deterministic rule/lexicon engine for Phnom Penh careful citation Khmer."""

    profile = _PROFILE
    engine_id = _ENGINE

    def analyze(self, text: str, *, expand_numbers: bool = True) -> dict[str, Any]:
        normalized = normalize_khmer(text)
        if expand_numbers and normalized and any(ch.isdecimal() for ch in normalized) and all(
            ch.isdecimal() or ch in ".,-" for ch in normalized
        ):
            try:
                spoken_form = spellout_cardinal(normalized)
            except (NumericContextRequired, ValueError) as exc:
                return {
                    "input": text, "normalized": normalized, "profile": self.profile,
                    "engine": self.engine_id, "deterministic": True,
                    "ipa": "⟦NUMERIC_CONTEXT_REQUIRED⟧", "ukrainian": "???",
                    "status": "NOT_ESTABLISHED", "confidence_tier": "D",
                    "rule_trace": ["NUMERIC_CONTEXT_REQUIRED"],
                    "reason": str(exc), "evidence": [], "units": [],
                    "provisional_candidates": [],
                    "phonetic_result": PhoneticResult((), False, False).to_dict(),
                    "numeric_expansion": {
                        "status": "CONTEXT_REQUIRED_OR_INVALID", "source": normalized,
                        "reason": str(exc), "ruleset": "CLDR-RBNF-km",
                        "cldr_revision": "dcd3a6bf709b98824148aac44e2417e3fc12ce94",
                    },
                }
            expanded = self.analyze(spoken_form)
            expanded["input"] = text
            expanded["normalized"] = normalized
            expanded["numeric_expansion"] = {
                "status": "EXPANDED", "source": normalized,
                "spoken_form": spoken_form, "ruleset": "CLDR-RBNF-km",
                "cldr_revision": "dcd3a6bf709b98824148aac44e2417e3fc12ce94",
            }
            expanded["rule_trace"] = list(dict.fromkeys(
                ["NUMERIC_SPELLOUT:CLDR-RBNF-km"] + expanded.get("rule_trace", [])
            ))
            return expanded
        if not normalized:
            return {
                "input": text, "normalized": normalized, "profile": self.profile,
                "engine": self.engine_id, "deterministic": True,
                "ipa": None, "ukrainian": None, "status": "NOT_ESTABLISHED",
                "rule_trace": [], "reason": "Empty input.",
                "phonetic_result": PhoneticResult((), False, False).to_dict(),
            }

        expanded_text, numeric_tokens = expand_numeric_tokens(normalized) if expand_numbers else (normalized, [])
        if expand_numbers and expanded_text != normalized:
            expanded = self.analyze(expanded_text)
            expanded["input"] = text
            expanded["normalized"] = normalized
            context_required = any(item["status"] != "EXPANDED" for item in numeric_tokens)
            expanded["numeric_expansion"] = {
                "status": "PARTIAL" if context_required else "EXPANDED",
                "source": normalized, "expanded_text": expanded_text,
                "tokens": numeric_tokens, "ruleset": "CLDR-RBNF-km",
                "cldr_revision": "dcd3a6bf709b98824148aac44e2417e3fc12ce94",
            }
            if context_required:
                expanded["status"] = "EVIDENCE_LIMITED"
                expanded["note"] = (expanded.get("note", "") + " Числові фрагменти з неоднозначним контекстом не вгадувалися.")
            return expanded

        tokens = _tokenize_input(normalized)
        rendered: list[dict[str, Any]] = []
        for token in tokens:
            if len(token) == 1 and _is_separator(token):
                rendered.append({
                    "source": token, "ipa": token, "ukrainian": token,
                    "status": "PUNCTUATION", "rule_trace": [], "reason": "", "evidence": [],
                })
            else:
                rendered.append(_analyze_unit(token))

        for unit in rendered:
            unit["confidence_tier"] = _confidence_tier(unit)
        linguistic = [unit for unit in rendered if unit["status"] not in {"PUNCTUATION", "NON_LINGUISTIC"}]
        resolved = [unit for unit in linguistic if unit["status"] == "PROPOSED"]
        complete = bool(linguistic) and all(
            unit["status"] == "PROPOSED"
            and unit.get("ipa") is not None
            and unit.get("ukrainian") is not None
            for unit in linguistic
        )
        has_provisional_preview = any(
            unit.get("provisional_ipa") or unit.get("provisional_ukrainian")
            or unit.get("provisional_candidates")
            for unit in linguistic
        )
        partial = not complete and (bool(resolved) or has_provisional_preview)

        typed_units = []
        for unit in rendered:
            status = unit["status"]
            source_ipa = unit.get("ipa")
            source_ua = unit.get("ukrainian")
            ipa_value = source_ipa if source_ipa is not None else f"⟦{status}⟧"
            structure = unit.get("structure", {})
            structural_sources = ["unicode17-ch16"] if structure else []
            phonology_sources = list(unit.get("evidence", []))
            unresolved_graphemes = []
            for syllable in structure.get("syllables", []):
                unresolved_graphemes.extend(
                    grapheme["text"] for grapheme in syllable.get("graphemes", [])
                    if grapheme["text"] != syllable.get("base_consonant")
                )
            uncertainty = ()
            if status not in {"PROPOSED", "PUNCTUATION", "NON_LINGUISTIC"} or source_ipa is None or source_ua is None:
                uncertainty = (PhoneticUncertainty(
                    status=status,
                    note=unit.get("reason", ""),
                    unresolved_graphemes=tuple(unresolved_graphemes),
                ),)
            if unit.get("uncertainty"):
                uncertainty = tuple(uncertainty) + tuple(
                    PhoneticUncertainty(
                        status=status,
                        note=str(detail),
                        unresolved_graphemes=tuple(unresolved_graphemes),
                    )
                    for detail in unit.get("uncertainty", ())
                )

            typed_ipa = None
            if status not in {"PUNCTUATION", "NON_LINGUISTIC"}:
                if source_ipa is not None:
                    kind = unit.get("ipa_kind", "PHONEMIC")
                    if kind not in {"PHONEMIC", "PHONETIC_BROAD", "PHONETIC_NARROW"}:
                        kind = "PHONEMIC"
                    uncertainty_notes = tuple(unit.get("uncertainty", ())) + ((unit.get("reason", ""),) if unit.get("reason") else ())
                    if status == "PROVISIONAL":
                        typed_ipa = from_provisional_full_ipa(
                            source_ipa,
                            kind=kind,
                            profile=self.profile,
                            provenance=tuple(phonology_sources),
                            uncertainty=uncertainty_notes,
                        )
                    else:
                        typed_ipa = from_ipa(
                            source_ipa,
                            status="UNCERTAIN",
                            kind=kind,
                            profile=self.profile,
                            provenance=tuple(phonology_sources),
                            uncertainty=uncertainty_notes,
                        )
                elif unit.get("provisional_ipa"):
                    fallback_trace = unit.get("fallback_trace", [])
                    fallback_unresolved = tuple(
                        grapheme
                        for item in fallback_trace
                        for grapheme in item.get("unresolved_graphemes", [])
                    )
                    typed_ipa = from_provisional_ipa(
                        unit["provisional_ipa"],
                        unresolved_graphemes=fallback_unresolved or ("UNKNOWN_REMAINDER",),
                        provenance=tuple(phonology_sources) or ("KHMER-PREVIEW-ONSET-IPA-V1",),
                        uncertainty=(unit.get("reason", ""),) if unit.get("reason") else (),
                        kind=unit.get("ipa_kind", "PHONETIC_BROAD"),
                        profile=self.profile,
                    )
                else:
                    typed_ipa = from_unknown_source_unit(
                        unit["source"],
                        provenance=tuple(phonology_sources) or ("KHMER-ENGINE-UNRESOLVED",),
                        uncertainty=(unit.get("reason", ""),) if unit.get("reason") else (),
                        profile=self.profile,
                    )
            typed_ua = (
                adapt_phonetic_result(typed_ipa, allow_uncertain=True)
                if typed_ipa is not None else source_ua
            )
            ua_value = typed_ua or source_ua or (
                "⟦НЕПІДТРИМУЄТЬСЯ⟧" if status == "INVALID_OR_UNSUPPORTED" else "???"
            )
            target_sources = (
                ["data/ukrainian/practical-policy.json"]
                if typed_ipa is not None and typed_ua not in {None, "???"}
                else []
            )
            typed_ipa_dict = typed_ipa.to_dict() if typed_ipa is not None else None
            typed_units.append(PhoneticUnitResult(
                source=unit["source"],
                status=status,
                ipa=ipa_value,
                ukrainian=ua_value,
                profile=self.profile,
                # Preserve explicit per-unit kind decisions; default to the
                # typed adapter's kind only for source-registered lexical IPA.
                ipa_kind=(
                    "NOT_APPLICABLE" if status in {"PUNCTUATION", "NON_LINGUISTIC"}
                    else unit.get("ipa_kind", typed_ipa.ipa_kind if typed_ipa is not None else "UNRESOLVED")
                ),
                ukrainian_kind=(
                    "NOT_APPLICABLE" if status in {"PUNCTUATION", "NON_LINGUISTIC"}
                    else "IPA_DERIVED_PROVISIONAL" if typed_ipa is not None and typed_ipa.status == "PROVISIONAL"
                    else "IPA_DERIVED" if typed_ipa is not None and typed_ipa.status in {"SUPPORTED", "UNCERTAIN"} and typed_ua is not None
                    else "UNRESOLVED"
                ),
                rule_trace=tuple(unit.get("rule_trace", [])),
                provenance={
                    "structure": tuple(structural_sources),
                    "phonology": tuple(phonology_sources),
                    "target_policy": tuple(target_sources),
                },
                uncertainty=uncertainty,
                typed_ipa=typed_ipa_dict,
            ))

        phonetic_result = PhoneticResult(
            units=tuple(typed_units),
            complete=complete,
            partial=partial,
        ).to_dict()

        if len(linguistic) == 1 and len(rendered) == 1:
            ipa = linguistic[0].get("ipa")
            ukrainian = linguistic[0].get("ukrainian")
        else:
            ipa = "".join(
                unit["ipa"] if unit.get("ipa") is not None else f"⟦{unit['status']}⟧"
                for unit in rendered
            )
            ukrainian = "".join(
                unit["ukrainian"] if unit.get("ukrainian") is not None else ("⟦НЕПІДТРИМУЄТЬСЯ⟧" if unit["status"] == "INVALID_OR_UNSUPPORTED" else _UNKNOWN_UKRAINIAN)
                for unit in rendered
            )

        structure = analyze_structure(normalized)
        rule_trace = list(dict.fromkeys(
            rule for unit in linguistic for rule in unit.get("rule_trace", [])
        ))
        evidence = list(dict.fromkeys(
            source for unit in linguistic for source in unit.get("evidence", [])
        ))
        reasons = list(dict.fromkeys(
            unit["reason"] for unit in linguistic if unit.get("reason")
        ))
        result: dict[str, Any] = {
            "input": text, "normalized": normalized, "profile": self.profile,
            "engine": self.engine_id, "deterministic": True,
            "ipa": ipa, "ukrainian": ukrainian,
            "status": _combine_status(linguistic),
            "confidence_tier": _aggregate_confidence_tier(linguistic),
            "confidence_tier_explanation": "A = independently adjudicated profile-matched gold; B = source-traceable provisional IPA with successful Ukrainian IPA adaptation; C = experimental/partial evidence; D = unsupported or unavailable. Tiers are categorical evidence labels, not probabilities or accuracy scores.",
            "rule_trace": rule_trace,
            "reason": " ".join(reasons),
            "evidence": evidence,
            "units": rendered,
            "provisional_candidates": [
                {"source": unit["source"], **candidate}
                for unit in rendered
                for candidate in unit.get("provisional_candidates", [])
            ],
            "word_segmentation": describe_word_segmentation(tokens, set(_LEXICON), normalized),
            "phonetic_result": phonetic_result,
            "structure": structure.phonological_representation,
            "complete": complete,
            "partial": partial,
        }
        if len(linguistic) == 1:
            for key in ("provisional_ipa", "provisional_ukrainian", "fallback_status", "fallback_trace",
                        "lexical_ua_reference", "lexical_mapping_agrees"):
                if key in linguistic[0]:
                    result[key] = linguistic[0][key]
        if numeric_tokens:
            result["numeric_expansion"] = {
                "status": "CONTEXT_REQUIRED", "source": normalized,
                "tokens": numeric_tokens, "ruleset": "CLDR-RBNF-km",
                "cldr_revision": "dcd3a6bf709b98824148aac44e2417e3fc12ce94",
            }
            result["note"] = result.get("note", "") + " Числові фрагменти з неоднозначним контекстом не вгадувалися."
            if result["status"] == "PROPOSED":
                result["status"] = "EVIDENCE_LIMITED"
        return result


# Backward-compatible name: this is no longer an ensemble or a model hybrid.
HybridKhmerEngine = RuleBasedKhmerEngine


def create_hybrid_engine() -> RuleBasedKhmerEngine:
    """Compatibility factory returning the deterministic rule engine only."""
    return RuleBasedKhmerEngine()
