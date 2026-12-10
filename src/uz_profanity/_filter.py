from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterable
from dataclasses import dataclass

from uz_profanity._patterns import CYRILLIC, LATIN, MASKED

LANGUAGES = ("ru", "uz", "en")
CATEGORIES = ("obscene", "rude")

# Characters that may split a word without ending it: "х.у.й", "пи-зда", Uzbek o' / oʻ / o‘,
# zero-width characters and the soft hyphen.
_SEPARATORS = ".-_|'`´‘’ʻʼ​‌‍⁠­"
_SEP_CLASS = "[" + re.escape(_SEPARATORS) + "]"
_CHAR = r"(?:[^\W_]|[*@$̀-ͯ])"
_TOKEN = re.compile(rf"{_CHAR}+(?:{_SEP_CLASS}+{_CHAR}+)*")
_SEP_RE = re.compile(_SEP_CLASS)
_REPEATS = re.compile(r"(.)\1+")

# Latin letters, digits and symbols that look like Cyrillic letters: "xуй", "6лять", "cyka"
_TO_CYR = str.maketrans(
    {
        "a": "а",
        "b": "в",
        "c": "с",
        "e": "е",
        "k": "к",
        "m": "м",
        "h": "н",
        "o": "о",
        "p": "р",
        "t": "т",
        "x": "х",
        "y": "у",
        "u": "и",
        "3": "з",
        "0": "о",
        "6": "б",
        "@": "а",
        "$": "с",
    }
)
# Cyrillic letters that look like Latin ones ("fuсk" with a Cyrillic "с"), then digits and symbols
_TO_LAT = str.maketrans(
    {
        "а": "a",
        "с": "c",
        "е": "e",
        "к": "k",
        "м": "m",
        "о": "o",
        "р": "p",
        "т": "t",
        "х": "x",
        "у": "y",
        "0": "o",
        "1": "i",
        "3": "e",
        "4": "a",
        "5": "s",
        "7": "t",
        "@": "a",
        "$": "s",
    }
)


@dataclass(frozen=True)
class Match:
    """One profane word found in a text."""

    start: int
    """Index of the first character in the original text."""
    end: int
    """Index after the last character in the original text."""
    text: str
    """The word as it is written in the text, e.g. ``"х.у.й"``."""
    word: str
    """The normalized word that was checked, e.g. ``"хуй"``."""
    language: str
    """``"ru"``, ``"uz"``, ``"en"``, or ``"custom"`` for ``extra_patterns``."""
    category: str
    """``"obscene"``, ``"rude"``, or ``"custom"`` for ``extra_patterns``."""


def normalize(word: str) -> str:
    """Normalize one word the way the filter sees it: ``"Х.У.Й"`` -> ``"хуй"``."""
    s = unicodedata.normalize("NFKC", word).lower().replace("ё", "е")
    s = _SEP_RE.sub("", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def _words(text: str) -> list[tuple[int, int, str]]:
    """Words of the text as (start, end, normalized word).

    Single letters in a row ("х у й") are joined into one word when there are at least three of them.
    """
    out: list[tuple[int, int, str]] = []
    run: list[tuple[int, int, str]] = []

    def flush() -> None:
        if len(run) >= 3:
            out.append((run[0][0], run[-1][1], "".join(w for _, _, w in run)))
        else:
            out.extend(run)
        run.clear()

    for m in _TOKEN.finditer(text):
        token = (m.start(), m.end(), normalize(m.group()))
        single = len(token[2]) == 1 and token[2] != "*"
        if single and run and "\n" not in text[run[-1][1] : token[0]]:
            run.append(token)
            continue
        flush()
        if single:
            run.append(token)
        else:
            out.append(token)
    flush()
    return [w for w in out if w[2].strip("*")]


def _compile(
    groups: dict[tuple[str, str], list[str]], languages: tuple[str, ...], categories: tuple[str, ...]
) -> list[tuple[re.Pattern[str], str, str]]:
    return [
        (re.compile("|".join(f"(?:{p})" for p in patterns)), language, category)
        for (language, category), patterns in groups.items()
        if language in languages and category in categories
    ]


class ProfanityFilter:
    """A configured filter. The module-level functions use one with the default settings.

    :param languages: languages to check, any of ``"ru"``, ``"uz"``, ``"en"``.
    :param categories: ``"obscene"`` (swear words and slurs) and/or ``"rude"`` (insults like "idiot").
    :param extra_patterns: your own regular expressions, matched against each normalized word
        (lowercase, separators removed); ``^`` means the start of the word.
    :param allow_words: words that are never reported, e.g. a name that looks like a swear word.
    """

    def __init__(
        self,
        *,
        languages: Iterable[str] = LANGUAGES,
        categories: Iterable[str] = CATEGORIES,
        extra_patterns: Iterable[str] = (),
        allow_words: Iterable[str] = (),
    ) -> None:
        self.languages = tuple(languages)
        self.categories = tuple(categories)
        unknown = set(self.languages) - set(LANGUAGES) or set(self.categories) - set(CATEGORIES)
        if unknown:
            raise ValueError(f"unknown languages or categories: {sorted(unknown)}")
        self._cyrillic = _compile(CYRILLIC, self.languages, self.categories)
        self._latin = _compile(LATIN, self.languages, self.categories)
        self._masked = [
            (word, language, category)
            for (language, category), words in MASKED.items()
            if language in self.languages and category in self.categories
            for word in words
        ]
        self._extra = [re.compile(p) for p in extra_patterns]
        self._allow = {normalize(w) for w in allow_words}

    def matches(self, text: str | None) -> list[Match]:
        """Every profane word in the text, in order, with its position."""
        if not text:
            return []
        found = []
        for start, end, word in _words(text):
            hit = self._check(word)
            if hit:
                found.append(Match(start, end, text[start:end], word, *hit))
        return found

    def find(self, text: str | None) -> list[str]:
        """Profane words as written in the text, without repeats. Empty list: the text is clean."""
        seen: set[str] = set()
        out = []
        for m in self.matches(text):
            if m.word not in seen:
                seen.add(m.word)
                out.append(m.text)
        return out

    def contains(self, text: str | None) -> bool:
        """Whether the text has at least one profane word."""
        return bool(self.matches(text))

    def censor(self, text: str, mask: str = "*") -> str:
        """The text with every character of profane words replaced by ``mask``; spaces are kept."""
        if not text:
            return text
        chars = list(text)
        for m in self.matches(text):
            for i in range(m.start, m.end):
                if not chars[i].isspace():
                    chars[i] = mask
        return "".join(chars)

    def _check(self, word: str) -> tuple[str, str] | None:
        if not any(c.isalpha() for c in word):
            return None  # numbers like "455" are not "ass", "306" is not "зоб"
        forms = {word, _REPEATS.sub(r"\1", word)}  # "хууууй", "ссука"
        if forms & self._allow:
            return None
        for form in forms:
            cyr = form.translate(_TO_CYR)
            lat = form.translate(_TO_LAT)
            for regex, language, category in self._cyrillic:
                if regex.search(cyr):
                    return language, category
            for regex, language, category in self._latin:
                if regex.search(lat):
                    return language, category
            for regex in self._extra:
                if regex.search(form) or regex.search(cyr) or regex.search(lat):
                    return "custom", "custom"
        return self._check_masked(word)

    def _check_masked(self, word: str) -> tuple[str, str] | None:
        # "х*й", "б**ть", "f*ck": a star inside the word stands for 1-4 letters
        core = word.strip("*")
        if "*" not in core:
            return None
        for variant in {core, core.translate(_TO_CYR)}:
            parts = re.split(r"\*+", variant)
            rx = re.compile("[a-zа-я]{1,4}".join(re.escape(p) for p in parts))
            for full, language, category in self._masked:
                if rx.fullmatch(full):
                    return language, category
        return None
