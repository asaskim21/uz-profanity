import pytest

import uz_profanity
from uz_profanity import ProfanityFilter

# (text, language, category) of the first match
PROFANE = [
    # Russian
    ("иди нахуй", "ru", "obscene"),
    ("Хуй знает", "ru", "obscene"),
    ("это пиздец", "ru", "obscene"),
    ("блять, опять", "ru", "obscene"),
    ("БЛЯДЬ", "ru", "obscene"),
    ("заебал уже", "ru", "obscene"),
    ("ты долбоёб", "ru", "obscene"),
    ("ёбаный бот", "ru", "obscene"),
    ("ёпта", "ru", "obscene"),
    ("сука", "ru", "obscene"),
    ("сучка", "ru", "obscene"),
    ("мудак", "ru", "obscene"),
    ("пидор", "ru", "obscene"),
    ("охуеть", "ru", "obscene"),
    ("нихуя не работает", "ru", "obscene"),
    ("похер", "ru", "obscene"),
    ("херня какая-то", "ru", "obscene"),
    ("уебок", "ru", "obscene"),
    ("гондон", "ru", "obscene"),
    ("залупа", "ru", "obscene"),
    ("выблядок", "ru", "obscene"),
    ("шлюха", "ru", "obscene"),
    ("дебил", "ru", "rude"),
    ("ты урод", "ru", "rude"),
    ("мразь", "ru", "rude"),
    ("говно ваш бот", "ru", "rude"),
    ("жопа", "ru", "rude"),
    # Russian written in Latin letters
    ("blyat", "ru", "obscene"),
    ("nahuy", "ru", "obscene"),
    ("pizdec", "ru", "obscene"),
    ("suka", "ru", "obscene"),
    # English
    ("fuck you", "en", "obscene"),
    ("fucking bot", "en", "obscene"),
    ("shit", "en", "obscene"),
    ("bullshit", "en", "obscene"),
    ("bitch", "en", "obscene"),
    ("motherfucker", "en", "obscene"),
    ("you dick", "en", "obscene"),
    ("asshole", "en", "rude"),
    ("bastard", "en", "rude"),
    # Uzbek, Latin
    ("jalab", "uz", "obscene"),
    ("qanjiq", "uz", "obscene"),
    ("qo'taq", "uz", "obscene"),
    ("dalbayob", "uz", "obscene"),
    ("haromi", "uz", "rude"),
    ("itvachcha", "uz", "rude"),
    # Uzbek, Cyrillic
    ("жалаб", "uz", "obscene"),
    ("қанжиқ", "uz", "obscene"),
    ("сикаман", "uz", "obscene"),
    ("қўтоқ", "uz", "obscene"),
    ("ҳароми", "uz", "rude"),
]

# Ways people hide swear words
OBFUSCATED = [
    "х.у.й",
    "х у й",
    "х-у-й",
    "хуууууй",
    "ссука",
    "xуй",  # Latin x
    "6лять",  # digit instead of a letter
    "e6ать",
    "пи3дец",
    "cyka",  # all Latin, reads as Russian
    "с*ка",
    "б**ть",
    "х*й",
    "f*ck",
    "fuсk",  # Cyrillic с inside an English word
    "sh1t",
    "$hit",
    "ｆｕｃｋ",  # fullwidth letters
    "х​уй",  # zero-width space inside
    "х­уй",  # soft hyphen inside
    "х̶у̶й̶",  # combining strikethrough
    "qoʻtaq",  # Uzbek modifier letter turned comma
    "qo‘taq",
    "qo`taq",
    "ПиЗдЕц",
]

# Texts that must stay clean: many contain a swear root inside a normal word
CLEAN = [
    # Russian
    "Здравствуйте! Чем могу помочь?",
    "Страхуй себя от потери данных",
    "Застрахуйте машину",
    "Оскорблять никого не нужно",
    "Употреблять и употребление",
    "Передайте тебе и себе спасибо",
    "Небо голубое, хлеб свежий",
    "Колебания и колебаться",
    "Корабля нет, два рубля",
    "Команда разработчиков",
    "Мудрый совет",
    "Учебник и учебный план",
    "Гребень и гребля",
    "Проект запущен",
    "Побег из тюрьмы",
    "Мандарин, мандат и командир",
    "Педикюр",
    "Сукно и сукровица",
    "Херсон и херувим",
    "Лохматый кот",
    "Уродливый шрифт",
    "Идиома",
    "Творог",
    "Ребята, ждём",
    "Требовать возврат",
    "Бляха на ремне",
    "Шлюз открыт",
    "Гондола в Венеции",
    "Пиджак и брюки",
    "Хулиган и художник",
    "Хуан из Испании",
    "Чмоки, до связи",
    "по-хорошему, кто-нибудь",
    "Это выглядит как ошибка, отправьте ссылку ещё раз",
    "Хорошо, пришлите видео до 500 МБ",
    # English
    "Hello, how can I help?",
    "Scunthorpe United",
    "Dickens novel",
    "eBay and ebook",
    "Assessment passed",
    "Classic bass and assume",
    "Shiitake mushrooms",
    "Wankel engine",
    "Fire retardant",
    "Bitcoin price",
    "Fukuoka trip",
    # Uzbek
    "Assalomu alaykum! Qanday yordam bera olaman?",
    "Xuddi shunday, rahmat",
    "Bu sikka emas",
    "Jalb qilish",
    "Ko'tarish kerak",
    "Sikl va siklon",
    "Bu harom",
    "Padar va ona",
    "Ассалому алайкум, ёрдам керакми?",
    "Кўтариш",
    "Жалб қилиш",
    "Ҳаром",
    # numbers, links
    "Отправьте https://youtu.be/abc-def_123",
    "3.14 и 306 и 2026 и 455",
    "a 4 5 5",
    "",
    "   ",
]


@pytest.mark.parametrize(("text", "language", "category"), PROFANE)
def test_profane_words_are_found(text: str, language: str, category: str) -> None:
    found = uz_profanity.matches(text)
    assert found, text
    assert (found[0].language, found[0].category) == (language, category)


@pytest.mark.parametrize("text", OBFUSCATED)
def test_hidden_swear_words_are_found(text: str) -> None:
    assert uz_profanity.contains(text)


@pytest.mark.parametrize("text", CLEAN)
def test_clean_text_is_not_reported(text: str) -> None:
    assert uz_profanity.find(text) == []


def test_none_is_clean() -> None:
    assert uz_profanity.find(None) == []
    assert not uz_profanity.contains(None)
    assert uz_profanity.matches(None) == []


def test_find_returns_words_as_written_without_repeats() -> None:
    assert uz_profanity.find("Сука, сука и х.у.й!") == ["Сука", "х.у.й"]


def test_matches_have_positions() -> None:
    text = "Это пиздец, сука"
    (first, second) = uz_profanity.matches(text)
    assert text[first.start : first.end] == first.text == "пиздец"
    assert (second.start, second.end, second.word) == (12, 16, "сука")


def test_spaced_letters_are_one_match() -> None:
    (m,) = uz_profanity.matches("ну х у й же")
    assert (m.text, m.word) == ("х у й", "хуй")


def test_spaced_letters_do_not_join_across_lines() -> None:
    assert not uz_profanity.contains("х\nу\nй")


def test_normalize() -> None:
    assert uz_profanity.normalize("Х.У.Й") == "хуй"
    assert uz_profanity.normalize("Ёлка") == "елка"
    assert uz_profanity.normalize("qoʻtaq") == "qotaq"


def test_languages_option() -> None:
    english_only = ProfanityFilter(languages=["en"])
    assert english_only.contains("fuck")
    assert not english_only.contains("сука")
    assert not english_only.contains("jalab")


def test_categories_option() -> None:
    obscene_only = ProfanityFilter(categories=["obscene"])
    assert obscene_only.contains("сука")
    assert not obscene_only.contains("дебил")
    assert not obscene_only.contains("idiot bastard")


def test_extra_patterns() -> None:
    f = ProfanityFilter(extra_patterns=[r"^спам", r"^casino"])
    (m,) = f.matches("Тут сп.ам")
    assert (m.word, m.language, m.category) == ("спам", "custom", "custom")
    assert f.contains("CASINO")


def test_allow_words() -> None:
    f = ProfanityFilter(allow_words=["Сука"])
    assert not f.contains("сука")
    assert f.contains("пиздец")


def test_unknown_options_are_rejected() -> None:
    with pytest.raises(ValueError):
        ProfanityFilter(languages=["kz"])
    with pytest.raises(ValueError):
        ProfanityFilter(categories=["mild"])
