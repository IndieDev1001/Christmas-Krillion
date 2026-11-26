"""
Universal answer matcher for Christmas Krillion  (no AI, stdlib only).

Drop-in grading for ANY question you write. The only required key is
"answers"; everything else is optional and only needed for special cases.

    {"id": 1, "question": "Who leads Santa's sleigh?", "points": 10,
     "answers": ["Rudolph"]}

OPTIONAL QUESTION KEYS
    type         "text" (default) | "person" | "number" | "date" | "list" | "keywords"
    distractors  known wrong answers that look close ("Dancer" when the answer is "Dasher")
    strict       True -> no typo/sounds-like/partial matching (exact-ish only)
    tolerance    numbers: accept within +/- this much       (e.g. 2)
    tolerance_pct numbers: accept within +/- this many %    (e.g. 5)
    needed       list/keywords: how many items are required (default: all)
    ordered      list: items must be given in order

ANSWER SHORTHAND (inside "answers")
    "Sled / Sleigh"             -> two answers in one string  (also "|" and ";")
    "Rudolph (the Red-Nosed Reindeer)" -> with AND without the brackets
    "Claus, Santa"              -> also accepts "Santa Claus"
    "United States of America"  -> also accepts "USA" (auto acronym, 3+ words)
    type "person": "Dr. Jane Q. Smith" also accepts "Jane Smith" and "Smith"

    list:      "answers": ["Rudolph", "Dasher", ["Sleigh", "Sled"], ...]
               (a nested list = aliases of ONE item)
    keywords:  "answers": [["heart","small","tiny"], ["noise","loud"]]
               (free-text answers: each group is "did they mention this idea?")

WHAT IT UNDERSTANDS AUTOMATICALLY
    case, accents, punctuation, apostrophes, "&", articles, filler ("I think it's...")
    plurals, UK/US spelling, xmas/christmas, st/saint, mr/mister...
    number words & digits ("twenty five" == "25" == "25.0" == "$25" == "25 dollars")
    fractions ("1/2" == "0.5"), negatives ("minus 5" == "-5"), percents, "a dozen"
    roman numerals ("Henry VIII" == "Henry 8"), ordinals ("first" == "1st")
    dates ("Dec 25th" == "25 December" == "12/25" == "2024-12-25"), year optional
    yes/no ("yeah", "yep", "true" == "yes"; "nope", "false" == "no")
    keyboard-aware typos (adjacent-key slips cost less), swapped letters, doubled letters
    sounds-alike spellings (rudolf / rudolph), missing/extra spaces, scrambled word order

ANTI-CHEAT
    hedging ("a, b, c" / "x or y"), negation ("not X"), padded answers, numbers never
    fuzzy-match, short words must be exact, distractors win ties, list items can only
    be counted once.

Extend the vocabulary any time:   register_synonyms({"sled": "sleigh"})
Check your question file:         validate_questions(QUESTIONS)  -> list of warnings
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from functools import lru_cache
from typing import Any, Iterable

CORRECT_AT = 0.85
CLOSE_AT = 0.55
MAX_EXTRA_WORDS = 2
MAX_INPUT_CHARS = 400

# --------------------------------------------------------------------------
# Vocabulary tables
# --------------------------------------------------------------------------
_ARTICLES = {"a", "an", "the"}
_NEGATIONS = {
    "not", "no", "never", "isnt", "wasnt", "arent", "dont", "doesnt",
    "didnt", "nope", "without", "except", "minus",
}


def _phrases(*items: str) -> list[tuple[str, ...]]:
    return sorted((tuple(p.split()) for p in items), key=len, reverse=True)


_LEAD_INS = _phrases(
    "the answer is", "the answer was", "my answer is", "i think it is",
    "i think its", "i think", "i guess its", "i guess it is", "i guess",
    "i believe its", "i believe it is", "i believe", "maybe", "probably",
    "perhaps", "its", "it is", "it was", "thats", "that is", "this is",
    "is it", "is that", "um", "uh", "umm", "hmm",
)
_TRAIL_INS = _phrases("i think", "i guess", "maybe", "probably")

_UNITS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
}
_TENS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
}
_BIG = {"hundred", "thousand", "million", "billion", "dozen"}
_NUMBER_WORDS = set(_UNITS) | set(_TENS) | _BIG
_ORDINALS = {
    "first": "1", "second": "2", "third": "3", "fourth": "4", "fifth": "5",
    "sixth": "6", "seventh": "7", "eighth": "8", "ninth": "9", "tenth": "10",
    "eleventh": "11", "twelfth": "12",
}

_SYMBOLS = {"%": "percent", "$": "dollar", "€": "euro", "£": "gbp", "°": "degree"}

_UNIT_CANON: dict[str, str] = {}
for _canon, _forms in {
    "percent": "percent pct",
    "dollar": "dollar dollars usd buck bucks",
    "cent": "cent cents",
    "euro": "euro euros",
    "gbp": "gbp",
    "degree": "degree degrees deg",
    "ft": "ft foot feet",
    "inch": "inch inches",
    "mile": "mile miles mi",
    "meter": "meter meters metre metres",
    "km": "km kilometer kilometers kilometre kilometres",
    "kg": "kg kilo kilos kilogram kilograms",
    "lb": "lb lbs pound pounds",
    "year": "year years yr yrs",
    "month": "month months",
    "week": "week weeks",
    "day": "day days",
    "hour": "hour hours hr hrs",
    "minute": "minute minutes mins",
    "time": "time times",
    "people": "people persons",
}.items():
    for _f in _forms.split():
        _UNIT_CANON[_f] = _canon
_QUALIFIERS = {"about", "around", "approximately", "approx", "roughly",
               "exactly", "just", "only", "precisely", "circa"}

_YES = {"yes", "yeah", "yep", "yup", "ya", "yea", "true", "correct", "affirmative"}
_NO = {"no", "nope", "nah", "false", "incorrect", "negative"}

_MONTHS = {}
for _i, _names in enumerate([
    "january jan", "february feb", "march mar", "april apr", "may",
    "june jun", "july jul", "august aug", "september sep sept sep",
    "october oct", "november nov", "december dec",
], start=1):
    for _n in _names.split():
        _MONTHS[_n] = _i
_DATE_FILLERS = {"of", "the", "on", "in", "its", "is", "it", "was", "day", "a", "an", "date"}

_BUILTIN_SYNONYMS = {
    "xmas": "christmas", "st": "saint", "mr": "mister", "mrs": "missus",
    "dr": "doctor", "jr": "junior", "sr": "senior", "vs": "versus",
    "tv": "television", "ok": "okay", "colour": "color",
    "favourite": "favorite", "grey": "gray", "theatre": "theater",
    "centre": "center", "neighbour": "neighbor", "honour": "honor",
    "flavour": "flavor", "labour": "labor", "metre": "meter",
    "litre": "liter", "programme": "program", "tyre": "tire",
    "aluminium": "aluminum", "pyjamas": "pajamas", "mum": "mom",
    "organise": "organize", "realise": "realize", "recognise": "recognize",
    "defence": "defense", "jewellery": "jewelry", "cosy": "cozy",
    "donut": "doughnut", "centre": "center",
}

_TITLES = {"mr", "mrs", "ms", "dr", "sir", "saint", "st", "sister", "madam",
           "lady", "lord", "miss", "mister", "missus", "doctor"}
_ACRONYM_SKIP = {"of", "the", "and", "a", "an", "for", "in", "on", "to"}

_TOKEN_RE = re.compile(r"\d+\.\d+|[^\W_]+")
_NUM_RE = re.compile(r"^-?\d+(?:\.\d+)?$")
_INT_RE = re.compile(r"^\d+$")
_HEDGE_RE = re.compile(r"[,;/|]|\b(?:or|vs|versus)\b")
_ROMAN_RE = re.compile(
    r"^(?=[mdclxvi]{2,}$)m{0,3}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$"
)
_ROMAN_VALUES = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100, "d": 500, "m": 1000}


# --------------------------------------------------------------------------
# Norm: the canonical form of an answer
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class Norm:
    tokens: tuple[str, ...]
    key: str
    compact: str
    sorted_compact: str
    phon: str
    nums: frozenset[str]
    value: Decimal | None = None          # set when the whole answer is one number
    unit: tuple[str, ...] = ()            # units that were stripped ("dollar")
    date: tuple[int | None, int | None, int | None] | None = None  # (m, d, y)


def _stem(t: str) -> str:
    if len(t) <= 3 or any(c.isdigit() for c in t):
        return t
    if t.endswith("ies") and len(t) > 4:
        return t[:-3] + "y"
    if t.endswith(("ches", "shes", "sses", "xes", "zes")):
        return t[:-2]
    if t.endswith("s") and not t.endswith(("ss", "us", "is")):
        return t[:-1]
    return t


_SYN: dict[tuple[str, ...], tuple[str, ...]] = {}


def _stem_phrase(phrase: str) -> tuple[str, ...]:
    return tuple(_stem(w) for w in _TOKEN_RE.findall(phrase.casefold()))


def register_synonyms(mapping: dict[str, str]) -> None:
    """Make words/phrases equivalent everywhere, e.g. {"sled": "sleigh",
    "saint nick": "santa claus"}. Works in both directions automatically,
    because both the typed answer and the stored answers are rewritten."""
    for k, v in mapping.items():
        key, val = _stem_phrase(k), _stem_phrase(v)
        if key and val:
            _SYN[key] = val
    normalize.cache_clear()
    _norm_variants.cache_clear()
    _accepted_norms.cache_clear()


def _apply_synonyms(tokens: list[str]) -> list[str]:
    if not _SYN:
        return tokens
    maxlen = max(len(k) for k in _SYN)
    out, i = [], 0
    while i < len(tokens):
        for n in range(min(maxlen, len(tokens) - i), 0, -1):
            rep = _SYN.get(tuple(tokens[i:i + n]))
            if rep is not None:
                out.extend(rep)
                i += n
                break
        else:
            out.append(tokens[i])
            i += 1
    return out


def _phonetic_word(w: str) -> str:
    if any(c.isdigit() for c in w):
        return w
    w = re.sub(r"^(kn|gn|pn|wr)", lambda m: m.group(1)[1], w)
    w = re.sub(r"^x", "s", w)
    for a, b in (("ph", "f"), ("ck", "k"), ("dg", "j"), ("tch", "ch"),
                 ("sch", "sk"), ("wh", "w"), ("gh", "")):
        w = w.replace(a, b)
    w = re.sub(r"c(?=[eiy])", "s", w)
    w = w.replace("c", "k").replace("q", "k").replace("z", "s").replace("x", "ks")
    if not w:
        return w
    w = w[0] + re.sub(r"[aeiouyhw]", "", w[1:])
    return re.sub(r"(.)\1+", r"\1", w)


def _canon_num(tok: str) -> str:
    try:
        s = format(Decimal(tok).normalize(), "f")
    except InvalidOperation:
        return tok
    return "0" if s in ("-0", "") else s


def _build(tokens, unit=(), date=None) -> Norm:
    tokens = tuple(tokens)
    value = None
    if len(tokens) == 1 and _NUM_RE.match(tokens[0]):
        value = Decimal(tokens[0])
    return Norm(
        tokens=tokens,
        key=" ".join(tokens),
        compact="".join(tokens),
        sorted_compact="".join(sorted(tokens)),
        phon="".join(_phonetic_word(t) for t in tokens),
        nums=frozenset(t for t in tokens if any(c.isdigit() for c in t)),
        value=value,
        unit=tuple(unit),
        date=date,
    )


def _strip_fillers(tokens: list[str]) -> list[str]:
    changed = True
    while changed and tokens:
        changed = False
        for p in _LEAD_INS:
            if len(tokens) > len(p) and tuple(tokens[: len(p)]) == p:
                tokens = tokens[len(p):]
                changed = True
                break
        for p in _TRAIL_INS:
            if len(tokens) > len(p) and tuple(tokens[-len(p):]) == p:
                tokens = tokens[: -len(p)]
                changed = True
                break
    return tokens


def _merge_number_words(tokens: list[str]) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(tokens):
        if tokens[i] not in _NUMBER_WORDS:
            out.append(tokens[i])
            i += 1
            continue
        total = current = 0
        j, prev = i, None
        while j < len(tokens):
            w = tokens[j]
            if w in _UNITS:
                if prev in _UNITS:
                    break
                current += _UNITS[w]
            elif w in _TENS:
                if prev in _UNITS or prev in _TENS:
                    break
                current += _TENS[w]
            elif w == "hundred":
                current = max(current, 1) * 100
            elif w == "dozen":
                current = max(current, 1) * 12
            elif w in ("thousand", "million", "billion"):
                mult = {"thousand": 10**3, "million": 10**6, "billion": 10**9}[w]
                total += max(current, 1) * mult
                current = 0
            elif (w == "and" and prev in _BIG and j + 1 < len(tokens)
                  and tokens[j + 1] in _NUMBER_WORDS):
                j += 1
                prev = w
                continue
            else:
                break
            prev = w
            j += 1
        out.append(str(total + current))
        i = max(j, i + 1)
    return out


# ---- dates -----------------------------------------------------------------
_ISO = re.compile(r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b")
_MDY = re.compile(r"\b(\d{1,2})[/.-](\d{1,2})[/.-](\d{2,4})\b")
_MD = re.compile(r"\b(\d{1,2})[/.-](\d{1,2})\b")


def _fix_year(y: int | None) -> int | None:
    if y is not None and y < 100:
        return 2000 + y if y < 50 else 1900 + y
    return y


def _numeric_date(text: str, date_mode: bool):
    m = _ISO.search(text)
    if m:
        y, mo, d = int(m[1]), int(m[2]), int(m[3])
    else:
        m = _MDY.search(text)
        if m:
            mo, d, y = int(m[1]), int(m[2]), int(m[3])
            if mo > 12 >= d:
                mo, d = d, mo
        elif date_mode and (m := _MD.search(text)):
            mo, d, y = int(m[1]), int(m[2]), None
            if mo > 12 >= d:
                mo, d = d, mo
        else:
            return None
    if not (1 <= mo <= 12 and 1 <= d <= 31):
        return None
    rest = text[: m.start()] + " " + text[m.end():]
    leftovers = [t for t in _TOKEN_RE.findall(rest) if t not in _DATE_FILLERS]
    if leftovers:
        return None
    return (mo, d, _fix_year(y))


def _month_date(tokens: list[str]):
    idx = [i for i, t in enumerate(tokens) if t in _MONTHS]
    if len(idx) != 1:
        return None
    mo = _MONTHS[tokens[idx[0]]]
    rest = [t for i, t in enumerate(tokens) if i != idx[0] and t not in _DATE_FILLERS]
    if not rest or len(rest) > 2 or not all(_INT_RE.match(t) for t in rest):
        return None
    day = year = None
    for t in rest:
        v = int(t)
        if day is None and 1 <= v <= 31:
            day = v
        elif year is None and v > 31:
            year = _fix_year(v)
        else:
            return None
    return (mo, day, year)


def _date_norm(date) -> Norm:
    mo, d, y = date
    return _build((f"{mo}-{d or 0}-{y or 0}",), date=date)


def _fractions(text: str) -> str:
    def val(v: Decimal) -> str:
        return format(v.quantize(Decimal("0.000001")).normalize(), "f")

    def mixed(m):
        if int(m[3]) == 0:
            return m[0]
        return " " + val(Decimal(m[1]) + Decimal(m[2]) / Decimal(m[3])) + " "

    def frac(m):
        if int(m[2]) == 0:
            return m[0]
        return " " + val(Decimal(m[1]) / Decimal(m[2])) + " "

    text = re.sub(r"\b(\d+)\s+(\d+)/(\d+)\b", mixed, text)
    return re.sub(r"\b(\d+)/(\d+)\b", frac, text)


@lru_cache(maxsize=8192)
def normalize(text: str, date_mode: bool = False) -> Norm:
    text = unicodedata.normalize("NFKD", text[:MAX_INPUT_CHARS])
    text = "".join(c for c in text if not unicodedata.combining(c)).casefold()
    text = text.replace("&", " and ")
    text = re.sub(r"['’`´]", "", text)
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
    for sym, word in _SYMBOLS.items():
        text = text.replace(sym, f" {word} ")

    nd = _numeric_date(text, date_mode)
    if nd:
        return _date_norm(nd)

    text = _fractions(text)
    text = re.sub(r"(?<![\w.)])-(?=\d)", " minus ", text)

    tokens = _TOKEN_RE.findall(text)
    tokens = _strip_fillers(tokens)
    tokens = _merge_number_words(tokens)

    # "minus 5" / "negative 5" -> "-5"
    merged, i = [], 0
    while i < len(tokens):
        if tokens[i] in ("minus", "negative") and i + 1 < len(tokens) \
                and _NUM_RE.match(tokens[i + 1]):
            merged.append("-" + tokens[i + 1])
            i += 2
        else:
            merged.append(tokens[i])
            i += 1
    tokens = merged

    tokens = [_ORDINALS.get(t, t) for t in tokens]
    tokens = [re.sub(r"^(\d+)(?:st|nd|rd|th)$", r"\1", t) for t in tokens]
    tokens = [_canon_num(t) if _NUM_RE.match(t) else t for t in tokens]

    md = _month_date(tokens)
    if md:
        return _date_norm(md)

    def _drop_article(i: int) -> bool:
        t = tokens[i]
        if t not in _ARTICLES:
            return False
        if t == "a":  # "u s a" is an acronym, "a snowman" is not
            near = tokens[max(0, i - 1):i] + tokens[i + 1:i + 2]
            if any(len(x) == 1 for x in near):
                return False
        return True

    tokens = [t for i, t in enumerate(tokens) if not _drop_article(i)] or tokens

    # whole answer is one yes/no
    if len(tokens) == 1:
        if tokens[0] in _YES:
            tokens = ["yes"]
        elif tokens[0] in _NO:
            tokens = ["no"]

    # "about 5 dollars" -> value 5, unit dollar
    unit: tuple[str, ...] = ()
    nums = [t for t in tokens if _NUM_RE.match(t)]
    if len(nums) == 1:
        others = [t for t in tokens if not _NUM_RE.match(t)]
        if all(o in _UNIT_CANON or o in _QUALIFIERS for o in others):
            unit = tuple(sorted({_UNIT_CANON[o] for o in others if o in _UNIT_CANON}))
            tokens = nums

    tokens = [_stem(t) for t in tokens]
    tokens = _apply_synonyms(tokens)
    return _build(tokens, unit=unit)


def _roman_to_int(tok: str) -> int:
    total = 0
    for i, ch in enumerate(tok):
        v = _ROMAN_VALUES[ch]
        total += -v if i + 1 < len(tok) and _ROMAN_VALUES[tok[i + 1]] > v else v
    return total


@lru_cache(maxsize=8192)
def _norm_variants(text: str, date_mode: bool = False) -> tuple[Norm, ...]:
    """The normal form, plus a roman-numerals-as-digits form if one exists."""
    n = normalize(text, date_mode)
    if n.date or not n.tokens:
        return (n,)
    conv = [str(_roman_to_int(t)) if _ROMAN_RE.match(t) else t for t in n.tokens]
    if tuple(conv) != n.tokens:
        return (n, _build(conv, unit=n.unit))
    return (n,)


# --------------------------------------------------------------------------
# Expanding accepted answers into every reasonable variant
# --------------------------------------------------------------------------
def _expand(ans: str, kind: str) -> list[str]:
    out: list[str] = []
    parts = [p.strip() for p in re.split(r"\s*\|\s*|\s+/\s+|\s*;\s*", ans) if p.strip()]
    for p in parts or [ans]:
        out.append(p)
        bare = re.sub(r"\s*[\(\[][^)\]]*[\)\]]", "", p).strip()
        if bare and bare != p:
            out.append(bare)
            out.append(re.sub(r"[\(\)\[\]]", " ", p))
        if p.count(",") == 1:
            last, first = (s.strip() for s in p.split(","))
            if (1 <= len(first.split()) <= 3 and 1 <= len(last.split()) <= 3
                    and not any(c.isdigit() for c in p)):
                out.append(f"{first} {last}")
        words = [w for w in re.findall(r"[^\W_]+", bare or p)]
        sig = [w for w in words if w.casefold() not in _ACRONYM_SKIP]
        if len(sig) >= 3 and all(w.isalpha() for w in sig):
            out.append("".join(w[0] for w in sig))
        if kind == "person":
            w = list(words)
            while w and w[0].casefold() in _TITLES:
                w = w[1:]
            if len(w) >= 2:
                out += [" ".join(w), f"{w[0]} {w[-1]}"]
                if len(w[-1]) >= 4:
                    out.append(w[-1])
            elif w:
                out.append(w[0])
    return out


def expand_answer_variants(answer: str, kind: str = "text") -> list[str]:
    """Return the explicit answer spellings accepted by the matcher."""
    return _expand(answer, kind)


@lru_cache(maxsize=4096)
def _accepted_norms(answers: tuple, kind: str, date_mode: bool):
    seen: set = set()
    out: list[tuple[Norm, str]] = []
    for ans in answers:
        for variant in expand_answer_variants(str(ans), kind):
            for n in _norm_variants(variant, date_mode):
                sig = (n.key, n.date)
                if n.tokens and sig not in seen:
                    seen.add(sig)
                    out.append((n, str(ans)))
    return tuple(out)


# --------------------------------------------------------------------------
# Typo distance: keyboard-aware, handles swaps and doubled letters
# --------------------------------------------------------------------------
_KB = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
_ADJ: dict[str, set[str]] = {}
for _r, _row in enumerate(_KB):
    for _c, _ch in enumerate(_row):
        near = set()
        for _dc in (-1, 1):
            if 0 <= _c + _dc < len(_row):
                near.add(_row[_c + _dc])
        if _r > 0:
            for _cc in (_c, _c + 1):
                if 0 <= _cc < len(_KB[_r - 1]):
                    near.add(_KB[_r - 1][_cc])
        if _r < len(_KB) - 1:
            for _cc in (_c - 1, _c):
                if 0 <= _cc < len(_KB[_r + 1]):
                    near.add(_KB[_r + 1][_cc])
        _ADJ[_ch] = near


def _wosa(a: str, b: str) -> float:
    la, lb = len(a), len(b)
    if not la or not lb:
        return float(max(la, lb))

    def dup(s: str, i: int) -> bool:  # is s[i] a doubled letter?
        return (i > 0 and s[i] == s[i - 1]) or (i + 1 < len(s) and s[i] == s[i + 1])

    d = [[0.0] * (lb + 1) for _ in range(la + 1)]
    for i in range(1, la + 1):
        d[i][0] = d[i - 1][0] + (0.5 if dup(a, i - 1) else 1.0)
    for j in range(1, lb + 1):
        d[0][j] = d[0][j - 1] + (0.5 if dup(b, j - 1) else 1.0)
    for i in range(1, la + 1):
        for j in range(1, lb + 1):
            if a[i - 1] == b[j - 1]:
                sub = 0.0
            elif b[j - 1] in _ADJ.get(a[i - 1], ()):
                sub = 0.5
            else:
                sub = 1.0
            d[i][j] = min(
                d[i - 1][j] + (0.5 if dup(a, i - 1) else 1.0),
                d[i][j - 1] + (0.5 if dup(b, j - 1) else 1.0),
                d[i - 1][j - 1] + sub,
            )
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1.0)
    return d[la][lb]


def _allowed_edits(n: int) -> float:
    if n <= 4:
        return 0
    if n <= 7:
        return 1
    if n <= 12:
        return 2
    return 3


def _pair_ok(x: str, y: str):
    """Edit distance if x~y within budget, else None."""
    if x == y:
        return 0.0
    n = max(len(x), len(y))
    allowed = _allowed_edits(n)
    if not allowed or not x or not y:
        return None
    if x[0] != y[0] and n < 8:
        return None
    d = _wosa(x, y)
    return d if d <= allowed else None


def _typo_distance(tt: tuple[str, ...], at: tuple[str, ...]):
    """Best distance between two token lists, giving each word its own budget
    when the word counts match. None if too different."""
    best = None

    def consider(d):
        nonlocal best
        if d is not None and (best is None or d < best):
            best = d

    consider(_pair_ok("".join(tt), "".join(at)))
    consider(_pair_ok("".join(sorted(tt)), "".join(sorted(at))))
    if len(tt) == len(at) and len(tt) > 1:
        for a_, b_ in ((tt, at), (tuple(sorted(tt)), tuple(sorted(at)))):
            total = 0.0
            for x, y in zip(a_, b_):
                d = _pair_ok(x, y)
                if d is None:
                    total = None
                    break
                total += d
            if total is not None and total <= 3:
                consider(total)
    return best


def _contains(tokens: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(tokens[i:i + n] == sub for i in range(len(tokens) - n + 1))


# --------------------------------------------------------------------------
# Comparing one typed form with one accepted form
# --------------------------------------------------------------------------
def _compare(t: Norm, a: Norm, hedged: bool, fuzzy: bool,
             tol: Decimal = Decimal(0), tol_pct: Decimal = Decimal(0)):
    if not t.tokens or not a.tokens:
        return 0.0, "empty"

    # dates
    if t.date and a.date:
        pairs = list(zip(t.date, a.date))
        if any(x is not None and y is not None and x != y for x, y in pairs):
            return 0.0, "date_mismatch"
        if t.date == a.date:
            return 1.0, "date"
        if any(y is not None and x is None for x, y in pairs):
            return 0.7, "date_incomplete"
        return 0.9, "date"

    # numbers (never fuzzy)
    if t.value is not None and a.value is not None:
        if t.unit and a.unit and t.unit != a.unit:
            return 0.0, "unit_mismatch"
        if t.value == a.value:
            return 1.0, "number"
        diff = abs(t.value - a.value)
        if (tol and diff <= tol) or (tol_pct and diff <= abs(a.value) * tol_pct / 100):
            return 0.95, "within_tolerance"
        return 0.0, "number_mismatch"

    if t.key == a.key:
        return 1.0, "exact"
    if t.compact == a.compact:
        return 0.99, "spacing"
    if len(t.tokens) > 1 and sorted(t.tokens) == sorted(a.tokens):
        return 0.97, "word_order"
    if t.sorted_compact == a.sorted_compact:
        return 0.96, "word_order_spacing"

    if hedged:
        return 0.0, "hedged"
    if t.nums != a.nums:
        return 0.0, "number_mismatch"
    if (_NEGATIONS & set(t.tokens)) - set(a.tokens):
        return 0.0, "negated"

    extra = len(t.tokens) - len(a.tokens)
    if _contains(t.tokens, a.tokens):
        return (0.90, "contains") if extra <= MAX_EXTRA_WORDS else (0.0, "padded")

    if not fuzzy:
        return 0.0, "strict"

    d = _typo_distance(t.tokens, a.tokens)
    if d is not None:
        return 0.95 - 0.03 * d, "typo"

    # typo inside a slightly padded answer: "big snwoman"
    n = len(a.tokens)
    if 0 < extra <= MAX_EXTRA_WORDS:
        best = None
        for i in range(len(t.tokens) - n + 1):
            wd = _typo_distance(t.tokens[i:i + n], a.tokens)
            if wd is not None and (best is None or wd < best):
                best = wd
        if best is not None:
            return 0.92 - 0.03 * best, "typo_contains"

    if (len(a.compact) >= 5 and len(t.phon) >= 3 and t.phon == a.phon
            and t.compact[0] == a.compact[0] and _wosa(t.compact, a.compact) <= 3):
        return 0.88, "sounds_like"

    if len(a.tokens) > 1 and set(t.tokens) < set(a.tokens):
        coverage = len(t.compact) / len(a.compact)
        return (0.86, "partial") if coverage >= 0.7 else (0.60, "partial_low")

    sim = 1 - _wosa(t.compact, a.compact) / max(len(t.compact), len(a.compact))
    if sim >= 0.7:
        return sim * 0.8, "near"
    return 0.0, "none"


# --------------------------------------------------------------------------
# Results
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class MatchResult:
    verdict: str            # "correct" | "close" | "incorrect"
    score: float
    method: str             # for debugging; don't show players
    matched: str | None
    hint: str = ""
    matched_count: int = 0  # list/keywords questions
    needed: int = 0

    @property
    def correct(self) -> bool:
        return self.verdict == "correct"


def _is_hedged(raw: str) -> bool:
    s = raw.casefold().strip(" \t\n,;/|.!?")
    return bool(_HEDGE_RE.search(s))


def _dec(x) -> Decimal:
    try:
        return Decimal(str(x))
    except InvalidOperation:
        return Decimal(0)


def _best(typed_variants, pairs, hedged, fuzzy, tol, tol_pct):
    best = (0.0, "none", None)
    for t in typed_variants:
        for a, src in pairs:
            score, method = _compare(t, a, hedged, fuzzy, tol, tol_pct)
            if score > best[0]:
                best = (score, method, src)
    return best


# --------------------------------------------------------------------------
# Public: single-answer grading
# --------------------------------------------------------------------------
def grade_answer(
    raw: str,
    accepted: Iterable[str],
    *,
    distractors: Iterable[str] = (),
    strict: bool = False,
    tolerance: float = 0,
    tolerance_pct: float = 0,
    kind: str = "text",
) -> MatchResult:
    date_mode = kind == "date"
    typed = _norm_variants(raw, date_mode)
    if not typed[0].tokens:
        return MatchResult("incorrect", 0.0, "empty", None)

    hedged = _is_hedged(raw)
    fuzzy = not strict
    tol, tol_pct = _dec(tolerance), _dec(tolerance_pct)

    pairs = _accepted_norms(tuple(accepted), kind, date_mode)
    score, method, matched = _best(typed, pairs, hedged, fuzzy, tol, tol_pct)

    bad = _accepted_norms(tuple(distractors), "text", date_mode)
    if bad:
        d_score, _, _ = _best(typed, bad, hedged, True, tol, tol_pct)
        if d_score >= CLOSE_AT and d_score > score:
            return MatchResult("incorrect", d_score, "distractor", None)

    if score >= CORRECT_AT:
        return MatchResult("correct", score, method, matched)
    if score >= CLOSE_AT:
        return MatchResult("close", score, method, matched,
                           "So close! Check your spelling or give the full answer.")
    if hedged:
        return MatchResult("incorrect", 0.0, "hedged", None, "Pick just one answer!")
    return MatchResult("incorrect", score, method, None)


# --------------------------------------------------------------------------
# Lists ("name 3 reindeer") and keywords (free-text answers)
# --------------------------------------------------------------------------
_SPLIT_AND = re.compile(r"\s*(?:[,;\n|/]|\s&\s|\band\b|\bplus\b)\s*", re.I)
_SPLIT_PLAIN = re.compile(r"\s*[,;\n|/]\s*")


def _entries(answers) -> list[list[str]]:
    return [[e] if isinstance(e, str) else [str(x) for x in e] for e in answers]


def _grade_list(raw, answers, *, needed=None, ordered=False, distractors=(),
                strict=False, kind="text") -> MatchResult:
    entries = _entries(answers)
    total = len(entries)
    needed = min(int(needed or total), total)
    base_bad = list(distractors)

    def others(i):
        return base_bad + [a for j, e in enumerate(entries) if j != i for a in e]

    def match(seg, candidates):
        best = None
        for i in candidates:
            r = grade_answer(seg, entries[i], distractors=others(i),
                             strict=strict, kind=kind)
            if r.correct and (best is None or r.score > best[1].score):
                best = (i, r)
        return best

    def run(segments):
        used: set[int] = set()
        if ordered:
            p = 0
            for seg in segments:
                if p < total and match(seg, [p]):
                    used.add(p)
                    p += 1
            return used
        for seg in segments:
            hit = match(seg, [k for k in range(total) if k not in used])
            if hit:
                used.add(hit[0])
        return used

    def greedy(text):
        words = text.split()
        maxlen = max(len(normalize(a).tokens) for e in entries for a in e) + 1
        used: set[int] = set()
        pos, p = 0, 0
        while pos < len(words):
            hit = None
            for L in range(1, min(maxlen, len(words) - pos) + 1):
                cands = [p] if ordered and p < total else (
                    [] if ordered else [k for k in range(total) if k not in used])
                m = match(" ".join(words[pos:pos + L]), cands)
                if m and m[1].method not in ("contains", "typo_contains"):
                    hit = (L, m[0])
                    break
            if hit:
                used.add(hit[1])
                p += 1
                pos += hit[0]
            else:
                pos += 1
        return used

    found = run([s for s in _SPLIT_AND.split(raw) if s.strip()])
    if len(found) < needed:
        found = max(found, run([s for s in _SPLIT_PLAIN.split(raw) if s.strip()]), key=len)
    if len(found) < needed:
        found = max(found, greedy(raw), key=len)

    n = len(found)
    if n >= needed:
        return MatchResult("correct", 1.0, "list", None, matched_count=n, needed=needed)
    if n > 0:
        return MatchResult("close", 0.6, "list", None,
                           f"You've got {n} of {needed}. Keep going!",
                           matched_count=n, needed=needed)
    return MatchResult("incorrect", 0.0, "list", None, matched_count=0, needed=needed)


def _grade_keywords(raw, groups, *, needed=None, strict=False) -> MatchResult:
    groups = _entries(groups)
    total = len(groups)
    needed = min(int(needed or total), total)
    typed = normalize(raw)
    toks = typed.tokens
    found = 0
    for aliases in groups:
        hit = False
        for an, _src in _accepted_norms(tuple(aliases), "text", False):
            n = len(an.tokens)
            for L in {max(1, n - 1), n, n + 1}:
                for i in range(len(toks) - L + 1):
                    before = set(toks[max(0, i - 2):i])
                    if (before & _NEGATIONS) - set(an.tokens):
                        continue
                    score, _ = _compare(_build(toks[i:i + L]), an, False, not strict)
                    if score >= CORRECT_AT:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                break
        found += hit
    if found >= needed:
        return MatchResult("correct", 1.0, "keywords", None, matched_count=found, needed=needed)
    if found > 0:
        return MatchResult("close", 0.6, "keywords", None,
                           f"You've covered {found} of {needed} key ideas.",
                           matched_count=found, needed=needed)
    return MatchResult("incorrect", 0.0, "keywords", None, matched_count=0, needed=needed)


# --------------------------------------------------------------------------
# Public: grade against a question dict (the one main.py should call)
# --------------------------------------------------------------------------
def grade_question(raw: str, question: dict[str, Any]) -> MatchResult:
    kind = question.get("type", "text")
    common = dict(
        distractors=question.get("distractors", ()),
        strict=question.get("strict", False),
    )
    if kind == "list":
        return _grade_list(raw, question["answers"], needed=question.get("needed"),
                           ordered=question.get("ordered", False),
                           kind=question.get("item_type", "text"), **common)
    if kind == "keywords":
        return _grade_keywords(raw, question["answers"], needed=question.get("needed"),
                               strict=common["strict"])
    return grade_answer(
        raw, question["answers"], kind=kind,
        tolerance=question.get("tolerance", 0),
        tolerance_pct=question.get("tolerance_pct", 0), **common,
    )


# --------------------------------------------------------------------------
# Sanity-check a question file at startup
# --------------------------------------------------------------------------
def validate_questions(questions: list[dict[str, Any]]) -> list[str]:
    warnings: list[str] = []
    seen_ids: set = set()
    for q in questions:
        qid = q.get("id", "?")
        tag = f"Question {qid}"
        if qid in seen_ids:
            warnings.append(f"{tag}: duplicate id")
        seen_ids.add(qid)
        for key in ("id", "question", "points", "answers"):
            if key not in q:
                warnings.append(f"{tag}: missing '{key}'")
        if not q.get("answers"):
            continue
        kind = q.get("type", "text")
        if kind not in ("text", "person", "number", "date", "list", "keywords"):
            warnings.append(f"{tag}: unknown type '{kind}'")
            continue
        try:
            if kind in ("list", "keywords"):
                entries = _entries(q["answers"])
                if q.get("needed", 0) > len(entries):
                    warnings.append(f"{tag}: 'needed' is bigger than the number of answers")
                for e in entries:
                    for a in e:
                        if not normalize(a).tokens:
                            warnings.append(f"{tag}: answer {a!r} is empty after cleanup")
                if kind == "list":
                    for e in entries:
                        for a in e:
                            r = grade_question(a, {**q, "needed": 1, "ordered": False})
                            if not r.correct:
                                warnings.append(f"{tag}: answer {a!r} doesn't match itself")
            else:
                for a in q["answers"]:
                    if not normalize(str(a), kind == "date").tokens:
                        warnings.append(f"{tag}: answer {a!r} is empty after cleanup")
                        continue
                    r = grade_question(str(a).split(" / ")[0].split("|")[0].strip(), q)
                    if not r.correct:
                        warnings.append(f"{tag}: answer {a!r} doesn't match itself")
                for bad in q.get("distractors", ()):
                    r = grade_answer(bad, q["answers"], kind=kind)
                    if r.correct:
                        warnings.append(
                            f"{tag}: distractor {bad!r} is accepted as a CORRECT answer")
                if kind == "number" or (kind == "text" and all(
                        normalize(str(a)).value is not None for a in q["answers"])):
                    if not q.get("tolerance") and not q.get("tolerance_pct"):
                        pass  # exact numbers are fine; tolerance is optional
        except Exception as exc:  # never let a bad question break startup
            warnings.append(f"{tag}: could not be checked ({exc})")
    return warnings


register_synonyms(_BUILTIN_SYNONYMS)