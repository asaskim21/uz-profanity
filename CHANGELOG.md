# Changelog

## 0.1.0 — unreleased

First version.

- `find`, `contains`, `censor`, `matches` for Uzbek (Latin and Cyrillic), Russian and English text.
- `ProfanityFilter` with `languages`, `categories`, `extra_patterns` and `allow_words`.
- Catches separators, stretched letters, Latin/Cyrillic look-alikes, digits, masks, fullwidth and
  zero-width characters, all forms of the Uzbek apostrophe.
- `uz_profanity.aiogram.HasProfanity` filter for aiogram 3.
