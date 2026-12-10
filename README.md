# uz-profanity

[![CI](https://github.com/asaskim21/uz-profanity/actions/workflows/ci.yml/badge.svg)](https://github.com/asaskim21/uz-profanity/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Profanity filter for **Uzbek** (Latin and Cyrillic), **Russian** and **English** text.
Made for chats and Telegram bots in Uzbekistan, where one message often mixes all three languages
and swear words are disguised as `х.у.й`, `б**ть`, `qoʻtaq` or `fuсk` with a Cyrillic `с`.

[Русский](README.ru.md) · [Oʻzbekcha](README.uz.md)

- No dependencies, pure Python 3.10+.
- Finds disguised words: separators (`х.у.й`, `х у й`), stretched letters (`хууууй`), Latin letters and digits
  instead of Cyrillic ones (`xуй`, `6лять`), and the reverse (`fuсk`), masks (`х*й`, `f*ck`),
  fullwidth letters, zero-width characters, all forms of the Uzbek apostrophe (`o'`, `oʻ`, `o‘`, ``o` ``).
- Leaves normal words alone: `страхуй`, `употреблять`, `мандарин`, `Scunthorpe`, `shiitake`, `sikka`, `jalb`.
- A ready-made filter for [aiogram 3](https://github.com/aiogram/aiogram).

## Install

```bash
pip install "uz-profanity @ git+https://github.com/asaskim21/uz-profanity"
# with the aiogram filter:
pip install "uz-profanity[aiogram] @ git+https://github.com/asaskim21/uz-profanity"
```

## Usage

```python
import uz_profanity

uz_profanity.contains("Assalomu alaykum!")       # False
uz_profanity.find("Сука, это х.у.й и qo'taq")   # ['Сука', 'х.у.й', "qo'taq"]
uz_profanity.censor("ну х у й же")               # 'ну * * * же'
```

`find` returns the words as they are written in the text. `matches` also gives positions, language and category:

```python
>>> uz_profanity.matches("Это пиздец")
[Match(start=4, end=10, text='пиздец', word='пиздец', language='ru', category='obscene')]
```

### Options

```python
from uz_profanity import ProfanityFilter

f = ProfanityFilter(
    languages=["uz", "ru"],          # default: "ru", "uz", "en"
    categories=["obscene"],          # "obscene" (swear words, slurs) and/or "rude" (insults: "дебил", "idiot")
    extra_patterns=[r"^casino"],     # your own regular expressions, matched against each normalized word
    allow_words=["Ебург"],           # words that are never reported (slang for Yekaterinburg)
)
f.contains("дебил")   # False: "rude" is switched off
```

### aiogram

```python
from aiogram import F, Router
from aiogram.types import Message
from uz_profanity.aiogram import HasProfanity

router = Router()


@router.message(F.chat.type.in_({"group", "supergroup"}), HasProfanity())
async def delete_profanity(message: Message, profanity: list[str]) -> None:
    await message.delete()
```

The handler gets the found words in `profanity`. Pass a configured filter with `HasProfanity(ProfanityFilter(...))`.
To delete other people's messages, the bot must be a group admin with the "Delete messages" right.

## How it works

Each word is normalized (lowercase, `ё` → `е`, separators and invisible characters removed) and matched against
word **roots**, not a list of words: a Russian swear word has hundreds of forms. Roots are anchored to the start
of the word and prefixes are listed explicitly, so `страхуй` (insure) or `себе` (oneself) are not swearing.
Latin look-alikes are mapped to Cyrillic for Cyrillic roots and back for Latin ones.

## Limitations

- It does not understand context: `сука` in a story about a dog is reported too. Use `allow_words` for such cases.
- The Uzbek list is short. If you know words that are missed, or normal words that are reported,
  please [open an issue](https://github.com/asaskim21/uz-profanity/issues) — that is the most useful contribution.
- A filter can be bypassed by a determined user; use it to keep chats clean, not as the only moderation.

## Development

```bash
uv sync
uv run pytest
uv run ruff check . && uv run mypy
```

Roots live in [`src/uz_profanity/_patterns.py`](src/uz_profanity/_patterns.py).
Every new root needs tests: a profane example and normal words that contain the same letters.

Developed with the help of [Claude Code](https://claude.com/claude-code); the code and the word lists are
reviewed and tested by the maintainer.

## License

[MIT](LICENSE)
