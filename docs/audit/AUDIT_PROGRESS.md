# Audit jarayoni — AUDIT_PROGRESS

Texnik topshiriq: [docs/MASTER_PROMPT.md](../MASTER_PROMPT.md). Doimiy qoidalar: [CLAUDE.md](../../CLAUDE.md).

Bu fayl auditning yagona «jurnali». Har bir bajarilgan vazifa shu yerga yoziladi, shuning uchun keyingi sessiya ishni shu fayl bo‘yicha davom ettira oladi (MASTER PROMPT, 21-band).

## Boshlang‘ich holat (2026-12-11)

| Ko‘rsatkich | Qiymat |
|---|---|
| Boshlang‘ich commit (`main`) | `028fa3d0f83443eb3dcf5bfe6736bf780bb6c6d6` |
| Ish branchi | `audit/international-quality-upgrade` (`main` dan) |
| Repozitoriyadagi fayllar | 2116 (shundan `audio/` 1895, `vendor/` 56) |
| HTML sahifalar | 129, ichki havolalar 3502, xato 0 (`tools/check_pages.py`) |
| Ma’ruzalar | 27: KaTeX formulalari 1730 (66 ta alohida + 1664 ta matn ichida), ishlangan misollar 54, test savollari 270, blits-savollar 135 |
| Laboratoriya | Kirish sahifasi (39 formula) va 29 ta ish (33 mashg‘ulot): 619 formula, 29 ta Python kodi |
| 2D simulyatorlar | 36 ta (`js/sims.js`), ovozli namoyish qadamlari 118 ta (`gen/tours.py`) |
| 3D modellar | 29 ta sahifa (`*-modellari.html`), ma’ruzalardagi ovozli namoyish qadamlari 414 ta |
| Lug‘at / mustaqil ta’lim | 141 atama / 45 mavzu |
| Ovoz | 1894 ta MP3, `uz-UZ-SardorNeural`. 2026-12-11 dagi jonli tekshiruv: 65 sahifadagi 2332 ta nutq matnining (takrorlar bilan) hammasida MP3 bor |
| Build | `python gen/build.py .` → OK: 27 ma’ruza, 29 laboratoriya ishi |

## Bosqichlar

| № | Bosqich (MASTER PROMPT bandi) | Holat |
|---|---|---|
| 0 | Repozitoriy tahlili, branch, MASTER_PROMPT, CLAUDE.md, README havolalari (18) | bajarildi |
| 1 | Xalqaro benchmarking va standartlarning amaldagi tahrirlari (4) | jarayonda |
| 2 | Ilmiy ekspertiza: ma’ruzalar, formulalar, misollar, testlar (6, 12) | jarayonda |
| 3 | Simulyatsiyalar va 3D modellar validatsiyasi (7, 8) | jarayonda |
| 4 | Laboratoriyalar: GUM, Python kodlari (11) | jarayonda |
| 5 | Ovoz va audio tizimi auditi (9) | kutilmoqda |
| 6 | Pedagogik ekspertiza (10) | kutilmoqda |
| 7 | Dasturiy audit, xavfsizlik, tezlik (14) | kutilmoqda |
| 8 | Kamchiliklarni tuzatish (17) | kutilmoqda |
| 9 | Avtomatik testlar va GitHub Actions (15) | kutilmoqda |
| 10 | Hisobotlar va 100 ballik baho (16, 20) | kutilmoqda |
| 11 | README, Pull Request (18) | kutilmoqda |

## Jurnal

### 2026-12-11 — 0-bosqich

- `audit/international-quality-upgrade` branchi `main` dagi `028fa3d` dan yaratildi.
- MASTER PROMPT va bajarish buyrug‘i o‘zgarishsiz `docs/MASTER_PROMPT.md` ga saqlandi.
- `CLAUDE.md` yaratildi. Oldin bunday fayl yo‘q edi.
- README ga texnik topshiriq va audit hujjatlariga havolalar qo‘shildi; mavjud matn o‘zgarmadi.
- Tekshiruv: build OK, `tools/check_pages.py` 0 xato.

## Keyingi sessiya uchun

Ish to‘xtab qolsa, shu fayldagi «Bosqichlar» jadvalidan holati «kutilmoqda» yoki «jarayonda» bo‘lgan birinchi bosqichdan davom eting.
