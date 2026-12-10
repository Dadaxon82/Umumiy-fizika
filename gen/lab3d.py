"""Laboratoriya ishlarining 3D modellari — lab sahifasidagi «Interaktiv model: <ish maqsadi> (3D)» bo‘limi.

Har bir yozuv (kalit — laboratoriya ishi raqami):
  app     — alohida (generatorsiz) 3D model fayli, `?embed=1` bilan iframe ichida ochiladi;
  text    — model tavsifi (sahnalar bo‘yicha);
  note    — boshqaruv, soddalashtirishlar va «o‘lchovlar virtual» izohi;
  hint    — «Ovozli namoyish» tugmasi yonidagi izoh;
  steps   — ovozli namoyish: (buyruq, matn); buyruq iframe ga postMessage bilan yuboriladi,
            matn ovoz chiqarib o‘qiladi (sonlar va birliklar so‘z bilan);
  simtask — «Model bilan topshiriqlar»;
  card    — simulyatorlar sahifasidagi kartochka matni.

Fayl parts/lab<N>.json lardan yig‘ilgan; tahrirni shu yerda qiling.
"""

M = {}

M[3] = dict(
    app='piknometr-modellari.html',
    text='Model ishni uch sahnada ko‘rsatadi. «Bo‘sh piknometr»: kapillyarli shlifli tiqinli Gey-Lyussak piknometri (25 yoki 50 ml) analitik tarozida (0,001 g) bir necha marta tortiladi, m<sub>0</sub> ning o‘rtachasi topiladi. «To‘ldirish va tortish»: piknometr distillangan suv bilan to‘ldiriladi, ortiqchasi kapillyardan chiqadi, sirti filtr qog‘oz bilan artiladi va m<sub>1</sub> tortiladi; termometr va suv zichligi jadvali (15–25 °C); so‘ng etil spirti, glitserin yoki tuz eritmasi bilan chayqab, to‘ldirib, m<sub>2</sub> tortiladi. «Natija va xatolik»: ρ<sub>x</sub> = ρ<sub>suv</sub>(m<sub>2</sub> − m<sub>0</sub>)/(m<sub>1</sub> − m<sub>0</sub>), Styudent usulidagi tasodifiy xatolik, tortish va temperatura xatoliklari, natija va jadval qiymati bilan solishtirish; tizimli xatoliklarni (havo pufakchasi, ho‘l tashqi sirt) yoqib ko‘rish mumkin.',
    note='Boshqaruv: 1–3 — sahnalar; probel — asosiy amal (tortish; 2-sahnada to‘ldirish va tortish; 3-sahnada yangi tajriba seriyasi); R — qaytadan; F — to‘liq ekran; sichqoncha bilan sahnani aylantirish va yaqinlashtirish mumkin. Soddalashtirishlar: tortishlar havoning Arximed kuchisiz (vakuumdagidek) olingan — tuzatma 3-sahnada izohlangan; piknometrdagi suyuqlik termometr ko‘rsatgan temperaturada deb olingan; pufakcha hajmi (0,030 sm³), tashqi sirtdagi parda va chayqalmaganda qolgan suv (≈ 0,08 g) — model qiymatlari; 10 % li tuz eritmasining 20 °C dan boshqa temperaturadagi zichligi taxminiy. Suv zichligi IAPWS-95 bo‘yicha (CRC Handbook), suyuqliklarniki — CRC Handbook va Kikoin jadvalidan. Modeldagi o‘lchov natijalari virtual: ular modeldagi haqiqiy qiymatga tasodifiy, lekin takrorlanuvchi tarqoqlik qo‘shib hosil qilinadi va haqiqiy tajriba natijasi emas — hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
    hint='Model o‘zi bo‘sh piknometrni tortishni, uni suv va etil spirti bilan to‘ldirib tortishni, zichlik va uning xatoligini hisoblashni hamda asosiy xatolik manbalarini ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
    card='Gey-Lyussak piknometri, analitik tarozi va termometr bilan suyuqlik (etil spirti, glitserin, tuz eritmasi) zichligini aniqlash: m<sub>0</sub>, m<sub>1</sub>, m<sub>2</sub> ni tortish, ρ<sub>x</sub> = ρ<sub>suv</sub>(m<sub>2</sub> − m<sub>0</sub>)/(m<sub>1</sub> − m<sub>0</sub>), Styudent usuli bilan xatolik va tizimli xatoliklar (havo pufakchasi, ho‘l sirt).',
    steps=[
        ({'s': 'tortish', 'seed': 43, 'vol': 25, 'n': 3, 'liq': 'spirt', 't': 20, 'bub': False, 'wet': False, 'tw': False, 'nr': False, 'truth': False, 'n0': 0, 'n1': 0, 'n2': 0, 'stage': 'suv', 'view': 'pikn', 'focus': 'asbob'},
         'Bu — yigirma besh millilitrli Gey-Lyussak piknometri. Uning shlifli tiqini ichida ingichka kapillyar bor: tiqin qo‘yilganda ortiqcha suyuqlik kapillyardan chiqib ketadi, shuning uchun idish har safar aynan bir xil hajmgacha to‘ladi. Massalarni bo‘linmasi nol butun mingdan bir gramm bo‘lgan analitik tarozida o‘lchaymiz.'),
        ({'s': 'tortish', 'n0': 3, 'view': 'tarozi', 'focus': 'olchov'},
         'Toza va quruq piknometrni tiqini bilan tarozi pallasiga qo‘yamiz va kamera eshigini yopamiz, chunki havo oqimi ko‘rsatishni o‘zgartiradi. Piknometrni uch marta olib, qayta qo‘yib tortdik: ko‘rsatishlar faqat oxirgi xonada farq qiladi. Bo‘sh piknometr massasining o‘rtacha qiymati o‘n sakkiz butun mingdan ikki yuz o‘n besh gramm.'),
        ({'s': 'toldirish', 'seed': 43, 'vol': 25, 'n': 3, 'liq': 'spirt', 't': 20, 'bub': False, 'wet': False, 'tw': False, 'nr': False, 'truth': False, 'n0': 3, 'n1': 0, 'n2': 0, 'stage': 'suv', 'fill': True, 'view': 'quy', 'focus': 'asbob'},
         'Endi piknometrni distillangan suv bilan to‘ldiramiz va tiqinni joyiga qo‘yamiz. Ortiqcha suv kapillyar orqali tashqariga chiqadi, shuning uchun suv hajmi har safar bir xil bo‘ladi. Tiqin ustidagi tomchi va tashqi sirtdagi namlik filtr qog‘oz bilan artiladi: tashqarida qolgan tomchilar massani oshirib yuboradi.'),
        ({'s': 'toldirish', 'n1': 3, 'view': 'tarozi', 'focus': 'olchov'},
         'Suv bilan to‘ldirilgan piknometrni tortamiz. Har tortishdan oldin uni qayta to‘ldirdik; uchta o‘lchovning o‘rtacha qiymati qirq uch butun mingdan bir yuz sakson gramm. Bo‘sh piknometr massasini ayirsak, piknometrdagi suvning massasi chiqadi: yigirma to‘rt butun mingdan to‘qqiz yuz oltmish besh gramm.'),
        ({'s': 'toldirish', 'view': 'term', 'focus': 'jadval'},
         'Suv zichligi temperaturaga bog‘liq, shuning uchun uning temperaturasini o‘lchaymiz. Termometr yigirma gradus Selsiyni ko‘rsatadi; bo‘linmasi bir gradus, demak xatoligi plyus-minus nol butun o‘ndan besh gradus. Jadvaldan suv zichligini olamiz: to‘qqiz yuz to‘qson sakkiz butun o‘ndan ikki kilogramm taqsim metr kub, temperatura noaniqligi esa unga nol butun yuzdan o‘n kilogramm taqsim metr kub xatolik beradi.'),
        ({'s': 'toldirish', 'stage': 'suyuq', 'fill': True, 'view': 'quy', 'focus': 'asbob'},
         'Suvni to‘kib, piknometrni tekshiriladigan suyuqlik — etil spirti bilan bir necha marta chayqaymiz: devorlarda qolgan suv tomchilari spirtni suyultirib, uning zichligini oshirib yuboradi. So‘ng piknometrni spirt bilan xuddi suvdagidek to‘ldiramiz, tiqinni qo‘yamiz va tashqi sirtini quruq qilib artamiz.'),
        ({'s': 'toldirish', 'n2': 3, 'view': 'tarozi', 'focus': 'olchov'},
         'Spirt bilan to‘ldirilgan piknometrni ham har safar qayta to‘ldirib, uch marta tortamiz. O‘rtacha massa o‘ttiz yetti butun mingdan to‘qqiz yuz ellik yetti gramm, piknometrdagi spirtning massasi esa o‘n to‘qqiz butun mingdan yetti yuz qirq ikki gramm. Hajm o‘sha, massa esa kichik — demak, spirtning zichligi suvnikidan kichik.'),
        ({'s': 'natija', 'seed': 43, 'vol': 25, 'n': 3, 'liq': 'spirt', 't': 20, 'bub': False, 'wet': False, 'tw': False, 'nr': False, 'truth': False, 'n0': 3, 'n1': 3, 'n2': 3, 'stage': 'suyuq', 'view': 'umumiy', 'focus': 'olchov'},
         'Ikkala holatda hajm bir xil, shuning uchun massalar nisbati zichliklar nisbatiga teng. Birinchi tajribada suv zichligi to‘qqiz yuz to‘qson sakkiz butun o‘ndan ikkini spirt massasi o‘n to‘qqiz butun mingdan yetti yuz qirq birga ko‘paytirib, suv massasi yigirma to‘rt butun mingdan to‘qqiz yuz oltmish beshga bo‘lamiz va yetti yuz sakson to‘qqiz butun yuzdan o‘ttiz ikki kilogramm taqsim metr kub olamiz.'),
        ({'s': 'natija', 'view': 'taxta', 'focus': 'hisob'},
         'Uchta tajribada zichlik bir-biriga yaqin chiqdi, o‘rtacha qiymati yetti yuz sakson to‘qqiz butun yuzdan o‘ttiz yetti kilogramm taqsim metr kub. O‘rtachaning standart chetlanishi nol butun mingdan o‘ttiz besh. Uchta o‘lchov uchun Styudent koeffitsiyenti to‘rt butun yuzdan o‘ttiz, demak tasodifiy xatolik nol butun yuzdan o‘n besh kilogramm taqsim metr kub.'),
        ({'s': 'natija', 'view': 'taxta', 'focus': 'natija'},
         'Tortish xatoligi nol butun mingdan ikki gramm va temperatura noaniqligi birgalikda nol butun yuzdan o‘n uch kilogramm taqsim metr kub asbob xatoligini beradi; tasodifiy xatolik bilan kvadratik qo‘shilib, to‘liq xatolik nol butun yuzdan yigirma bo‘ladi. Natija: yetti yuz sakson to‘qqiz butun o‘ndan to‘rt plyus-minus nol butun o‘ndan ikki kilogramm taqsim metr kub, jadvaldagi yetti yuz sakson to‘qqiz butun o‘ndan uch bilan mos keladi.'),
        ({'s': 'natija', 'bub': True, 'view': 'pikn', 'focus': 'xato'},
         'Endi tizimli xatoliklarni ko‘ramiz. Piknometr ichida nol butun mingdan o‘ttiz santimetr kub havo pufakchasi qolsa, spirt massasi kichik chiqadi va o‘rtacha zichlik nol butun yuzdan to‘qson yetti kilogramm taqsim metr kubga kamayadi: natija jadvalga mos kelmay qoladi. Tashqi sirt artilmasa esa, aksincha, zichlik bir butun yuzdan o‘n kilogramm taqsim metr kubga ortadi.'),
        ({'s': 'natija', 'bub': False, 'liq': 'glitserin', 'view': 'umumiy', 'focus': 'natija'},
         'Xuddi shu usul boshqa suyuqliklarga ham qo‘llanadi. Glitserin uchun natija bir ming ikki yuz oltmish bir butun o‘ndan besh plyus-minus nol butun o‘ndan uch kilogramm taqsim metr kub bo‘lib, jadvaldagi bir ming ikki yuz oltmish bir butun o‘ndan uch bilan mos keladi. Tuz eritmasining zichligini o‘lchab, jadval yordamida uning konsentratsiyasini ham aniqlash mumkin.'),
    ],
    simtask=[
        '«To‘ldirish va tortish» sahnasida m<sub>0</sub>, m<sub>1</sub> va m<sub>2</sub> ni uch martadan o‘lchang va \\(\\rho_x = \\rho_\\text{suv}\\,(m_2 - m_0)/(m_1 - m_0)\\) formula bilan har tajriba uchun zichlikni hisoblang. O‘rtacha qiymat, Styudent koeffitsiyenti bilan tasodifiy xatolik va natijani panel bilan solishtiring.',
        'Temperaturani 15 °C va 25 °C ga o‘zgartiring. Jadvaldan olinadigan \\(\\rho_\\text{suv}\\) va spirt zichligining natijasi qanday o‘zgaradi? Nima uchun temperaturani ±0,5 °C aniqlikda bilish kerak?',
        '«Ichida havo pufakchasi qoldi» kalitini yoqing. Natija ortadimi yoki kamayadimi? Siljishni \\(\\Delta\\rho \\approx -\\rho_x V_\\text{puf}/V\\) bilan baholang va modeldagi qiymat bilan solishtiring. Pufakcha suv bilan to‘ldirishda qolsa-chi?',
        'Tajribalar sonini 3 dan 6 gacha oshiring. Styudent koeffitsiyenti va tasodifiy xatolik \\(\\Delta_t\\) qanday o‘zgaradi? To‘liq xatolikning qaysi qismi tajribalar soniga bog‘liq emas?',
        'Glitserin va 10 % li osh tuzi eritmasining zichligini aniqlang va jadval qiymati bilan solishtiring. Qaysi suyuqlikda tasodifiy xatolik kattaroq va nima uchun?',
    ],
)
