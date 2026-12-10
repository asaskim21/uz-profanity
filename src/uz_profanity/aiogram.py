"""Filter for aiogram 3: ``pip install "uz-profanity[aiogram]"``.

.. code-block:: python

    from aiogram import F, Router
    from aiogram.types import Message
    from uz_profanity.aiogram import HasProfanity

    router = Router()

    @router.message(F.chat.type.in_({"group", "supergroup"}), HasProfanity())
    async def delete_profanity(message: Message, profanity: list[str]) -> None:
        await message.delete()

The handler receives the found words in the ``profanity`` argument.
The bot needs the "Delete messages" admin right to delete other users' messages.
"""

from __future__ import annotations

from typing import Any

from aiogram.filters import Filter
from aiogram.types import Message

from uz_profanity import _default
from uz_profanity._filter import ProfanityFilter


class HasProfanity(Filter):
    """Passes messages whose text or caption has profane words.

    :param profanity_filter: a configured :class:`~uz_profanity.ProfanityFilter`;
        by default all languages and categories are checked.
    """

    def __init__(self, profanity_filter: ProfanityFilter | None = None) -> None:
        self.profanity_filter = profanity_filter or _default

    async def __call__(self, message: Message) -> bool | dict[str, Any]:
        text = message.text or message.caption
        words = self.profanity_filter.find(text)
        if not words:
            return False
        return {"profanity": words}
