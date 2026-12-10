import asyncio
from datetime import datetime, timezone

import pytest

pytest.importorskip("aiogram")

from aiogram.types import Chat, Message

from uz_profanity import ProfanityFilter
from uz_profanity.aiogram import HasProfanity


def make_message(text: str | None = None, caption: str | None = None) -> Message:
    return Message(
        message_id=1,
        date=datetime.now(timezone.utc),
        chat=Chat(id=-100, type="supergroup"),
        text=text,
        caption=caption,
    )


def run(filter_: HasProfanity, message: Message) -> object:
    return asyncio.run(filter_(message))


def test_text_with_profanity_passes_with_words() -> None:
    assert run(HasProfanity(), make_message("ну ты и сука")) == {"profanity": ["сука"]}


def test_caption_is_checked() -> None:
    assert run(HasProfanity(), make_message(caption="qo'taq")) == {"profanity": ["qo'taq"]}


def test_clean_message_does_not_pass() -> None:
    assert run(HasProfanity(), make_message("Assalomu alaykum")) is False


def test_message_without_text_does_not_pass() -> None:
    assert run(HasProfanity(), make_message()) is False


def test_configured_filter() -> None:
    only_english = HasProfanity(ProfanityFilter(languages=["en"]))
    assert run(only_english, make_message("сука")) is False
    assert run(only_english, make_message("shit")) == {"profanity": ["shit"]}
