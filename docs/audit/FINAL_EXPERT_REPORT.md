# Yakuniy ekspert xulosasi — FINAL_EXPERT_REPORT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 16-, 19- va 20-bandlar. Ish jurnali: [AUDIT_PROGRESS.md](AUDIT_PROGRESS.md). Barcha topilmalar: [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv).

> **Ekspertizani kim bajargani.** Audit, tuzatishlar, testlar va baholashni sun’iy intellekt modeli Claude (Anthropic) bajardi. Ilmiy ekspertiza mavzu guruhlari bo‘yicha uning yordamchi agentlariga bo‘lib berildi; har bir topilma keyin alohida ko‘rib chiqildi. Inson-ekspertlar (fizik, metodist, dasturchi) ishtirok etmadi.
>
> Shuning uchun 3-bo‘limdagi baho loyihaning ichki o‘z-o‘zini baholashi hisoblanadi. U rasmiy akkreditatsiya, sertifikat yoki QS/THE bahosi emas. Natijalarni fan o‘qituvchisi yoki mustaqil ekspert ko‘rib chiqishi tavsiya etiladi.

## 1. Asosiy ma’lumotlar

| Ko‘rsatkich | Qiymat |
|---|---|
| Repozitoriy | [Dadaxon82/Umumiy-fizika](https://github.com/Dadaxon82/Umumiy-fizika) |
| Boshlang‘ich holat | `main`, `028fa3d` |
| Audit davomida birlashtirilgan `main` | `5053ef5`: boshqa sessiya qo‘shgan 29 ta laboratoriya 3D modeli (`04ae0f6`), merge — `892c6e1`; `0f8cd8f`: annotatsiya (muallif so‘rovi, `6eb2642` bilan bir xil), merge — `25c8bc2` |
| Branch | [`audit/international-quality-upgrade`](https://github.com/Dadaxon82/Umumiy-fizika/tree/audit/international-quality-upgrade) |
| Sayt va testlardagi o‘zgarishlar | 50 ta audit commiti (oxirgisi `da063e0`); `main` (`0f8cd8f`) ga nisbatan: 159 ta fayl, +4597 / −701 qator. Hisobotlar alohida commitlarda |
| Yakuniy testlar o‘tkazilgan commit | `da063e0` |
| Pull Request | [Pull Request ochish](https://github.com/Dadaxon82/Umumiy-fizika/compare/main...audit/international-quality-upgrade?expand=1) (`gh` o‘rnatilmagan, shuning uchun havola orqali ochiladi) |
| Preview | alohida preview yo‘q: GitHub Pages sayti `main` branchidan quriladi. Branchni yuklab olib, istalgan statik server bilan ochish mumkin; yakuniy testlar shunday bajarildi (lokal `http.server`, `/Umumiy-fizika/` yo‘li bilan) |
| `main` ga birlashtirish | qilinmagan, muallif tasdig‘ini kutadi |

## 2. Sonli natijalar (20-band)

| Ko‘rsatkich | Soni | Izoh |
|---|---:|---|
| Tekshirilgan sahifalar | 159 | Barcha HTML fayllar havola tekshiruvidan o‘tdi (4005 havola, xato 0). 128 ta sahifa uchta brauzer dvigatelida ochildi: konsol xatolari, so‘rovlar, formulalar, nutq matnlari. Mazmuni ekspert tomonidan o‘qildi: 27 ma’ruza, laboratoriya kirish qismi va 29 ish (33 mashg‘ulot), lug‘at (141 atama), mustaqil ta’lim (45 mavzu), 36 ta 2D va 29 ta 3D model. `main` dan kelgan 29 ta laboratoriya 3D modeli va lab sahifalaridagi ularning bloklari faqat avtomatik tekshirildi |
| Tekshirilgan formulalar | 2417 | Manba matnida: ma’ruzalar 1730, lug‘at va mustaqil ta’lim 29, laboratoriyalar 658 (178 tasi alohida tahlil qilindi). Sahifada chizilishi: 63 sahifada 2987 ta KaTeX formulasi, uchta brauzerda xato 0 |
| Tekshirilgan simulyatsiyalar | 65 (+29) | 36 ta 2D model: 148 ta avtomatik fizik test, 72 ta etalon hisobi, 118 ta ovozli namoyish qadami. 29 ta 3D model sahifasi: 131 sahna, 354 fizik funksiya, 142 ta etalon hisobi, 414 qadam. `main` dan kelgan 29 ta laboratoriya 3D modeli: faqat yuklanish, konsol, WebGL, canvas nomlari (A11Y-12) va konstantalar testi, ekspert hisobi yo‘q |
| Tekshirilgan animatsiyalar | 65 (+29) | 36 ta 2D model 30 va 120 kadr/s da (8 tasi uzluksiz animatsiya: «Pauza» va reduced-motion, 16 holat). 58 ta 3D sahifa: WebGL konteksti yo‘qolishi va tiklanishi. 3D bloklar ko‘prigi: 27/27 |
| Tekshirilgan audio fayllar | 2275 (tinglangan: 0) | Fayl darajasida: manifest bilan mosligi, hajm. Matn darajasida: 2275 ta noyob nutq matni (66 sahifada 2714 ta). Birorta MP3 odam tomonidan tinglanmadi |
| Aniqlangan ilmiy va matematik xatolar | 121 | tasdiqlangan topilmalar: 106 tasi ekspertizadan, 15 tasi testlar va qo‘shimcha tekshiruvlardan; yana 10 tasi asos bilan rad etildi. P1 — 15, P0 topilmadi |
| Aniqlangan dasturiy xatolar | 37 | P1 — 2: A11Y-07, INF-01 (animatsiyani to‘xtatib bo‘lmasligi; avtomatik test va CI yo‘qligi) |
| Bartaraf etilgan kamchiliklar | 151 | tasdiqlangan 160 ta kamchilikdan |
| Bartaraf etilmagan kamchiliklar | 9 | 2.1-bo‘limdagi ro‘yxat |
| Muvaffaqiyatli testlar | 1214 | pytest 841 (Edge bilan; 4 tasi o‘tkazib yuborildi, sababi TEST_REPORT da); `test_sims_physics` Chromium 148; `test_sims_physics` WebKit 148; `test_tts_speech` Chromium 21; `test_tts_speech` WebKit 21; brauzer testi Edge: 12/12 tekshiruv turi; brauzer testi Chromium: 12/12 tekshiruv turi; brauzer testi WebKit: 11/12 tekshiruv turi |
| Muvaffaqiyatsiz testlar | 1 | WebKit: keyboard — A11Y-13, ochiq; xuddi shu tekshiruv takrorlanganda 10/10 o‘tdi (TEST_REPORT, 4-bo‘lim) |
| Dastlabki ekspert bahosi | 73,5 / 100 | «yaxshi, ammo takomillashtirish zarur» (3-bo‘lim) |
| Yakuniy ekspert bahosi | 86,5 / 100 | «yuqori daraja». Maqsad (kamida 95 ball) ga erishilmadi |
| Branch va Pull Request | — | 1-bo‘limda |
| Preview | — | 1-bo‘limda |

Topilmalar guruhlar bo‘yicha:

| Guruh | Topilmalar | Rad etildi | Tasdiqlangan | P1 | P2 | P3 | Tuzatildi | Tuzatilmagan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ilmiy va matematik | 131 | 10 | 121 | 15 | 88 | 18 | 120 | 1 |
| Dasturiy | 37 | 0 | 37 | 2 | 20 | 15 | 31 | 6 |
| Pedagogik | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 2 |
| **Jami** | **170** | **10** | **160** | **17** | **108** | **35** | **151** | **9** |

Guruhlar `ISSUE_TRACKER.csv` dagi `category` ustuni bo‘yicha ajratildi:

- ilmiy va matematik: formula, son qiymat, birlik, belgilash, konstanta, ma’lumot, noaniqlik, mos kelmaslik, yorliq, grafik, algoritm, lug‘at, test savoli, ovozli izoh mazmuni, laboratoriya, simulyator, laboratoriya kodidagi hisob;
- dasturiy: foydalanish imkoniyati, interfeys, tezlik, xavfsizlik, infratuzilma, nutq matnini tayyorlash (`normUz`) va ovozli matn qoidalari;
- pedagogik: ma’ruza tuzilmasi va test izohlari.

### 2.1. Bartaraf etilmagan kamchiliklar

| ID | Ustuvorlik | Fayl | Kamchilik | Holat |
|---|---|---|---|---|
| AUD-01 | P2 | `audio/uz/manifest.json` | branchda matni o‘zgargan nutq matnlarining MP3 fayli hali yo‘q: yakuniy e2e da 2275 ta noyob matndan 243 tasi (audit tuzatishlari va TTS-10…12 natijasi; shungacha brauzerning Web Speech ovozi ishlaydi) | merge kutilmoqda |
| LAB-26 | P2 | `gen/labs_a.py, gen/labs_b.py calc` | GUM elementlari qisman: B tur noaniqlik (asbob xatoligi) 1/29 ishda, kengaytirilgan noaniqlik (k = 2) 1/29, ishonch ehtimoli 1/29; A tur 12/29, tarqalish 16/29, nisbiy xatolik 29/29 (kalit so‘z tahlili) | ochiq (ma’lumot kerak) |
| PERF-01 | P2 | `css/*.css, vendor/fonts` | Lighthouse Performance (talab ≥ 90; simulyatsiya: mobil 150 ms RTT, 1,6 Mbit/s, CPU 4×): yakuniy da063e0 da mobil (3 o‘lchov medianasi) lecture1 78, laboratoriya 85, lab1 va lecture14 90, simulyatorlar 92, index 97, kuchlar-modellari 98; desktop (1 o‘lchov) lecture1 76, lab1 89 (main dan kelgan 3D sayohat iframe i: TBT 2 → 279 ms), qolganlari 99–100. Boshlang‘ich holatga nisbatan mobil simulyatorlar 98 → 92, laboratoriya 88 → 85; ehtimoliy sabab (tasdiqlanmagan) — CLS uchun qo‘shilgan shriftlarni oldindan yuklash (95b297e): sekin tarmoqda birinchi chizilish kechikadi (simulyatorlar FCP 1,5 → 1,8 s) | ochiq |
| A11Y-13 | P3 | `lab1.html, lab13.html` | faqat WebKit da: Tab bilan hali yuklanmagan 3D iframe ga o‘tilganda sahifa unga aylantirilmaydi (yakuniy e2e: 20 ta iframe fokusidan 5 tasi ekrandan tashqarida qoldi); yakuniy e2e da lab1 va lab14 da shundan keyingi kiritish maydoni ham aylantirish to‘xtashi va yana 1,5 s kutilgandan keyin ham ko‘rinish maydoniga chiqmadi. Edge va Chromium da kuzatilmadi | ochiq |
| CON-01 | P3 | `gen/build.py:163,170; js/app.js:653` | iframe da allow="fullscreen" va allowfullscreen birga: Chrome konsolida ogohlantirish (xato emas) | qabul qilingan istisno |
| NET-01 | P3 | `gen/other.py` | HyperPhysics havolasi http:// (aralash bo‘lmagan, lekin shifrlanmagan) | qabul qilingan istisno |
| PED-01 | P3 | `gen/lec_*.py quiz` | test izohlarining 205 tasi (270 dan) 30 belgidan qisqa (manba matni, HTML teglarsiz; median 18,5 belgi) — ko‘pincha faqat formula yoki javob; nega boshqa variantlar noto‘g‘riligi tushuntirilmaydi | ochiq (muallif qarori) |
| PED-02 | P3 | `gen/lec_*.py` | «Hook» (muammoli savol) va «Reflection» (o‘z-o‘zini baholash) alohida bo‘lim sifatida yo‘q | ochiq (muallif qarori) |
| TTS-13 | P3 | `js/app.js tex2words` | formuladagi qavslar o‘qilmaydi: liftda vazn P = m(g + a) «pe teng em ge plyus a», 11-lab p_t(t_h) «pe te te ha» (3 matn) — tinglovchi mg + a dan ajrata olmaydi | ochiq |

## 3. 100 ballik ichki baho (16-band)

«Oldin» ustuni — `028fa3d` dagi holat. U auditda topilgan kamchiliklar va o‘sha commitda ishga tushirilgan testlar asosida qo‘yildi. Tekshirilmagan jihatlarga ball qo‘yilmadi: ular oxirgi ustunda.

Baho audit doirasiga qo‘yilgan: `028fa3d` dagi mazmun va audit tuzatishlari. Audit davomida `main` dan birlashtirilgan 29 ta laboratoriya 3D modeli bu bahoga kirmaydi: ular ekspert ko‘rigidan o‘tmagan, faqat avtomatik testlarda tekshirilgan.

| № | Mezon | Maks. | Oldin | Keyin | Asosiy dalillar | Nega to‘liq ball emas |
|---|---|---:|---:|---:|---|---|
| 1 | Ilmiy mazmun va fizik qonuniyatlar | 20 | 16 | 19 | 116 ta ekspert topilmasi, 15 tasi jiddiy (P1). Masalan: D–T sintezi Quyosh energiyasining manbai deb berilgan (MA-01); alfa-spektrning chiziqliligi tunnel effekti bilan izohlangan (MA-02); Stefan–Bolsman qonunida «ravshanlik» atamasi (OPT-01). Tasdiqlangan 106 tasi tuzatildi, 10 tasi asos bilan rad etildi ([SCIENTIFIC_AUDIT](SCIENTIFIC_AUDIT.md)) | `koinot` dagi yulduz va galaktika koordinatalari, Monte-Karlo gistogrammalari va o‘yin qismlari tekshirilmadi. Ekspertizani inson-ekspert takrorlamadi |
| 2 | Matematik formulalar va hisoblash aniqligi | 10 | 8 | 9 | 55 ta ekspert topilmasi (formula, son, birlik, belgilash, konstanta) va testlarda topilgan 5 tasi tuzatildi, masalan Kleman–Dezorm tenglamasi (LAB-01), Planck B_λ birligi (SIM-01). 31 ta konstanta CODATA 2022 bilan avtomatik solishtiriladi. 2987 formula (63 sahifa) uchta brauzerda xatosiz chiziladi ([FORMULA_VALIDATION](FORMULA_VALIDATION.md)) | Laboratoriya formulalarining 178/658 tasi alohida tahlil qilindi, qolganlari matn bilan birga o‘qildi |
| 3 | Simulyatsiyalarning fizik ishonchliligi | 15 | 11 | 14 | `028fa3d` da `test_sims_physics` ning 148 testidan 32 tasi xato. Ulardan 25 tasi haqiqiy tafovut: kapillyarlikda Laplas bosimi 30 % gacha farq qilgan, Planck grafigi o‘qida 10⁹ marta xato bo‘lgan. Yakunda 148/148, uchta brauzerda. 3D modellarda 142 ta etalon hisobi ([SIMULATION_VALIDATION](SIMULATION_VALIDATION.md)) | 3D modellar uchun avtomatik fizik test yo‘q (faqat ekspert hisobi). `molekula` modeli Eyler usulida, qat’iy qadamsiz |
| 4 | 2D va 3D animatsiyalar sifati | 10 | 7,5 | 8,5 | 36/36 model kadr chastotasidan mustaqil. 29/29 3D modelda WebGL konteksti tiklanadi (uchta brauzer). 8 ta animatsiyaga «Pauza» va reduced-motion qo‘shildi (A11Y-07). Induksiya modelida vaqt masshtabi ko‘rsatiladi (SIM-F3). Canvaslarga nom berildi (A11Y-09) ([ANIMATION_AUDIT](ANIMATION_AUDIT.md)) | 3D sahifalarda `visibilitychange` yo‘q. Xotira va GPU yuklamasi o‘lchanmadi. Three.js r128 (2021) |
| 5 | Pedagogik va metodik sifat | 10 | 7 | 7 | 13 komponentdan 11 tasi har bir ma’ruzada bor. 109 ta o‘lchanadigan natija Bloom darajalari bo‘yicha tahlil qilindi. «Kimyogar uchun» bloki 27/27 ma’ruzada ([PEDAGOGICAL_AUDIT](PEDAGOGICAL_AUDIT.md)) | Alohida «muammoli vaziyat» (Hook) va «refleksiya» bo‘limlari yo‘q (PED-02). Test izohlari qisqa (PED-01). Bular ma’ruza tuzilmasi va muallif uslubiga tegadi, shuning uchun muallif qarorisiz o‘zgartirilmadi va ball ham o‘zgarmadi |
| 6 | Virtual laboratoriyalar | 10 | 7 | 8 | 28 ta LAB topilmasi tuzatildi. Ulardan 4 tasi jiddiy: Kleman–Dezorm keltirib chiqarishi va zichlik noaniqligi (matnda va kodda). 4 tasi (LAB-27…30: yaxlitlash, aniqlik klassi, xatolik hissasi) ekspertizadan keyin parallel ishda topildi. 30 ta Python kodi bajariladi (29/29 test). 37 ta namunaviy jadval qayta hisoblandi. Namunaviy ma’lumot «o‘quv ma’lumoti» deb belgilandi (LAB-25) | GUM elementlari qisman: B tur noaniqlik va kengaytirilgan noaniqlik 29 ishdan 1 tasida (LAB-26, asbob ma’lumotlari kerak). 4 ta ishda virtual model yo‘q |
| 7 | Ovozli tushuntirishlar | 5 | 3,5 | 4 | Nutqda o‘qilmaydigan 8 xil belgi va «yarim yemirilish davri» bilan noto‘g‘ri eshitiladigan iboralar tuzatildi, qoldiq 0. Formulaning o‘qilishi: shtrix, yashirin ko‘paytma (Q = cmΔT → «ku teng se em delta te»), yolg‘iz birliklar (TTS-10…12); birlashtirishdan oldingi 1894 ta noyob nutq matni eski va yangi kod bilan solishtirildi, 21 ta yangi test. Bir vaqtda bitta ovoz — uchta brauzerda ([AUDIO_AUDIT](AUDIO_AUDIT.md)) | 2275 ta MP3 dan birortasi tinglanmadi. 243 ta matnning MP3 si `main` ga birlashtirilgach yaratiladi. Formuladagi qavslar o‘qilmaydi (TTS-13) |
| 8 | Testlar va baholash tizimi | 5 | 4 | 4,5 | 270 ta savolning kaliti, variantlari va takrorlari tekshirildi, topilgan savol xatolari tuzatildi. Ball hisoblash 28 sahifada uchta brauzerda avtomatik tekshiriladi: 100 %, 0 %, qisman, tozalash. JN 30 / ON 20 / YaN 50 va kalkulyator o‘zgarmagan | Izohlarning 205/270 tasi 30 belgidan qisqa va javob nega noto‘g‘ri ekanini tushuntirmaydi (PED-01) |
| 9 | UI/UX va inklyuzivlik | 5 | 3,5 | 4,5 | axe-core: `028fa3d` da 3 xil qoida bo‘yicha 130 ta buzilish (34 ta sahifa × mavzu, Edge), yakunda 0 (uchta dvigatel). Klaviatura: `028fa3d` da 1 ta sahifada fokus muammosi (A11Y-10, A11Y-11 tuzatildi), yakunda 2 — faqat WebKit da (lab1.html, lab14.html), takrorlanganda qaytarilmadi (A11Y-13, ochiq). Nomsiz canvas: 56 → 0 (A11Y-09; `main` dan kelgan laboratoriya modellarida A11Y-12). 4K ekranda gorizontal toshib ketish tuzatildi (A11Y-06). Lighthouse Accessibility: 100 (7 sahifa, mobil va desktop). ([ACCESSIBILITY_REPORT](ACCESSIBILITY_REPORT.md)) | Ekran o‘qish dasturi, haqiqiy telefon va interaktiv doskada sinov o‘tkazilmadi |
| 10 | Dasturiy sifat, tezlik va xavfsizlik | 10 | 6 | 8 | Avtomatik test va CI yo‘q edi (INF-01). Endi 845 ta pytest, uchta brauzerda 12 turdagi tekshiruvni bajaradigan brauzer testi va GitHub Actions bor. Sahifa siljishi (CLS, brauzer testi, 72 holat) eng ko‘pi: Edge da 0,21 → 0,001, yakunda uchta brauzerda ≤ 0,006; o‘lchovga asoslangan zaxira shriftlar (PERF-04, PERF-05). Xavfsizlik testlari: `eval` yo‘q, `postMessage` manbasi tekshiriladi, tashqi havolalarda `noopener` ([TEST_REPORT](TEST_REPORT.md)) | Lighthouse Performance 90 dan past: mobil `lecture1` 78, `laboratoriya` 85; desktop `lecture1` 76, `lab1` 89 (PERF-01). Three.js r128. GitHub Actions push dan keyin birinchi marta ishga tushadi |
| | **Jami** | **100** | **73,5** | **86,5** | | |

Darajalar (16-band): oldin — 70–84 ball, «yaxshi, ammo takomillashtirish zarur»; keyin — 85–94 ball, «yuqori daraja». Maqsad (kamida 95 ball) ga erishilmadi, sabablari 5-bo‘limda.

## 4. Qabul mezonlari (19-band)

| Mezon | Holat | Dalil |
|---|---|---|
| Barcha ma’ruza va laboratoriya sahifalari auditdan o‘tkazilgan | qisman | 27 ma’ruza, kirish qismi va 29 ish ([AUDIT_COVERAGE.csv](AUDIT_COVERAGE.csv)). Lab sahifalaridagi «Interaktiv model (3D)» bo‘limi `main` dan kelgan, ekspert ko‘rigidan o‘tmagan |
| Barcha simulyatsiyalar individual tekshirilgan | qisman | 36 ta 2D va 29 ta 3D model ([SIMULATION_VALIDATION](SIMULATION_VALIDATION.md)). `main` dan kelgan 29 ta laboratoriya 3D modeli individual tekshirilmadi |
| Ilmiy va matematik xatolar bartaraf etilgan | bajarildi | Tasdiqlangan topilmalarning hammasi tuzatildi. Ochiq qolgan LAB-26 — xato emas, GUM elementlarini to‘ldirish (2.1) |
| Fizik hisoblashlar etalon natijalar bilan solishtirilgan | bajarildi | 72 + 142 ta etalon hisobi, 148 ta avtomatik test |
| Animatsiyalar fizik modellarga mos ishlaydi | bajarildi | 2D: ekrandagi natija etalon bilan (148/148), kadr chastotasidan mustaqil (36/36). 3D: ekspert hisobi; avtomatik fizik test yo‘q |
| Formulalar barcha tegishli sahifalarda to‘g‘ri aks etadi | bajarildi | 63 sahifa, 2987 formula, xato 0, uchta brauzer |
| Audio va matn o‘zaro mos | qisman | 2275 ta noyob matndan 2032 tasining MP3 si joriy matnga mos. 243 tasining MP3 si `main` ga birlashtirilgach yaratiladi. Odam tinglamadi |
| Ovozli namoyishlar simulyatsiyalar bilan sinxronlashtirilgan | qisman | 118 + 414 qadam matni modelning o‘zi ko‘rsatadigan holat bilan solishtirildi. 3D ko‘prik 27/27 ishlaydi, bir vaqtda bitta ovoz. Sinxronlik ko‘z va quloq bilan kuzatilmadi |
| Test javoblari va ball hisoblash to‘g‘ri | bajarildi | 270 savol; 28 sahifada avtomatik ball testi; baho kalkulyatori |
| P0 va P1 darajadagi hal qilinmagan muammolar yo‘q | bajarildi | 17 ta P1 topilmaning 17 tasi tuzatildi; P0 topilmadi. Ochiq qolganlar: P2 — 3 ta, P3 — 6 ta (2.1) |
| Build muvaffaqiyatli | bajarildi | `gen/build.py` → «OK: 27 ma’ruza, 29 laboratoriya ishi»; build natijasi repozitoriyadagi HTML bilan baytma-bayt bir xil (`test_build.py`) |
| Ishlamaydigan ichki havolalar yo‘q | bajarildi | 159 fayl, 4005 havola, xato 0 |
| Asosiy jarayonlarda JavaScript xatolari yo‘q | bajarildi | 128 sahifa × 3 brauzer: konsol xatosi 0 |
| Mobil va desktop interfeyslar sinovdan o‘tkazilgan | bajarildi (emulyatsiya) | 12 sahifa × 6 o‘lcham (360 px dan 3840 px gacha), uchta brauzer; haqiqiy qurilmada emas |
| GitHub Pages arxitekturasi saqlangan | bajarildi | Statik sayt, server va pullik xizmat qo‘shilmadi; `ovoz.yml` o‘zgarmadi; faqat test uchun `tests.yml` qo‘shildi |
| Lighthouse va accessibility natijalari hujjatlashtirilgan | bajarildi | [TEST_REPORT](TEST_REPORT.md) 6-bo‘lim (qurilma, tarmoq, sozlamalar bilan), [ACCESSIBILITY_REPORT](ACCESSIBILITY_REPORT.md) |
| Lighthouse ≥ 90 (to‘rt yo‘nalish, asosiy sahifalar) | qisman | Accessibility, Best Practices, SEO: 100 (7 sahifa, mobil va desktop). Performance, desktop: lecture1 76, lab1 89, qolganlari 99–100. Performance, mobil (mediana): index 97, lecture1 78, lecture14 90, lab1 90, laboratoriya 85, simulyatorlar 92, kuchlar-modellari 98. 90 dan past: `lecture1.html`, `laboratoriya.html` mobil, `lecture1.html`, `lab1.html` desktop (PERF-01) |
| Mualliflik huquqi va akademik halollik saqlangan | bajarildi | Audit muallif ma’lumotlari va litsenziyalarni o‘zgartirmadi. Annotatsiyadagi «Fan dasturini tuzuvchi» qatori muallifning o‘z so‘rovi bilan yangilandi (`6eb2642`). Namunaviy ma’lumotlar «o‘quv ma’lumoti» deb belgilandi. Tinglanmagan audio «tekshirilgan» deb ko‘rsatilmadi |

## 5. Erishilmagan natijalar va qolgan vazifalar

1. **Maqsadli 95 ball.** Yakuniy ichki baho — 86,5. Farqning asosiy qismi quyidagi bandlarda.
2. **Performance (PERF-01).** Lighthouse Performance 90 dan past: mobil rejimda `lecture1` (78) va `laboratoriya` (85), desktop da `lecture1` (76) va `lab1` (89). Sabablari: sahifa chizilishini to‘sadigan CSS va brauzerda yuzlab formulani KaTeX bilan chizish; `lab1` da `main` dan kelgan 3D sayohat iframe i. `simulyatorlar` mobil 98 → 92 ga tushdi; ehtimoliy sabab (tasdiqlanmagan) — CLS uchun qo‘shilgan shriftlarni oldindan yuklash (`95b297e`) sekin tarmoqda birinchi chizilishni kechiktiradi. Yechim — formulalarni build vaqtida chizish va kritik CSS ni sahifaga qo‘shish. Bu arxitekturaga tegadi, shuning uchun alohida ish sifatida qoldirildi.
3. **GUM (LAB-26).** B tur noaniqlik uchun har bir ishdagi asboblarning haqiqiy xatolik chegaralari kerak. Ular o‘ylab topilmadi (21-band). Kafedradagi asboblarning pasport ma’lumotlari bilan to‘ldirish kerak.
4. **Pedagogik tuzilma (PED-01, PED-02).** Alohida «muammoli vaziyat» va «refleksiya» bo‘limlari hamda kengaytirilgan test izohlari — muallif qarori.
5. **Ovoz (AUD-01, TTS-13).** `main` ga birlashtirilgach `ovoz.yml` 243 ta MP3 yaratadi. Keyin ularni va tanlab olingan boshqa fayllarni odam tinglab chiqishi kerak. Formuladagi qavslarni o‘qish qoidasi (TTS-13) muallif bilan kelishib qo‘shilishi kerak.
6. **Odam ishtirokidagi sinovlar.** Ekran o‘qish dasturi (NVDA, JAWS, VoiceOver), haqiqiy telefon va interaktiv doska, Safari va lokal Firefox da sinov o‘tkazilmadi. WebKit da topilgan fokus muammosini (A11Y-13) haqiqiy Safari da tekshirish kerak.
7. **Inson-ekspert tekshiruvi.** Ilmiy va pedagogik xulosalarni fan mutaxassisi ko‘rib chiqishi kerak.
8. **Laboratoriya 3D modellari.** Audit davomida `main` ga qo‘shilgan 29 ta model (`04ae0f6`) bu auditda ekspert ko‘rigidan o‘tmadi: fizik hisoblar, ovozli namoyish matnlari va topshiriqlar alohida tekshirilishi kerak. Avtomatik testlar ularda ikkita kamchilik topdi va ikkalasi tuzatildi: 3DL-01 (izohdagi μ₀ qiymati eskirgan va noto‘g‘ri baholangan edi) va A11Y-12 (canvaslarda matnli nom yo‘q edi).
9. **Xalqaro tajriba.** Taqqoslash ochiq manbalar asosida qilindi, cheklovlari [INTERNATIONAL_BENCHMARK](INTERNATIONAL_BENCHMARK.md) da.

## 6. Ish muhiti va uning cheklovlari (21-band)

- Windows 11, Python 3.13, Playwright 1.61: Edge 158, Chromium 149, WebKit 26.5. Lokal Firefox ishga tushmadi («spawn UNKNOWN»), u faqat GitHub Actions da sinaladi.
- Lighthouse 13.8.0, lokal server, simulyatsiya qilingan tarmoq va CPU. GitHub Pages dagi haqiqiy natija CDN va foydalanuvchi tarmog‘iga bog‘liq.
- Yakuniy tekshiruvda protsessor yuklamasi har 15–20 soniyada yozib borildi (`cpu_log.csv`, `_Total` hisoblagichi): brauzer testlari (09:32:04–10:32:17, 228 o‘lchov): o‘rtacha 10 %, mediana 2 %, 80 % va undan yuqori — 1 ta o‘lchov; Lighthouse (10:32:17–10:41:06, 34 o‘lchov): o‘rtacha 4 %, mediana 3 %, 80 % va undan yuqori — 0 ta o‘lchov.
- GitHub Actions (`tests.yml`) Pull Request ochilganda ishga tushadi; natijasi Pull Request sahifasida ko‘rinadi.

## 7. Topshirilgan hujjatlar (20-band)

| Fayl | Mazmuni |
|---|---|
| [INTERNATIONAL_BENCHMARK.md](INTERNATIONAL_BENCHMARK.md) | Xalqaro universitetlar va standartlar tajribasi bilan taqqoslash |
| [SCIENTIFIC_AUDIT.md](SCIENTIFIC_AUDIT.md) | Fizik qonuniyatlar va ilmiy mazmun ekspertizasi |
| [FORMULA_VALIDATION.md](FORMULA_VALIDATION.md) | Formulalar va hisoblashlar |
| [SIMULATION_VALIDATION.md](SIMULATION_VALIDATION.md) | 2D va 3D modellarning ilmiy validatsiyasi |
| [ANIMATION_AUDIT.md](ANIMATION_AUDIT.md) | Animatsiyalar |
| [AUDIO_AUDIT.md](AUDIO_AUDIT.md) | Ovoz va sinxronizatsiya |
| [PEDAGOGICAL_AUDIT.md](PEDAGOGICAL_AUDIT.md) | Pedagogik va metodik tahlil |
| [ACCESSIBILITY_REPORT.md](ACCESSIBILITY_REPORT.md) | WCAG 2.2 bo‘yicha tekshiruv |
| [TEST_REPORT.md](TEST_REPORT.md) | Avtomatik testlar va Lighthouse |
| [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv) | Barcha topilmalar |
| [AUDIT_COVERAGE.csv](AUDIT_COVERAGE.csv) | Tekshirilgan sahifa va modellar |
| [CHANGELOG.md](CHANGELOG.md) | Commitlar bo‘yicha o‘zgarishlar |
| FINAL_EXPERT_REPORT.md | Ushbu hujjat |
