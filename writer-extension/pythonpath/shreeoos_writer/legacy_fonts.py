"""Legacy Devanagari font → Unicode conversion.

Ships the Kruti Dev 010 table (also compatible with DevLys 010) adapted from
Girish Kapale's MIT-licensed ``kruti-dev-unicode-converter``:
https://github.com/girishkapale/kruti-dev-unicode-converter

The algorithm is the important part: legacy fonts store *visual* order, so the
short-i matra must move after its consonant cluster and reph (र्) must move
before its cluster. Additional legacy fonts can be registered from a JSON
mapping (see ``load_custom_mapping``) so users are not locked in.

Shivaji / DVB-TT mappings are deliberately **not** guessed: an unverified
mapping silently corrupts Marathi. Use a custom JSON table for those fonts.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from .errors import ConversionError

IPRE = "\ue002"  # private-use marker for pre-base short-i
REPH = "\ue001"  # private-use marker for reph
HAL = "\u094d"
NUK = "\u093c"
I_MATRA = "\u093f"
SIGNS = "ािीुूृॄेैोौॅॉंँ़"
MAT = "ािीुूृॄेैोौॅॉ"
_DEV_DIGITS = "०१२३४५६७८९"

CONSONANT_RANGES = ((0x0915, 0x0939), (0x0958, 0x095F))


def _is_cons(ch: str) -> bool:
    if not ch:
        return False
    cp = ord(ch)
    return any(lo <= cp <= hi for lo, hi in CONSONANT_RANGES)


@dataclass
class FontDefinition:
    name: str
    consonants: list[tuple[str, str, str | None]] = field(default_factory=list)
    forward: list[tuple[str, str]] = field(default_factory=list)
    reverse: list[tuple[str, str]] = field(default_factory=list)
    i_matra: str = "f"
    reph: str = "Z"
    aa_bar: str | None = "k"
    halant: str = "~"
    nukta: str = "+"
    ra_sub: str = "z"
    legacy_digits: str | None = None


@dataclass
class _Compiled:
    definition: FontDefinition
    forward: dict[str, str]
    reverse: dict[str, str]
    forward_max: int
    reverse_max: int


_FONTS: dict[str, _Compiled] = {}


def _compile(definition: FontDefinition) -> _Compiled:
    fw: dict[str, str] = {}
    rv: dict[str, str] = {}
    halant = definition.halant or "~"
    nukta = definition.nukta or "+"
    ra_sub = definition.ra_sub or "z"
    for unicode_char, full, half in definition.consonants:
        fw[full] = unicode_char
        if half:
            fw[half] = unicode_char + HAL
            if definition.aa_bar:
                fw[half + definition.aa_bar] = unicode_char
        rv[unicode_char] = full
        rv[unicode_char + HAL] = half or full + halant
        rv[unicode_char + NUK + HAL] = half + nukta if half else full + nukta + halant
        rv[unicode_char + HAL + "र"] = full + ra_sub
    fw.update(definition.forward)
    rv.update(definition.reverse)
    fw[definition.i_matra] = IPRE
    fw[definition.reph] = REPH
    rv[IPRE] = definition.i_matra
    rv[REPH] = definition.reph
    if definition.legacy_digits:
        for i, ch in enumerate(definition.legacy_digits[:10]):
            fw[ch] = _DEV_DIGITS[i]
    return _Compiled(
        definition=definition,
        forward=fw,
        reverse=rv,
        forward_max=max((len(k) for k in fw), default=1),
        reverse_max=max((len(k) for k in rv), default=1),
    )


def register_font(definition: FontDefinition) -> str:
    if not definition.name:
        raise ConversionError("Legacy font mapping needs a name.")
    if not definition.consonants and not definition.forward:
        raise ConversionError("Legacy font mapping is empty.")
    key = definition.name.strip().lower().replace(" ", "").replace("-", "")
    _FONTS[key] = _compile(definition)
    return key


def available_fonts() -> list[str]:
    return sorted(_FONTS)


def _greedy(text: str, mapping: dict[str, str], max_len: int) -> str:
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        for length in range(min(max_len, n - i), 0, -1):
            key = text[i : i + length]
            if key in mapping:
                out.append(mapping[key])
                i += length
                break
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def to_unicode(text: str, font: str = "krutidev010", devanagari_digits: bool = False) -> str:
    compiled = _FONTS.get(_normalise_font_key(font))
    if compiled is None:
        raise ConversionError(
            f"No verified mapping for '{font}'. Built in: {', '.join(available_fonts())}. "
            "Load a custom JSON mapping for other legacy fonts."
        )
    s = _greedy(text or "", compiled.forward, compiled.forward_max)
    s = s.replace("्ा", "").replace("़्", "़्").replace("ाॉ", "ॉ")

    # Short-i: typed before the consonant cluster, stored after it in Unicode.
    while True:
        p = s.find(IPRE)
        if p < 0:
            break
        j = p + 1
        if j < len(s) and _is_cons(s[j]):
            j += 1
            if j < len(s) and s[j] == NUK:
                j += 1
            while j + 1 < len(s) and s[j] == HAL and _is_cons(s[j + 1]):
                j += 2
                if j < len(s) and s[j] == NUK:
                    j += 1
            s = s[:p] + s[p + 1 : j] + I_MATRA + s[j:]
        else:
            s = s[:p] + I_MATRA + s[p + 1 :]

    # Reph: typed after the syllable, stored before it in Unicode.
    while True:
        p = s.find(REPH)
        if p < 0:
            break
        k = p - 1
        while k >= 0 and s[k] in SIGNS:
            k -= 1
        if k >= 0 and _is_cons(s[k]):
            while True:
                if k >= 2 and s[k - 1] == HAL and _is_cons(s[k - 2]):
                    k -= 2
                elif k >= 3 and s[k - 1] == HAL and s[k - 2] == NUK and _is_cons(s[k - 3]):
                    k -= 3
                else:
                    break
            s = s[:k] + "र" + HAL + s[k:p] + s[p + 1 :]
        else:
            s = s[:p] + "र" + HAL + s[p + 1 :]

    s = unicodedata.normalize("NFC", s)
    if devanagari_digits:
        s = s.translate({ord(str(i)): _DEV_DIGITS[i] for i in range(10)})
    return s


_RE_REPH = re.compile(
    "(?<!" + HAL + ")र" + HAL + "((?:[क-हक़-य़]" + NUK + "?" + HAL + ")*[क-हक़-य़]" + NUK + "?)([" + MAT + "]*)"
)
_RE_I = re.compile("((?:[क-हक़-य़]" + NUK + "?" + HAL + ")*[क-हक़-य़]" + NUK + "?)" + I_MATRA)


def from_unicode(text: str, font: str = "krutidev010", ascii_digits: bool = False) -> str:
    compiled = _FONTS.get(_normalise_font_key(font))
    if compiled is None:
        raise ConversionError(f"No verified mapping for '{font}'.")
    s = unicodedata.normalize("NFC", text or "").replace("\u200c", "").replace("\u200d", "")
    s = _RE_REPH.sub(lambda m: m.group(1) + m.group(2) + REPH, s)
    s = _RE_I.sub(lambda m: IPRE + m.group(1), s)
    s = _greedy(s, compiled.reverse, compiled.reverse_max)
    digits = compiled.definition.legacy_digits
    if not ascii_digits and digits:
        s = s.translate({ord(_DEV_DIGITS[i]): digits[i] for i in range(10)})
    else:
        s = s.translate({ord(_DEV_DIGITS[i]): str(i) for i in range(10)})
    return s


def _normalise_font_key(name: str) -> str:
    key = (name or "").strip().lower().replace(" ", "").replace("-", "")
    aliases = {
        "krutidev010": "krutidev010",
        "krutidev10": "krutidev010",
        "krutidev": "krutidev010",
        "devlys010": "krutidev010",
        "devlys10": "krutidev010",
        "devlys": "krutidev010",
    }
    return aliases.get(key, key)


def detect_legacy_font(font_name: str) -> str | None:
    """Map a Writer font name to a built-in mapping key, if one exists."""
    normalised = (font_name or "").lower()
    if "kruti" in normalised or "devlys" in normalised:
        return "krutidev010"
    return None


def load_custom_mapping(path: str | Path) -> str:
    """Register a JSON mapping. Returns the registered font key.

    Expected shape (all keys optional except ``name`` and one mapping source)::

        {
          "name": "Shivaji",
          "i_matra": "f", "reph": "Z", "halant": "~", "nukta": "+",
          "aa_bar": "k", "ra_sub": "z", "legacy_digits": "...",
          "consonants": [["क", "d", "D"], ...],
          "forward": [["vk", "आ"], ...],
          "reverse": [["आ", "vk"], ...]
        }
    """
    p = Path(path)
    try:
        data = json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise ConversionError(f"Could not read legacy-font mapping: {p}") from exc
    if not isinstance(data, dict):
        raise ConversionError("Legacy-font mapping must be a JSON object.")
    consonants = []
    for item in data.get("consonants") or []:
        if not isinstance(item, (list, tuple)) or len(item) < 2:
            raise ConversionError("Each consonant must be [unicode, fullGlyph, halfGlyph?].")
        consonants.append((str(item[0]), str(item[1]), str(item[2]) if len(item) > 2 and item[2] else None))
    forward = [(str(a), str(b)) for a, b in (data.get("forward") or []) if a]
    reverse = [(str(a), str(b)) for a, b in (data.get("reverse") or []) if a]
    definition = FontDefinition(
        name=str(data.get("name") or p.stem),
        consonants=consonants,
        forward=forward,
        reverse=reverse,
        i_matra=str(data.get("i_matra", "f")),
        reph=str(data.get("reph", "Z")),
        aa_bar=str(data["aa_bar"]) if data.get("aa_bar") else None,
        halant=str(data.get("halant", "~")),
        nukta=str(data.get("nukta", "+")),
        ra_sub=str(data.get("ra_sub", "z")),
        legacy_digits=str(data["legacy_digits"]) if data.get("legacy_digits") else None,
    )
    return register_font(definition)


# --------------------------------------------------------------------------- #
# Kruti Dev 010 (MIT, adapted)
# --------------------------------------------------------------------------- #

_KRUTI = FontDefinition(
    name="krutidev010",
    i_matra="f",
    reph="Z",
    aa_bar="k",
    halant="~",
    nukta="+",
    ra_sub="z",
    legacy_digits="åƒ„…†‡ˆ‰Š‹",
    consonants=[
        ("क", "d", "D"),
        ("ख", "[k", "["),
        ("ग", "x", "X"),
        ("घ", "?k", "?"),
        ("ङ", "³", None),
        ("च", "p", "P"),
        ("छ", "N", None),
        ("ज", "t", "T"),
        ("झ", ">", "÷"),
        ("ञ", "¥", None),
        ("ट", "V", None),
        ("ठ", "B", None),
        ("ड", "M", None),
        ("ढ", "<", None),
        ("ण", ".k", "."),
        ("त", "r", "R"),
        ("थ", "Fk", "F"),
        ("द", "n", None),
        ("ध", "/k", "/"),
        ("न", "u", "U"),
        ("प", "i", "I"),
        ("फ", "Q", "¶"),
        ("ब", "c", "C"),
        ("भ", "Hk", "H"),
        ("म", "e", "E"),
        ("य", ";", "¸"),
        ("र", "j", None),
        ("ल", "y", "Y"),
        ("ळ", "G", None),
        ("व", "o", "O"),
        ("श", "'k", "'"),
        ("ष", '"k', '"'),
        ("स", "l", "L"),
        ("ह", "g", "º"),
    ],
    forward=[
        ("v", "अ"),
        ("vk", "आ"),
        ("vks", "ओ"),
        ("vkS", "औ"),
        ("v‚", "ऑ"),
        ("vW", "ॲ"),
        ("b", "इ"),
        ("bZ", "ई"),
        ("Ã", "ई"),
        ("b±", "ईं"),
        ("m", "उ"),
        ("Å", "ऊ"),
        ("_", "ऋ"),
        (",", "ए"),
        (",s", "ऐ"),
        ("k", "ा"),
        ("h", "ी"),
        ("q", "ु"),
        ("w", "ू"),
        ("`", "ृ"),
        ("s", "े"),
        ("S", "ै"),
        ("ks", "ो"),
        ("kS", "ौ"),
        ("‚", "ॉ"),
        ("k‚", "ॉ"),
        ("W", "ॅ"),
        ("a", "ं"),
        ("¡", "ँ"),
        ("%", "ः"),
        ("+", "़"),
        ("~", "्"),
        ("z", "्र"),
        ("ª", "्र"),
        ("î", "्य"),
        ("È", "ीं"),
        ("Ê", "ी" + REPH),
        ("±", REPH + "ं"),
        ("Ä", "घ"),
        ("Ò", "भ"),
        ("ô", "क्क"),
        ("ä", "क्त"),
        ("–", "दृ"),
        ("—", "कृ"),
        ("Ñ", "कृ"),
        ("é", "न्न"),
        ("™", "न्न्"),
        ("à", "ह्न"),
        ("Ü", "ह्न"),
        ("á", "ह्य"),
        ("â", "हृ"),
        ("ã", "ह्म"),
        ("ºz", "ह्र"),
        ("í", "द्द"),
        ("Ì", "द्द"),
        ("{", "क्ष्"),
        ("{k", "क्ष"),
        ("=", "त्र"),
        ("«", "त्र्"),
        ("K", "ज्ञ"),
        ("}", "द्व"),
        ("J", "श्र"),
        ("|", "द्य"),
        (")", "द्ध"),
        ("Ø", "क्र"),
        ("Ý", "फ्र"),
        ("Ú", "फ्र"),
        ("æ", "द्र"),
        ("ç", "प्र"),
        ("Á", "प्र"),
        ("#", "रु"),
        (":", "रू"),
        ("Ù", "त्त्"),
        ("Ùk", "त्त"),
        ("ê", "ट्ट"),
        ("Í", "ट्ट"),
        ("ë", "ट्ठ"),
        ("Î", "ट्ठ"),
        ("ì", "ड्ड"),
        ("Ô", "ड्ड"),
        ("ï", "ड्ढ"),
        ("Ï", "ड्ढ"),
        ("è", "ध्"),
        ("èk", "ध"),
        ("Ë", "ध्"),
        ("Ö", "झ्"),
        ("A", "।"),
        ("AA", "॥"),
        ("·", "ऽ"),
        ("•", "ऽ"),
        ("ñ", "॰"),
        ("-", "."),
        ("&", "-"),
        ("]", ","),
        ("@", "/"),
        ("¼", "("),
        ("½", ")"),
        ("¿", "{"),
        ("À", "}"),
        ("¾", "="),
        ("(", ";"),
        ("\\", "?"),
        ("^", "‘"),
        ("*", "’"),
        ("Þ", "“"),
        ("ß", "”"),
    ],
    reverse=[
        ("अ", "v"),
        ("आ", "vk"),
        ("ओ", "vks"),
        ("औ", "vkS"),
        ("ऑ", "v‚"),
        ("ॲ", "vW"),
        ("अॅ", "vW"),
        ("इ", "b"),
        ("ई", "bZ"),
        ("उ", "m"),
        ("ऊ", "Å"),
        ("ऋ", "_"),
        ("ए", ","),
        ("ऐ", ",s"),
        ("ा", "k"),
        ("ी", "h"),
        ("ु", "q"),
        ("ू", "w"),
        ("ृ", "`"),
        ("े", "s"),
        ("ै", "S"),
        ("ो", "ks"),
        ("ौ", "kS"),
        ("ॉ", "‚"),
        ("ॅ", "W"),
        ("ं", "a"),
        ("ँ", "¡"),
        ("ः", "%"),
        ("़", "+"),
        ("्", "~"),
        ("क्ष", "{k"),
        ("क्ष्", "{"),
        ("त्र", "="),
        ("त्र्", "«"),
        ("ज्ञ", "K"),
        ("श्र", "J"),
        ("द्ध", ")"),
        ("द्य", "|"),
        ("द्व", "}"),
        ("द्द", "í"),
        ("ट्ट", "ê"),
        ("ट्ठ", "ë"),
        ("ड्ड", "ì"),
        ("ड्ढ", "ï"),
        ("ट्र", "Vª"),
        ("ड्र", "Mª"),
        ("ढ्र", "<ª"),
        ("छ्र", "Nª"),
        ("द्र", "æ"),
        ("क्र", "Ø"),
        ("ह्र", "ºz"),
        ("ह्म", "ã"),
        ("ह्य", "á"),
        ("ह्न", "à"),
        ("न्न", "é"),
        ("न्न्", "™"),
        ("त्त", "Ùk"),
        ("त्त्", "Ù"),
        ("क्त", "ä"),
        ("क्क", "ô"),
        ("ट्य", "Vî"),
        ("ठ्य", "Bî"),
        ("ड्य", "Mî"),
        ("ढ्य", "<î"),
        ("छ्य", "Nî"),
        ("रु", "#"),
        ("रू", ":"),
        ("र्", "j~"),
        ("।", "A"),
        ("॥", "AA"),
        ("ऽ", "·"),
        ("॰", "ñ"),
        (".", "-"),
        ("-", "&"),
        (",", "]"),
        ("/", "@"),
        ("(", "¼"),
        (")", "½"),
        ("{", "¿"),
        ("}", "À"),
        ("=", "¾"),
        (";", "("),
        ("?", "\\"),
        ("‘", "^"),
        ("’", "*"),
        ("“", "Þ"),
        ("”", "ß"),
        ("'", "*"),
        ('"', "ß"),
    ],
)

register_font(_KRUTI)
