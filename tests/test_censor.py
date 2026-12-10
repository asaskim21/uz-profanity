import uz_profanity
from uz_profanity import ProfanityFilter


def test_censor_replaces_each_character() -> None:
    assert uz_profanity.censor("Это пиздец, сука!") == "Это ******, ****!"


def test_censor_keeps_spaces_inside_spaced_words() -> None:
    assert uz_profanity.censor("ну х у й же") == "ну * * * же"


def test_censor_covers_separators() -> None:
    assert uz_profanity.censor("x.у.й и qo'taq") == "***** и ******"


def test_censor_mask() -> None:
    assert uz_profanity.censor("shit happens", mask="#") == "#### happens"


def test_censor_leaves_clean_text_alone() -> None:
    text = "Assalomu alaykum! Страхуй себя."
    assert uz_profanity.censor(text) == text


def test_censor_empty() -> None:
    assert uz_profanity.censor("") == ""


def test_censor_with_configured_filter() -> None:
    f = ProfanityFilter(categories=["obscene"])
    assert f.censor("дебил и сука") == "дебил и ****"
