# -*- coding: utf-8 -*-
"""Tone colouring and Zhuyin conversion for Hanyu Pinyin readings."""
import html
import re
import unicodedata
from functools import lru_cache

_INITIALS = {
    "b": "ㄅ", "p": "ㄆ", "m": "ㄇ", "f": "ㄈ", "d": "ㄉ", "t": "ㄊ", "n": "ㄋ", "l": "ㄌ",
    "g": "ㄍ", "k": "ㄎ", "h": "ㄏ", "j": "ㄐ", "q": "ㄑ", "x": "ㄒ",
    "zh": "ㄓ", "ch": "ㄔ", "sh": "ㄕ", "r": "ㄖ", "z": "ㄗ", "c": "ㄘ", "s": "ㄙ",
}
_FINALS = {
    "a": "ㄚ", "o": "ㄛ", "e": "ㄜ", "ai": "ㄞ", "ei": "ㄟ", "ao": "ㄠ", "ou": "ㄡ",
    "an": "ㄢ", "en": "ㄣ", "ang": "ㄤ", "eng": "ㄥ", "ong": "ㄨㄥ",
    "i": "ㄧ", "ia": "ㄧㄚ", "ie": "ㄧㄝ", "iao": "ㄧㄠ", "iu": "ㄧㄡ", "ian": "ㄧㄢ",
    "in": "ㄧㄣ", "iang": "ㄧㄤ", "ing": "ㄧㄥ", "iong": "ㄩㄥ",
    "u": "ㄨ", "ua": "ㄨㄚ", "uo": "ㄨㄛ", "uai": "ㄨㄞ", "ui": "ㄨㄟ", "uan": "ㄨㄢ",
    "un": "ㄨㄣ", "uang": "ㄨㄤ", "ü": "ㄩ", "üe": "ㄩㄝ", "üan": "ㄩㄢ", "ün": "ㄩㄣ",
}
_WHOLE = {
    "a": "ㄚ", "o": "ㄛ", "e": "ㄜ", "ê": "ㄝ", "ai": "ㄞ", "ei": "ㄟ", "ao": "ㄠ", "ou": "ㄡ",
    "an": "ㄢ", "en": "ㄣ", "ang": "ㄤ", "eng": "ㄥ", "er": "ㄦ", "r": "ㄦ",
    "yi": "ㄧ", "ya": "ㄧㄚ", "yo": "ㄧㄛ", "ye": "ㄧㄝ", "yai": "ㄧㄞ", "yao": "ㄧㄠ", "you": "ㄧㄡ",
    "yan": "ㄧㄢ", "yin": "ㄧㄣ", "yang": "ㄧㄤ", "ying": "ㄧㄥ", "yong": "ㄩㄥ",
    "wu": "ㄨ", "wa": "ㄨㄚ", "wo": "ㄨㄛ", "wai": "ㄨㄞ", "wei": "ㄨㄟ", "wan": "ㄨㄢ",
    "wen": "ㄨㄣ", "wang": "ㄨㄤ", "weng": "ㄨㄥ",
    "yu": "ㄩ", "yue": "ㄩㄝ", "yuan": "ㄩㄢ", "yun": "ㄩㄣ",
}
# Finals each group of initials combines with. Impossible syllables must stay
# out, or joined readings such as "xuexi" could be split in the wrong place.
_COMBINATIONS = (
    ("b p m", "a o ai ei ao an en ang eng i ie iao ian in ing u"),
    ("m", "e ou iu"), ("p", "ou"), ("b", "ia"),
    ("f", "a o ei ou an en ang eng u"),
    ("d t", "a e ai ei ao ou an ang eng ong i ie iao ian ing u uo ui uan un"),
    ("d", "en ia iu"),
    ("n l", "a e ai ei ao ou an ang eng ong i ie iao iu ian in iang ing u uo uan un ü üe"),
    ("n", "en"), ("l", "o ia"),
    ("g k h", "a e ai ei ao ou an en ang eng ong u ua uo uai ui uan un uang"),
    ("j q x", "i ia ie iao iu ian in iang ing iong ü üe üan ün"),
    ("zh ch sh", "a e ai ao ou an en ang eng i u ua uo uai ui uan un uang"),
    ("zh sh", "ei"), ("zh ch", "ong"),
    ("r", "e ao ou an en ang eng ong i u ua uo ui uan un"),
    ("z c s", "a e ai ao ou an en ang eng ong i u uo ui uan un"),
    ("z", "ei"), ("c", "ei"),
)


def _build_syllables():
    table = dict(_WHOLE)
    for initials, finals in _COMBINATIONS:
        for initial in initials.split():
            for final in finals.split():
                if initial in ("zh", "ch", "sh", "r", "z", "c", "s") and final == "i":
                    sound = ""
                else:
                    sound = _FINALS[final]
                spelled = final.replace("ü", "u") if initial in ("j", "q", "x") else final
                table[initial + spelled] = _INITIALS[initial] + sound
    return table


SYLLABLES = _build_syllables()
_MAX_SYLLABLE = max(map(len, SYLLABLES))
_TONE_MARKS = {"\u0304": 1, "\u0301": 2, "\u030c": 3, "\u0306": 3, "\u0300": 4}
_ZHUYIN_TONES = {1: "", 2: "ˊ", 3: "ˇ", 4: "ˋ"}
_HAN_RE = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0003134f〇]")
_TOKEN_RE = re.compile(r"(?:[uU]:|[^\W\d_]|[\u0300-\u030c])+[1-5]?")


def _letters(token):
    """Split a token into (original text, plain letter, tone) units."""
    out = []
    for char in unicodedata.normalize("NFC", token):
        parts = unicodedata.normalize("NFD", char)
        tone = next((_TONE_MARKS[c] for c in parts if c in _TONE_MARKS), 0)
        plain = unicodedata.normalize("NFC", "".join(c for c in parts if c not in _TONE_MARKS)).lower()
        if plain == ":" and out and out[-1][1] == "u":
            out[-1] = (out[-1][0] + char, "ü", out[-1][2])
        elif not plain and out:
            out[-1] = (out[-1][0] + char, out[-1][1], out[-1][2] or tone)
        else:
            out.append((char, "ü" if plain == "v" else plain, tone))
    return out


def _split_token(token):
    """Return [(text, plain syllable, tone)] for one word, or None if not pinyin."""
    number = int(token[-1]) if token[-1].isdigit() else 0
    units = _letters(token[:-1] if number else token)
    if number == 5 and any(unit[2] for unit in units):
        number = 0  # tone marks with a neutral erhua suffix: "wánr5"
    plain = "".join(unit[1] for unit in units)
    if not units or len(plain) != len(units):
        return None
    size = len(units)
    best = [None] * (size + 1)
    best[0] = ((0, 0), ())
    for start in range(size):
        if best[start] is None:
            continue
        cost, path = best[start]
        for end in range(start + 1, min(size, start + _MAX_SYLLABLE) + 1):
            syllable = plain[start:end]
            if syllable not in SYLLABLES:
                continue
            marks = [unit[2] for unit in units[start:end] if unit[2]]
            if len(marks) > 1:
                continue
            # An apostrophe is required before a syllable that starts with a
            # vowel, so without one the other split is meant: fangan = fan gan.
            awkward = (2 if syllable == "r" else 1) if start and syllable[0] in "aoeêr" and (
                syllable == "r" or syllable[0] != "r") else 0
            candidate = ((cost[0] + awkward, cost[1] + 1), path + ((start, end),))
            if best[end] is None or candidate[0] < best[end][0]:
                best[end] = candidate
    if best[size] is None:
        return None
    out = []
    for start, end in best[size][1]:
        tone = next((unit[2] for unit in units[start:end] if unit[2]), 0)
        out.append(["".join(unit[0] for unit in units[start:end]), plain[start:end], tone or 5])
    if number:
        if len(out) > 2 or (len(out) == 2 and out[1][1] != "r"):
            return None
        out[0][2] = number
        out[0][0] += str(number)
    return [tuple(item) for item in out]


@lru_cache(maxsize=2048)
def parse(reading, term=""):
    """Split a reading into (text, syllable, tone) parts; syllable is '' for other text.

    Returns None unless the term is written in Chinese characters and the whole
    reading looks like pinyin, so kana, IPA and Vietnamese readings are untouched.
    """
    reading = str(reading or "")
    if not reading or (term and not _HAN_RE.search(term)):
        return None
    parts, position, found = [], 0, False
    for match in _TOKEN_RE.finditer(reading):
        if match.start() > position:
            parts.append((reading[position:match.start()], "", 0))
        token = match.group(0)
        syllables = _split_token(token)
        if syllables:
            parts.extend(syllables)
            found = True
        elif len(token) == 1 and token.isascii():
            parts.append((token, "", 0))  # letters in words such as "A chē"
        else:
            return None
        position = match.end()
    if position < len(reading):
        parts.append((reading[position:], "", 0))
    return tuple(parts) if found else None


def to_zhuyin(syllable, tone):
    sound = SYLLABLES[syllable]
    if syllable == "r":
        return sound
    return "˙" + sound if tone == 5 else sound + _ZHUYIN_TONES[tone]


def render(reading, term="", mode="pinyin", colour=True):
    """HTML for a reading: mode is 'pinyin', 'zhuyin' or 'both'."""
    parts = parse(reading, term)
    if not parts:
        return html.escape(str(reading or ""))

    def span(text, tone):
        text = html.escape(text)
        return f'<span class="tone tone-{tone}">{text}</span>' if colour else text

    lines = []
    if mode != "zhuyin":
        lines.append('<span class="pinyin">{}</span>'.format("".join(
            span(text, tone) if syllable else html.escape(text) for text, syllable, tone in parts)))
    if mode != "pinyin":
        words = [
            span(to_zhuyin(syllable, tone), tone) if syllable else html.escape(text.strip())
            for text, syllable, tone in parts if syllable or text.strip(" '’·")
        ]
        lines.append('<span class="zhuyin">{}</span>'.format(" ".join(words)))
    return "".join(lines)
