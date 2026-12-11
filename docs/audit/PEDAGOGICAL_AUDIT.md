# Pedagogik va metodik audit — PEDAGOGICAL_AUDIT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 10–12-bandlar. Topilmalar: [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv).

Fan dasturi, mavzular ketma-ketligi, o‘quv yuklamasi va JN 30 / ON 20 / YaN 50 taqsimoti o‘zgartirilmadi. Quyidagi sonlar `gen/lec_*.py`, `gen/labs*.py` dagi manba ma’lumotlari va yaratilgan HTML sahifalardan skript bilan olindi. Taxminiy (kalit so‘z bo‘yicha) hisoblar alohida belgilangan.

## 1. Ma’ruza tuzilmasi va 10-banddagi ketma-ketlik

Har bir ma’ruza (M1–M27) bir xil 10 bo‘limli shablonda yaratiladi (`gen/build.py`, `lecture_page`).

| 10-banddagi bosqich | Ma’ruzadagi bo‘lim | 27 ma’ruzada jami |
|---|---|---:|
| Hook (muammoli vaziyat) | alohida bo‘lim yo‘q; 1-bo‘lim maqsad bayoni bilan boshlanadi | — (PED-02) |
| Learning Outcomes | 1. «Maqsad va kutilayotgan natijalar» + fan dasturidagi TN | 109 natija |
| Core Concept | 2. «Reja va tayanch tushunchalar» | 135 reja bandi, 192 tushuncha |
| Mathematical Model | 3. «Nazariy qism» | ma’ruza sahifalarida 1730 formula |
| Visualization | 5. «Interaktiv model» | har ma’ruzada 1–2 ta 2D model (30 xil) va 3D blok |
| Worked Example | 4. «Ishlangan misollar» | 54 (har ma’ruzada 2 ta) |
| Misconception | 7. «Tipik xato tushunchalar» | 84 juftlik «noto‘g‘ri tasavvur — to‘g‘ri tushuncha» |
| Simulation Task | 5-bo‘lim, «Model bilan topshiriqlar» | 253 |
| Assessment | 8. «Nazorat testi», 9. «Blits-so‘rov» | 270 test savoli, 135 blits savol |
| Reflection | alohida bo‘lim yo‘q | — (PED-02) |

Qo‘shimcha bo‘limlar: 6. «Sun’iy intellekt bilan ishlash topshirig‘i» (27 ta; hammasida Python bilan hisoblash yoki modellash bor) va 10. «Adabiyotlar» (117 ta manba va xalqaro darsliklar ro‘yxati).

## 2. 13 ta majburiy komponent

| # | Komponent | Holat | Dalil |
|---:|---|---|---|
| 1 | Qiziqarli muammoli vaziyat | yo‘q | PED-02 (ochiq, P3) |
| 2 | O‘lchanadigan ta’lim natijalari | bor | 109 natija; Blum tahlili 3-bo‘limda |
| 3 | Tayanch tushunchalar | bor | 192 |
| 4 | Fundamental fizik qonuniyatlar | bor | nazariy qism; ilmiy tekshiruv: [SCIENTIFIC_AUDIT.md](SCIENTIFIC_AUDIT.md) |
| 5 | Formulalarning keltirib chiqarilishi | bor, chuqurligi har xil | [FORMULA_VALIDATION.md](FORMULA_VALIDATION.md); keltirib chiqarish to‘liqligi alohida o‘lchanmadi |
| 6 | Grafik va vizual tushuntirish | bor | 27/27 ma’ruzada 2D model va 3D blok |
| 7 | Bosqichma-bosqich yechilgan masalalar | bor | 54; hamma oraliq sonlar qayta hisoblangan |
| 8 | Kimyo faniga integratsiya | bor | 27/27, 82 band (4-bo‘lim) |
| 9 | Tipik noto‘g‘ri tushunchalar | bor | 84 |
| 10 | Interaktiv simulyatsiya topshirig‘i | bor | 253 |
| 11 | Mustaqil fikrlash topshiriqlari | bor | 27 SI topshirig‘i, mustaqil ta’lim mavzulari va keys-stadi (`mustaqil.html`) |
| 12 | Nazorat savollari | bor | 270 test + 135 blits |
| 13 | Ilmiy adabiyotlar | bor | 117 manba |

## 3. Blum taksonomiyasi

109 ta ta’lim natijasi bosh fe’li bo‘yicha taxminan tasniflandi (fe’l lug‘ati bilan, qo‘lda tuzatilmagan):

| Daraja | Natijalar |
|---|---:|
| Remember (eslab qolish) | 1 |
| Understand (tushunish) | 12 |
| Apply (qo‘llash) | 59 |
| Analyze (tahlil) | 22 |
| Evaluate (baholash) | 5 |
| Create (yaratish) | 0 |
| aniqlanmadi | 10 |

Har ma’ruzada natijalar qamragan darajalar soni: eng kami 1, median 2, eng ko‘pi 4.

Xulosa:

- natijalar asosan «qo‘llash» va «tahlil» darajasida;
- «yaratish» darajasi natijalarda yo‘q, lekin topshiriqlarda bor: SI topshiriqlarining 27 tasida ham talaba Python da o‘z hisobini yoki modelini tuzadi;
- natijalar matnini o‘zgartirish fan dasturidagi ta’lim natijalariga bog‘liq, shuning uchun muallif qaroriga qoldirildi.

## 4. Kimyo yo‘nalishi (60530100) bilan bog‘lanish

Har ma’ruzada «Kimyogar uchun: fizika va kimyo bog‘liqligi» bloki bor (27/27, jami 82 band, har birida 3–4 ta).

10.2-banddagi yo‘nalishlar bo‘yicha kalit so‘z tahlili (taxminiy):

| Yo‘nalish | Ma’ruzalar soni | Ma’ruzalar |
|---|---:|---|
| Spektroskopiya | 12 | M6, 7, 15, 17–23, 25, 27 |
| Zamonaviy instrumental tahlil | 14 | M1, 10–18, 20–22, 27 |
| Fizik kimyo (eritma, sirt tarangligi, adsorbsiya, fazaviy o‘tish) | 8 | M7, 11, 13, 15, 18, 21, 22, 24 |
| Molekulyar kinetika | 4 | M1, 3, 5, 8 |
| Kristallografiya | 4 | M12, 17, 20, 22 |
| Kimyoviy termodinamika | 3 | M5, 10, 13 |
| Elektrokimyo | 3 | M13, 16, 18 |
| Atom va molekula tuzilishi | 3 | M5, 7, 27 |
| Materialshunoslik | 3 | M4, 11, 19 |
| Diffuziya | 1 | M8 |

M2, M9 va M26 dagi bandlar bu kalit so‘zlarga tushmadi, lekin kimyoviy misollar ularda ham bor. Masalan, M26 da nishonlangan atomlar va radiouglerod usuli keltirilgan.

Kalit so‘z tahlili faqat bog‘lanish borligini ko‘rsatadi, chuqurligini baholamaydi. Kimyoviy termodinamika, elektrokimyo va diffuziya bo‘yicha bloklarni kengaytirish mumkin, lekin bu fan dasturi doirasidagi mualliflik qarori.

## 5. Testlar va baholash (12-band)

### 5.1. Test savollari

| Tekshiruv | Natija |
|---|---|
| Savollar | 270 (27 × 10), har birida 4 variant va bitta kalit |
| Kalit indeksi variantlar ichida | 270/270 |
| Takroriy savol matni | 0 |
| Bir savolda bir xil variant | 0. Avtomatik solishtirish 10 ta shubhali holat berdi; hammasi qo‘lda ko‘rildi va belgilar bilan farq qiladi (√2 s va 2 s, I_c + ma² va I_c − ma²) |
| Sahifadagi kalit o‘rni | build vaqtida aralashtiriladi: A 66, B 72, C 62, D 70 |
| Har savolda izoh | 270/270 |

Ekspert tekshiruvida 8 ta test topilmasi chiqdi; hammasi tuzatildi:

| ID | Muammo |
|---|---|
| MA-04, MEX-08 | Chalg‘ituvchi variant ham to‘g‘ri edi (ikki to‘g‘ri javob) |
| MA-05, EL-06 | Savol noaniq edi: A ishorasi yoki yo‘nalish qoidasi belgilanmagan |
| EL-02 | Ikki variant bir xil qiymat (3600 J = 3,6·10³ J) |
| MA-06 | «ikki yarim yemirilish davri» 2,5 deb tushunilishi mumkin edi |
| LAB-21 | Variantlar laboratoriya kirish qismidagi yaxlitlash qoidasiga zid edi |
| OPT-03 | Izohda «cos φ marta kamayadi» xato edi |

`tests/test_content.py` quyidagilarni avtomatik tekshiradi:

- test tuzilmasi va savollar soni (270);
- har bir savolda kalit bitta;
- kalit o‘rinlarining taqsimoti.

### 5.2. Ball hisoblash

| Joy | Tekshiruv | Natija |
|---|---|---|
| O‘z-o‘zini tekshirish testi (`js/app.js`) | kod o‘qildi: tanlangan variant `data-a` bilan solishtiriladi; to‘liq javob berilganda foiz, aks holda «Javob berilgan: n/10» chiqadi | to‘g‘ri |
| Baho kalkulyatori (`baholash.html`) | JN = 1-MT (5) + DF (20) + 2-MT (5) = 30; ON 20; YaN 50; saralash 18 / 12 / 30 (60 %); 90 dan — a’lo, 70 dan — yaxshi, 60 dan — qoniqarli | sahifadagi rubrika matni bilan bir xil |
| JN 30 / ON 20 / YaN 50 | `git diff 028fa3d` | o‘zgarmagan. Faqat kalkulyator maydonlari `id="on"`/`id="yn"` → `calc-on`/`calc-yn` qilindi, chunki ular bo‘lim `id` lari bilan takrorlanardi (HTML xatosi) |

### 5.3. Feedback va baholash turlari

- **Formativ:** har ma’ruzadagi 10 savollik test izoh bilan. Izohlar qisqa: median 18,5 belgi, 205 tasi 30 belgidan kam. Ko‘pincha faqat formula yoki javob beriladi, boshqa variantlar nega noto‘g‘riligi tushuntirilmaydi (PED-01, ochiq). Izohlarni kengaytirish 270 ta yangi matn va ular uchun ovoz yozishni talab qiladi, shuning uchun muallif bilan kelishib bajarish tavsiya etiladi.
- **Summativ:** JN, ON, YaN rubrikalari, TN va nazorat matritsasi (`baholash.html`).
- **Diagnostik:** alohida kirish testi yo‘q. Blits-so‘rov (135 savol) dars boshida shu maqsadda ishlatilishi mumkin.

## 6. Virtual laboratoriyalar (11-band)

Qamrov:

- `laboratoriya.html` — umumiy kirish qismi;
- 29 ta to‘liq laboratoriya sahifasi;
- ikki mashg‘ulotli ishlarning ikkinchi raqami uchun 4 ta yo‘naltiruvchi sahifa (`lab7`, `lab14`, `lab16`, `lab32`): ular birinchi mashg‘ulot sahifasiga o‘tkazadi, masalan `lab14` → `lab13`.

15 komponent bo‘yicha (29 ta to‘liq sahifa):

| Komponent | Holat |
|---|---|
| Maqsad, nazariy asos, jihozlar, tartib, xavfsizlik, nazorat savollari, hisobot va baholash | 29/29 |
| Virtual o‘lchash asboblari (virtual model) | 25/29 (`lab3`, `lab10`, `lab11`, `lab18` da yo‘q) |
| O‘lchash natijalari va jadval | 29/29. Hammasi «namunaviy (o‘quv) natijalar» deb belgilangan; kirish qismi ham belgilandi (LAB-25) |
| Matematik hisoblash | 29/29. Ekspert 178 formulani tekshirdi, 37 jadval Python da qayta hisoblandi; 28 ta topilma tuzatildi (LAB-01…24, LAB-27…30) |
| Python kodi | 29 ta ish kodi har test yurgizilganda alohida jarayonda bajariladi va natijasi matn bilan solishtiriladi (`tests/test_lab_code.py`, 29 test); kirish qismidagi kod ekspert tomonidan bajarildi |
| Grafiklar | 15/29 ishda aniq grafik topshirig‘i bor (masalan, qiyalikdan kattalik topish: lab5, 6, 8, 9, 10, 15, 18–20, 23–25, 29, 31, 33); qolganlarida hisobot shabloni «Grafik (zarur bo‘lsa)» deydi. Python kodlari grafik chizmaydi |
| Statistik tahlil | eng kichik kvadratlar usuli 13/29, o‘rtacha va standart chetlanish 11/29 |
| O‘lchash noaniqligi (GUM) | qisman, quyida |
| Natijalarni izohlash | 29/29: hisobot shablonida xulosa talab qilinadi |

GUM tamoyillari bo‘yicha (kalit so‘z tahlili, taxminiy):

| GUM elementi | Ishlar |
|---|---:|
| Nisbiy xatolik | 29/29 |
| Xatolikning tarqalishi (xususiy hosilalar yoki kvadratik yig‘indi) | 16/29 |
| A tur (statistik) baholash | 12/29 |
| B tur (asbob xatoligi) | 1/29 (`lab1`) |
| Kengaytirilgan noaniqlik (k = 2) | 1/29 (`lab30`) |
| Ishonch ehtimoli, Styudent koeffitsiyenti | 1/29 (`lab1`) |

Kirish qismida GUM, A va B tur, yig‘ma va kengaytirilgan noaniqlik, Styudent koeffitsiyenti tushuntirilgan.

B tur noaniqlikni har bir ishga qo‘shish uchun laboratoriyadagi haqiqiy asboblarning aniqlik sinfi yoki pasport xatoligi kerak. Bu ma’lumot repozitoriyada yo‘q. Uni o‘ylab topish 21-banddagi taqiqqa zid, shuning uchun bu kamchilik ochiq qoldirildi (LAB-26, P2). Tavsiya: kafedra asboblar ro‘yxatini aniqlik sinflari bilan bersa, har bir ishning «Natijalarni hisoblash» bo‘limiga B tur va kengaytirilgan noaniqlik qo‘shiladi.

## 7. Ochiq qolgan pedagogik kamchiliklar

| ID | Kamchilik | Nega ochiq |
|---|---|---|
| PED-01 | Test izohlari qisqa | 270 ta yangi matn va ular uchun ovoz kerak; muallif bilan kelishish lozim |
| PED-02 | Alohida «Hook» va «Reflection» bo‘limlari yo‘q | Ma’ruza tuzilmasi — mualliflik qarori; fan dasturini o‘zgartirmasdan qo‘shish mumkin (tavsiya trackerda) |
| LAB-26 | B tur va kengaytirilgan noaniqlik ko‘p ishlarda yo‘q | Haqiqiy asboblar xatoligi ma’lumoti kerak |
