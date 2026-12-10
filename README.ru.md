# uz-profanity

Фильтр мата для текста на **узбекском** (латиница и кириллица), **русском** и **английском**.
Сделан для чатов и Telegram-ботов в Узбекистане: в одном сообщении часто смешаны все три языка,
а мат маскируют под `х.у.й`, `б**ть`, `qoʻtaq` или `fuсk` с русской `с`.

[English](README.md) · [Oʻzbekcha](README.uz.md)

- Без зависимостей, Python 3.10+.
- Ловит замаскированный мат: разделители (`х.у.й`, `х у й`), растянутые буквы (`хууууй`), латиницу и цифры
  вместо кириллицы (`xуй`, `6лять`) и наоборот (`fuсk`), звёздочки (`х*й`, `f*ck`), широкие символы,
  невидимые символы, все виды узбекского апострофа (`o'`, `oʻ`, `o‘`, ``o` ``).
- Не трогает обычные слова: `страхуй`, `употреблять`, `мандарин`, `Scunthorpe`, `sikka`, `jalb`.
- Готовый фильтр для [aiogram 3](https://github.com/aiogram/aiogram).

## Установка

```bash
pip install "uz-profanity @ git+https://github.com/asaskim21/uz-profanity"
# с фильтром для aiogram:
pip install "uz-profanity[aiogram] @ git+https://github.com/asaskim21/uz-profanity"
```

## Как пользоваться

```python
import uz_profanity

uz_profanity.contains("Assalomu alaykum!")       # False
uz_profanity.find("Сука, это х.у.й и qo'taq")   # ['Сука', 'х.у.й', "qo'taq"]
uz_profanity.censor("ну х у й же")               # 'ну * * * же'
```

Настройки — через `ProfanityFilter`: языки (`languages`), категории (`categories`: `obscene` — мат,
`rude` — оскорбления вроде «дебил»), свои шаблоны (`extra_patterns`) и слова-исключения (`allow_words`).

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

Чтобы удалять чужие сообщения, бот должен быть админом группы с правом «Удалять сообщения».

## Ограничения

- Контекст фильтр не понимает: «сука» в рассказе про собаку тоже найдётся. Для таких слов есть `allow_words`.
- Узбекский список пока короткий. Если знаете слова, которые фильтр пропускает, или обычные слова, которые
  он ловит, — [напишите в issues](https://github.com/asaskim21/uz-profanity/issues). Это самая полезная помощь.
- Упорный пользователь может обойти любой фильтр: это помощник модерации, а не замена ей.

Сделано с помощью [Claude Code](https://claude.com/claude-code); код и списки слов проверяет автор.

Лицензия — [MIT](LICENSE).
