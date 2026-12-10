"""Profanity filter for Uzbek (Latin and Cyrillic), Russian and English text.

>>> import uz_profanity
>>> uz_profanity.contains("Assalomu alaykum!")
False
>>> uz_profanity.censor("ты х.у.й")
'ты *****'
"""

from __future__ import annotations

from uz_profanity._filter import CATEGORIES, LANGUAGES, Match, ProfanityFilter, normalize

__all__ = [
    "CATEGORIES",
    "LANGUAGES",
    "Match",
    "ProfanityFilter",
    "censor",
    "contains",
    "find",
    "matches",
    "normalize",
]
__version__ = "0.1.0"

_default = ProfanityFilter()


def find(text: str | None) -> list[str]:
    """Profane words as written in the text, without repeats. Empty list: the text is clean."""
    return _default.find(text)


def contains(text: str | None) -> bool:
    """Whether the text has at least one profane word."""
    return _default.contains(text)


def censor(text: str, mask: str = "*") -> str:
    """The text with every character of profane words replaced by ``mask``; spaces are kept."""
    return _default.censor(text, mask)


def matches(text: str | None) -> list[Match]:
    """Every profane word in the text, in order, with its position, language and category."""
    return _default.matches(text)
