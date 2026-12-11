# Test hisoboti — TEST_REPORT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 15- va 19-bandlar. Testlarning tavsifi: [tests/README.md](../../tests/README.md).

Yakuniy natijalar `da063e0` commitida olingan: sayt va testlardagi oxirgi o‘zgarish shu commitda. Undan keyingi commitlar faqat hujjatlarni (`docs/`, `README.md`, `CLAUDE.md`) o‘zgartiradi; `25c8bc2` — kod daraxti `da063e0` bilan bir xil bo‘lgan merge. Oldingi urinishlar va ular nega takrorlangani 4.1–4.2-bo‘limlarda.

## 1. Sinov muhiti

| Ko‘rsatkich | Qiymat |
|---|---|
| Kompyuter | Intel Core i7-11700K (8 yadro, 16 oqim), 15,9 GB RAM |
| Operatsion tizim | Windows 11 Pro 10.0.22621 |
| Python, pytest, NumPy | 3.13.14, 9.2.0, 2.5.5 |
| Playwright | 1.61.0 |
| Brauzerlar | Edge 158.0.4370.61, Chromium 149.0.7827.55, WebKit 26.5 |
| axe-core | 4.14.1 |
| Lighthouse | 13.8.0 (Node.js 22.24.0), Edge 158 headless |
| Veb-server | Python `http.server` (`/Umumiy-fizika/` yo‘li bilan, GitHub Pages kabi); Lighthouse uchun — gzip va `Cache-Control: max-age=600` |

Firefox lokal muhitda ishga tushmadi (Playwright: `BrowserType.launch: spawn UNKNOWN`), shuning uchun Firefox testlari faqat GitHub Actions da bajariladi (`.github/workflows/tests.yml`). Safari o‘rnida Playwright WebKit ishlatildi.

## 2. Umumiy natija

| To‘plam | Tekshiruvlar | O‘tdi | Xato | O‘tkazib yuborildi |
|---|---:|---:|---:|---:|
| pytest (`tests/`, Edge bilan) | 845 | 841 | 0 | 4 |
| `test_sims_physics.py` — Chromium | 148 | 148 | 0 | 0 |
| `test_sims_physics.py` — WebKit | 148 | 148 | 0 | 0 |
| `test_tts_speech.py` — Chromium | 21 | 21 | 0 | 0 |
| `test_tts_speech.py` — WebKit | 21 | 21 | 0 | 0 |
| Brauzer testi `e2e_browser.py` — Edge (tekshiruv turlari) | 12 | 12 | 0 | 0 |
| Brauzer testi `e2e_browser.py` — Chromium (tekshiruv turlari) | 12 | 12 | 0 | 0 |
| Brauzer testi `e2e_browser.py` — WebKit (tekshiruv turlari) | 12 | 11 | 1 | 0 |

`test_sims_physics.py` va `test_tts_speech.py` Edge da pytest to‘plami ichida bajariladi. Chromium va WebKit da ular alohida ishga tushirildi (CI dagi kabi).

Build: `OK: 27 ma'ruza, 29 laboratoriya ishi`. Ichki havolalar: `Sahifalar: 159, tekshirilgan havolalar: 4005, xato: 0`.

pytest da o‘tkazib yuborilgan testlar:
- 4 ta: `tests/test_static_html.py:156: message tinglovchisi yo‘q`. `postMessage` tinglovchisi bo‘lmagan fayllarda manba (origin) tekshiruvi qo‘llanmaydi.

## 3. pytest to‘plami

| Fayl | Testlar | Nimani tekshiradi |
|---|---:|---|
| `test_build.py` | 2 | `gen/build.py` qurgan HTML repozitoriyadagi bilan bir xil; ichki havolalar |
| `test_constants.py` | 1 (31 konstanta) | fizik konstantalar CODATA 2022 bilan |
| `test_content.py` | 6 | ma’ruza va laboratoriya bo‘limlari; 270 test savolining tuzilmasi, kaliti, izohi, takrorlanmasligi |
| `test_lab_code.py` | 29 | laboratoriya Python kodlari alohida jarayonda xatosiz bajariladi |
| `test_tts_rules.py` | 1 | ovozli matn qoidalari |
| `test_static_html.py` | 635 | WCAG ning statik qismi va xavfsizlik (`eval`, `postMessage` manbasi, aralash kontent, `rel=noopener`) |
| `test_audio_manifest.py` | 2 | `manifest.json` va MP3 fayllar mosligi |
| `test_sims_physics.py` | 148 | 36 ta 2D modelning ekrandagi natijasi analitik etalon bilan |
| `test_tts_speech.py` | 21 | formula va matnning nutqqa aylanishi: shtrix, yashirin ko‘paytma, indeks, birlik, izotop (uz, ru, en). |

## 4. Brauzer testi (yakuniy commit)

| Tekshiruv | Edge 158.0.4370.61 | Chromium 149.0.7827.55 | WebKit 26.5 |
|---|---|---|---|
| Sahifalar: konsol xatosi, 4xx/5xx | 128 sahifa — 0 muammo | 128 sahifa — 0 muammo | 128 sahifa — 0 muammo |
| KaTeX formulalari | 2 987 formula — 0 muammo | 2 987 formula — 0 muammo | 2 987 formula — 0 muammo |
| Nutq matnlari | 2 275 noyob matn; MP3 siz 243 — 0 muammo | 2 275 noyob matn; MP3 siz 243 — 0 muammo | 2 275 noyob matn; MP3 siz 243 — 0 muammo |
| 2D simulyatorlar (chegaraviy qiymat, 30/120 kadr/s) | 36 model — 0 muammo | 36 model — 0 muammo | 36 model — 0 muammo |
| 3D modellar: WebGL, kontekst tiklanishi, canvas nomi | 58 sahifa; kontekst tiklanishi 58/58; nomsiz canvas 0 — 0 muammo | 58 sahifa; kontekst tiklanishi 58/58; nomsiz canvas 0 — 0 muammo | 58 sahifa; kontekst tiklanishi 58/58; nomsiz canvas 0 — 0 muammo |
| Pauza va reduced-motion | 16 holat (8 model × 2 rejim) — 0 muammo | 16 holat (8 model × 2 rejim) — 0 muammo | 16 holat (8 model × 2 rejim) — 0 muammo |
| Ma’ruzadagi 3D ko‘prik | 27 ta 3D blok — 0 muammo | 27 ta 3D blok — 0 muammo | 27 ta 3D blok — 0 muammo |
| Bir vaqtda bitta ovoz | bitta ovoz qoidasi — 0 muammo | bitta ovoz qoidasi — 0 muammo | bitta ovoz qoidasi — 0 muammo |
| Moslashuvchanlik va CLS | 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,0014 — 0 muammo | 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,0059 — 0 muammo | 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,0000 — 0 muammo |
| axe-core (WCAG 2.2 A/AA) | 34 (sahifa × mavzu) — 0 muammo | 34 (sahifa × mavzu) — 0 muammo | 34 (sahifa × mavzu) — 0 muammo |
| Test savollari: ball hisoblash | 28 sahifa, 278 savol — 0 muammo | 28 sahifa, 278 savol — 0 muammo | 28 sahifa, 278 savol — 0 muammo |
| Klaviatura fokusi | 17 sahifa, 416 fokus qadami; skip-link 16/16 — 0 muammo | 17 sahifa, 416 fokus qadami; skip-link 16/16 — 0 muammo | 17 sahifa, 366 fokus qadami; skip-link 0/0 — **2 muammo** |
| **Jami muammolar** | **0** (17,0 daqiqa) | **0** (23,5 daqiqa) | **2** (18,7 daqiqa) |

Izohlar:

- **MP3 siz matnlar.** Ularning MP3 lari `main` ga birlashtirilgach `ovoz.yml` yaratadi. Shuning uchun bu holat sukut bo‘yicha xato hisoblanmaydi; tekshirish uchun `--strict-audio` bayrog‘i bor.
- **WebKit va havolalar.** WebKit, Safari kabi, Tab bilan havolalarga o‘tmaydi. Shu sababli u yerda «asosiy mazmunga o‘tish» havolasi tekshirilmaydi.
- **WebKit va klaviatura (A11Y-13).** WebKit dagi 2 ta muammo (lab1 va lab14 → lab13): 3D sayohat iframe idan keyingi kiritish maydoni aylantirish to‘xtashi va yana 1,5 s kutilgandan keyin ham ko‘rinish maydoniga chiqmagan. Undan oldingi qadamda WebKit Tab bilan hali yuklanmagan iframe ga kirgan va sahifani unga aylantirmagan: yakuniy testda 20 ta iframe fokusidan 5 tasi ekrandan tashqarida qoldi (test iframe fokusini baholamaydi). Xuddi shu tekshiruv (`FOCUS_JS`, 1366×768, o‘sha kutishlar) ikkala sahifada 5 martadan takrorlandi: 10/10 o‘tdi, iframe ga fokus esa 10/10 holda ekrandan tashqarida qoldi. Uchinchi urinishda ham lab14 da bir marta chiqqan (4.2). Sabab aniqlanmadi, test shartlari o‘zgartirilmadi; topilma ochiq (A11Y-13, P3). Edge va Chromium da kuzatilmadi.

### 4.1. Yakuniy tekshiruvning birinchi urinishi (`2f22211`)

Birinchi urinishda Edge brauzer testi 13 ta muammo ko‘rsatdi (57 daqiqa). Natija yashirilmadi; har bir muammo tahlil qilindi:

| Muammo | Soni | Sabab | Natija |
|---|---:|---|---|
| `pages`: `ERR_CONNECTION_REFUSED` | 10 | Test serverining ulanish navbati 5 ta edi. Protsessor 100 % band bo‘lgani uchun navbat to‘lib, Windows yangi ulanishlarni rad etgan. Yuklamani avvalgi Lighthouse o‘lchovlaridan qolib ketgan 11 ta headless Edge va shu kompyuterda parallel ishlagan boshqa sessiyaning brauzer testlari bergan | Test kamchiligi: navbat 128 ga oshirildi (`418270e`, INF-02); qolib ketgan brauzerlar to‘xtatildi |
| `katex`: lab14, lab32 da «chizilmagan ajratgich» | 2 | Bu yo‘naltiruvchi sahifalar (meta refresh), ularda formula yo‘q. Tekshiruv manzil sahifa (lab13, lab31) hali yuklanayotganda bajarilgan | Test kamchiligi: manzil sahifaning `load` hodisasi kutiladi (`418270e`) |
| `responsive`: laboratoriya.html, 1920 px, CLS 0,167 | 1 | Haqiqiy kamchilik. Protsessor band bo‘lganda shrift birinchi chizilishgacha tayyor bo‘lmaydi; zaxira shrift (Segoe UI) Inter dan 7 % tor, almashinuvda matn qayta bo‘linadi | Tuzatildi: o‘lchovga asoslangan zaxira shriftlar (`2f12e3b`, PERF-04). Xuddi shu yuklamada 6 yuklashdan 4 tasida 0,16–0,17 → 6/6 da ≤ 0,009 |

Shu sababli Chromium testi to‘xtatildi va yakuniy tekshiruv tuzatilgan commitda qaytadan bajarildi (yuqoridagi jadvallar). Yakuniy tekshiruvda protsessor yuklamasi har 15–20 soniyada yozib borildi (`cpu_log.csv`, `_Total` hisoblagichi): brauzer testlari (09:32:04–10:32:17, 228 o‘lchov): o‘rtacha 10 %, mediana 2 %, 80 % va undan yuqori — 1 ta o‘lchov; Lighthouse (10:32:17–10:41:06, 34 o‘lchov): o‘rtacha 4 %, mediana 3 %, 80 % va undan yuqori — 0 ta o‘lchov.

### 4.2. Ikkinchi (`2f12e3b`) va uchinchi (`e2d71ab`) urinishlar, ulardan keyingi o‘zgarishlar

Ikkinchi urinish `2f12e3b` commitida tinch protsessorda bajarildi. Natijalari:

| To‘plam | Natija |
|---|---|
| pytest (Edge) | 646 o‘tdi, 4 o‘tkazib yuborildi |
| Brauzer testi — Edge | 0 muammo (1249 s) |
| Brauzer testi — WebKit | 0 muammo (862 s) |
| Brauzer testi — Chromium | 1 muammo (1040 s): `responsive` mustaqil.html, 360×740, CLS 0,1198 (manbalar: `container`, `chip`, `chip`) |
| `test_sims_physics.py` — Chromium, WebKit | 148 / 148 o‘tdi |

Chromium dagi muammo yashirilmadi va qayta o‘lchab tahlil qilindi:

- `cls_diag` (Chromium, mustaqil.html, 360×740): `2f12e3b` da CLS 0,1198 — 20 yuklashdan 19 tasida (CPU ×1 va ×4, sovuq va iliq kesh, tinch protsessorda ham). Manba: JetBrains Mono kech yuklanganda chiplar qatori qayta bo‘linadi, chunki zaxira shrift (Windows da Consolas) 9,1 % tor.
- `main` birlashtirilgan, tuzatishsiz holatda (`892c6e1`) — 12 yuklashdan 11 tasida 0,1198. Tuzatish bilan (`e2d71ab`, PERF-05) — 20 yuklashning hammasida 0.
- Joylashuv solishtiruvi (Chromium, shriftlar yuklangandan keyin, 10 sahifa × 3 o‘lcham: 360, 1366, 1920 px): 16 806 element, farq 0 px — yakuniy ko‘rinish o‘zgarmadi.
- JetBrains Mono bloklanganda (zaxira shrift bilan chizish): eski zaxira bilan haqiqiy shriftdan farq 199 px gacha (mustaqil.html 360 px da 802 elementdan 772 tasi siljigan), yangi zaxira bilan ≤ 0,5 px, birinchi ekranda vertikal farq 0.

Shundan keyin kodga yana quyidagi o‘zgarishlar kirdi:

- `4cc69b4` — 4-, 22-, 24-, 26-laboratoriya ishlarida yaxlitlash va xatolik baholari (LAB-27…30);
- `75a9b09` — formulaning o‘qilishi: shtrix, yashirin ko‘paytma, indeksdagi matn, songa bog‘lanmagan birlik (TTS-10…12) va yangi `test_tts_speech.py`;
- `5ea782c` — CI: `test_tts_speech.py` brauzerli bosqichda bajariladi;
- `892c6e1` — `main` dagi o‘zgarishlar audit branchiga birlashtirildi: audit davomida boshqa sessiya qo‘shgan 29 ta laboratoriya 3D modeli (`04ae0f6`, `e3fc863`, `5053ef5`). Konflikt faqat ikki manba qatorida bo‘ldi (4- va 24-ishlar), ikkalasida ham audit tuzatishi (`4cc69b4`) qoldirildi; HTML sahifalar `gen/build.py` bilan qayta yig‘ildi;
- `e2d71ab` — JetBrains Mono uchun o‘lchovga asoslangan zaxira shrift (PERF-05).

Uchinchi urinish `e2d71ab` da bajarildi (08:14–09:14):

| To‘plam | Natija |
|---|---|
| pytest (Edge) | 841 o‘tdi, 4 o‘tkazib yuborildi |
| build va havolalar | xatosiz: 159 sahifa, 4005 havola |
| Brauzer testi — Edge | 29 muammo (1025 s) |
| Brauzer testi — Chromium | 30 muammo (1393 s) |
| Brauzer testi — WebKit | 30 muammo (1103 s) |
| `test_sims_physics.py`, `test_tts_speech.py` — Chromium, WebKit | 148 / 148, 21 / 21 o‘tdi |

- 29 tasi uchala brauzerda bir xil: `main` dan kelgan laboratoriya 3D modellarida canvaslarning matnli nomi yo‘q (A11Y-12). `da063e0` da tuzatildi. Uchta brauzerda 29 sahifa yuklanishda va har bir sahna (3–4 ta) almashgandan keyin tekshirildi: nomsiz canvas 0, JS xatosi 0.
- Chromium, `namlik-modellari.html`: bitta shrift so‘rovi `net::ERR_NO_BUFFER_SPACE` bilan uzildi (Windows da soket buferi to‘lgan). Bu test muhitining xatosi: sahifa qayta tekshirilganda chiqmadi.
- WebKit, klaviatura, lab14 (→ lab13): 8-Tab dagi maydon kutishdan keyin ham (≈ 5,6 s) ekrandan tashqarida qoldi. Iz: WebKit Tab bilan hali yuklanmagan 3D iframe ga (`loading="lazy"`) kiradi va sahifani aylantirmaydi; keyingi Tab larda silliq aylantirish iframe dagi model yuklanayotganda sekinlashadi (sahifa va iframe bitta asosiy oqimda). Shu tekshiruv alohida 4 marta takrorlanganda muammo chiqmadi; model sahifalarida sahifani aylantiruvchi kod yo‘q. Test shartlari o‘zgartirilmadi.

Uchinchi urinishdan keyingi o‘zgarishlar:

- `6eb2642` — annotatsiya: fan dasturi tuzuvchisi (muallif so‘rovi); `main` ga alohida chiqarildi (`0f8cd8f`);
- `da063e0` — laboratoriya 3D modellarida canvaslarga matnli nom (A11Y-12);
- `25c8bc2` — `main` (`0f8cd8f`) birlashtirildi; kod daraxti `da063e0` bilan bir xil.

Shuning uchun yakuniy tekshiruv (yuqoridagi jadvallar) to‘rtinchi marta, `da063e0` da bajarildi.

## 5. Boshlang‘ich holat (028fa3d) bilan solishtirish

Yakuniy test fayllari (`tests/e2e_browser.py`, `tests/test_sims_physics.py`) boshlang‘ich `028fa3d` nusxasida ham Edge da ishga tushirildi. Shu bilan ikkala holat bir xil test bilan o‘lchandi. 028fa3d da topilgan muammolar audit topilmalari bilan mos keladi (ISSUE_TRACKER):

| Tekshiruv | Edge 158.0.4370.61 |
|---|---|
| Sahifalar: konsol xatosi, 4xx/5xx | 99 sahifa — **1 muammo** |
| KaTeX formulalari | 2 598 formula — 0 muammo |
| Nutq matnlari | 1 894 noyob matn; MP3 siz 0 — **1 muammo** |
| 2D simulyatorlar (chegaraviy qiymat, 30/120 kadr/s) | 36 model — 0 muammo |
| 3D modellar: WebGL, kontekst tiklanishi, canvas nomi | 29 sahifa; kontekst tiklanishi 29/29; nomsiz canvas 56 — **29 muammo** |
| Pauza va reduced-motion | 16 holat (8 model × 2 rejim) — **16 muammo** |
| Ma’ruzadagi 3D ko‘prik | 27 ta 3D blok — 0 muammo |
| Bir vaqtda bitta ovoz | bitta ovoz qoidasi — 0 muammo |
| Moslashuvchanlik va CLS | 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,2146 — **4 muammo** |
| axe-core (WCAG 2.2 A/AA) | 34 (sahifa × mavzu) — **19 muammo** |
| Test savollari: ball hisoblash | 28 sahifa, 278 savol — 0 muammo |
| Klaviatura fokusi | 17 sahifa, 424 fokus qadami; skip-link 16/16 — **1 muammo** |
| **Jami muammolar** | **71** (13,3 daqiqa) |

`test_sims_physics.py`, 028fa3d, Edge: 116 o‘tdi, 32 xato. Xatolar tahlili [SIMULATION_VALIDATION.md](SIMULATION_VALIDATION.md) da.

## 6. Lighthouse

Sozlamalar (mobil): Lighthouse 13.8.0, HeadlessChrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0; forma: mobile; throttling: RTT 150 ms, 1,6 Mbit/s, CPU × 4 (simulate); benchmarkIndex 2860.5.

Sozlamalar (desktop): Lighthouse 13.8.0, HeadlessChrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0; forma: desktop; throttling: RTT 40 ms, 10,0 Mbit/s, CPU × 1 (simulate); benchmarkIndex 2840.

Har bir sahifa mobil rejimda 3 marta o‘lchandi; jadvalda mediana, qavs ichida 3 ta Performance qiymati. Desktop rejimda 1 marta o‘lchandi.

Lighthouse lokal serverda ishladi, shuning uchun tarmoq simulyatsiya qilinadi. GitHub Pages dagi haqiqiy natija CDN ga va foydalanuvchi tarmog‘iga bog‘liq.

### Mobil

| Sahifa | Performance (028fa3d → yakuniy) | Accessibility | Best Practices | SEO | LCP, s | TBT, ms | CLS |
|---|---|---|---|---|---|---|---|
| `index.html` | 98 → **97** (97, 98, 97) | 95 → **100** | 100 → **100** | 100 → **100** | 1,7 → 2,1 | 134 → 148 | 0,009 → 0,000 |
| `lecture1.html` | 71 → **78** (78, 78, 78) | 100 → **100** | 100 → **100** | 100 → **100** | 3,8 → 3,8 | 695 → 411 | 0,000 → 0,000 |
| `lecture14.html` | 86 → **90** (90, 89, 96) | 100 → **100** | 100 → **100** | 100 → **100** | 3,5 → 1,4 | 273 → 395 | 0,005 → 0,000 |
| `lab1.html` | 80 → **90** (90, 97, 90) | 100 → **100** | 100 → **100** | 100 → **100** | 3,5 → 1,6 | 219 → 372 | 0,161 → 0,000 |
| `laboratoriya.html` | 88 → **85** (86, 85, 85) | 100 → **100** | 100 → **100** | 100 → **100** | 3,2 → 3,7 | 266 → 246 | 0,005 → 0,000 |
| `simulyatorlar.html` | 98 → **92** (92, 92, 92) | 100 → **100** | 100 → **100** | 100 → **100** | 1,5 → 1,8 | 149 → 299 | 0,036 → 0,000 |
| `kuchlar-modellari.html` | 98 → **98** (98, 98, 98) | 100 → **100** | 100 → **100** | 100 → **100** | 2,0 → 2,0 | 6 → 6 | 0,001 → 0,001 |

### Desktop

| Sahifa | Performance (028fa3d → yakuniy) | Accessibility | Best Practices | SEO | LCP, s | TBT, ms | CLS |
|---|---|---|---|---|---|---|---|
| `index.html` | 100 → **100** | 95 → **100** | 100 → **100** | 100 → **100** | 0,4 → 0,5 | 0 → 6 | 0,004 → 0,000 |
| `lecture1.html` | 78 → **76** | 100 → **100** | 100 → **100** | 100 → **100** | 1,0 → 1,3 | 479 → 502 | 0,010 → 0,000 |
| `lecture14.html` | 97 → **99** | 100 → **100** | 100 → **100** | 100 → **100** | 0,9 → 0,4 | 135 → 90 | 0,002 → 0,000 |
| `lab1.html` | 100 → **89** | 100 → **100** | 100 → **100** | 100 → **100** | 0,7 → 0,3 | 2 → 279 | 0,009 → 0,000 |
| `laboratoriya.html` | 84 → **100** | 100 → **100** | 100 → **100** | 100 → **100** | 0,6 → 0,7 | 26 → 22 | 0,322 → 0,000 |
| `simulyatorlar.html` | 100 → **100** | 100 → **100** | 100 → **100** | 100 → **100** | 0,7 → 0,5 | 0 → 21 | 0,016 → 0,000 |
| `kuchlar-modellari.html` | 100 → **100** | 100 → **100** | 100 → **100** | 100 → **100** | 0,5 → 0,5 | 0 → 0 | 0,002 → 0,001 |

90 dan past ball qolgan sahifalar (mobil): `lecture1.html`, `laboratoriya.html`; desktop da: `lecture1.html` 76, `lab1.html` 89. Ular PERF-01 (ochiq) da qayd etilgan.

Sabablar (Lighthouse diagnostikasi bo‘yicha):

- 4 ta CSS fayli va `alifbo.js` sahifa chizilishini to‘sadi;
- ma’ruzalardagi yuzlab formula brauzerda KaTeX auto-render bilan chiziladi: 4 marta sekinlashtirilgan CPU da asosiy oqim bir necha soniya band bo‘ladi (TBT);
- shrift fayllari hajmi.

Boshlang‘ich holatga nisbatan pasayishlar:

- `lab1.html`, desktop: 100 → 89. Sahifada `main` dan kelgan laboratoriya 3D sayohati (iframe, three.js) bor, `028fa3d` da u yo‘q edi. Lighthouse uni yuklaydi va asosiy oqim band bo‘ladi (TBT 2 → 279 ms).
- `simulyatorlar.html` (98 → 92), `laboratoriya.html` (88 → 85), mobil. Ehtimoliy sabab (alohida o‘lchov bilan tasdiqlanmagan): shriftlar oldindan yuklanadi (`95b297e`, CLS ni kamaytirish uchun). Sekin tarmoq simulyatsiyasida 4 ta shrift fayli (≈ 160 KiB) CSS bilan bir vaqtda yuklanadi va birinchi chizilish kechikadi: simulyatorlar FCP 1,5 → 1,8 s. Evaziga sahifa siljishi yo‘qoldi: simulyatorlar CLS 0,036 → 0,000, lab1 0,161 → 0,000.
- `index.html` mobil (98 → 97): uchta o‘lchov oralig‘i ustma-ust tushadi (97–98). `lecture1.html` desktop (78 → 76): bir martalik o‘lchov; TBT ning asosiy manbai o‘sha — KaTeX.

Yechim arxitekturaga tegadi: formulalarni build vaqtida chizish, kritik CSS ni sahifaga qo‘shish. Shuning uchun bu ish alohida rejalashtirishga qoldirildi.

## 7. GitHub Actions

`.github/workflows/tests.yml` har bir Pull Request da va `main` ga push qilinganda ishga tushadi:

- pytest (Ubuntu);
- brauzer testi va fizik validatsiya: Chromium, Firefox, WebKit matritsasi.

Ish natijalari Pull Request sahifasida ko‘rinadi.

## 8. Qo‘lda bajarilgan tekshiruvlar va cheklovlar

Odam tomonidan qo‘lda test o‘tkazilmadi. Avtomatik testlardan tashqari, kamchiliklarni topish uchun skriptli tekshiruvlar qilindi:

- CLS manbalarini aniqlash;
- sticky sarlavhada fokus;
- canvas nomlari;
- test savollari tahlili.

Ularning natijalari tegishli commit izohlarida yozilgan.

Tekshirilmaganlar:

- ekran o‘qish dasturlari (NVDA, JAWS, VoiceOver);
- haqiqiy telefon va planshetlar (faqat viewport emulyatsiyasi);
- interaktiv doskalar;
- MP3 fayllarni tinglash;
- Firefox (lokal) va haqiqiy Safari.
