# Foydalanish imkoniyati — ACCESSIBILITY_REPORT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 13-band. Standart: WCAG 2.2, A va AA darajalari. Yakuniy natijalar `da063e0` commitida olingan.

## 1. Usullar

| Usul | Qamrov | Vosita |
|---|---|---|
| Avtomatik WCAG tekshiruvi | 17 sahifa × 2 mavzu (yorug‘ va qorong‘i), 3 ta brauzer dvigateli | axe-core, `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa` teglari (jumladan 2.5.8 target-size) |
| Statik HTML tekshiruvi | 130 HTML fayl, JS fayllar | `tests/test_static_html.py` (461 test): `lang`, `title`, kattalashtirish taqiqlanmagan, takroriy `id`, rasm/iframe/tugma/maydon nomlari, sarlavha darajalari, `prefers-reduced-motion` |
| Klaviatura | 17 sahifa, har birida 25 ta Tab | `tests/e2e_browser.py --only keyboard`: element ko‘rinadi, fokus belgisi bor, to‘liq yopilmagan (2.4.7, 2.4.11), «asosiy mazmunga o‘tish» (2.4.1) |
| Harakat | 8 ta animatsiyali model × 2 rejim | `--only motion`: «Pauza» (2.2.2), `prefers-reduced-motion` |
| Moslashuvchanlik | 12 sahifa × 6 o‘lcham: 360×740, 375×812, 768×1024, 1366×768, 1920×1080, 3840×2160 | `--only responsive`: gorizontal toshib ketish (1.4.10), CLS |
| Canvas nomlari | 29 ta 3D sahifa | `--only models`: har bir canvasda `aria-label` (1.1.1) |
| Lighthouse Accessibility | 7 sahifa, mobil va desktop | Lighthouse 13.8.0 |

## 2. Natijalar

### axe-core

| Brauzer | Sahifa × mavzu | Buzilishlar | Tafsilot |
|---|---:|---:|---|
| Edge 158.0.4370.61 | 34 | 0 | — |
| Chromium 149.0.7827.55 | 34 | 0 | — |
| WebKit 26.5 | 34 | 0 | — |

### Klaviatura

| Brauzer | Sahifalar | Tekshirilgan fokus qadamlari | Muammo | «Asosiy mazmunga o‘tish» |
|---|---:|---:|---:|---|
| Edge | 17 | 416 | 0 | 16/16 |
| Chromium | 17 | 416 | 0 | 16/16 |
| WebKit | 17 | 366 | 2 | qo‘llanmaydi (Tab havolaga o‘tmaydi) |

### Lighthouse Accessibility

| Sahifa | Mobil | Desktop |
|---|---:|---:|
| `index.html` | 100 | 100 |
| `lecture1.html` | 100 | 100 |
| `lecture14.html` | 100 | 100 |
| `lab1.html` | 100 | 100 |
| `laboratoriya.html` | 100 | 100 |
| `simulyatorlar.html` | 100 | 100 |
| `kuchlar-modellari.html` | 100 | 100 |

### Harakat, moslashuvchanlik, canvas

- Edge: 3d modellar: webgl, kontekst tiklanishi, canvas nomi — 58 sahifa; kontekst tiklanishi 58/58; nomsiz canvas 0, 0 muammo; pauza va reduced-motion — 16 holat (8 model × 2 rejim), 0 muammo; moslashuvchanlik va cls — 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,0014, 0 muammo
- Chromium: 3d modellar: webgl, kontekst tiklanishi, canvas nomi — 58 sahifa; kontekst tiklanishi 58/58; nomsiz canvas 0, 0 muammo; pauza va reduced-motion — 16 holat (8 model × 2 rejim), 0 muammo; moslashuvchanlik va cls — 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,0059, 0 muammo
- WebKit: 3d modellar: webgl, kontekst tiklanishi, canvas nomi — 58 sahifa; kontekst tiklanishi 58/58; nomsiz canvas 0, 0 muammo; pauza va reduced-motion — 16 holat (8 model × 2 rejim), 0 muammo; moslashuvchanlik va cls — 72 (12 sahifa × 6 o‘lcham); CLS eng katta 0,0000, 0 muammo

## 3. Tuzatilgan kamchiliklar

| ID | WCAG 2.2 | Muammo | Tuzatish | Commit |
|---|---|---|---|---|
| A11Y-01 | 1.3.1, 4.1.2 | `baholash.html` da `id="on"`/`id="yn"` takrorlanardi | kalkulyator maydonlari `calc-on`, `calc-yn` | `2a41a1c` |
| A11Y-02 | 1.3.1, 2.4.6 | `index.html` da h1 dan keyin h3 | sarlavha darajasi tartiblandi | `2a41a1c` |
| A11Y-03 | 1.4.1 | matn ichidagi havolalar faqat rang bilan ajralardi (axe link-in-text-block) | tagchiziq | `b08c84b` |
| A11Y-04 | 2.5.3 | 56 ta «M1»/«L1» havolasining `aria-label` i ko‘rinadigan matnni o‘z ichiga olmasdi | nom ko‘rinadigan matndan boshlanadi | `b08c84b` |
| A11Y-05 | 2.1.1 | gorizontal aylanadigan kod bloklari klaviaturadan fokuslanmasdi | `tabindex="0"`, `role="region"`, nom | `b08c84b` |
| A11Y-06 | 1.4.10 | 3840 px ekranda 12 px gorizontal aylantirish | 4K da chekka `-1.5vw` | `b08c84b` |
| A11Y-07 | 2.2.2, 2.3.3 | 8 ta 2D animatsiyani to‘xtatib bo‘lmasdi; reduced-motion hisobga olinmasdi | «Pauza» tugmasi; reduced-motion da to‘xtatilgan holda ochiladi | `ca8020d` |
| A11Y-08 | 1.4.3 | qorong‘i mavzuda faol til tugmasi 3,67:1 | 5,17:1 (`#2563eb`) | `26dfcae` |
| A11Y-09 | 1.1.1 | 29 ta 3D sahifada WebGL sahna va 121 ta grafik canvasi nomsiz | `role="img"` va `aria-label` (sahifa yoki kartochka sarlavhasi) | `60b862f` |
| A11Y-10 | 2.4.7, 2.4.11 | koinot modeli intro paytida ko‘rinmas panel tugmalari fokuslanardi | intro paytida panel `visibility:hidden` | `e4878c1` |
| A11Y-11 | 2.4.11 | sahifa pastga siljiganda sticky sarlavhaning yuqori qatoridagi tugmalar fokusda ham ko‘rinmasdi | `.site-header:has(:focus-visible) { top:0 }` | `aba095b` |
| A11Y-12 | 1.1.1 | `main` dan kelgan 29 ta laboratoriya 3D sahifasida WebGL sahna va grafik canvaslari nomsiz (yuklanishda 50 ta) | A11Y-09 dagi skriptning o‘zi | `da063e0` |

Bundan tashqari, sahifa siljishi (CLS) kamaytirildi: PERF-02 (`b4ef8ee`), PERF-03 (`95b297e`) va PERF-04 (`2f12e3b`, sekin qurilma uchun o‘lchovga asoslangan zaxira shriftlar). Bu WCAG mezoni emas, lekin foydalanuvchi o‘qiyotgan joyni yo‘qotmasligi uchun muhim.

## 4. 13-band talablari bo‘yicha holat

| Talab | Holat |
|---|---|
| Desktop, planshet, telefon | viewport emulyatsiyasida tekshirildi (6 o‘lcham); haqiqiy qurilmalarda tekshirilmadi |
| Interaktiv doska | 3840×2160 o‘lchamda tekshirildi; haqiqiy doskada sensorli boshqaruv tekshirilmadi |
| Yorug‘ va qorong‘i mavzu | axe ikkala mavzuda: 0 buzilish |
| Reduced motion | 2D modellar (A11Y-07) va 29 ta 3D sahifa `prefers-reduced-motion` ni hisobga oladi |
| Klaviatura | avtomatik tekshirildi (17 sahifa); A11Y-10, A11Y-11 tuzatildi; WebKit da A11Y-13 ochiq (5-bo‘lim) |
| Ekran o‘qish dasturi | **tekshirilmadi** (NVDA, JAWS, VoiceOver bilan sinov o‘tkazilmadi) |
| Rang kontrasti | axe 1.4.3 (ikki mavzu); A11Y-08 tuzatildi |
| Formulalarning mobil ko‘rinishi | 360 va 375 px da gorizontal toshib ketish yo‘q; KaTeX xatosi 0 |
| Matnli muqobil | 2D canvaslar `role="img"` va nom; 3D canvaslar A11Y-09, A11Y-12; ovozli namoyish matni ekranda (`.tour-cap`) |

## 5. Cheklovlar va tavsiyalar

1. Avtomatik vositalar WCAG mezonlarining faqat bir qismini tekshiradi. Ekran o‘qish dasturi bilan inson tomonidan sinov (masalan, NVDA + Edge va VoiceOver + Safari da 3–4 asosiy sahifa) keyingi bosqich sifatida tavsiya etiladi.
2. 3D sahnalarning mazmuni ekran o‘qish dasturi foydalanuvchisiga sahifa matni, natija jadvallari va ovozli namoyish matni orqali yetkaziladi. Sahna holatini jonli tavsiflash (`aria-live`) qo‘shilmagan.
3. WebKit da klaviatura testi sekin ishlaydi: og‘ir 3D sahifalarda har qadam 1–8 s. Natija to‘g‘ri, lekin vaqt ko‘proq ketadi.
4. **A11Y-13 (ochiq, P3).** Faqat WebKit da: Tab bilan hali yuklanmagan (`loading="lazy"`) 3D iframe ga o‘tilganda sahifa unga aylantirilmaydi, fokus ekrandan tashqarida qoladi. Yakuniy testda 20 ta iframe fokusidan 5 tasi shunday bo‘ldi; test iframe fokusini o‘zi baholamaydi. Bundan tashqari, lab1 va lab14 → lab13 da iframe dan keyingi kiritish maydoni ham ko‘rinish maydoniga chiqmadi (yakuniy testdagi 2 ta muammo). Xuddi shu tekshiruv ikkala sahifada 5 martadan takrorlanganda 10/10 o‘tdi, sababi aniqlanmadi. Haqiqiy Safari da tekshirish tavsiya etiladi.
