"""Confidence-gated, non-authoritative second-pass IPA verification."""
from __future__ import annotations

from typing import Any, Callable
import unicodedata

_UNCERTAIN = {
    "PARTIAL", "SEGMENTAL_ONLY", "ANALYSIS_DEPENDENT", "NOT_ESTABLISHED", "PROPOSED", "UNVERIFIED", "NOT_INDEPENDENTLY_ADJUDICATED",
    "UNSUPPORTED", "UNCERTAIN", "PROVISIONAL", "INCOMPLETE",
}
_ESTABLISHED = {"ESTABLISHED", "WELL_SUPPORTED", "SUPPORTED"}


def needs_crosscheck(result: dict[str, Any]) -> bool:
    """Return true only on explicit uncertainty or missing/placeholder IPA."""
    tier = str(result.get("confidence_tier", "")).upper()
    if tier in {"C", "D"}:
        return True
    for key in ("ipa_status", "phonology_status", "prosody_status",
                "profile_status", "ukrainian_status"):
        value = result.get(key)
        if value is None:
            continue
        normalized = str(value).upper()
        if any(trigger in normalized for trigger in _UNCERTAIN):
            return True
        if key in {"ipa_status", "phonology_status", "prosody_status"} and normalized not in _ESTABLISHED:
            return True
    ipa = result.get("canonical_ipa") or result.get("ipa")
    if not isinstance(ipa, str) or not ipa.strip():
        return True
    if any(marker in ipa for marker in ("⟦", "???", "?")):
        return True
    return False


class CrossCheckEngine:
    """Run a primary engine first; invoke one language-matched verifier only if needed.

    Verifier output is diagnostic evidence only. It never replaces primary IPA or
    Ukrainian output and must carry a non-empty provenance mapping.
    """

    def __init__(
        self,
        primary_engine: Any,
        verifier: Callable[[str], dict[str, Any]],
        *,
        language: str,
        verifier_language: str,
        verifier_id: str = "mekongphon",
    ) -> None:
        if language not in {"km", "my"} or verifier_language != language:
            raise ValueError("verifier language must exactly match the primary language (km or my)")
        self.primary_engine = primary_engine
        self.verifier = verifier
        self.language = language
        self.verifier_id = verifier_id

    def analyze(self, text: str) -> dict[str, Any]:
        result = dict(self.primary_engine.analyze(text))
        if not needs_crosscheck(result):
            result["crosscheck"] = {
                "status": "SKIPPED_CONFIDENT",
                "language": self.language,
                "verifier": self.verifier_id,
                "reason": "primary result has no explicit uncertainty trigger",
                "canonical_unchanged": True,
            }
            return result
        try:
            raw = self.verifier(result.get("normalized", text))
            if not isinstance(raw, dict):
                raise ValueError("verifier must return typed candidate metadata")
            ipa = raw.get("ipa")
            provenance = raw.get("provenance")
            if not isinstance(ipa, str) or not ipa.strip() or not isinstance(provenance, dict) or not provenance:
                raise ValueError("verifier candidate requires non-empty IPA and provenance")
            kind = raw.get("kind", "PHONETIC_BROAD")
            provider_status = str(raw.get("status", "PARTIAL")).upper()
            if provider_status == "CANDIDATE":
                provider_status = "PARTIAL"
            if kind not in {"PHONEMIC", "PHONETIC_BROAD", "PHONETIC_NARROW"}:
                raise ValueError("verifier kind must identify a supported IPA candidate type")
            if provider_status not in {"COMPLETE", "PARTIAL"}:
                raise ValueError("verifier status must be COMPLETE or PARTIAL")
            uncertainty = raw.get("uncertainty")
            if uncertainty is None:
                uncertainty = ["not independently adjudicated"]
            if not isinstance(uncertainty, (list, tuple)) or not all(
                isinstance(item, str) and item.strip() for item in uncertainty
            ):
                raise ValueError("verifier uncertainty must be a list of non-empty strings")
            candidate = {
                "kind": kind,
                "notation": "IPA",
                "ipa_raw": ipa,
                "status": "PROVISIONAL",
                "provider": self.verifier_id,
                "profile": raw.get("profile", "UNVERIFIED"),
                "provider_status": provider_status,
                "profile_match": raw.get("profile_match", "UNVERIFIED"),
                "uncertainty": list(uncertainty),
                "provenance": provenance,
                "promotion": "WITHHELD_PENDING_INDEPENDENT_PROFILE_MATCHED_ADJUDICATION",
            }
            primary_ipa = result.get("canonical_ipa") or result.get("ipa")
            primary_status = str(result.get("ipa_status") or result.get("status") or "").upper()
            comparable = (
                isinstance(primary_ipa, str) and bool(primary_ipa.strip())
                and not any(marker in primary_ipa for marker in ("⟦", "???", "?"))
                and (primary_status in _ESTABLISHED or str(result.get("confidence_tier", "")).upper() in {"A", "B"})
            )
            if comparable:
                left = unicodedata.normalize("NFC", primary_ipa).strip().strip("/[]").strip()
                right = unicodedata.normalize("NFC", ipa).strip().strip("/[]").strip()
                relation = "EXACT_AGREEMENT" if left == right else "DIVERGENCE"
            else:
                relation = "NOT_COMPARABLE"
            result["crosscheck"] = {
                "status": "CANDIDATE_AVAILABLE",
                "language": self.language,
                "verifier": self.verifier_id,
                "candidate": candidate,
                "comparison": {
                    "relation": relation,
                    "scope": "exact normalized IPA string only; no profile equivalence or accuracy inference",
                },
                "canonical_unchanged": True,
            }
        except Exception as exc:
            result["crosscheck"] = {
                "status": "VERIFIER_FAILED",
                "language": self.language,
                "verifier": self.verifier_id,
                "reason": str(exc) or type(exc).__name__,
                "canonical_unchanged": True,
            }
        return result
