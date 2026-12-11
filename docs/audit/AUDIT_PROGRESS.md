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
| 1 | Xalqaro benchmarking va standartlarning amaldagi tahrirlari (4) | bajarildi |
| 2 | Ilmiy ekspertiza: ma’ruzalar, formulalar, misollar, testlar (6, 12) | bajarildi |
| 3 | Simulyatsiyalar va 3D modellar validatsiyasi (7, 8) | bajarildi |
| 4 | Laboratoriyalar: GUM, Python kodlari (11) | bajarildi; GUM qisman (LAB-26 ochiq) |
| 5 | Ovoz va audio tizimi auditi (9) | bajarildi; odam tinglamagan |
| 6 | Pedagogik ekspertiza (10) | bajarildi; PED-01, PED-02 ochiq |
| 7 | Dasturiy audit, xavfsizlik, tezlik (14) | bajarildi; PERF-01 ochiq |
| 8 | Kamchiliklarni tuzatish (17) | bajarildi |
| 9 | Avtomatik testlar va GitHub Actions (15) | bajarildi; CI Pull Request ochilganda ishga tushadi |
| 10 | Hisobotlar va 100 ballik baho (16, 20) | bajarildi |
| 11 | README, Pull Request (18) | bajarildi: branch push qilindi; Pull Request ochish havolasi berildi (`gh` yo‘q); `main` ga birlashtirish muallif roziligini kutadi |

## Jurnal

### 2026-12-11 — 0-bosqich

- `audit/international-quality-upgrade` branchi `main` dagi `028fa3d` dan yaratildi.
- MASTER PROMPT va bajarish buyrug‘i o‘zgarishsiz `docs/MASTER_PROMPT.md` ga saqlandi.
- `CLAUDE.md` yaratildi. Oldin bunday fayl yo‘q edi.
- README ga texnik topshiriq va audit hujjatlariga havolalar qo‘shildi; mavjud matn o‘zgarmadi.
- Tekshiruv: build OK, `tools/check_pages.py` 0 xato.

### 2026-12-11 — 1-bosqich: xalqaro taqqoslash

- QS 2027 va THE 2027 reytinglari, 10 ta resurs (MIT OCW, Stanford, Harvard, Cambridge, Oxford, ETH, Berkeley, PhET, OpenStax, Feynman Lectures) va 15 ta standartning amaldagi nashri rasmiy sahifalardan tekshirildi. Natija: [INTERNATIONAL_BENCHMARK.md](INTERNATIONAL_BENCHMARK.md).
- Ochilmagan sahifalar (HTTP 403: topuniversities.com, Harvard demonstratsiyalari, Feynman Lectures, iso.org) «tekshirilmadi» yoki «qisman» deb belgilandi.
- Topshiriqdagi taxmindan ikki farq chiqdi va brauzerda qayta tekshirildi:
  - OpenStax litsenziyasi CC BY-NC-SA 4.0; kitoblarni katta til modellarini o‘qitishda ishlatish taqiqlangan;
  - PhET ning CC BY 4.0 litsenziyasi faqat 2026-03-29 gacha chiqqan HTML simulyatsiyalarga tegishli.
- Loyiha 30 ta amaliyot bo‘yicha taqqoslandi: 7 tasi bor, 5 tasi audit davomida bajarildi, 14 tasi qisman, 4 tasi yo‘q.

### 2026-12-11 — 2-bosqich: ilmiy ekspertiza

- 27 ma’ruza, lug‘at, mustaqil ta’lim, laboratoriya kirish qismi va 29 ish, 36 ta 2D va 29 ta 3D model mavzu bo‘yicha 9 ta guruhga bo‘lib tekshirildi (MEX, MA, EL, OPT, LAB, SIM, 3DA, 3DB, 3DO).
- 116 ta topilma: 15 jiddiy, 92 kichik, 9 noaniq. 106 tasi qabul qilindi: 99 tasi taklif qilingan matn bilan, 7 tasi o‘zgartirib. 10 tasi asos bilan rad etildi.
- Tuzatishlar: `7ba9b8e`, `be4d846`, `400cc66`, `7c5448d`, `98a8f9d`, `a3d6d6e`. Har bir commitdan keyin build va `tests/` o‘tdi.

### 2026-12-11 — 3–4-bosqichlar: simulyatorlar, 3D modellar, laboratoriyalar

- 2D: 72 ta etalon hisobi, 118 namoyish qadami (`fbc2e93`, SIM-01…23).
- 3D: 354 fizik funksiya, 142 etalon hisobi, 414 qadam (`1d85a99`).
- Laboratoriyalar: 178 formula, 37 jadval qayta hisoblandi, 30 ta Python kodi bajarildi (`15226df`, LAB-01…24; `e950700`, LAB-25). Keyinroq lab 3D modellari ustidagi parallel ish yana 4 ta topilma berdi; qayta hisoblab tasdiqlandi va tuzatildi (`4cc69b4`, LAB-27…30).
- Ovoz (formulaning o‘qilishi): shtrix, yashirin ko‘paytma, yolg‘iz birliklar (`75a9b09`, TTS-10…12). 66 sahifaning nutq matnlari eski va yangi kod bilan to‘liq solishtirildi: 1894 noyob matndan 193 tasi o‘zgardi, 202 xil almashinuv ko‘rib chiqildi. Birinchi variantdagi 2 xato (indeksdagi `\text{}` bo‘linishi, matndagi «mg» → «milligramm») shu solishtiruvda topilib tuzatildi. Yangi `tests/test_tts_speech.py`: 21 holat. To‘liq pytest: 667 passed, 4 skipped. Formuladagi qavslar o‘qilmasligi ochiq qoldi (TTS-13). MP3 si yo‘q matnlar 81 → 259.
- `tests/test_sims_physics.py` (148 test, `3eb146b`). 028fa3d da: 116 o‘tdi, 32 xato. Xatolar bo‘yicha 7 ta tuzatish: `043704a`…`f825a12` (SIM-F1…F7). Yakunda 148/148 — Edge, Chromium, WebKit.

### 2026-12-11 — 5-bosqich: ovoz

- `normUz` tuzatildi: τ, shtrix, «+», birliklar ko‘paytmasi, °C, kd, sr (`19107ce`, TTS-01…06, 09).
- 65 sahifadagi nutq matnlari oldin va keyin solishtirildi: 38 ta noyob matn o‘zgardi, hammasi ko‘rib chiqildi. O‘qib bo‘lmaydigan belgi qoldig‘i 0.
- O‘sha bosqichda 81 ta, TTS-10…12 dan keyin jami 259 ta nutq matnining MP3 si yo‘q edi. `main` (5053ef5) birlashtirilgandan keyin yakuniy brauzer testida bu son 243 ta. Ular `main` ga birlashtirilgach `ovoz.yml` orqali yaratiladi (AUD-01). MP3 lar odam tomonidan tinglanmadi.

### 2026-12-11 — 6–7-bosqichlar: pedagogika, foydalanish imkoniyati, tezlik

- WCAG: A11Y-01…06 (`2a41a1c`, `b08c84b`); animatsiyani to‘xtatish va reduced-motion, A11Y-07 (`ca8020d`); qorong‘i mavzu kontrasti, A11Y-08 (`26dfcae`).
- Klaviatura va ekran o‘qish dasturlari uchun:
  - 3D model sahifalaridagi canvaslarga matnli nom, A11Y-09 (`60b862f`);
  - `koinot-modellari.html`: intro paytida ko‘rinmas panel fokusni olmaydi, A11Y-10 (`e4878c1`);
  - sarlavha: fokus yuqori qatordagi tugmalarda bo‘lsa, qator ko‘rinadi (WCAG 2.4.11), A11Y-11 (`aba095b`).
- CLS (sahifa siljishi):
  - «Tinglash» tugmasi shriftlardan keyin qo‘shiladi (`b4ef8ee`, PERF-02);
  - asosiy shriftlar oldindan yuklanadi (`95b297e`, PERF-03).
  - Natija: laboratoriya.html da 1366 px kenglikda CLS 0,21 → 0,001.
  - Yakuniy tekshiruvda protsessor band bo‘lganda CLS yana chiqdi (1920 px da 0,167): shrift birinchi chizilishgacha yuklanmay qolgan. Zaxira shriftlar Inter va Figtree o‘lchamiga moslandi (`size-adjust`), `2f12e3b`, PERF-04. Xuddi shu yuklamada 6 yuklashdan 4 tasida 0,16–0,17 edi → 6/6 da ≤ 0,009. Shriftlar yuklangandan keyingi joylashuv o‘zgarmadi: 8 sahifa × 3 o‘lcham, 2495 element, farq 0 px.
- Lighthouse mobil (3 marta, mediana, preload siz → bilan): lab1 87 → 94; boshqa sahifalarda farq tebranish ichida. Ma’ruza sahifalarida Performance < 90 (PERF-01 ochiq: render-blocking CSS va KaTeX ni brauzerda chizish).
  - Keyinroq aniqlandi: `lh_run.py` har ishga tushganda headless Edge ni yopmay qoldirgan. 01:58–02:50 dagi o‘lchovlar 1–8 ta shunday fon brauzeri ishlab turganda qilingan. A/B juftliklari navbatma-navbat o‘lchangani uchun nisbiy farq o‘rinli, lekin mutlaq ballar past chiqqan bo‘lishi mumkin. Yakuniy va boshlang‘ich Lighthouse o‘lchovlari bu brauzerlar to‘xtatilgandan keyin protsessor yuklamasi yozib borilgan holda qaytadan qilindi ([TEST_REPORT](TEST_REPORT.md)).
- Pedagogika: 13 komponentdan 11 tasi bor; alohida Hook va Reflection yo‘q (PED-02). Test izohlari qisqa (PED-01).

### 2026-12-11 — 9-bosqich: avtomatik testlar

- pytest to‘plami va Playwright brauzer testi, `.github/workflows/tests.yml` (`708784e`, `2e88a1b`, `1b1b60f`, `a4bb1b1`).
- Brauzer testiga qo‘shilgan bo‘limlar:
  - WebGL kontekstini yo‘qotish va tiklash, «Pauza» (`35effb3`, `0091f66`);
  - KaTeX (`7cbfedf`);
  - axe ikki mavzuda (`18d1adb`);
  - test savollari bo‘yicha ball hisoblash va klaviatura fokusi (`eb28051`, `0b5c48d`, `2f22211`).
- Test serverining ulanish navbati 5 dan 128 ga oshirildi va yo‘naltiruvchi sahifalarda manzil sahifa kutiladi (`418270e`, INF-02).
- Yakuniy natijalar: [TEST_REPORT.md](TEST_REPORT.md).

### 2026-12-11 — 10-bosqich: yakuniy tekshiruv

- Birinchi urinish (`2f22211`): pytest 646 o‘tdi, 4 o‘tkazib yuborildi; build va havolalar xatosiz. Edge brauzer testi 13 ta muammo ko‘rsatdi:
  - 10 ta `ERR_CONNECTION_REFUSED`: protsessor 100 % band, test serverining ulanish navbati (5) to‘lgan → INF-02;
  - lab14, lab32 da KaTeX: bu yo‘naltiruvchi sahifalar, tekshiruv manzil sahifa yuklanayotganda bajarilgan → INF-02;
  - laboratoriya.html 1920 px da CLS 0,167 — haqiqiy kamchilik → PERF-04.
- Yuklama manbalari: avvalgi Lighthouse o‘lchovlaridan qolib ketgan 11 ta headless Edge (119 jarayon, to‘xtatildi) va shu kompyuterda parallel ishlagan boshqa sessiyaning brauzer testlari (ularga tegilmadi). Protsessor yuklamasi har 15 soniyada yozib borildi.
- Birinchi urinish to‘xtatildi; yakuniy tekshiruv tuzatilgan `2f12e3b` commitida qaytadan boshlandi.
- Ikkinchi urinish (`2f12e3b`): pytest 646 o‘tdi, 4 o‘tkazib yuborildi; Edge va WebKit da 0 muammo, Chromium da 1 ta — mustaqil.html 360×740 da CLS 0,1198. Qayta o‘lchanganda u tinch protsessorda ham chiqdi (20 yuklashdan 19 tasida): JetBrains Mono yuklanguncha uning o‘rnida 9,1 % tor Consolas ishlatilardi → PERF-05.
- Boshlang‘ich holat (`028fa3d`) xuddi shu brauzer testi bilan o‘lchandi: Edge da 71 ta muammo.
- Ikkinchi urinishdan keyin kodga kirgan o‘zgarishlar: `4cc69b4` (LAB-27…30), `75a9b09` (TTS-10…12, `test_tts_speech.py`), `5ea782c` (CI).
- Audit davomida `main` ga boshqa sessiya 29 ta laboratoriya ishining 3D modelini qo‘shdi (`04ae0f6`, `e3fc863`, `5053ef5`). Pull Request konfliktsiz bo‘lishi uchun `main` audit branchiga birlashtirildi (`892c6e1`). Konflikt ikki manba qatorida bo‘ldi, ikkalasida audit tuzatishi qoldirildi. Testlar yangi sahifalarda ikki narsani topdi:
  - `test_constants.py` regexi hex rang kodini son deb o‘qirdi (INF-03, `cb674fa`);
  - 24-lab modelida μ₀ izohi CODATA 2018 bo‘yicha edi (3DL-01, `e9a4d56`).
- PERF-05 (`e2d71ab`): JetBrains Mono uchun o‘lchovga asoslangan zaxira shrift. Chromium da CLS 0,1198 → 0 (20/20), shriftlar yuklangach joylashuv o‘zgarmadi (16 806 element, farq 0 px).
- Uchinchi urinish (`e2d71ab`): pytest 841 o‘tdi, 4 o‘tkazib yuborildi; build va havolalar xatosiz (159 sahifa, 4005 havola); 2D simulyator fizikasi 148/148 va `test_tts_speech` 21/21 — Chromium va WebKit da. Brauzer testi: Edge 29, Chromium 30, WebKit 30 muammo.
  - 29 tasi uchala brauzerda bir xil: `main` dan kelgan 29 ta laboratoriya 3D modelida canvaslarga matnli nom yo‘q edi (WCAG 1.1.1). Ma’ruza modellaridagi (A11Y-09) skriptning aynan o‘zi qo‘shildi: A11Y-12, `da063e0`. Uch brauzerda 29 sahifa yuklanishda va har bir sahna almashgandan keyin tekshirildi: nomsiz canvas 0, JS xatosi 0.
  - Chromium: `namlik-modellari.html` da bitta shrift so‘rovi `ERR_NO_BUFFER_SPACE` (Windows tarmoq buferi to‘lgan, test muhiti). Shu sahifa qayta tekshirilganda xato yo‘q.
  - WebKit: lab14 (→ lab13) da 8-Tab dagi maydon 5,6 s dan keyin ham ekrandan tashqarida qoldi. Iz: WebKit Tab bilan yuklanmagan 3D iframe ga (`loading="lazy"`) kiradi, sahifani aylantirmaydi; keyingi Tab da silliq aylantirish iframe dagi 3D model yuklanayotganda sekinlashadi (bitta asosiy oqim). Alohida 4 marta takrorlanganda xato chiqmadi; model sahifalarida sahifani aylantiruvchi kod yo‘q. Test shartlari o‘zgartirilmadi.
- Muallif so‘rovi: annotatsiyada fan dasturi tuzuvchisi bitta (`6eb2642`). Muallif roziligi bilan `main` ga alohida chiqarildi (`0f8cd8f`), so‘ng audit branchiga birlashtirildi (`25c8bc2`, kod daraxti `da063e0` bilan bir xil).
- To‘rtinchi, yakuniy urinish `da063e0` da: pytest 841 o‘tdi, 4 o‘tkazib yuborildi; build va havolalar xatosiz (159 sahifa, 4005 havola). Brauzer testi (128 sahifa): Edge 0 muammo (1023 s), Chromium 0 muammo (1410 s), WebKit 2 muammo (1121 s). WebKit dagi 2 muammo — klaviatura (lab1, lab14 → lab13): 3D iframe dan keyingi kiritish maydoni ko‘rinish maydoniga chiqmadi; xuddi shu tekshiruv 5 martadan takrorlanganda 10/10 o‘tdi, sababi aniqlanmadi, topilma ochiq (A11Y-13, P3). Chromium va WebKit da 2D simulyator fizikasi 148/148, `test_tts_speech` 21/21 (ikkalasida bir xil). Nomsiz canvas 0, WebGL konteksti tiklanishi har brauzerda 58/58, CLS eng ko‘pi 0,0059; nutq: 2275 noyob matn, MP3 siz 243. Lighthouse: boshlang‘ich (`028fa3d`) va yakuniy holat navbatma-navbat o‘lchandi (mobil Performance (3 marta, mediana; `028fa3d` → yakuniy): index 98 → 97, kuchlar-modellari 98 → 98, lab1 80 → 90, laboratoriya 88 → 85, lecture1 71 → 78, lecture14 86 → 90, simulyatorlar 98 → 92. Desktop Performance (1 marta): lab1 89, lecture1 76, qolganlari 99–100. Accessibility 100; Best Practices 100; SEO 100 (mobil va desktop)). Natijalar: [TEST_REPORT.md](TEST_REPORT.md).
- Yakuniy natijalar tahlili: WebKit dagi klaviatura topilmasi xuddi shu tekshiruv bilan 5 martadan takrorlanganda qaytarilmadi (10/10), lekin yuklanmagan 3D iframe ga fokus WebKit da har safar ekrandan tashqarida qoldi. Kod va test o‘zgartirilmadi, topilma ochiq qoldirildi (A11Y-13, P3). Lighthouse da boshlang‘ich holatga nisbatan uchta pasayish bor: lab1 desktop 100 → 89 (`main` dan kelgan 3D sayohat iframe i), simulyatorlar mobil 98 → 92 va laboratoriya 88 → 85 (ehtimoliy sabab — CLS uchun shriftlarni oldindan yuklash, tasdiqlanmagan). Ular PERF-01 ga yozildi.

## Keyingi sessiya uchun

Ish to‘xtab qolsa, shu fayldagi «Bosqichlar» jadvalidan holati «kutilmoqda» yoki «jarayonda» bo‘lgan birinchi bosqichdan davom eting.
