# Formulalar validatsiyasi — FORMULA_VALIDATION

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 6-band. Topilmalar: [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv), birliklar bo‘yicha qamrov: [AUDIT_COVERAGE.csv](AUDIT_COVERAGE.csv).

## 1. Nima tekshirildi

| Manba | Soni | Usul |
|---|---:|---|
| Ma’ruzalardagi KaTeX formulalari (M1–M27) | 1730 (66 ta alohida + 1664 ta matn ichida) | ekspert manba matnidan o‘qidi; qavslar, `\left`/`\right`, makroslar tuzilmasi tekshirildi |
| Lug‘at va mustaqil ta’lim formulalari | 25 + 4 | xuddi shu |
| Laboratoriya formulalari | 658 (kirish qismi 39 + 29 ish 619); 178 tasi alohida tahlil qilindi | keltirib chiqarish, birliklar, noaniqlik formulalari |
| Laboratoriya namunaviy jadvallari | 37 | har bir qator Python da qayta hisoblandi |
| Laboratoriya Python kodlari | 30 (kirish + 29 ish) | alohida jarayonda bajarildi, natija matn bilan solishtirildi |
| Ishlangan misollar | 64 (54 ma’ruza + 10 mustaqil ta’lim) | har bir oraliq va yakuniy son qayta hisoblandi |
| Test savollari | 270 | kalit, variantlar, izoh |
| Simulyator topshiriqlari | 253 | javob kaliti bor topshiriqlar hisoblandi |

Bular formulaning ma’nosini tekshirish edi. Chizilishi alohida tekshirildi (2-bo‘lim).

## 2. Formulalar sahifada to‘g‘ri chizilishi

`js/app.js` KaTeX auto-render ni `throwOnError: false` bilan chaqiradi. Noto‘g‘ri formula konsolga xato chiqarmaydi, sahifada qizil `.katex-error` matni bo‘lib qoladi. Shuning uchun brauzer testiga alohida tekshiruv qo‘shildi (`tests/e2e_browser.py`, `KATEX_JS`):

| Ko‘rsatkich | Natija (yakuniy `da063e0`: 128 sahifa; Edge, Chromium, WebKit — bir xil) |
|---|---:|
| Chizilgan KaTeX formulalari | 2987 (63 sahifada) |
| `.katex-error` (xato formula) | 0 |
| Chizilmay qolgan `\( \)` yoki `$$` ajratgichli matn elementlari | 0 |

Mobil ekranda formulalar: 12 ta asosiy sahifa 360×740 va 375×812 o‘lchamlarda gorizontal toshib ketmaydi ([ACCESSIBILITY_REPORT.md](ACCESSIBILITY_REPORT.md), responsive bo‘limi).

## 3. Formulalar bo‘yicha topilmalar

116 ta ekspert topilmasidan 55 tasi bevosita formula va hisob bilan bog‘liq: formula 22, son qiymat 14, birlik 9, belgilash 6, konstanta 4. Ularning hammasi qabul qilinib tuzatildi; rad etilgan 10 ta topilma bu turlarga kirmaydi.

Misollar:

| ID | Eski | Yangi | Asos |
|---|---|---|---|
| LAB-01 | (p₁/p₀)^(γ−1) = (p₁/p₂)^γ | p₁/p₀ = (p₁/p₂)^γ, ya’ni γ = ln(p₁/p₀)/ln(p₁/p₂) | adiabata 1→2 va izoterma 1→3 tenglamalari |
| LAB-02, LAB-03 | ρ = ρ_s·m₁/(m₁−m₂) xatoligi mustaqil hadlar yig‘indisi sifatida | xususiy hosilalar bilan | m₁ surat va maxrajda qatnashadi (korrelyatsiya) |
| MEX-02 | «~0,03 m/s², g ning 0,3 % idan kichik» | «0,034 m/s² dan oshmaydi, g ning 0,35 % idan kichik» | ω²R = (2π/86164 s)²·6,378·10⁶ m = 0,0339 m/s² |
| MA-15 | yadro zichligi ≈ 0,16 nuklon/fm³ | ≈ 0,14 nuklon/fm³ (markazda ≈ 0,16) | o‘sha jumladagi R = 1,2·A^(1/3) fm dan n = 3/(4π·1,2³) = 0,138 fm⁻³ |
| OPT-03 | «Amplituda cos φ marta kamayadi» | E = E₀cos φ, shuning uchun I = I₀cos²φ | «n marta kamayadi» n ga bo‘lishni bildiradi, cos φ ≤ 1 |
| OPT-04 | yorug‘lik «eng kam vaqt» yo‘lidan | optik yo‘l uzunligi statsionar | Ferma prinsipi; botiq ko‘zguda maksimum ham bo‘ladi |
| SIM-01 | B_λ ·10⁻⁹·10⁻¹² | ·10⁻⁹·10⁻³ | o‘q yorlig‘i kVt/(sr·m²·nm) |

To‘liq ro‘yxat (eski matn, yangi matn, ilmiy asos, commit) — [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv).

## 4. Nazariya, kod, ekran, grafik va ovoz mosligi

6-band talab qiladi: bitta formula nazariy matnda, koddagi hisobda, ekrandagi natijada, grafikda va ovozli izohda bir xil bo‘lishi kerak. Bu quyidagicha tekshirildi:

| Bog‘lanish | Tekshiruv | Natija |
|---|---|---|
| Nazariya ↔ 2D simulyator kodi | 72 ta ekspert etalon hisobi; `tests/test_sims_physics.py` 148 ta test haqiqiy JS ni brauzerda chaqiradi | 148/148 (Edge, Chromium, WebKit) |
| Nazariya ↔ 3D model kodi | 354 ta fizik funksiya o‘qildi, 142 ta etalon hisobi | tafovutlar tuzatildi (3DA, 3DB, 3DO) |
| Kod ↔ ekrandagi son | simulyator natija jadvali etalon bilan; `−0,00` ko‘rinishi tuzatildi (SIM-F1) | o‘tdi |
| Matn ↔ ovoz | ovozli izoh matni ekspert tomonidan o‘qildi (118 + 414 qadam); brauzerda nutq matnida o‘qib bo‘lmaydigan belgi 0 | 1894 ta matn, belgi qoldig‘i 0 |
| Konstantalar | `tests/test_constants.py`: 31 ta konstanta CODATA 2022 | o‘tdi |

## 5. Cheklovlar

- Har bir formulaning ma’nosi ekspert o‘qishi bilan tekshirildi. Hamma formulalar uchun ramziy (CAS) tekshiruv qilinmadi.
- Formulalarning ovozli o‘qilishi avtomatik tekshirildi (belgi qoldig‘i, qoidalar). Odam tomonidan tinglanmadi ([AUDIO_AUDIT.md](AUDIO_AUDIT.md)).
- Laboratoriyalardagi 658 formulaning hammasi ham alohida tahlil qilinmadi: 178 tasi alohida, qolganlari namunaviy jadvallarni (37 ta) va kodni (30 ta) qayta hisoblash orqali bilvosita tekshirildi.
