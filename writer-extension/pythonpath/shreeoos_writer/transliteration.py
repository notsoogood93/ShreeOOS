"""Devanagari ↔ Latin transliteration (IAST, ITRANS-style, Harvard-Kyoto).

Implemented with a small, data-driven state machine so it works for Sanskrit
and Marathi (including ळ, ऱ, ॲ, ऑ) without third-party packages. IAST is the
reference scheme; ITRANS and HK are derived from it.

The converter is deliberately conservative: unknown characters pass through,
and ZWJ/ZWNJ are preserved so Devanagari conjuncts keep their shape.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field

from .errors import ConversionError

HAL = "\u094d"
NUK = "\u093c"
ZWJ = "\u200d"
ZWNJ = "\u200c"
DEV_DIGITS = "०१२३४५६७८९"


@dataclass(frozen=True)
class Scheme:
    name: str
    vowels: dict[str, str]
    matras: dict[str, str]
    consonants: dict[str, str]
    signs: dict[str, str]
    om: str
    digits: dict[str, str]
    virama_token: str = ""
    aliases: dict[str, str] = field(default_factory=dict)
    danda: str = "."


_IAST = Scheme(
    name="iast",
    vowels={
        "अ": "a",
        "आ": "ā",
        "इ": "i",
        "ई": "ī",
        "उ": "u",
        "ऊ": "ū",
        "ऋ": "ṛ",
        "ॠ": "ṝ",
        "ऌ": "ḷ",
        "ॡ": "ḹ",
        "ए": "e",
        "ऐ": "ai",
        "ओ": "o",
        "औ": "au",
        "ऍ": "ê",
        "ऑ": "ô",
        "ऎ": "e",
        "ऒ": "o",
        "ॲ": "æ",
        "ऄ": "a",
    },
    matras={
        "ा": "ā",
        "ि": "i",
        "ी": "ī",
        "ु": "u",
        "ू": "ū",
        "ृ": "ṛ",
        "ॄ": "ṝ",
        "ॢ": "ḷ",
        "ॣ": "ḹ",
        "े": "e",
        "ै": "ai",
        "ो": "o",
        "ौ": "au",
        "ॅ": "ê",
        "ॉ": "ô",
        "ॆ": "e",
        "ॊ": "o",
    },
    consonants={
        "क": "k",
        "ख": "kh",
        "ग": "g",
        "घ": "gh",
        "ङ": "ṅ",
        "च": "c",
        "छ": "ch",
        "ज": "j",
        "झ": "jh",
        "ञ": "ñ",
        "ट": "ṭ",
        "ठ": "ṭh",
        "ड": "ḍ",
        "ढ": "ḍh",
        "ण": "ṇ",
        "त": "t",
        "थ": "th",
        "द": "d",
        "ध": "dh",
        "न": "n",
        "प": "p",
        "फ": "ph",
        "ब": "b",
        "भ": "bh",
        "म": "m",
        "य": "y",
        "र": "r",
        "ल": "l",
        "ळ": "ḷ",
        "व": "v",
        "श": "ś",
        "ष": "ṣ",
        "स": "s",
        "ह": "h",
        "क़": "q",
        "ख़": "ḵẖ",
        "ग़": "ġ",
        "ज़": "z",
        "ड़": "ṛ",
        "ढ़": "ṛh",
        "फ़": "f",
        "य़": "ẏ",
        "ऱ": "ṟ",
        "ऴ": "ḻ",
    },
    signs={
        "ं": "ṃ",
        "ँ": "m̐",
        "ः": "ḥ",
        "ऽ": "'",
        "।": ".",
        "॥": "..",
        "ॐ": "oṃ",
    },
    om="oṃ",
    digits={ch: str(i) for i, ch in enumerate(DEV_DIGITS)},
    virama_token="",
    danda="|",
)

_ITRANS = Scheme(
    name="itrans",
    vowels={
        "अ": "a",
        "आ": "A",
        "इ": "i",
        "ई": "I",
        "उ": "u",
        "ऊ": "U",
        "ऋ": "RRi",
        "ॠ": "RRI",
        "ऌ": "LLi",
        "ॡ": "LLI",
        "ए": "e",
        "ऐ": "ai",
        "ओ": "o",
        "औ": "au",
        "ऍ": "E",
        "ऑ": "O",
        "ऎ": "e",
        "ऒ": "o",
        "ॲ": "ê",
    },
    matras={
        "ा": "A",
        "ि": "i",
        "ी": "I",
        "ु": "u",
        "ू": "U",
        "ृ": "RRi",
        "ॄ": "RRI",
        "ॢ": "LLi",
        "ॣ": "LLI",
        "े": "e",
        "ै": "ai",
        "ो": "o",
        "ौ": "au",
        "ॅ": "E",
        "ॉ": "O",
        "ॆ": "e",
        "ॊ": "o",
    },
    consonants={
        "क": "k",
        "ख": "kh",
        "ग": "g",
        "घ": "gh",
        "ङ": "~N",
        "च": "ch",
        "छ": "Ch",
        "ज": "j",
        "झ": "jh",
        "ञ": "~n",
        "ट": "T",
        "ठ": "Th",
        "ड": "D",
        "ढ": "Dh",
        "ण": "N",
        "त": "t",
        "थ": "th",
        "द": "d",
        "ध": "dh",
        "न": "n",
        "प": "p",
        "फ": "ph",
        "ब": "b",
        "भ": "bh",
        "म": "m",
        "य": "y",
        "र": "r",
        "ल": "l",
        "ळ": "L",
        "व": "v",
        "श": "sh",
        "ष": "Sh",
        "स": "s",
        "ह": "h",
        "क़": "q",
        "ख़": "K",
        "ग़": "G",
        "ज़": "z",
        "ड़": "R",
        "ढ़": "Rh",
        "फ़": "f",
        "य़": "Y",
        "ऱ": "R",
        "ऴ": "L",
    },
    signs={"ं": "M", "ँ": "~M", "ः": "H", "ऽ": ".a", "।": "|", "॥": "||", "ॐ": "OM"},
    om="OM",
    digits={ch: str(i) for i, ch in enumerate(DEV_DIGITS)},
    aliases={
        "aa": "A",
        "ii": "I",
        "ee": "I",
        "uu": "U",
        "oo": "U",
        "R^i": "RRi",
        "R^I": "RRI",
        "L^i": "LLi",
        "L^I": "LLI",
        "M": "M",
        "N^": "~N",
        "JN": "~n",
        "GY": "~n",
        "w": "v",
        "x": "kSh",
        "kSh": "kSh",
        "ê": "ê",
        "æ": "ê",
    },
    danda="|",
)

_HK = Scheme(
    name="hk",
    vowels={
        "अ": "a",
        "आ": "A",
        "इ": "i",
        "ई": "I",
        "उ": "u",
        "ऊ": "U",
        "ऋ": "R",
        "ॠ": "RR",
        "ऌ": "lR",
        "ॡ": "lRR",
        "ए": "e",
        "ऐ": "ai",
        "ओ": "o",
        "औ": "au",
        "ऍ": "e",
        "ऑ": "o",
        "ऎ": "e",
        "ऒ": "o",
        "ॲ": "ê",
    },
    matras={
        "ा": "A",
        "ि": "i",
        "ी": "I",
        "ु": "u",
        "ू": "U",
        "ृ": "R",
        "ॄ": "RR",
        "ॢ": "lR",
        "ॣ": "lRR",
        "े": "e",
        "ै": "ai",
        "ो": "o",
        "ौ": "au",
        "ॅ": "e",
        "ॉ": "o",
        "ॆ": "e",
        "ॊ": "o",
    },
    consonants={
        "क": "k",
        "ख": "kh",
        "ग": "g",
        "घ": "gh",
        "ङ": "G",
        "च": "c",
        "छ": "ch",
        "ज": "j",
        "झ": "jh",
        "ञ": "J",
        "ट": "T",
        "ठ": "Th",
        "ड": "D",
        "ढ": "Dh",
        "ण": "N",
        "त": "t",
        "थ": "th",
        "द": "d",
        "ध": "dh",
        "न": "n",
        "प": "p",
        "फ": "ph",
        "ब": "b",
        "भ": "bh",
        "म": "m",
        "य": "y",
        "र": "r",
        "ल": "l",
        "ळ": "L",
        "व": "v",
        "श": "z",
        "ष": "S",
        "स": "s",
        "ह": "h",
        "क़": "k",
        "ख़": "kh",
        "ग़": "g",
        "ज़": "j",
        "ड़": "D",
        "ढ़": "Dh",
        "फ़": "ph",
        "य़": "y",
        "ऱ": "r",
        "ऴ": "L",
    },
    signs={"ं": "M", "ँ": "~", "ः": "H", "ऽ": "'", "।": "|", "॥": "||", "ॐ": "OM"},
    om="OM",
    digits={ch: str(i) for i, ch in enumerate(DEV_DIGITS)},
    danda="|",
)

SCHEMES = {"iast": _IAST, "itrans": _ITRANS, "hk": _HK}
SCHEME_ALIASES = {
    "iast": "iast",
    "iso": "iast",
    "iso15919": "iast",
    "roman": "iast",
    "itrans": "itrans",
    "itranslike": "itrans",
    "hk": "hk",
    "harvardkyoto": "hk",
    "harvard-kolkata": "hk",
}


def get_scheme(name: str) -> Scheme:
    key = (name or "").lower().replace(" ", "").replace("_", "")
    key = SCHEME_ALIASES.get(key, key)
    if key not in SCHEMES:
        raise ConversionError(f"Unknown transliteration scheme '{name}'. Use IAST, ITRANS, or HK.")
    return SCHEMES[key]


@dataclass
class _Reverse:
    consonants: dict[str, str]
    vowels: dict[str, tuple[str, str]]  # token -> (independent, matra)
    signs: dict[str, str]
    digits: dict[str, str]
    virama: list[str]
    max_len: int
    ambiguous: dict[str, tuple[str, str, str]] = field(default_factory=dict)


def _reverse(scheme: Scheme) -> _Reverse:
    # Invert the Devanagari → Latin tables into Latin → Devanagari tables.
    cons: dict[str, str] = {}
    for dev, token in scheme.consonants.items():
        cons.setdefault(token, dev)
    vowels: dict[str, tuple[str, str]] = {}
    for dev, token in scheme.vowels.items():
        matra = _matra_for_vowel(dev)
        vowels.setdefault(token, (dev, matra))
    # IAST uses ṛ for both vocalic ऋ and ड़, and ḷ for both ऌ and ळ. Reverse
    # mapping favours the vowel (the common Sanskrit case); the consonants get
    # explicit dotted aliases so they remain reachable.
    ambiguous: dict[str, tuple[str, str, str]] = {}
    if scheme.name == "iast":
        for token, alias in (("ṛ", "r̤"), ("ḷ", "l̤")):
            if token in cons:
                cons[alias] = cons[token]
                if token in vowels:
                    indep, matra = vowels[token]
                    ambiguous[token] = (indep, matra, cons[token])
                cons.pop(token, None)
    for alias, token in scheme.aliases.items():
        if token in vowels:
            vowels[alias] = vowels[token]
        elif token in cons:
            cons[alias] = cons[token]
    signs: dict[str, str] = {}
    for dev, token in scheme.signs.items():
        signs.setdefault(token, dev)
    digits: dict[str, str] = {}
    for dev, token in scheme.digits.items():
        digits.setdefault(token, dev)
    virama = [scheme.virama_token] if scheme.virama_token else []
    all_keys = list(cons) + list(vowels) + list(signs) + list(digits) + virama
    return _Reverse(
        consonants=cons,
        vowels=vowels,
        signs=signs,
        digits=digits,
        virama=virama,
        max_len=max((len(k) for k in all_keys if k), default=1),
        ambiguous=ambiguous,
    )


_VOWEL_TO_MATRA = {
    "अ": "a",
    "आ": "ā",
    "इ": "i",
    "ई": "ī",
    "उ": "u",
    "ऊ": "ū",
    "ऋ": "ṛ",
    "ॠ": "ṝ",
    "ऌ": "ḷ",
    "ॡ": "ḹ",
    "ए": "e",
    "ऐ": "ai",
    "ओ": "o",
    "औ": "au",
    "ऍ": "ê",
    "ऑ": "ô",
    "ऎ": "e",
    "ऒ": "o",
    "ॲ": "æ",
    "ऄ": "a",
}


def _matra_for_vowel(dev_vowel: str) -> str:
    # Find the matching matra by the vowel's canonical token in the IAST table.
    token = _IAST.vowels.get(dev_vowel, "")
    for matra, matra_token in _IAST.matras.items():
        if matra_token == token:
            return matra
    return ""


def _tokenize(text: str, reverse: _Reverse) -> list[tuple[str, str]]:
    tokens: list[tuple[str, str]] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        matched = False
        for length in range(min(reverse.max_len, n - i), 0, -1):
            chunk = text[i : i + length]
            if chunk in reverse.ambiguous:
                tokens.append((chunk, "ambiguous"))
                i += length
                matched = True
                break
            if chunk in reverse.consonants:
                tokens.append((chunk, "cons"))
                i += length
                matched = True
                break
            if chunk in reverse.vowels:
                tokens.append((chunk, "vowel"))
                i += length
                matched = True
                break
            if chunk in reverse.signs:
                tokens.append((chunk, "sign"))
                i += length
                matched = True
                break
            if chunk in reverse.digits:
                tokens.append((chunk, "digit"))
                i += length
                matched = True
                break
            if chunk in reverse.virama:
                tokens.append((chunk, "virama"))
                i += length
                matched = True
                break
        if not matched:
            tokens.append((ch, "other"))
            i += 1
    return tokens


def latin_to_devanagari(text: str, scheme_name: str = "iast") -> str:
    scheme = get_scheme(scheme_name)
    reverse = _reverse(scheme)
    tokens = _tokenize(unicodedata.normalize("NFC", text or ""), reverse)
    out: list[str] = []
    pending = False

    def finalize_pending() -> None:
        nonlocal pending
        if pending:
            out.append(HAL)
            pending = False

    for pos, (token, kind) in enumerate(tokens):
        if kind == "cons":
            if pending:
                out.append(HAL)
            out.append(reverse.consonants[token])
            pending = True
        elif kind == "ambiguous":
            indep, matra, consonant = reverse.ambiguous[token]
            next_token = tokens[pos + 1][0] if pos + 1 < len(tokens) else ""
            if pending:
                if matra:
                    out.append(matra)
                else:
                    out.append(indep)
                pending = False
            elif next_token == "a":
                out.append(consonant)
                pending = True
            else:
                out.append(indep)
                pending = False
        elif kind == "vowel":
            indep, matra = reverse.vowels[token]
            if pending:
                if token == "a":
                    pending = False
                elif matra:
                    out.append(matra)
                    pending = False
                else:
                    out.append(indep)
                    pending = False
            else:
                out.append(indep)
        elif kind == "sign":
            if pending:
                out.append(HAL)
                pending = False
            out.append(reverse.signs[token])
        elif kind == "digit":
            out.append(reverse.digits[token])
            pending = False
        elif kind == "virama":
            out.append(HAL)
            pending = False
        else:
            if token in (ZWJ, ZWNJ):
                out.append(token)
                continue
            finalize_pending()
            out.append(token)
    finalize_pending()
    return unicodedata.normalize("NFC", "".join(out))


def _devanagari_tokens(text: str):
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch in _IAST.consonants:
            if i + 1 < n and text[i + 1] == NUK and ch + NUK in _IAST.consonants:
                yield ch + NUK, "cons"
                i += 2
                continue
            yield ch, "cons"
        elif ch in _IAST.vowels:
            yield ch, "vowel"
        elif ch in _IAST.matras:
            yield ch, "matra"
        elif ch in _IAST.signs:
            yield ch, "sign"
        elif ch in _IAST.digits:
            yield ch, "digit"
        elif ch == HAL:
            yield ch, "virama"
        else:
            yield ch, "other"
        i += 1


def devanagari_to_latin(text: str, scheme_name: str = "iast") -> str:
    scheme = get_scheme(scheme_name)
    text = unicodedata.normalize("NFC", text or "")
    tokens = list(_devanagari_tokens(text))
    out: list[str] = []
    i = 0
    while i < len(tokens):
        token, kind = tokens[i]
        if kind == "cons":
            base = scheme.consonants.get(token, token)
            out.append(base)
            nxt = tokens[i + 1] if i + 1 < len(tokens) else None
            if nxt and nxt[1] == "virama":
                i += 1  # consume virama; no inherent vowel
                # Keep ZWJ/ZWNJ if present.
                while i + 1 < len(tokens) and tokens[i + 1][0] in (ZWJ, ZWNJ):
                    out.append(tokens[i + 1][0])
                    i += 1
            elif nxt and nxt[1] == "matra":
                out.append(scheme.matras.get(nxt[0], _IAST.matras.get(nxt[0], "")))
                i += 1
            elif nxt and nxt[0] in ("ं", "ँ", "ः"):
                out.append("a")
            else:
                out.append("a")
        elif kind == "vowel":
            out.append(scheme.vowels.get(token, token))
        elif kind == "matra":
            out.append(scheme.matras.get(token, _IAST.matras.get(token, "")))
        elif kind == "sign":
            if token == "ॐ":
                out.append(scheme.om)
            else:
                out.append(scheme.signs.get(token, token))
        elif kind == "digit":
            out.append(scheme.digits.get(token, token))
        elif kind == "virama":
            pass
        else:
            if token in (ZWJ, ZWNJ):
                out.append(token)
            elif token == "।":
                out.append(scheme.danda)
            elif token == "॥":
                out.append(scheme.danda * 2)
            else:
                out.append(token)
        i += 1
    return "".join(out)


def convert(text: str, source: str = "devanagari", target: str = "iast") -> str:
    """Convert between Devanagari and a Latin scheme (or between schemes)."""
    source_key = (source or "").lower()
    target_key = (target or "").lower()
    if source_key in ("devanagari", "deva", "unicode"):
        if target_key in ("devanagari", "deva", "unicode"):
            return unicodedata.normalize("NFC", text or "")
        return devanagari_to_latin(text, target)
    if target_key in ("devanagari", "deva", "unicode"):
        return latin_to_devanagari(text, source)
    # Latin → Latin via Devanagari as the pivot.
    return devanagari_to_latin(latin_to_devanagari(text, source), target)
