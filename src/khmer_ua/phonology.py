from .data import CONSONANTS, SHIFTER_ELIGIBILITY
from .model import KhmerSyllable

COENG = "្"
MUUSIKATOAN = "៉"
TRIISAP = "៊"
ZWNJ = "\u200C"
COENG_BASE_REGISTER_EXCEPTIONS = {"ង", "ញ", "ន", "ម", "យ", "រ", "ល", "វ"}


def resolve_effective_register(
    base: dict, chars: list[str], subscripts: list[str] | tuple[str, ...] = ()
) -> tuple[str | None, str | None]:
    """Resolve register shifters and the source-described single-COENG context.

    A single subscript normally supplies the vowel register, except for the
    eight source-listed second-series subscripts whose cluster vowel follows
    the first consonant. Multiple subscripts remain unresolved. This returns
    a series label only; it does not predict surface vowel IPA.
    """
    register = base.get("register")
    structural = [ch for ch in chars if ch != ZWNJ]
    positions = [i for i, ch in enumerate(structural) if ch in {MUUSIKATOAN, TRIISAP}]
    if not positions:
        if len(subscripts) == 1:
            subscript = next((item for item in CONSONANTS if item["char"] == subscripts[0]), None)
            if not subscript or not subscript.get("register"):
                return register, "COENG_SUBSCRIPT_REGISTER_UNRESOLVED"
            if subscripts[0] in COENG_BASE_REGISTER_EXCEPTIONS:
                return register, "COENG_SUBSCRIPT_BASE_REGISTER_EXCEPTION"
            return subscript["register"], "COENG_SUBSCRIPT_REGISTER"
        if len(subscripts) > 1:
            return register, "MULTIPLE_COENG_REGISTER_UNRESOLVED"
        return register, None
    if len(positions) > 1:
        return register, "MULTIPLE_REGISTER_SHIFTERS"
    if positions[0] != 1:
        return register, "MISPLACED_REGISTER_SHIFTER"
    shifter = structural[positions[0]]
    if base["char"] not in SHIFTER_ELIGIBILITY.get(shifter, set()):
        return register, "NON_STANDARD_SHIFTER_USE"
    if base["char"] == "ប" and shifter == MUUSIKATOAN:
        return "first", "BA_TO_PA_EXCEPTION"
    if shifter == MUUSIKATOAN and register == "second":
        return "first", "MUUSIKATOAN"
    if shifter == TRIISAP and register == "first":
        return "second", "TRIISAP"
    return register, "NON_STANDARD_SHIFTER_USE"


def resolve_register(syllable: KhmerSyllable) -> str | None:
    """Resolve effective register from the full orthographic syllable.

    Unlike a base-letter lookup, this honours valid register shifters. The
    parser and this helper share the same resolver to prevent divergent rules.
    """
    if syllable.base_consonant is None:
        return None
    item = next((x for x in CONSONANTS if x["char"] == syllable.base_consonant), None)
    if not item:
        return None
    register, rule = resolve_effective_register(item, list(syllable.normalized_text), syllable.subscripts)
    if rule in {"MULTIPLE_REGISTER_SHIFTERS", "MISPLACED_REGISTER_SHIFTER", "NON_STANDARD_SHIFTER_USE"}:
        return item.get("register")
    return register


def resolve_inherent_vowel(syllable: KhmerSyllable) -> str | None:
    # This function deliberately returns a series label, not a fabricated IPA vowel.
    # Exact vowel quality depends on the complete orthographic environment and
    # contemporary phonetic analysis.
    if syllable.vowel_signs or syllable.independent_vowel:
        return None
    return syllable.inherent_vowel
