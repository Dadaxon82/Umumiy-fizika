# Ilmiy ekspertiza — SCIENTIFIC_AUDIT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 6-, 7-, 11-bandlar. Boshlang‘ich holat: `main` dagi `028fa3d`. Barcha topilmalar: [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv).

## 1. Qamrov

| Hudud | Manba fayllar | Birliklar | Nima tekshirildi |
|---|---|---|---|
| Mexanika (MEX) | `gen/lec_mex.py` | M1–M7 | nazariya, formulalar, ishlangan misollar, test savollari, simulyator topshiriqlari |
| Molekulyar fizika, atom va yadro (MA) | `gen/lec_mol.py`, `gen/lec_atom.py`, `gen/other.py` | M8–M11, M25–M27, lug‘at, mustaqil ta’lim | xuddi shu + 141 atama va 45 mustaqil ta’lim mavzusi |
| Elektr va magnetizm (EL) | `gen/lec_el.py` | M12–M18 | xuddi shu |
| Optika (OPT) | `gen/lec_opt.py` | M19–M24 | xuddi shu |
| Laboratoriyalar (LAB) | `gen/lab_intro.py`, `gen/labs_a.py`, `gen/labs_b.py` | kirish + 29 ish (33 mashg‘ulot) | nazariya, formulalar, namunaviy jadvallar, Python kodi, noaniqlik hisobi, xavfsizlik |
| 2D simulyatorlar (SIM) | `js/sims.js`, `gen/tours.py` | 36 model, 118 ovozli namoyish qadami | fizik model, integrator, ekrandagi natija, grafik, ovozli izoh |
| 3D modellar (3DA, 3DB, 3DO) | 29 ta `*-modellari.html`, `gen/lec_*.py` dagi `sim3d` | 29 model, 131 sahna, 414 qadam | fizik funksiyalar, sahna parametrlari, ovozli namoyish, matn |

Ish usuli:

- Har bir birlik manba fayldan o‘qildi. Har bir sonli da’vo Python da qayta hisoblandi.
- Konstantalar CODATA 2022 (NIST) bilan, birliklar BIPM SI Brochure (9-nashr) bilan solishtirildi. Yadro ma’lumotlari AME2020, NUBASE2020 va ENSDF bilan, noaniqlik hisobi JCGM 100:2008 (GUM) bilan solishtirildi.
- Har bir topilma uchun «eski matn → taklif → ilmiy asos» yozildi. Keyin har biri alohida ko‘rib chiqildi: qabul qilindi, tahrir bilan qabul qilindi yoki rad etildi.
- Tuzatishlar faqat manbaga (`gen/*.py`, `js/*.js`, model sahifalari) kiritildi, HTML esa `gen/build.py` bilan qayta yaratildi.

## 2. Natijalar

| Hudud | Topilma | Jiddiy (P1) | Kichik (P2) | Shubhali (P3) | O‘zgarishsiz qabul | Tahrir bilan qabul | Rad etildi |
|---|---:|---:|---:|---:|---:|---:|---:|
| MEX | 9 | 0 | 9 | 0 | 8 | 1 | 0 |
| MA | 17 | 2 | 12 | 3 | 15 | 2 | 0 |
| EL | 9 | 0 | 8 | 1 | 9 | 0 | 0 |
| OPT | 6 | 1 | 5 | 0 | 4 | 2 | 0 |
| LAB | 24 | 4 | 19 | 1 | 24 | 0 | 0 |
| SIM | 23 | 4 | 17 | 2 | 23 | 0 | 0 |
| 3DA | 10 | 0 | 8 | 2 | 7 | 0 | 3 |
| 3DB | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 3DO | 17 | 4 | 13 | 0 | 8 | 2 | 7 |
| **Jami** | **116** | **15** | **92** | **9** | **99** | **7** | **10** |

Kritik (P0) xato topilmadi. Tasdiqlangan 106 ta topilmaning hammasi tuzatildi.

Topilma turlari: formula 22, ovozli izoh 17, son qiymat 14, mos kelmaslik 12, birlik 9, ma’lumot 6, kod 6, test savoli 6, belgilash 6, noaniqlik 4, yorliq 4, konstanta 4, algoritm 2, lug‘at 2, grafik 2.

### 2.1. Jiddiy (P1) tuzatishlar

| ID | Joy | Xato | Tuzatish |
|---|---|---|---|
| OPT-01 | M23, Stefan–Bolsman qonuni | σT⁴ «energetik ravshanlik» deb atalgan; kursda «ravshanlik» — luminance | «energetik yorituvchanlik» (ISO 80000-7, M_e) |
| MA-01 | M27, termoyadro sintezi | D–T reaksiyasi «Quyosh va yulduzlar energiyasining manbai» deb ko‘rsatilgan | Quyoshda vodorod pp-zanjir va CNO sikli orqali yonadi; D–T — yerdagi reaktorlar uchun |
| MA-02 | M26, alfa-yemirilish | Chiziqli spektr tunnel effekti bilan izohlangan | Tunnel effekti yarim yemirilish davrlarining katta farqini (Geiger–Nuttall) tushuntiradi; energiya chiziqli, chunki sathlar diskret |
| LAB-01 | 15-ish, Kleman–Dezorm | Keltirib chiqarishda daraja noto‘g‘ri: (p₁/p₀)^(γ−1) = (p₁/p₂)^γ | p₁/p₀ = (p₁/p₂)^γ, ya’ni γ = ln(p₁/p₀)/ln(p₁/p₂) |
| LAB-02, LAB-03 | 4-ish, zichlik noaniqligi | m₁ surat va maxrajda qatnashadi, lekin xatoliklar mustaqil deb kvadratlar yig‘indisida qo‘shilgan (matnda va kodda) | Xususiy hosilalar bilan hisoblash |
| LAB-04 | 4-ish, havo pufakchalari | Pufakchalar m₂ ni «oshiradi» deyilgan | Qo‘shimcha Arximed kuchi m₂ ni kamaytiradi, zichlik kattalashib chiqadi |
| SIM-01 | `planck` simulyatori | B_λ ning birlik ko‘paytuvchisi 10⁻¹² (o‘q yorlig‘i kVt) | 10⁻³ |
| SIM-02 | `beam` ovozli namoyishi | Egilish «millimetrning bir necha o‘ndan biri» deyilgan | f = Fl³/(48EI) ≈ 6,7 mm |
| SIM-03 | `wheatstone` simulyatori | Muvozanat chegarasi 10⁻⁶ A: slayder qadamida muvozanat hech qachon ko‘rsatilmaydi | 10⁻⁵ A |
| SIM-04 | `coulomb` simulyatori | Kuch mN da 2 ta qiymatli raqam bilan (0,022 mN) | N da, 3 ta qiymatli raqam |
| 3DO-01…03 | M4 ovozli namoyishi | Prujina bikrligi «nyuton metr» deb aytilgan | «nyuton taqsim metr» (N/m) |
| 3DO-14 | Yadro kuchlari modeli matni | Matn slayderda «3 fm dan keyin Kulon ustun» bo‘lishini aytadi, model esa buni ko‘rsatmaydi | Matn modelning o‘zi ko‘rsatadigan holatga moslandi (≈ 4 fm) |

### 2.2. Rad etilgan topilmalar (10)

| ID | Taklif | Rad etish sababi |
|---|---|---|
| 3DA-01 | Temir c = 460 → 450 J/(kg·K) | 460 — mintaqadagi maktab va OTM jadvallaridagi qiymat; CRC (449) dan farqi 2,5 % ichida, modelning o‘quv maqsadiga ta’sir qilmaydi |
| 3DA-09, 3DA-10 | Al va Fe solishtirma qarshiligini almashtirish | Kurs adabiyotidagi (Serway) qiymatlar; farq 3–6 %, natija 2 ta qiymatli raqam bilan ko‘rsatiladi |
| 3DO-06…12 | Ovozli matndagi raqamlarni so‘z bilan yozish | `js/app.js` dagi `normUz` raqamlarni o‘zi so‘zga aylantiradi; brauzerda tekshirildi, talaffuz to‘g‘ri |

### 2.3. Qo‘shimcha topilmalar

Ekspertizadan keyingi brauzer va avtomatik testlar yana quyidagilarni topdi (hammasi tuzatildi):

| ID | Mazmun |
|---|---|
| SIM-F2 | Mayatnik davri katta amplitudada T₀(1+θ₀²/16) taqribiy formula bilan hisoblanardi (60° da 0,4 % xato). Endi aniq davr T₀/AGM(1, cos(θ₀/2)) ko‘rsatiladi, taqribiy formula esa alohida qatorda |
| SIM-F3 | Induksiya modelida vaqt sekinlashtirilgani aytilmagan edi. Endi «Vaqt t» va «Animatsiya tezligi» ko‘rsatiladi; ε_max = 1,5π·1,25^−2,5·NvB₀a |
| SIM-F4 | Bor radiuslari a₀ = 0,0529 nm bilan; endi CODATA a₀ = 0,0529177 nm |
| SIM-F5 | Ko‘rinadigan nurlanish ulushi 380–750 nm va qo‘pol yig‘indi bilan; endi ma’ruzalardagi 380–760 nm va aniq integral |
| SIM-F6 | Kapillyarlik variantlarida matndagi σ hisobdagi qiymatdan farq qilardi |
| SIM-F7 | Frank–Gers: E₁ = 4,9 eV → 4,887 eV (NIST ASD, Hg 6s6p ³P₁), λ = 253,7 nm |
| 3DO-18 | ¹⁶⁶Er 4⁺ sathi 264,9 → 265,0 keV (ENSDF 264,985 keV; ma’ruza matni bilan bir xil) |
| LAB-25 | Kirish qismidagi Python namunasidagi sonlar «namunaviy (o‘quv) ma’lumot» deb belgilandi |

Laboratoriya ishlari uchun 3D modellar tayyorlayotgan parallel ish (alohida branch) yana 4 ta topilma berdi. Ularning har biri qayta hisoblab tasdiqlandi va tuzatildi (`4cc69b4`):

| ID | Mazmun |
|---|---|
| LAB-27 | 4-ish: shisha zichligi 998,2·25,30/10,12 = 2495,5 kg/m³; jadval va natijada 2495 edi, to‘g‘ri yaxlitlash 2496 |
| LAB-28 | 22-ish: «ampermetr klassi 1,0» bilan xatolik ko‘rsatishning 1 % idan olingan edi (±4 mA). Aniqlik klassi shkala chegarasiga nisbatan (IEC 60051-1, GOST 8.401). Endi: shkalasi 500 mA bo‘lsa, har bir tok ±5 mA, I₁+I₂−I₃ uchun ≈ ±9 mA. Tugun qoidasi bo‘yicha xulosa o‘zgarmadi |
| LAB-29 | 24-ish: burchak va radius xatoliklari hissasi ≈0,4 mkT deyilgan, hisob bo‘yicha 0,46–0,49 va 0,13 → ≈0,5 mkT. 0,4 bilan natijadagi ±0,5 chiqmaydi |
| LAB-30 | 26-ish: n̄ = 1,5095 → 1,510 (lab kodi ham 1,510). Burchak xatoligi hissasi to‘rt burchak bo‘yicha o‘rtacha ≈0,030; avvalgi 0,025 faqat 50° qatoriga mos edi. Natija 1,51 ± 0,03 o‘zgarmadi |

Ovozli izohlardagi talaffuz xatolari (TTS-01…09) [AUDIO_AUDIT.md](AUDIO_AUDIT.md) da.

## 3. Avtomatik ilmiy testlar

| Test | Nima tekshiriladi | Natija |
|---|---|---|
| `tests/test_constants.py` | `gen/*.py`, `js/*.js` va 3D sahifalarda 31 ta konstantaning har bir yozuvi CODATA 2022 qiymatini yozilgan xona aniqligigacha to‘g‘ri yaxlitlaydi | o‘tdi |
| `tests/test_content.py` | ma’ruza va laboratoriya bo‘limlari to‘liq; test savollari: 4 ta har xil variant, kalit, izoh, takror yo‘q | 6/6 o‘tdi |
| `tests/test_lab_code.py` | 29 ta laboratoriya Python kodi alohida jarayonda bajariladi | 29/29 o‘tdi |
| `tests/test_sims_physics.py` | 36 ta simulyatorning haqiqiy JS kodi brauzerda chaqirilib, natija analitik formulaga solishtiriladi | 148/148 (Edge, Chromium, WebKit) |

## 4. Tekshirilmagan yoki cheklangan joylar

- Ekspertlar formulalarni manba matnidan o‘qidi. Chizilishi keyin brauzerda alohida tekshirildi: yakuniy testda 63 sahifada 2987 ta formula, uchta brauzerda xato 0 ([FORMULA_VALIDATION.md](FORMULA_VALIDATION.md)).
- Ma’ruza ekspertizasida `sim3d` (3D namoyish) matnlari chiqarib qo‘yilgan; ular 3D model ekspertizasida (3DA, 3DB, 3DO) tekshirildi.
- `koinot-modellari.html`: har bir yulduz va Mahalliy guruh galaktikasining koordinata hamda masofalari tekshirilmadi. Quyosh, Somon yo‘li, M31, R₀ va Quyosh sistemasi jadvallari etalon bilan solishtirildi. Masofalarni siqib ko‘rsatish (vizual masshtab) va kamera yo‘llari ham tekshiruvdan tashqarida.
- `yemirilish-modellari.html`: Monte-Karlo gistogrammalari brauzerda alohida yurgizilmadi, magnit maydonda og‘ish faqat yo‘nalish bo‘yicha tekshirildi. `yadro-modellari.html`: o‘yin qismi va vizual effektlar (Sommerfeld presessiyasi «bo‘rttirilgan» deb belgilangan) tekshirilmadi.
- Gamov modelidagi yarim yemirilish davri real qiymatdan taxminan 20 marta qisqa. Bu soddalashtirish modelning o‘zida yozilgan; o‘zgartirilmadi.
- Mustaqil ta’limdagi «mikroto‘lqinli pechda moy suvdan tez isiydi» degan da’voni oflayn manba bilan tasdiqlab bo‘lmadi. Xato deb belgilanmadi.
- Ekspertiza yozuvlari (99 ta ilmiy asos va 122 ta «tekshirilmagan qism» izohi) dastlab ingliz tilida yozilgan. [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv) va [AUDIT_COVERAGE.csv](AUDIT_COVERAGE.csv) ga ularning o‘zbekcha tarjimasi kiritildi. Tarjimada har bir yozuvdagi sonlar asl matn bilan avtomatik solishtirildi (0 ta farq); ba’zi atamalar qavs ichida inglizcha qoldirildi.
