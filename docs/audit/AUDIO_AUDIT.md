# Ovoz va audio tizimi auditi — AUDIO_AUDIT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 9-band.

> **Muhim cheklov.** Bu auditda birorta MP3 fayl odam tomonidan tinglanmadi (`main` dagi 2275 tadan 0 tasi). Talaffuz, urg‘u, intonatsiya, ovoz balandligi va uzilishlar baholanmadi. Quyidagi natijalar matn, kod va fayl darajasidagi avtomatik tekshiruvlarga asoslangan. Ular tinglash o‘rnini bosmaydi. Shu sababli birorta audio fayl «tekshirilgan» deb belgilanmagan.

## 1. Tizim tuzilishi

| Qism | Tavsif |
|---|---|
| Matn manbasi | Sahifadagi ko‘rinadigan matn (ma’ruza bo‘limlari, laboratoriya bosqichlari) va ovozli namoyish qadamlari (`gen/tours.py`, `gen/lec_*.py` dagi `sim3d.steps`) |
| Nutq matniga aylantirish | `js/app.js`, `normUz()`: LaTeX, sonlar, birliklar, daraja va indekslar, grek harflari so‘z bilan yoziladi |
| Fayl nomi | normallashgan matnning xeshi → `audio/uz/<xesh>.mp3`; ro‘yxat `audio/uz/manifest.json` da |
| MP3 yaratish | `.github/workflows/ovoz.yml` → `tools/tts_generate.py` (`edge-tts`, ovoz `uz-UZ-SardorNeural`, tezlik −4 %). Faqat `main` ga push bo‘lganda ishlaydi |
| Ijro | MP3 bo‘lsa — `<audio>`; bo‘lmasa — brauzerning Web Speech API si; ovozli namoyishda matn `.tour-cap` da ko‘rsatiladi |

`tools/tts_extract.py` nutq matnlarini brauzerda `YAF_TTS.items()` orqali oladi. Shuning uchun `normUz` dagi o‘zgarish keyingi MP3 yaratishda avtomatik hisobga olinadi.

## 2. Fayllar

| Ko‘rsatkich | Qiymat |
|---|---:|
| MP3 fayllar (`main`, 2026-12-11) | 2275 (auditning boshida 1894; 381 tasi `main` ga parallel ishda qo‘shilgan laboratoriya 3D namoyishlariniki) |
| Umumiy hajm | 205 143 120 bayt |
| Format | MPEG-2 Layer III, 48 kbit/s, 24 kHz, mono (dastlabki 1894 faylda aniqlangan; yangi 381 fayl formati alohida tekshirilmadi) |
| Umumiy davomiylik (hajm ÷ 6000 bayt/s) | ≈ 34 191 s ≈ 9,5 soat |
| Eng qisqa / eng uzun / o‘rtacha | 11 232 bayt (≈ 1,9 s) / 396 000 bayt (66 s) / 90 173 bayt (≈ 15,0 s) |
| `manifest.json` ↔ fayllar | to‘liq mos (`tests/test_audio_manifest.py`) |

Fayl soni va hajmlari GitHub API (`git/trees`, `main` 5053ef5; 0f8cd8f da MP3 o‘zgarmagan) dan olindi: bu nusxada MP3 fayllar yuklab olinmagan.

## 3. Avtomatik tekshiruvlar

| Tekshiruv | 028fa3d | Yakuniy branch |
|---|---|---|
| Nutqli sahifalar / nutq matnlari (takrorlar bilan; 4 ta yo‘naltiruvchi sahifasiz) | 66 / 2333 | 66 / 2714 |
| Noyob nutq matnlari | 1894 | 2275 |
| MP3 si yo‘q matn | 0 | 243 (matni audit tuzatishlari va TTS-10…12 natijasida o‘zgargan; `main` ga birlashtirilgach `ovoz.yml` yaratadi) |
| Nutqda o‘qib bo‘lmaydigan belgi (qat’iy ro‘yxat) | ½ — 1 ta matn, τ — 3 | 0 |
| Boshqa o‘qilmaydigan belgilar | · 26, τ 5, + 5, ′ 2, ½ 2, × 1, * 1, ° 1 | 0 |
| Bir vaqtda ikki ovoz | yo‘q | yo‘q (Edge, Chromium, WebKit) |

Yakuniy ustun `main` dan kelgan 29 ta laboratoriya 3D namoyishining nutq matnlarini ham o‘z ichiga oladi (381 ta yangi matn); ularda ham o‘qib bo‘lmaydigan belgi topilmadi. Manba: yakuniy brauzer testi (Edge), [TEST_REPORT](TEST_REPORT.md).
| Ovoz qoidasi: «ikki/bir/uch yarim yemirilish davri» kabi 2,5 yoki 1,5 deb eshitiladigan ibora | 1 ta (`test_tts_rules` xato) | 0 |

Bir vaqtda faqat bitta ovoz yangrashi brauzer testida tekshiriladi (`--only audio`):

1. ma’ruza o‘qilmoqda — bitta manba;
2. o‘qish paytida ovozli namoyish boshlanadi — o‘qish to‘xtaydi, yana bitta manba;
3. namoyish to‘xtatiladi — ovoz yo‘q.

## 4. Tuzatishlar

### 4.1. Nutq matniga aylantirish (`normUz`, commit `19107ce`)

| ID | Avval | Endi |
|---|---|---|
| TTS-01 | τ o‘qilmasdi | «tau» |
| TTS-02 | d′ | «de shtrix» |
| TTS-03 | +q, i₁ + i₂ | «plyus ku», «… plyus …» |
| TTS-04 | J/(mol·K), N·m, Ω·m | «mol-kelvin», «nyuton-metr», «om-metr»; qolgan «·» → «ko‘paytirilgan» |
| TTS-05 | 8×, ²³⁶U*, °C | «8 karrali», «uyg‘ongan holatda», «gradus Selsiy» |
| TTS-06 | kd, sr | «kandela», «steradian» |

O‘zgarishdan oldin va keyin 65 sahifadagi barcha nutq matnlari solishtirildi: 38 ta noyob matn o‘zgardi. Har biri qo‘lda ko‘rib chiqildi, kutilmagan o‘zgarish yo‘q.

### 4.2. Ovozli izoh mazmuni

| ID | Mazmun |
|---|---|
| 3DO-01…03 | Prujina bikrligi «nyuton metr» → «nyuton taqsim metr» |
| 3DO-04, 3DA-07, 3DA-08 | 3D namoyishdagi sonlar: tortishish kuchi ≈ 17 mikronyuton; muz zichligi 917 kg/m³, suvda 92 % botadi |
| 3DO-14 | Yadro kuchlari modeli matni model aslida ko‘rsatadigan holatga moslandi |
| SIM-02, SIM-06…08, SIM-22, SIM-23 | 2D namoyish matni va qadam parametrlari natija jadvaliga moslandi (masalan, to‘sin egilishi ≈ 6,7 mm; kaliy uchun qizil chegara ≈ 540 nm) |
| TTS-07, TTS-08, TTS-09, MA-06, MA-07 | «uchta yarim», «yana bitta yarim yemirilish davri», «ikki yarim yemirilish davri» kabi 3,5 / 1,5 / 2,5 deb eshitiladigan iboralar qayta yozildi |

Ovozli izohlardagi 7 ta topilma (3DO-06…12) rad etildi: ular raqamlarni so‘z bilan yozishni taklif qilgan, lekin `normUz` raqamlarni o‘zi to‘g‘ri o‘qiydi (brauzerda tekshirildi).

### 4.3. Formulaning o‘qilishi (`tex2words`, `normUz`, commit `75a9b09`)

Topilmalar laboratoriya 3D modellari ustidagi parallel ishda va nutq matnlarini qayta ko‘rishda aniqlandi.

| ID | Avval | Endi |
|---|---|---|
| TTS-10 | LaTeX dagi shtrix tashlab ketilardi: 1/F = 1/d + 1/d′ → «… bo‘lingan de» (manbada 27 joy) | «… bo‘lingan de shtrix»; rus va ingliz tilida «штрих», «prime» |
| TTS-11 | Yonma-yon yozilgan harflar bitta so‘z: Q = cmΔT → «ku teng cm delta te»; F = u·dm/dt → «u detsimetr bo‘lingan dt» | «ku teng se em delta te»; «u de em, bo‘lingan de te»; √(2gh) → «2 ge ha». Indeks ichidagi so‘z (F_ishq, T_kr), `\text{}` dagi birlik va izotop bo‘linmaydi |
| TTS-12 | Songa bog‘lanmagan birlik belgisi: «(mm bo‘limli)», «bir necha mkm», «(lm, kd, lk)» | «(millimetr bo‘limli)», «bir necha mikrometr», «(lyumen, kandela, lyuks)»; «kilogramm (kg)» da nom takrorlanmaydi |

Tekshirish usuli: 66 sahifaning nutq matnlari eski va yangi `js/app.js` bilan brauzerda to‘liq yig‘ildi va tartibi bo‘yicha solishtirildi. 1894 ta noyob matndan 193 tasi o‘zgardi. 202 xil almashinuvning har biri kontekstida ko‘rib chiqildi. Shu solishtiruvda birinchi variantdagi ikki xato topilib, commitdan oldin tuzatildi:

1. `_\text{kr}`, `_\text{suv}` kabi jingalak qavssiz indeksda `\text` ning argumenti indeksdan tashqarida qolib, harflarga bo‘linardi («kr» → «ka er», «suv» → «es u ve»; 22 xil almashinuv).
2. Matndagi «og‘irlik kuchi mg» «milligramm» deb o‘qilardi. `mg` va `ml` birliklar ro‘yxatidan chiqarildi, chunki matnda ular ko‘pincha m·g va m·l ko‘paytmasi.

Natija `tests/test_tts_speech.py` da 21 ta holat bilan mustahkamlandi (o‘zbek, rus, ingliz).

### 4.4. Ochiq qolgan masalalar

| ID | Mazmun |
|---|---|
| TTS-13 | Formuladagi qavslar o‘qilmaydi. Liftdagi vazn P = m(g + a) «pe teng em ge plyus a» deb eshitiladi, tinglovchi uni mg + a dan ajrata olmaydi; 11-labda p_t(t_h) «pe te te ha» (3 ta matn). Qavs uchun umumiy qoida yuzlab formulaning nutqini o‘zgartiradi va har birini qayta ko‘rib chiqish kerak, shuning uchun bu bosqichda kiritilmadi |
| — | Oddiy matndagi kichik harfli belgilar (masalan, «og‘irlik kuchi mg») harflab o‘qilmaydi: o‘zbekcha so‘zlardan avtomatik ajratib bo‘lmaydi. Bunday joylarni manbada LaTeX bilan yozish tavsiya etiladi |

## 5. 9-band talablari bo‘yicha holat

| Talab | Holat |
|---|---|
| Talaffuz, urg‘u, intonatsiya, tezlik, balandlik bir xilligi, uzilishlar | **tekshirilmadi** (tinglanmadi) |
| Fizik atamalar va SI birliklarining aytilishi | matn darajasida tekshirildi (normallashtiruvchi + ekspert o‘qishi) |
| Formula, son, kasr, daraja, indeks, grek harflari | matn darajasida tekshirildi; o‘qilmaydigan belgi 0; shtrix va yashirin ko‘paytma tuzatildi (TTS-10, TTS-11); formuladagi qavslar o‘qilmaydi (TTS-13, ochiq) |
| Audio fayllar mavjudligi | `main`: 2275/2275; branch: 2275 ta noyob matndan 2032 tasining MP3 si bor, 243 tasi birlashtirishni kutmoqda |
| Matn va audio mosligi | fayl nomi matn xeshidan olinadi: matn o‘zgarsa eski MP3 ishlatilmaydi |
| Audio va simulyatsiya sinxronligi | ko‘prik va bitta ovoz qoidasi avtomatik tekshirildi; ko‘z va quloq bilan kuzatilmadi |
| Bir vaqtda bir nechta audio | yo‘q (avtomatik test) |
| Matnli muqobil | bor: o‘qiladigan matn sahifada ko‘rinadi, namoyishda `.tour-cap` izohi chiqadi, MP3 bo‘lmasa Web Speech ishlaydi |

## 6. Tavsiyalar

1. `main` ga birlashtirilgandan keyin `ovoz.yml` 243 ta MP3 ni yaratganini tekshirish (brauzer testi `--strict-audio`).
2. Tinglash rejasi: har bir ma’ruza, laboratoriya va namoyishdan tasodifiy tanlangan kamida 5 % fayl (≈ 114 ta) muallif yoki o‘zbek tili mutaxassisi tomonidan tinglanadi, natija shu faylga yoziladi.
3. Ovoz balandligini avtomatik o‘lchash (EBU R 128, bepul `ffmpeg` `ebur128` filtri) — CI ga qo‘shish mumkin.
4. MP3 yaratish rasmiy bo‘lmagan bepul `edge-tts` xizmatiga bog‘liq. Sayt ishlashi unga bog‘liq emas (MP3 lar statik), lekin xizmat o‘zgarsa yangi matnlar uchun MP3 yaratish to‘xtashi mumkin.
