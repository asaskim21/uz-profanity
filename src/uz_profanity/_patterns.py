"""Word roots.

Every pattern is matched against ONE normalized word: lowercase, ``ё`` -> ``е``, separators removed
(``х.у.й`` -> ``хуй``). Cyrillic patterns see the word with Latin look-alikes mapped to Cyrillic
(``xyй`` -> ``хуй``); Latin patterns see it with digits and symbols mapped to letters (``sh1t`` -> ``shit``).

Roots are used instead of word lists because obscene words have hundreds of forms. ``^`` anchors a root
to the start of the word and prefixes are listed explicitly: otherwise harmless words such as
``страхуй`` (insure) or ``себе`` (oneself) would match.

Keys are ``(language, category)``. Categories: ``obscene`` (swear words, slurs) and ``rude``
(insults and vulgar words that are not swearing).
"""

from __future__ import annotations

CYRILLIC: dict[tuple[str, str], list[str]] = {
    ("ru", "obscene"): [
        r"пизд",
        r"^(?:на|по|о|от|ни|до|за|рас|раз|под|вы|у|с|в|при|про|пере)?ху[йеяию]",
        r"^(?:на|по|ни)хер|^хер(?:ня|ни|ней|ню|ов|ово|а)?$",
        r"^(?:вы)?бля(?:$|[дт])",
        r"^(?:за|на|по|от|у|вы|до|раз|рас|съ|объ|об|под|пере|при|про|недо|долбо|долба|далбо|далба|мозго)?"
        r"еб(?:$|а|у|л|н|ы|и|е|о|ись|ет|ем|ук|ич)",
        r"^епт(?:а|ь)?$",
        r"^сук(?:а|и|у|ой|ам|ами|ах|е|ин|ина|ины|ин[оа]?)$|^сучк|^сучар",
        r"^муд(?:ак|ил|ач|озвон|ень)",
        r"^пид(?:ор|ар|р)|^педик(?:$|и$|а$|ов$)|^педераст",
        r"залуп",
        r"^г[ао]ндон",
        r"^шлюх|^шалав",
        r"^(?:за|по|на|от|раз)?дроч",
        r"^манд(?:а|у|ой|е|ы)$",
    ],
    ("ru", "rude"): [
        r"^дебил|^ублюд|^мраз(?:ь|и|ью)$|^урод(?:$|ы$|ина|ец|ов$)|^идиот|^говн|^дерьм|^жоп|^твар(?:ь|и)$",
        r"^гнид|^падл|^сволоч|^лох(?:$|и$|ов$|у$|ам$)|^чмо(?:$|ш)",
    ],
    ("uz", "obscene"): [
        r"^жалаб",
        r"^[кқ]анжи[кқ]",
        r"^сик(?:иб|ди|ай|аман|тир|иш)",
        r"^(?:[кқ][уў]то[кқ]|кутак|котак)",
        r"^далба[йе]",
    ],
    ("uz", "rude"): [
        r"^[хҳ]ароми$",
        r"^итвачча",
        r"^падарла[ъ]?нат",
    ],
}

LATIN: dict[tuple[str, str], list[str]] = {
    ("en", "obscene"): [
        r"^(?:mother|motha)?f+u*c+k",
        r"(?:^|bull|horse|dip)shit(?!ake)",  # not "shiitake" (repeated letters are squeezed)
        r"^bitch",
        r"^cunt",
        r"^dick(?:$|s$|head)",
        r"^whore",
        r"^slut",
        r"^wank(?!el)",  # not the Wankel engine
        r"^twat",
        r"^fag(?:$|s$|got)",
        r"^nigg",
    ],
    ("en", "rude"): [
        r"^ass(?:hole)?$|^arsehole",
        r"^bastard",
        r"^retard(?:$|s$|ed$)",  # not "retardant"
    ],
    # Russian swearing written in Latin letters
    ("ru", "obscene"): [
        r"^bl[iy]a(?:$|t|d)",
        r"pizd",
        r"^(?:na|po|ni)(?:h|x)u[yij]",
        r"^(?:h|x)u[yij](?:$|n)",
        r"^suka$",
        r"^(?:za|na|po|vy|do)?eb(?:at|an|al|u|lo|nu)",  # not "ebay", not "ebook"
        r"^mudak",
        r"^pid[oa]r",
    ],
    # Uzbek Latin; apostrophes are removed before matching (qo'taq -> qotaq).
    # "sikka" (coin) and "jalb" (attract) are not swearing.
    ("uz", "obscene"): [
        r"^jalab",
        r"^qanjiq|^kanjik",
        r"^sik(?:ib|di|ay|aman|tir|ish)",
        r"^qotaq|^kotak",
        r"^dalbay|^dalbaeb",
    ],
    ("uz", "rude"): [
        r"^haromi$",
        r"^itvachcha",
        r"^padarlanat",
    ],
}

# Full forms that masked words are compared with: "х*й", "б**ть", "f*ck"
MASKED: dict[tuple[str, str], tuple[str, ...]] = {
    ("ru", "obscene"): (
        "хуй",
        "хуя",
        "хуе",
        "хуйня",
        "нахуй",
        "похуй",
        "пизда",
        "пиздец",
        "блядь",
        "блять",
        "бля",
        "ебать",
        "ебал",
        "ебаный",
        "заебал",
        "сука",
        "суки",
        "мудак",
        "пидор",
    ),
    ("en", "obscene"): ("fuck", "fucking", "shit", "bitch", "cunt"),
}
