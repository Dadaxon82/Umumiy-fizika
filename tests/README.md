# Testlar

Elektron darslikning avtomatik testlari. Ular [docs/MASTER_PROMPT.md](../docs/MASTER_PROMPT.md) ning 15-bandi
asosida yozilgan va GitHub Actions da ([.github/workflows/tests.yml](../.github/workflows/tests.yml)) har bir
Pull Request uchun ishga tushadi.

## Statik testlar (pytest)

```bash
pip install pytest numpy
python -m pytest tests -q
```

| Fayl | Nimani tekshiradi |
|---|---|
| `test_build.py` | `gen/build.py` vaqtinchalik papkaga qurgan HTML repozitoriyadagi bilan baytma-bayt bir xil (tuzatishlar HTML ga emas, manbaga kiritilgan); `tools/check_pages.py` bo‘yicha ichki havolalar va langarlar |
| `test_constants.py` | `gen/*.py`, `js/*.js` va 3D model sahifalaridagi fizik konstantalar CODATA 2022 qiymatlarini yozilgan xona aniqligigacha to‘g‘ri yaxlitlaydi |
| `test_content.py` | har bir ma’ruza va laboratoriyada barcha bo‘limlar bor; test savollari: 4 ta har xil variant, to‘g‘ri kalit, izoh (feedback), takroriy savol yo‘q; tayyor sahifalarda to‘g‘ri javob o‘rinlari A–D bo‘yicha muvozanatli |
| `test_lab_code.py` | har bir laboratoriya ishidagi Python (NumPy) kodi alohida jarayonda xatosiz bajariladi va natija chiqaradi |
| `test_tts_rules.py` | ovozli matn qoidalari (masalan, «ikki yarim yemirilish davri» kabi 2,5 deb eshitiladigan iboralar yo‘q) |
| `test_static_html.py` | WCAG 2.2 AA ning avtomatik tekshiriladigan qismi: `lang`, `title`, kattalashtirish taqiqlanmagan, takroriy `id` yo‘q, rasm/iframe/tugma/maydon nomlari, sarlavha darajalari, `prefers-reduced-motion`; xavfsizlik: `eval` yo‘q, `postMessage` manbasi tekshiriladi, aralash kontent yo‘q, `target=_blank` da `rel=noopener` |
| `test_audio_manifest.py` | `audio/uz/manifest.json` va repozitoriyadagi MP3 fayllar bir-biriga to‘liq mos |

## Brauzer testi (Playwright)

```bash
pip install playwright
python -m playwright install chromium firefox webkit      # yoki tizimdagi Edge: --browser msedge
python tests/e2e_browser.py --browser chromium firefox webkit --axe axe.min.js
```

Bo‘limlar (`--only` bilan alohida ishga tushiriladi; sukut bo‘yicha hammasi):

| Bo‘lim | Nimani tekshiradi |
|---|---|
| `pages` | barcha sahifalar konsol xatosiz va 4xx/5xx javobsiz yuklanadi; KaTeX formulalari xatosiz chiziladi (`.katex-error` yo‘q, chizilmay qolgan `\( \)` yoki `$$` yo‘q); nutq matnlarining MP3 lari manifestda bor va nutqda o‘qib bo‘lmaydigan belgilar qolmagan |
| `sims` | 36 ta 2D simulyator chegaraviy parametrlarda ham chekli natija beradi; kadr tezligi (30 va 120 kadr/s) natijaga ta’sir qilmaydi |
| `models` | 29 ta 3D sahifada WebGL konteksti yaratiladi; har bir canvas matnli nomga ega (WCAG 1.1.1); `WEBGL_lose_context` bilan kontekst yo‘qotilib tiklangach sahna qayta chiziladi |
| `motion` | 8 ta animatsiyali 2D model: «Pauza» harakatni to‘xtatadi, «Davom ettirish» qayta boshlaydi; `prefers-reduced-motion: reduce` da model to‘xtatilgan holda ochiladi (WCAG 2.2.2) |
| `bridge` | ma’ruza ichidagi 3D iframe ko‘prigi (`postMessage`) javob beradi |
| `audio` | bir vaqtda faqat bitta ovoz yangraydi (o‘qish ↔ ovozli namoyish) |
| `responsive` | 12 ta asosiy sahifa 360–3840 px kengliklarda gorizontal toshib ketmaydi; yuklanishdagi sahifa siljishi CLS < 0,1 |
| `axe` | axe-core: WCAG 2.0/2.1/2.2 A va AA buzilishlari yo‘q — yorug‘ va qorong‘i mavzuda (`--axe axe.min.js` kerak) |
| `quiz` | o‘z-o‘zini tekshirish testlari: hamma javob to‘g‘ri — 100 %, hammasi noto‘g‘ri — 0 %, qisman javob, «Qayta boshlash» |
| `keyboard` | Tab bilan 25 qadam: har bir fokuslangan element ko‘rinadi, fokus belgisi bor va boshqa element ostida qolmaydi (WCAG 2.4.7, 2.4.11); «Asosiy mazmunga o‘tish» havolasi birinchi va ishlaydi (2.4.1) |

`main` ga birlashtirilmagan tarmoqda o‘zgargan matnlarning MP3 lari hali bo‘lmaydi: ularni `ovoz.yml`
birlashtirishdan keyin tayyorlaydi, shuning uchun bu holat sukut bo‘yicha xato hisoblanmaydi (`--strict-audio`
bilan qat’iy tekshirish mumkin).

## Simulyatorlar fizik validatsiyasi (pytest + Playwright)

```bash
pip install pytest numpy playwright
python -m playwright install chromium              # yoki tizimdagi Edge: BROWSER=msedge
BROWSER=chromium python -m pytest tests/test_sims_physics.py -q
```

`test_sims_physics.py` `js/sims.js` dagi 36 ta 2D modelning har birini `tests/harness.html` sahifasida
foydalanuvchi interfeysidagi kabi parametrlar bilan chizadi va ekranda ko‘rsatilgan qiymatlarni mustaqil analitik
etalon bilan solishtiradi: kinematika, Nyuton qonunlari, to‘qnashuvlar, mayatnik (kichik va katta amplituda —
elliptik integral Gauss–Lejandr kvadraturasi bilan), ideal gaz jarayonlari, elektrostatika, Om/Kirxgof, Faradey
qonuni, optika va linzalar, Plank/Vin/Stefan–Bolsman, fotoeffekt, vodorod spektri, Frank–Gers (NIST ASD),
radioaktiv yemirilish statistikasi (binomial taqsimot) va bog‘lanish energiyasi (AME2020). Konstantalar — CODATA 2022.

Ruxsat etilgan xatolik: ekranda ko‘rsatilgan oxirgi xonaning yarmi va qo‘shimcha nisbiy 2·10⁻⁴ (modellardagi
4 xonali konstantalar uchun); tajriba bilan solishtiriladigan joyda (tomchi modeli, AME2020) — 1,5 %. Har bir
holatning asosi test ichidagi izohda. Oxirgi test 36 ta modelning hammasi kamida bitta etalon test bilan
qamralganini va sahifada JavaScript xatosi yo‘qligini tekshiradi. Brauzer topilmasa testlar o‘tkazib yuboriladi;
CI da `REQUIRE_BROWSER=1` — xato hisoblanadi.

## Ovozli o‘qish qoidalari (pytest + Playwright)

```bash
BROWSER=chromium python -m pytest tests/test_tts_speech.py -q
```

`test_tts_speech.py` `js/app.js` dagi formula → nutq matni aylantirishini (`tex2words`, `normUz`) odam o‘qiganidek
natija bilan solishtiradi: shtrix «shtrix» deb o‘qiladi; formulada yonma-yon yozilgan harflar ko‘paytma sifatida alohida
o‘qiladi (Q = cmΔT → «ku teng se em delta te», √(2gh) → «2 ge ha»), indeks ichidagi so‘z (F_ishq, T_kr), `\text{}` dagi
birlik va izotop bo‘linmaydi; songa bog‘lanmagan birlik belgisi so‘z bilan o‘qiladi, matndagi m·g esa «milligramm» emas.
Brauzer `sims` fixture’i bilan umumiy (`conftest.py`).
