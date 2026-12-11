# Simulyatsiyalar validatsiyasi — SIMULATION_VALIDATION

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 7- va 8-bandlar. Ilmiy topilmalar: [SCIENTIFIC_AUDIT.md](SCIENTIFIC_AUDIT.md), to‘liq ro‘yxat: [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv).

## 1. Usul

Har bir model uch bosqichda tekshirildi:

1. **Ekspert tahlili.** Kod o‘qildi, fizik model va integrator aniqlandi. Natijalar Python da etalon formula bilan qayta hisoblandi: 2D da 72 ta, 3D da 142 ta etalon hisobi. Ovozli namoyish qadamlari ham o‘qildi: 2D da 118 ta, 3D da 414 ta.
2. **Avtomatik fizik testlar** (`tests/test_sims_physics.py`, `tests/simlib.py`, `tests/harness.html`). Haqiqiy `js/sims.js` brauzerda yuklanadi. Har bir model berilgan parametrlarda chiziladi va ekrandagi natija jadvalidan sonlar o‘qiladi. Ular analitik formula bilan, ruxsat etilgan farq ichida solishtiriladi. Jami 148 ta test (36 model + qamrov testi).
3. **Brauzer testi** (`tests/e2e_browser.py`):
   - 36 ta model chegaraviy parametrlarda chekli natija beradi;
   - 30 va 120 kadr/s da natija bir xil;
   - 3D modellarda WebGL konteksti yaratiladi va yo‘qotilgandan keyin tiklanadi;
   - ma’ruzaga joylangan 3D ko‘prik (`postMessage`) ishlaydi;
   - animatsiyali modellarni to‘xtatish mumkin.

## 2. Natija

| Ko‘rsatkich | 028fa3d (boshlang‘ich) | Yakuniy |
|---|---:|---:|
| `test_sims_physics` (Edge 158) | 116 o‘tdi, 32 xato | 148/148 |
| `test_sims_physics` (Chromium 149, WebKit 26.5) | — | 148/148 |
| Ekspert topilmalari (2D) | 23 | 23 tuzatildi |
| Qo‘shimcha topilmalar (SIM-F1…F7) | 7 | 7 tuzatildi |

Boshlang‘ich koddagi 32 ta xatoning 25 tasi haqiqiy tafovut:

- kapillyarlik: Laplas bosimi 30 % gacha farq qilgan (8 ta test);
- vodorod spektri: 0,03–0,05 % yaxlitlash farqi (5);
- Plank: shkala 10⁹ marta xato (4);
- Kulon: kuch mN da, 2 ta qiymatli raqam (3);
- induksiya: vaqt va masshtab ko‘rsatilmagan (3);
- urilish: bitta holatda u₁ ishorasi xato (1);
- Frank–Gers: λ = 253 nm, etalon 253,7 nm (1).

Qolgan 7 tasi mayatnikning aniq davri qatori. Bu qator audit davomida qo‘shilgan, boshlang‘ich kodda yo‘q edi.

Brauzer testi (yakuniy commit):

- Edge 158.0.4370.61: simulyatorlar 36/36, 3D WebGL 58/58, kontekst tiklanishi 58/58, to‘xtatish 16/16, ko‘prik 27/27;
- Chromium 149.0.7827.55: simulyatorlar 36/36, 3D WebGL 58/58, kontekst tiklanishi 58/58, to‘xtatish 16/16, ko‘prik 27/27;
- WebKit 26.5: simulyatorlar 36/36, 3D WebGL 58/58, kontekst tiklanishi 58/58, to‘xtatish 16/16, ko‘prik 27/27.

## 3. 2D simulyatorlar (36)

Animatsiyali modellarda fizik vaqt kadrlar orasidagi haqiqiy vaqtdan olinadi: dt = min(Δt, 0,1 s). Shuning uchun natija kadr chastotasiga bog‘liq emas (brauzer testi 30 va 120 kadr/s da tekshiradi). Qolgan modellar yopiq formula bilan hisoblanadi: parametr o‘zgarganda qayta chiziladi, integrator kerak emas.

| Model | Animatsiya | Integrator | Etalon hisobi | Ovozli qadam | Fizik test | 028fa3d da xato test | Topilmalar |
|---|---|---|---:|---:|---:|---:|---|
| `vernier` | — | yo‘q (yopiq formula, statik) | 2 | 4 | 3 | 0 | SIM-17 |
| `kinem` | — | analitik yechim | 2 | 4 | 3 | 0 | — |
| `projectile` | ha | analitik yechim | 2 | 4 | 3 | 0 | — |
| `newton` | ha | yarim oshkor Eyler | 2 | 4 | 3 | 0 | — |
| `spring` | — | yo‘q (yopiq formula, statik) | 1 | 3 | 4 | 0 | SIM-06 |
| `beam` | — | yo‘q (yopiq formula, statik) | 1 | 4 | 3 | 0 | SIM-02, SIM-16 |
| `collision` | ha | analitik yechim | 2 | 3 | 5 | 1 | SIM-09 |
| `rotation` | ha | analitik yechim | 2 | 3 | 8 | 0 | — |
| `oscill` | ha | analitik yechim | 3 | 4 | 10 | 7 | SIM-F2 |
| `maxwell` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 4 | 0 | — |
| `gas` | — | yo‘q (yopiq formula, statik) | 2 | 4 | 8 | 0 | — |
| `calorimeter` | — | analitik yechim | 1 | 3 | 4 | 0 | SIM-18 |
| `capillary` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 8 | 8 | SIM-11, SIM-23, SIM-F6 |
| `archimedes` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 4 | 0 | SIM-19, SIM-20 |
| `coulomb` | — | yo‘q (yopiq formula, statik) | 2 | 4 | 4 | 3 | SIM-04, SIM-05 |
| `capacitor` | — | analitik yechim | 2 | 3 | 3 | 0 | — |
| `circuit` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | — |
| `kirchhoff` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | — |
| `wheatstone` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | SIM-03 |
| `vacdiode` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 1 | 0 | SIM-08, SIM-13 |
| `bfield` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | — |
| `induction` | ha | analitik yechim | 2 | 3 | 3 | 3 | SIM-F3 |
| `rlc` | — | analitik yechim | 2 | 3 | 4 | 0 | — |
| `ac` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | SIM-07 |
| `young` | — | yo‘q (yopiq formula, statik) | 1 | 3 | 3 | 0 | — |
| `grating` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | SIM-14, SIM-15 |
| `malus` | — | yo‘q (yopiq formula, statik) | 3 | 3 | 4 | 0 | SIM-21 |
| `lens` | ha | yo‘q (yopiq formula, statik) | 2 | 4 | 4 | 0 | — |
| `snell` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 4 | 0 | — |
| `planck` | — | yo‘q (yopiq formula, statik) | 3 | 3 | 4 | 4 | SIM-01, SIM-F5 |
| `photo` | — | yo‘q (yopiq formula, statik) | 2 | 4 | 5 | 0 | SIM-22 |
| `photometry` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 3 | 0 | — |
| `bohr` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 5 | 5 | SIM-10, SIM-F4 |
| `franck` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 1 | 1 | SIM-F7 |
| `decay` | ha | analitik yechim | 3 | 3 | 7 | 0 | — |
| `binding` | — | yo‘q (yopiq formula, statik) | 2 | 3 | 4 | 0 | — |

Masshtabni oshkor qilish: induksiya modelida animatsiya sekinlashtirilgani endi ekranda yoziladi («Animatsiya tezligi 0,9× (sekinlashtirilgan)», SIM-F3). Boshqa animatsiyali modellar real vaqtda ishlaydi yoki vaqt o‘qi bilan ko‘rsatiladi.

## 4. 3D modellar (29)

Kadr vaqti dt = min(Δt, 0,05 s) bilan cheklanadi; ba’zi modellarda sekinlashtirish ko‘paytuvchisi bor. Integratorlar: analitik 14, aralash 12, Eyler 1 (`molekula`, sifat ko‘rsatish uchun), RK4 1 (`kontur`), yarim oshkor Eyler 1.

| Sahifa | Sahna | Fizik funksiya | Ovozli qadam | Etalon hisobi | Integrator | Topilma | Brauzer (WebGL + kontekst tiklanishi) |
|---|---:|---:|---:|---:|---|---:|---|
| `saqlanish-modellari.html` | 5 | 8 | 15 | 7 | aralash | 0 | ms:OK ch:OK we:OK |
| `aylanma-modellari.html` | 4 | 7 | 16 | 3 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `tebranish-modellari.html` | 4 | 10 | 16 | 5 | aralash | 0 | ms:OK ch:OK we:OK |
| `molekula-modellari.html` | 4 | 9 | 16 | 4 | Eyler | 0 | ms:OK ch:OK we:OK |
| `gaz-qonunlari-modellari.html` | 4 | 7 | 16 | 4 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `termodinamika-modellari.html` | 4 | 6 | 16 | 3 | aralash | 3 | ms:OK ch:OK we:OK |
| `gidrostatika-modellari.html` | 4 | 7 | 16 | 3 | aralash | 5 | ms:OK ch:OK we:OK |
| `elektrostatika-modellari.html` | 4 | 10 | 16 | 4 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `zanjir-modellari.html` | 4 | 7 | 16 | 4 | aralash | 2 | ms:OK ch:OK we:OK |
| `razryad-modellari.html` | 4 | 12 | 16 | 4 | aralash | 0 | ms:OK ch:OK we:OK |
| `magnit-modellari.html` | 4 | 9 | 16 | 4 | aralash | 0 | ms:OK ch:OK we:OK |
| `induksiya-modellari.html` | 4 | 18 | 16 | 7 | aralash | 0 | ms:OK ch:OK we:OK |
| `kontur-modellari.html` | 4 | 16 | 16 | 5 | RK4 | 0 | ms:OK ch:OK we:OK |
| `ozgaruvchan-modellari.html` | 4 | 12 | 16 | 5 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `interferensiya-modellari.html` | 4 | 16 | 16 | 4 | analitik yechim | 1 | ms:OK ch:OK we:OK |
| `difraksiya-modellari.html` | 4 | 18 | 16 | 6 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `dispersiya-modellari.html` | 4 | 14 | 16 | 5 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `kozgu-linza-modellari.html` | 4 | 12 | 16 | 5 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `nurlanish-modellari.html` | 4 | 17 | 16 | 6 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `fotometriya-modellari.html` | 4 | 16 | 16 | 5 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `rezerford-modellari.html` | 4 | 18 | 16 | 6 | aralash | 0 | ms:OK ch:OK we:OK |
| `yemirilish-modellari.html` | 4 | 20 | 16 | 5 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `bolinish-modellari.html` | 4 | 17 | 16 | 5 | analitik yechim | 0 | ms:OK ch:OK we:OK |
| `koinot-modellari.html` | 4 | 10 | 9 | 4 | analitik yechim | 6 | ms:OK ch:OK we:OK |
| `kinematika-modellari.html` | 2 | 8 | 9 | 4 | aralash | 1 | ms:OK ch:OK we:OK |
| `nyuton-modellari.html` | 3 | 7 | 13 | 4 | yarim oshkor Eyler | 0 | ms:OK ch:OK we:OK |
| `kuchlar-modellari.html` | 4 | 9 | 16 | 5 | aralash | 5 | ms:OK ch:OK we:OK |
| `optika-modellari.html` | 7 | 14 | 0 | 6 | analitik yechim | 1 | ms:OK ch:OK we:OK |
| `yadro-modellari.html` | 18 | 20 | 0 | 10 | aralash | 4 | ms:OK ch:OK we:OK |

Brauzer ustunida: ms — Edge, ch — Chromium, we — WebKit.

Kontekst tiklanishi `WEBGL_lose_context` bilan sinaldi:

- avval kontekst ataylab yo‘qotiladi, keyin tiklanadi;
- three.js (r128) `webglcontextlost` hodisasida `preventDefault` qiladi, shu sababli kontekst qaytadi;
- tiklangandan keyin sahna yana chiziladi: kadr PNG hajmi oldingisining kamida 30 % i, aks holda kadr bo‘sh deb hisoblanadi.

## 5. Ma’lum soddalashtirishlar

- `yemirilish-modellari.html`: Gamov modeli yarim yemirilish davrini taxminan 20 marta qisqa beradi. Bu modelda yozilgan.
- `yadro-modellari.html`: Sommerfeld presessiyasi «bo‘rttirilgan» deb belgilangan; `estBeta` evristikasi «soddalashtirilgan» deb belgilangan.
- `koinot-modellari.html`: masofalar vizual siqib ko‘rsatiladi (`rmap`). Siqishning ekranda aytilishi alohida tekshirilmadi.

## 6. Tekshirilmagan joylar

- 3D modellarning fizik funksiyalari uchun avtomatik test yozilmadi. Ular ekspert etalon hisobi (142 ta) va brauzerda ishga tushish testi bilan tekshirildi.
- Firefox da fizik testlar lokal muhitda ishga tushmadi: Playwright Firefox `spawn UNKNOWN` xatosini berdi, operatsion tizim yuklab olingan brauzer faylini bloklaydi. Bu testlar GitHub Actions da (`tests.yml`, Firefox) bajariladi.
- Ovozli namoyish bilan harakatning sinxronligi (qadam boshlanganda kerakli obyekt ajratilishi) odam tomonidan kuzatilmadi; avtomatik test faqat ko‘prik ishlashini va bitta ovoz yangrashini tekshiradi.
- Audit davomida `main` ga qo‘shilgan 29 ta laboratoriya 3D modeli (`shtangensirkul-modellari.html` … `spektr-frank-gers-modellari.html`, ro‘yxat — `gen/lab3d.py`) bu auditda ekspert tomonidan tekshirilmadi. Ular brauzer testida (yuklanish, konsol, WebGL konteksti, lab sahifasidagi ko‘prik) va pytest da (konstantalar, nutq qoidalari, statik WCAG) tekshirildi. Topilma: 3DL-01 — μ₀ izohi CODATA 2018 bo‘yicha edi, tuzatildi.
