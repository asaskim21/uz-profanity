# uz-profanity

**Oʻzbekcha** (lotin va kirill), **ruscha** va **inglizcha** matnlar uchun soʻkinish soʻzlari filtri.
Oʻzbekistondagi chatlar va Telegram botlar uchun yaratilgan: bitta xabarda koʻpincha uchala til aralash
boʻladi, soʻkinish esa `х.у.й`, `б**ть`, `qoʻtaq` yoki kirill `с` harfli `fuсk` koʻrinishida yashiriladi.

[English](README.md) · [Русский](README.ru.md)

- Hech qanday bogʻliqlik yoʻq, Python 3.10+.
- Yashirilgan soʻzlarni topadi: ajratuvchilar (`х.у.й`, `х у й`), choʻzilgan harflar (`хууууй`),
  kirill oʻrniga lotin harflari va raqamlar (`xуй`, `6лять`) va aksincha (`fuсk`), yulduzchalar (`х*й`, `f*ck`),
  koʻrinmas belgilar, oʻzbek apostrofining barcha shakllari (`o'`, `oʻ`, `o‘`, ``o` ``).
- Oddiy soʻzlarga tegmaydi: `sikka`, `jalb`, `koʻtarish`, `harom`, `страхуй`, `Scunthorpe`.
- [aiogram 3](https://github.com/aiogram/aiogram) uchun tayyor filtr.

## Oʻrnatish

```bash
pip install "uz-profanity @ git+https://github.com/asaskim21/uz-profanity"
# aiogram filtri bilan:
pip install "uz-profanity[aiogram] @ git+https://github.com/asaskim21/uz-profanity"
```

## Foydalanish

```python
import uz_profanity

uz_profanity.contains("Assalomu alaykum!")       # False
uz_profanity.find("Сука, это х.у.й и qo'taq")   # ['Сука', 'х.у.й', "qo'taq"]
uz_profanity.censor("ну х у й же")               # 'ну * * * же'
```

Sozlamalar `ProfanityFilter` orqali: tillar (`languages`), turlar (`categories`: `obscene` — soʻkinish,
`rude` — haqorat), oʻz shablonlaringiz (`extra_patterns`) va istisno soʻzlar (`allow_words`).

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

Boshqalarning xabarlarini oʻchirish uchun bot guruhda «Xabarlarni oʻchirish» huquqiga ega admin boʻlishi kerak.

## Cheklovlar

- Filtr kontekstni tushunmaydi. Bunday soʻzlar uchun `allow_words` bor.
- Oʻzbekcha roʻyxat hozircha qisqa. Filtr oʻtkazib yuboradigan soʻzlarni yoki notoʻgʻri ushlaydigan oddiy
  soʻzlarni bilsangiz, [issue oching](https://github.com/asaskim21/uz-profanity/issues) — bu eng foydali yordam.
- Har qanday filtrni aylanib oʻtish mumkin: bu moderatsiyaga yordamchi, uning oʻrnini bosmaydi.

[Claude Code](https://claude.com/claude-code) yordamida yaratilgan; kod va soʻzlar roʻyxatini muallif tekshiradi.

Litsenziya — [MIT](LICENSE).
