"""CLDR-backed Khmer numeric spellout before grapheme-to-phoneme analysis.

Rule source: Unicode CLDR common/rbnf/km.xml, pinned revision
dcd3a6bf709b98824148aac44e2417e3fc12ce94. This module expands only
unambiguous cardinal numeric tokens; it does not assign IPA itself.
"""
from __future__ import annotations

import unicodedata

ZWSP = "\u200b"
ONES = {
    0: "សូន្យ", 1: "មួយ", 2: "ពីរ", 3: "បី", 4: "បួន",
    5: "ប្រាំ", 6: "ប្រាំមួយ", 7: "ប្រាំពីរ", 8: "ប្រាំបី", 9: "ប្រាំបួន",
}
TENS = {
    20: "ម្ភៃ", 30: "សាមសិប", 40: "សែសិប", 50: "ហាសិប",
    60: "ហុកសិប", 70: "ចិតសិប", 80: "ប៉ែតសិប", 90: "កៅសិប",
}
SCALES = (
    (10_000_000_000, "ពាន់\u200bកោដិ"),
    (1_000_000, "លាន"),
    (100_000, "សែន"),
    (10_000, "ម៉ឺន"),
    (1_000, "ពាន់"),
    (100, "រយ"),
)


class NumericContextRequired(ValueError):
    """Raised when a digit sequence is not safely interpretable as a cardinal."""


def _cardinal(value: int) -> str:
    if value < 10:
        return ONES[value]
    if value == 10:
        return "ដប់"
    if value < 20:
        return "ដប់" + ZWSP + _cardinal(value - 10)
    if value < 100:
        tens = (value // 10) * 10
        return TENS[tens] + (ZWSP + _cardinal(value % 10) if value % 10 else "")
    for scale, word in SCALES:
        if value >= scale:
            quotient, remainder = divmod(value, scale)
            return _cardinal(quotient) + ZWSP + word + (
                ZWSP + _cardinal(remainder) if remainder else ""
            )
    raise ValueError("number is outside the supported CLDR Khmer spellout range")


def _ascii_digits(token: str) -> str:
    out = []
    families = set()
    for char in token:
        if char.isdecimal():
            codepoint = ord(char)
            if codepoint < 0x80:
                families.add("ascii")
            elif 0x17E0 <= codepoint <= 0x17E9:
                families.add("khmer")
            else:
                raise NumericContextRequired("only ASCII and Khmer decimal digits are supported by this locale ruleset")
            out.append(str(unicodedata.decimal(char)))
        elif char.isdigit():
            raise NumericContextRequired("non-decimal numeric glyph requires an explicit reading mode")
        else:
            out.append(char)
    if len(families) > 1:
        raise NumericContextRequired("mixed digit scripts require an explicit reading mode")
    return "".join(out)

def _parse(token: str) -> tuple[int, str | None]:
    normalized = _ascii_digits(token.strip())
    if not normalized or not any(ch.isdigit() for ch in normalized):
        raise ValueError("expected a numeric token")
    if any(ch in normalized for ch in "/:-+%"):
        raise NumericContextRequired("date, time, range, identifier or signed-context notation requires an explicit reading mode")
    if normalized.count(".") > 1:
        raise NumericContextRequired("multiple decimal separators require an explicit reading mode")
    integer, dot, fraction = normalized.partition(".")
    if "," in integer:
        groups = integer.split(",")
        if not groups[0].isdigit() or not 1 <= len(groups[0]) <= 3 or any(len(g) != 3 or not g.isdigit() for g in groups[1:]):
            raise ValueError("invalid thousands grouping")
        integer = "".join(groups)
    if not integer.isdigit() or (dot and (not fraction or not fraction.isdigit())):
        raise NumericContextRequired("numeric token requires an explicit reading mode")
    value = int(integer)
    if value >= 1_000_000_000_000:
        raise NumericContextRequired("value exceeds the pinned Khmer CLDR spellout range")
    return value, fraction if dot else None


def spellout_cardinal(token: str) -> str:
    """Spell an unambiguous Khmer cardinal integer/decimal using CLDR forms."""
    value_token = token.strip()
    negative = value_token.startswith("-")
    body = value_token[1:] if negative else value_token
    value, fraction = _parse(body)
    result = _cardinal(value)
    if fraction is not None:
        result += ZWSP + "ចុច" + ZWSP + ZWSP.join(ONES[int(d)] for d in fraction)
    return ("ដក" + ZWSP if negative else "") + result


def expand_numeric_tokens(text: str) -> tuple[str, list[dict]]:
    """Expand standalone cardinal tokens in mixed text; report context-bound forms."""
    import re

    source = str(text)
    protected_patterns = (
        (re.compile(r"(?<!\w)[+-]?\d+(?:\s*(?:[/:-]|[–—])\s*\d+)+(?!\w)"), "date_time_range_phone_or_range"),
        (re.compile(r"(?<![\w-])\d+-[^\W\d_][\w-]*"), "hyphenated_identifier"),
        (re.compile(r"(?i)(?<!\w)(?:https?://|www\.)\S+"), "url"),
        (re.compile(r"(?<!\w)[\w.+-]+@[\w.-]+(?:\.[A-Za-z]{2,})?(?!\w)"), "email_or_handle"),
        (re.compile(r"(?<!\w)@[A-Za-z0-9_]+"), "social_handle"),
        (re.compile(r"(?<!\w)#\d+(?!\w)"), "hashtag_or_identifier"),
        (re.compile(r"(?i)(?<!\w)(?:USD|EUR|GBP|LAK|MMK|KHR|THB|JPY|CNY|VND)\s*\d+(?:,\d{3})*(?:\.\d+)?(?!\w)"), "currency_code"),
        (re.compile(r"(?i)(?<!\w)\d+(?:\.\d+)?(?:st|nd|rd|th)(?!\w)"), "ordinal"),
        (re.compile(r"(?i)(?<!\w)\d+(?:\.\d+)?(?:kg|km|cm|mm|mg|ml|lb|oz|°c|°f)(?!\w)"), "measurement_unit"),
        (re.compile(r"(?<!\w)\d+\s*[+*/=]\s*\d+(?!\w)"), "mathematical_expression"),
        (re.compile(r"(?<!\w)\d+(?:\.\d+){2,}(?!\w)"), "version"),
        (re.compile(r"(?<!\w)(?:[$€£¥]\s*\d+(?:,\d{3})*(?:\.\d+)?|\d+(?:,\d{3})*(?:\.\d+)?\s*[%‰])(?!\w)"), "currency_or_percentage"),
    )
    protected = []
    records = []
    comma_runs = re.compile(r"(?<![\w-])\d+(?:,\d+)+(?!\w)")
    valid_grouping = re.compile(r"\d{1,3}(?:,\d{3})+")
    for match in comma_runs.finditer(source):
        if not valid_grouping.fullmatch(match.group().split(".", 1)[0]):
            protected.append((match.start(), match.end()))
            records.append({
                "source": match.group(), "start": match.start(), "end": match.end(),
                "status": "INVALID", "reason": "invalid thousands grouping",
            })
    for pattern, reason in protected_patterns:
        for match in pattern.finditer(source):
            if any(match.start() < end and match.end() > start for start, end in protected):
                continue
            protected.append((match.start(), match.end()))
            records.append({
                "source": match.group(), "start": match.start(), "end": match.end(),
                "status": "CONTEXT_REQUIRED", "reason": reason,
            })

    pattern = re.compile(r"(?<![\w-])[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?!\w)")
    replacements = []
    for match in pattern.finditer(source):
        if any(match.start() < end and match.end() > start for start, end in protected):
            continue
        token = match.group()
        try:
            spoken = spellout_cardinal(token)
        except NumericContextRequired as exc:
            records.append({
                "source": token, "start": match.start(), "end": match.end(),
                "status": "CONTEXT_REQUIRED", "reason": str(exc),
            })
        except ValueError as exc:
            records.append({
                "source": token, "start": match.start(), "end": match.end(),
                "status": "INVALID", "reason": str(exc),
            })
        else:
            replacements.append((match.start(), match.end(), spoken))
            records.append({
                "source": token, "start": match.start(), "end": match.end(),
                "status": "EXPANDED", "spoken_form": spoken,
            })

    if not replacements:
        return source, sorted(records, key=lambda item: item["start"])
    pieces = []
    cursor = 0
    for start, end, spoken in replacements:
        pieces.extend((source[cursor:start], spoken))
        cursor = end
    pieces.append(source[cursor:])
    return "".join(pieces), sorted(records, key=lambda item: item["start"])
