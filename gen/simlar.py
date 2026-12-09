"""2–27-ma'ruzalarning 5-bo'limidagi «Virtual laboratoriya» bloklari (build.py → simx_block).

Manbalar va joylash qoidalari (tekshirilgan: 2026-12-08):
- PhET Interactive Simulations (Kolorado universiteti, phet.colorado.edu) — CC BY-NC 4.0: notijorat foydalanishda
  sahifaga joylash (iframe) ruxsat etilgan, muallif blok ostida ko'rsatiladi. O'zbekcha tarjimasi to'liq va sifatli
  simulyatsiyalar _uz, qolganlari _en tilida ochiladi (under-pressure ning uz tarjimasi kirillcha va chala — en).
  Java simulyatsiyalari (rotation, torque, discharge-lamps, radio-waves, nuclear-fission) brauzerda CheerpJ orqali
  ishlaydi: yuklanishi 20–60 soniya, telefonda sekin.
- V. Vaščák animatsiyalari (vascak.cz) faqat havola sifatida, muallif saytida yangi oynada ochiladi: sayt reklama
  bilan ishlaydi va boshqa saytga joylashga ruxsat e'lon qilinmagan.
- Posterlar: img/sim/<id>.webp — PhET saytidagi skrinshotlardan (640×420).

Har bir ma'ruza: title, text — sarlavha va kirish; sims — simulyatsiyalar (birinchisi asosiy, ovozli yo'riqnoma unga);
steps — ovozli yo'riqnoma qadamlari (sonlar so'z bilan: ovoz tabiiy o'qishi uchun; tugma nomlari «» ichida simulyatsiyadagidek);
tasks — tadqiqot topshiriqlari; links — Vaščák animatsiyalari; hide — 5-bo'limdagi PhET ro'yxatidan olib tashlanadiganlar
(sahifaga joylangan simulyatsiyalar u yerda avtomatik takrorlanmaydi).
"""


def P(slug, name, en, desc, lang="uz", q=""):
    """PhET HTML5 simulyatsiyasi; q — so'rov parametri (masalan, initialScreen=2 — shu ekrandan boshlanadi)."""
    return {"t": "phet", "id": slug, "name": name, "en": en, "desc": desc, "lang": lang, "q": q}


def J(proj, sim, name, en, desc):
    """PhET Java simulyatsiyasi (CheerpJ): /sims/cheerpj/<proj>/latest/<proj>.html?simulation=<sim>."""
    return {"t": "java", "id": sim, "proj": proj, "name": name, "en": en, "desc": desc, "lang": "en"}


def V(vid, name, desc):
    """V. Vaščák animatsiyasi: template.php?s=<vid>&l=uz."""
    return {"id": vid, "name": name, "desc": desc}


SIMX = {}

# ============================ I. MEXANIKA ============================
SIMX[2] = dict(
    title="Virtual laboratoriya: otilgan jism harakati va aylanma kinematika",
    text="Jismni turli burchak, tezlik va balandlikdan otib, traektoriya, uchish vaqti, uzoqligi va ko‘tarilish balandligini o‘lchang; "
         "tezlik va tezlanish vektorlarini kuzatib, egri chiziqli harakatda normal va tangensial tezlanishlarning o‘rnini aniqlang. "
         "Ikkinchi simulyatsiyada aylanayotgan diskdagi nuqtalarning burchak va chiziqli kattaliklarini taqqoslang.",
    sims=[
        P("projectile-motion", "Otilgan jism harakati", "Projectile Motion", q="initialScreen=1", desc=
          "Qovoq, to‘p, beysbol to‘pi va boshqa jismlarni turli burchak, tezlik va balandlikdan oting; o‘lchov asbobi traektoriyaning istalgan nuqtasida "
          "vaqt, gorizontal ko‘chish va balandlikni ko‘rsatadi. To‘rt ekran: «Kirish», «Vektorlar», «Qarshilik» (havo qarshiligi), «Laboratoriya» (g va jism parametrlari)."),
        J("rotation", "rotation", "Aylanma harakat kinematikasi", "Ladybug Revolution",
          "Aylanayotgan disk ustidagi xonqizi va qo‘ng‘iz misolida burilish burchagi, burchak tezlik va burchak tezlanish hamda nuqtaning chiziqli tezligi "
          "va markazga intilma tezlanishi vektorlar va grafiklar bilan ko‘rsatiladi."),
    ],
    steps=[
        "«Kirish» ekranida qovoq o‘n metr balandlikdagi minora ustidan nol gradus burchak bilan, ya’ni gorizontal otiladi. "
        "Pastdagi qizil tugmani bosib oting, so‘ng yuqoridagi asboblar qutisidan o‘lchov asbobini sudrab chiqarib, uni qovoq yerga tushgan nuqtaga qo‘ying.",
        "Asbob uchish vaqtini taxminan bir butun o‘ndan to‘rt sekund deb ko‘rsatadi: bu ikki h ning g ga nisbatidan olingan kvadrat ildizga teng. "
        "Endi «Boshlang‘ich tezlik» ni o‘ttiz metr sekundga oshirib, yana oting. Uchish vaqti o‘zgarmaydi, gorizontal ko‘chish esa ikki marta ortadi: "
        "gorizontal va vertikal harakatlar bir-biridan mustaqil.",
        "Minorani nol balandlikka tushiring, stvolni qirq besh gradusga burang va tezlikni yigirma metr sekundga o‘rnatib oting. "
        "So‘ng o‘ttiz va oltmish gradusda oting: ikkala traektoriya bir nuqtaga tushadi, chunki uchish uzoqligi ikkilangan burchak sinusiga proporsional.",
        "O‘ng panelda tezlik vektori uchun «Komponentlar» ni, tezlanish vektori uchun «Natijasi» ni belgilang va «Sekinlashtirilgan rejim» ni tanlab, qirq besh gradusda yana oting. "
        "Tezlikning gorizontal tashkil etuvchisi o‘zgarmaydi, vertikal tashkil etuvchisi esa har sekundda taxminan o‘n metr sekundga kamayadi; tezlanish doimo pastga yo‘nalgan.",
        "Traektoriyaning eng yuqori nuqtasiga e’tibor bering: bu yerda tezlik gorizontal, tezlanish esa unga perpendikulyar. "
        "Demak, shu nuqtada butun g normal tezlanish bo‘ladi va egrilik radiusi gorizontal tezlik kvadratining g ga nisbatiga teng: qirq besh gradusda taxminan yigirma metr. "
        "Boshqa nuqtalarda g ning urinma bo‘ylab tashkil etuvchisi tezlik kattaligini o‘zgartiradi.",
        "Endi «Havo qarshiligi» belgisini yoqing va xuddi shu otishni takrorlang. Traektoriya nosimmetrik bo‘lib qoladi: tushish qismi tikroq, "
        "uzoqlik va balandlik kamayadi. Havo qarshiligi bo‘lganda eng uzoqqa otish burchagi qirq besh gradusdan kichik.",
    ],
    tasks=[
        r"«Kirish» ekranida \(h=0\), \(v_0=20\) m/s da \(\alpha=15^\circ, 30^\circ, 45^\circ, 60^\circ, 75^\circ\) uchun uchish uzoqligi \(L\) ni o‘lchang va \(L=v_0^2\sin2\alpha/g\) bilan solishtiring; nisbiy xatolikni hisoblang. Qaysi burchaklar juftligi bir xil uzoqlik beradi va nima uchun?",
        r"Eng yuqori nuqtadagi balandlik \(H\) va unga yetish vaqti \(t_H\) ni o‘lchab, \(H=v_0^2\sin^2\alpha/(2g)\) va \(t_H=v_0\sin\alpha/g\) bilan solishtiring. Shu nuqtada traektoriyaning egrilik radiusi \(R=(v_0\cos\alpha)^2/g\) ni hisoblang.",
        r"Minorani \(h=10\) m ga ko‘tarib, \(v_0=15\) m/s da eng katta uzoqlik beradigan burchakni tajribada toping (burchakni 2–3° qadam bilan o‘zgartiring). Natijani \(\tan\alpha_{\text{opt}}=v_0/\sqrt{v_0^2+2gh}\) (≈ 36°) bilan tekshiring: nima uchun optimal burchak 45° dan kichik?",
        r"«Laboratoriya» ekranida erkin tushish tezlanishini Oydagidek 1,62 m/s² ga o‘rnating. Bir xil \(v_0\) va \(\alpha\) da uchish vaqti va uzoqlik Yerdagiga nisbatan necha marta ortadi? Javobni \(g_{\text{Yer}}/g_{\text{Oy}}\approx6{,}05\) nisbati bilan izohlang.",
        r"«Qarshilik» ekranida (havo qarshiligi doimo yoqilgan) \(v_0=25\) m/s da burchakni 30° dan 50° gacha o‘zgartirib, eng katta uzoqlik burchagini toping. Massa va diametr o‘zgarganda bu burchak qanday o‘zgaradi? Natijani qarshilik kuchi \(F=\tfrac12 C\rho Sv^2\) bilan tushuntiring.",
        r"«Aylanma harakat kinematikasi» simulyatsiyasida diskni o‘zgarmas burchak tezlik bilan aylantiring. Markazdan turli masofadagi xonqizi va qo‘ng‘izning burchak tezligi bir xil, chiziqli tezligi esa \(v=\omega r\) bo‘yicha farq qilishini va markazga intilma tezlanish \(a_n=\omega^2r\) ekanini vektorlar va grafiklar bo‘yicha tekshiring.",
    ],
    links=[
        V("gp_vrh_sikmy", "Gorizontga burchak ostida otish", "Burchak va tezlikni o‘zgartirib, traektoriya, uchish uzoqligi va balandlikni kuzating."),
        V("gp_vrh_vodorovny", "Gorizontal otish", "Turli balandlik va tezlikda gorizontal otilgan jism qayerga tushishini oldindan hisoblab, tekshiring."),
        V("gp_vrh_svisly", "Vertikal yuqoriga otish", "Ko‘tarilish va tushish vaqtlari, tezlikning vaqtga bog‘liqligi."),
        V("mech_kruznice", "Aylana bo‘ylab tekis harakat", "Chiziqli va burchak tezlik, davr va markazga intilma tezlanish vektorlari."),
    ],
)

SIMX[3] = dict(
    title="Virtual laboratoriya: Nyuton qonunlari",
    text="Aravachadagi yashik, muzlatkich yoki odamlarga itaruvchi kuch berib, kuchlar yig‘indisi, tezlik va tezlanishni kuzating; "
         "tezlanishning kuch va massaga bog‘liqligini o‘lchang, ishqalanish va inersiya hodisalarini Nyuton qonunlari bilan tushuntiring.",
    sims=[
        P("forces-and-motion-basics", "Kuchlar va harakat", "Forces and Motion: Basics", q="initialScreen=4", desc=
          "To‘rt ekran: «Natijaviy kuch» (arqon tortish), «Harakat», «Ishqalanish» va «Tezlanish». Jismlarga itaruvchi kuch beriladi; "
          "kuchlar, ularning yig‘indisi, massa, tezlik va tezlanish ko‘rsatiladi, ishqalanishni «Yo‘q» dan «Katta» gacha o‘zgartirish mumkin."),
    ],
    steps=[
        "«Tezlanish» ekranida o‘ng paneldagi «Kuchlar», «Kuchlarning yig‘indisi», «Qiymatlar», «Massa», «Tezlik» va «Tezlanish» belgilarini yoqing. "
        "Ishqalanish slayderini chapga, «Yo‘q» holatiga suring. Aravachada ellik kilogrammli yashik turibdi.",
        "Pastdagi «Itaruvchi kuch» ni yuz nyutonga o‘rnating va kuzating: tezlanish ikki metr sekund kvadrat, tezlik esa tekis ortib boradi. "
        "Kuchni ikki yuz nyutonga oshirsangiz, tezlanish ham ikki marta ortadi.",
        "Endi itaruvchi kuchni nolga qaytaring. Kuchlar yig‘indisi nolga teng, ammo yashik to‘xtamaydi — o‘zgarmas tezlik bilan harakatini davom ettiradi. "
        "Bu Nyutonning birinchi qonuni: jismga ta’sir qiluvchi kuchlar muvozanatlashganda u tinch yoki to‘g‘ri chiziqli tekis harakat holatini saqlaydi.",
        "O‘ng pastdagi to‘q sariq tugma bilan qayta boshlang, ishqalanishni yana «Yo‘q» ga qo‘ying va yashik ustiga pastdagi ikkinchi yashikni sudrab qo‘ying. "
        "Yuz nyuton kuch bilan itaring: massa ikki marta katta, tezlanish esa ikki marta kichik — bir metr sekund kvadrat. Bu Nyutonning ikkinchi qonuni.",
        "Ishqalanishni o‘rtacha qiling va itaruvchi kuchni asta-sekin oshiring. Avval yashik qo‘zg‘almaydi: tinchlikdagi ishqalanish kuchi itaruvchi kuchga teng va qarama-qarshi yo‘nalgan. "
        "Chegaraviy qiymatdan so‘ng yashik harakatga keladi va ishqalanish kuchi biroz kamayadi — bu sirpanish ishqalanishi.",
        "«Natijaviy kuch» ekraniga o‘ting: arqonning ikki tomoniga odamlarni joylashtirib, «Boshla!» tugmasini bosing. "
        "Kuchlar yig‘indisi nolga teng bo‘lsa, arava qimirlamaydi; aks holda natijaviy kuch yo‘nalishida tezlanish bilan harakatlanadi.",
    ],
    tasks=[
        r"«Tezlanish» ekranida ishqalanishsiz holatda yashikka 50, 100, 150, 200 N kuch qo‘yib, tezlanishni o‘lchang. \(a(F)\) grafigini chizing va uning qiyaligidan massani toping: \(m=F/a\).",
        r"Bir xil \(F=200\) N kuchda turli jismlar (yashik, muzlatkich, odamlar, chelak) uchun tezlanishni o‘lchab, \(a(1/m)\) grafigini chizing. Massasi «?» bilan berilgan sovg‘a qutisining massasini shu usulda aniqlang.",
        r"Ishqalanishni yoqib, yashikni joyidan qo‘zg‘atuvchi eng kichik kuchni va harakatni tekis saqlovchi kuchni toping. Tinchlikdagi va sirpanish ishqalanish koeffitsientlarini \(\mu=F/(mg)\) orqali hisoblang; qaysi biri katta va nima uchun?",
        r"Itaruvchi kuchni olib tashlang: ishqalanish bor va yo‘q bo‘lganda harakat qanday davom etadi? Natijani Nyutonning birinchi qonuni va Galileyning qiya tekislik tajribasi bilan izohlang.",
        r"Odam yashikni \(F\) kuch bilan itarganda yashik odamga qanday kuch bilan ta’sir qiladi? Nyutonning uchinchi qonuniga ko‘ra bu kuchlar nima uchun bir-birini muvozanatlamaydi — ular qaysi jismlarga qo‘yilgan?",
        r"«Harakat» ekranida yashik o‘zgarmas \(v\) tezlik bilan harakatlanayotganda u bilan birga harakatlanuvchi sanoq sistemasida yashik tinch turadi. Galiley almashtirishlari \(x'=x-vt\), \(v'=v_x-v\) yordamida ikkala sistemada tezlanish bir xil ekanini ko‘rsating.",
    ],
    links=[
        V("mech_newton1", "Nyutonning birinchi qonuni", "Inersiya: kuch ta’sir qilmaganda jism harakat holatini saqlaydi."),
        V("mech_newton2", "Nyutonning ikkinchi qonuni", "Tezlanishning kuch va massaga bog‘liqligini o‘lchash."),
        V("mech_newton3", "Nyutonning uchinchi qonuni", "Ta’sir va aks ta’sir kuchlari turli jismlarga qo‘yilgan."),
        V("mech_sily", "Qiya tekislikdagi kuchlar", "Og‘irlik kuchini tashkil etuvchilarga ajratish, ishqalanish va tezlanish."),
        V("mech_kolo", "Sanoq sistemalari", "Bir harakatning turli sanoq sistemalaridagi ko‘rinishi — Galiley nisbiylik prinsipi."),
    ],
)

SIMX[4] = dict(
    title="Virtual laboratoriya: elastiklik kuchi va butun olam tortishish qonuni",
    text="Prujinaga kuch qo‘yib, Guk qonunini o‘lchang, prujinalarni parallel va ketma-ket ulang, deformatsiya energiyasini hisoblang; "
         "ikkinchi simulyatsiyada ikki jismning gravitatsion tortishish kuchini massa va masofaga bog‘liq holda tekshiring.",
    sims=[
        P("hookes-law", "Guk qonuni", "Hooke's Law", q="initialScreen=1", desc=
          "Uch ekran: «Kirish» (bitta yoki ikkita prujina), «Sistemalar» (parallel va ketma-ket ulash), «Energiya» (potensial energiya va kuch grafiklari). "
          "Qo‘yilgan kuch, elastiklik kuchi, siljish va muvozanat nuqtasi ko‘rsatiladi."),
        P("gravity-force-lab", "Tortishish kuchi", "Gravity Force Lab", desc=
          "Ikki sharning massasi va ular orasidagi masofani o‘zgartirib, gravitatsion tortishish kuchini o‘lchang; kuch vektorlari va son qiymatlari ko‘rsatiladi."),
    ],
    steps=[
        "«Kirish» ekranida o‘ng paneldagi «Qo‘yilgan kuch», «Elastiklik kuchi», «Siljish» va «Qiymatlar» belgilarini yoqing. Prujina bikirligi ikki yuz nyuton metr.",
        "«Qo‘yilgan kuch» slayderini ellik nyutonga o‘rnating: prujina nol butun yigirma besh metrga cho‘ziladi. Elastiklik kuchi qo‘yilgan kuchga teng, lekin qarama-qarshi yo‘nalgan.",
        "Kuchni yuz nyutonga oshiring: siljish ham ikki marta ortadi. Kuchni manfiy qiling — prujina siqiladi. Siljish kuchga to‘g‘ri proporsional: bu Guk qonuni.",
        "Endi bikirlikni to‘rt yuz nyuton metrga oshiring: xuddi shu kuchda siljish ikki marta kamayadi. Bikirlik prujinaning materiali, o‘ramlar soni va o‘lchamlariga bog‘liq.",
        "«Sistemalar» ekraniga o‘ting. Avval parallel ulangan ikki prujinaga, so‘ng o‘ngdagi tugma bilan ketma-ket ulangan prujinalarga bir xil kuch qo‘yib, siljishlarni solishtiring. "
        "Parallel ulanishda bikirliklar qo‘shiladi, ketma-ket ulanishda esa ularning teskari qiymatlari qo‘shiladi.",
        "«Energiya» ekranida «Energiya grafigi» ni tanlang va siljishni o‘zgartiring: potensial energiya siljish kvadratiga proporsional, grafik — parabola. Siljish ikki marta ortsa, energiya to‘rt marta ortadi.",
    ],
    tasks=[
        r"«Kirish» ekranida \(k=200\) N/m da qo‘yilgan kuchni −100 dan 100 N gacha 20 N qadam bilan o‘zgartirib, \(x(F)\) jadvalini to‘ldiring. Grafik qiyaligidan \(k\) ni toping va sozlangan qiymat bilan solishtiring.",
        r"«Sistemalar» ekranida \(k_1=200\) va \(k_2=400\) N/m prujinalarni avval parallel, so‘ng ketma-ket ulang. \(F=60\) N da siljishlarni o‘lchab, \(k_{par}=k_1+k_2\) va \(1/k_{ket}=1/k_1+1/k_2\) formulalarini tekshiring.",
        r"«Energiya» ekranida \(k=100\) N/m da siljish 0,2; 0,4; 0,6; 0,8 m bo‘lganda potensial energiyani yozib oling va \(E_p=kx^2/2\) bilan solishtiring. Energiya grafigi va kuch grafigi orasidagi bog‘lanishni (yuza) tushuntiring.",
        r"«Tortishish kuchi» simulyatsiyasida massalarni o‘zgarmas qoldirib, masofani 2, 4, 8 m qiling: kuch necha marta kamayadi? O‘lchangan \(F\), \(m_1\), \(m_2\), \(r\) dan gravitatsiya doimiysi \(G=Fr^2/(m_1m_2)\) ni hisoblang.",
        r"1000 kg li ikki shar markazlari orasidagi masofa 2 m bo‘lganda tortishish kuchini o‘lchang va uni bitta sharning og‘irligi \(mg\) bilan solishtiring. Kundalik hayotda jismlar orasidagi gravitatsion tortishish nima uchun sezilmaydi?",
        r"Vaščák «Lift» animatsiyasida lift yuqoriga va pastga tezlanish bilan harakatlanganda tarozi ko‘rsatishini kuzating: vazn \(P=m(g\pm a)\) ekanini va erkin tushishda vaznsizlik holatini tushuntiring.",
    ],
    links=[
        V("mf_young", "Cho‘zilish deformatsiyasi", "Sterjenning nisbiy uzayishi va mexanik kuchlanish: Guk qonuni va Yung moduli."),
        V("mech_treni", "Ishqalanish kuchi", "Sirpanish ishqalanishining normal bosim kuchi va sirt turiga bog‘liqligi."),
        V("gp_cavendish", "Kavendish tajribasi", "Buralma tarozida gravitatsiya doimiysini o‘lchash."),
        V("mech_vytah", "Liftdagi vazn", "Tezlanish bilan harakatlanuvchi liftda jism vaznining o‘zgarishi."),
        V("gp_beztizny", "Vaznsizlik", "Erkin tushayotgan sistemadagi jismlarning vaznsizlik holati."),
    ],
)

SIMX[5] = dict(
    title="Virtual laboratoriya: impuls va energiyaning saqlanishi",
    text="Sharlarning elastik va noelastik to‘qnashuvlarida impuls, kinetik energiya va massa markazining harakatini o‘lchang; "
         "ikkinchi simulyatsiyada skeytchi misolida potensial va kinetik energiyaning o‘zaro aylanishi va ishqalanishdagi energiya yo‘qotilishini kuzating.",
    sims=[
        P("collision-lab", "To‘qnashuvlar laboratoriyasi", "Collision Lab", q="initialScreen=2", desc=
          "To‘rt ekran: «Kirish», «Bir o‘lchamli tadqiqot», «Ikki o‘lchamli tadqiqot», «Noelastik to‘qnashuv». Sharlarning massasi, tezligi va elastiklik "
          "koeffitsientini o‘zgartirib, tezlik va impuls vektorlari, impuls diagrammasi, massa markazi va kinetik energiyani kuzating."),
        P("energy-skate-park", "Skeyt-parkda energiya", "Energy Skate Park", desc=
          "Turli shakldagi trassada harakatlanayotgan skeytchining kinetik, potensial va issiqlik energiyalari ustunli va doiraviy diagrammalarda ko‘rsatiladi; "
          "massa, ishqalanish va erkin tushish tezlanishini o‘zgartirish mumkin."),
    ],
    steps=[
        "«Bir o‘lchamli tadqiqot» ekranida ikki shar bor: massalari nol butun besh va bir butun besh kilogramm. "
        "Chap pastdagi «Qo‘shimcha ma’lumotlar» belgisini yoqing — har bir sharning massasi, tezligi va impulsi jadvali chiqadi. O‘ng panelda «Impuls» va «Kinetik energiya» ni ham yoqing.",
        "Elastiklik yuz foizda — bu absolyut elastik to‘qnashuv. Ijro tugmasini bosing va to‘qnashuvdan oldingi va keyingi impulslarni solishtiring: ularning yig‘indisi o‘zgarmaydi, kinetik energiya ham saqlanadi.",
        "«Impuls diagrammasi» tugmasini bosing: sharlarning impuls vektorlari uchma-uch qo‘shiladi va natijaviy vektor to‘qnashuvdan keyin ham o‘zgarmaydi. "
        "«Massa markazi» ni yoqing: yopiq sistemaning massa markazi o‘zgarmas tezlik bilan harakatlanadi.",
        "Qayta boshlang va «Elastiklik» slayderini nolga tushiring. Endi to‘qnashuvdan keyin sharlar bir xil tezlik bilan birga harakatlanadi: "
        "impuls yana saqlanadi, ammo kinetik energiya kamayadi — uning bir qismi ichki energiyaga aylanadi.",
        "Elastiklikni yuz foizga qaytaring, massalarni teng qiling va jadvalda ikkinchi sharning tezligini nolga o‘zgartiring. "
        "To‘qnashuvdan so‘ng birinchi shar to‘xtaydi, ikkinchisi esa uning tezligi bilan harakatlanadi: teng massali sharlar tezliklarini almashadi.",
        "«Ikki o‘lchamli tadqiqot» ekranida sharlarni burchak ostida to‘qnashtiring: impulsning har bir tashkil etuvchisi alohida saqlanadi. "
        "Teng massali sharlardan biri tinch tursa, elastik nomarkaziy to‘qnashuvdan keyin ular to‘qson gradus burchak ostida ajraladi.",
    ],
    tasks=[
        r"«Bir o‘lchamli tadqiqot» ekranida \(m_1=0{,}5\) kg, \(m_2=1{,}5\) kg, \(v_2=0\) bo‘lganda elastik to‘qnashuvdan keyingi tezliklarni o‘lchang va \(v_1'=\frac{m_1-m_2}{m_1+m_2}v_1\), \(v_2'=\frac{2m_1}{m_1+m_2}v_1\) formulalari bilan solishtiring.",
        r"Absolyut noelastik to‘qnashuvda (elastiklik 0 %, \(v_2=0\)) kinetik energiyaning yo‘qolgan ulushini o‘lchang va \(\Delta E/E=m_2/(m_1+m_2)\) bilan tekshiring. Massalar nisbatini o‘zgartirib, eng katta va eng kichik yo‘qotishni toping.",
        r"Elastiklikni 50 % ga qo‘yib, tiklanish koeffitsientini tezliklardan hisoblang: \(e=|v_2'-v_1'|/|v_2-v_1|\). Natija sozlangan qiymatga mos keladimi?",
        r"«Ikki o‘lchamli tadqiqot» ekranida teng massali sharlardan biri tinch turganda elastik to‘qnashuvdan keyingi yo‘nalishlarni «Traektoriya» bo‘yicha kuzating va ular orasidagi burchak 90° ekanini impuls hamda energiya saqlanish qonunlaridan isbotlang.",
        r"«Skeyt-parkda energiya» simulyatsiyasida skeytchini ma’lum balandlikdan qo‘yib yuboring va pastki nuqtadagi tezlikni \(v=\sqrt{2gh}\) bilan solishtiring. Ishqalanishni yoqing: mexanik energiyaning qancha qismi issiqlikka aylanganini diagrammadan baholang.",
        r"Nyuton beshigi (Vaščák animatsiyasi): bir chetdan ikki shar urilganda nima uchun aynan ikki shar uchib chiqadi? Javobni impuls va kinetik energiyaning birgalikdagi saqlanishi bilan asoslang.",
    ],
    links=[
        V("mech_houpacka", "Nyuton beshigi", "Ketma-ket elastik to‘qnashuvlarda impuls va energiyaning uzatilishi."),
        V("mech_pruzna", "Elastik to‘qnashuv", "Ikki aravachaning to‘qnashuvi: tezliklar, impuls va kinetik energiya."),
        V("mech_nepruzna", "Noelastik to‘qnashuv", "To‘qnashuvdan keyin birga harakat va kinetik energiyaning kamayishi."),
        V("mech_zze", "Mexanik energiyaning saqlanishi", "Potensial va kinetik energiyaning o‘zaro aylanishi."),
        V("mech_prace", "Mexanik ish", "Kuch va ko‘chish orasidagi burchakka bog‘liq ish."),
    ],
)

SIMX[6] = dict(
    title="Virtual laboratoriya: kuch momenti, inersiya momenti va impuls momenti",
    text="Aylanuvchi platformaga kuch qo‘yib, kuch momenti, inersiya momenti va burchak tezlanish orasidagi bog‘lanishni grafiklar bilan o‘rganing; "
         "ikkinchi simulyatsiyada richag muvozanati shartini — momentlar qoidasini tekshiring.",
    sims=[
        J("rotation", "torque", "Kuch momenti", "Torque",
          "To‘rt varaq: «Intro», «Torque», «Moment of Inertia», «Angular Momentum». Platformaga qo‘yilgan kuch, kuch yelkasi, kuch momenti, "
          "inersiya momenti, burchak tezlanish va impuls momentining vaqtga bog‘liq grafiklari ko‘rsatiladi; platforma radiusi va massasini o‘zgartirish mumkin."),
        P("balancing-act", "Richag muvozanati", "Balancing Act", desc=
          "Taxtaning ikki tomoniga turli massali g‘isht va jismlarni qo‘yib, muvozanat shartini o‘rganing; noma’lum massalarni momentlar qoidasi bilan aniqlang."),
    ],
    steps=[
        "Java simulyatsiyasi birinchi marta yarim daqiqagacha yuklanishi mumkin. Yuklangach, yuqoridagi «Torque» varag‘ini oching: chapda aylana platforma, o‘ngda kuch, kuch yelkasi va kuch momentining grafiklari.",
        "«Applied Force» maydoniga bir yozing va yonidagi «Go!» tugmasini bosing. Kuch yelkasi to‘rt metr, demak kuch momenti to‘rt nyuton metr: platforma tekis tezlanuvchan aylana boshlaydi, burchak tezlik grafigi to‘g‘ri chiziq bo‘ladi.",
        "«Reset All» tugmasi bilan qayta boshlab, «Radius of Force» ni ikki metrga kamaytiring va xuddi shu kuchni qo‘ying: kuch momenti va burchak tezlanish ikki marta kamayadi. Kuch momenti kuch va uning yelkasi ko‘paytmasiga teng.",
        "«Moment of Inertia» varag‘iga o‘ting. «Outer Radius» ni to‘rt metrdan ikki metrga kamaytiring: bir xil kuch momentida burchak tezlanish to‘rt marta ortadi, "
        "chunki diskning inersiya momenti radius kvadratiga proporsional.",
        "«Platform Mass» ni oshiring: inersiya momenti massaga proporsional ortadi, burchak tezlanish esa kamayadi. "
        "Bu aylanma harakat dinamikasining asosiy tenglamasi: kuch momenti inersiya momenti va burchak tezlanish ko‘paytmasiga teng.",
        "«Angular Momentum» varag‘ida burchak tezlik va impuls momenti grafiklarini kuzating: impuls momenti inersiya momenti va burchak tezlik ko‘paytmasiga teng. "
        "Tashqi kuch momenti ta’sir qilmasa, u o‘zgarmaydi: inersiya momenti kamaysa, burchak tezlik ortadi.",
    ],
    tasks=[
        r"«Torque» varag‘ida \(F=1\) N, \(r=4\) m da burchak tezlanishni grafikdan o‘lchang (gradus/s² ni rad/s² ga o‘tkazing) va \(\varepsilon=Fr/I\) bilan solishtiring; platformaning inersiya momentini «Moment of Inertia» varag‘idan oling.",
        r"Bir xil \(F\) da kuch yelkasini 1, 2, 3, 4 m qilib, \(\varepsilon(r)\) bog‘lanishni chizing. Grafik to‘g‘ri chiziqmi? Uning qiyaligi nimaga teng?",
        r"«Moment of Inertia» varag‘ida ichki radiusni noldan oshirib (halqa), \(I=\tfrac12m(R^2+r^2)\) formulasini tekshiring. Bir xil massa va tashqi radiusda halqaning inersiya momenti yaxlit diskdan nima uchun katta?",
        r"«Force of Brake» bilan aylanayotgan platformani to‘xtating: to‘xtash vaqti va burilish burchagini o‘lchab, tormozlovchi momentni toping. Tormozlashda bajarilgan ish \(A=I\omega^2/2\) ekanini tekshiring.",
        r"«Richag muvozanati» simulyatsiyasida turli massali jismlarni tayanch nuqtasidan turli masofaga qo‘yib, muvozanat shartini \(m_1l_1=m_2l_2\) bilan tekshiring; noma’lum massali jismlarning massasini shu qoida bilan aniqlang.",
        r"Vaščák «Inersiya momenti» animatsiyasida qiya tekislikdan dumalayotgan yaxlit shar, silindr va halqa poygasini kuzating. G‘olibni \(a=g\sin\alpha/(1+I/(mR^2))\) formulasi bilan tushuntiring.",
    ],
    links=[
        V("mech_moment", "Inersiya momenti: dumalash poygasi", "Qiya tekislikdan dumalayotgan turli jismlarning tezlanishi."),
        V("mech_maxwell", "Maksvell mayatnigi", "Ilgarilanma va aylanma harakat energiyalarining o‘zaro aylanishi."),
        V("mech_paka", "Richag", "Kuch momenti va richagning muvozanat sharti."),
        V("mech_teziste", "Massa markazi", "Jism massa markazini tajribada aniqlash."),
        V("mech_watt", "Markazdan qochma regulyator", "Aylanish tezligiga bog‘liq holda sharlarning ko‘tarilishi."),
    ],
)

SIMX[7] = dict(
    title="Virtual laboratoriya: mayatniklar, tebranish energiyasi va to‘lqinlar",
    text="Matematik mayatnik davrini uzunlik, massa, erkin tushish tezlanishi va amplitudaga bog‘liq holda o‘lchang; tebranish energiyasi va so‘nishni kuzating. "
         "Qo‘shimcha simulyatsiyalarda prujinali tebrangich va arqondagi ko‘ndalang to‘lqinlarni o‘rganing.",
    sims=[
        P("pendulum-lab", "Matematik mayatnik", "Pendulum Lab", q="initialScreen=3", desc=
          "Uch ekran: «Kirish», «Energiya», «Laboratoriya». Uzunlik, massa, erkin tushish tezlanishi (Yer, Oy, Yupiter, noma’lum sayyora) va ishqalanishni o‘zgartirib, "
          "tebranish davrini o‘lchang; chizg‘ich, sekundomer, davr hisoblagichi, tezlik va tezlanish vektorlari, energiya grafigi mavjud."),
        P("masses-and-springs", "Prujinali tebrangich", "Masses and Springs", desc=
          "Prujinalarga turli massali yuklarni osib, tebranish davri, muvozanat holati, energiya va so‘nishni o‘rganing."),
        P("wave-on-a-string", "Arqondagi to‘lqin", "Wave on a String", desc=
          "Arqonda impuls yoki davriy to‘lqin hosil qiling; amplituda, chastota, so‘nish va taranglikni o‘zgartiring, mahkamlangan va erkin uchdan qaytishni kuzating."),
    ],
    steps=[
        "«Laboratoriya» ekranida mayatnik uzunligi nol butun yetmish metr, massasi bir kilogramm, erkin tushish tezlanishi Yerdagidek. Yukni sichqoncha bilan taxminan o‘n gradusga og‘dirib, qo‘yib yuboring.",
        "Chap pastdagi «Hisoblagich» belgisini yoqing va uning tugmasini bosing: u bitta to‘liq tebranish davrini o‘lchaydi. "
        "Taxminan bir butun oltmish sakkiz sekund chiqadi — bu ikki pi ko‘paytirilgan uzunlikning g ga nisbatidan olingan kvadrat ildizga teng.",
        "Massani nol butun uch kilogrammga o‘zgartirib, davrni qayta o‘lchang: davr deyarli o‘zgarmaydi. Endi uzunlikni bir metrga oshiring: davr taxminan ikki sekund bo‘ladi. "
        "Matematik mayatnik davri massaga bog‘liq emas va uzunlikning kvadrat ildiziga proporsional.",
        "Erkin tushish tezlanishi ro‘yxatidan «Oy» ni tanlang: davr taxminan ikki yarim marta ortadi. Yupiterda esa davr kamayadi.",
        "Yuqori chapdagi «Tezlik vektori» va «Tezlanish vektori» ni yoqing: muvozanat holatidan o‘tishda tezlik eng katta, chetki nuqtalarda nolga teng. "
        "So‘ng «Energiya grafigi» ni oching: kinetik va potensial energiya bir-biriga aylanadi, ularning yig‘indisi o‘zgarmaydi.",
        "Ishqalanish slayderini biroz o‘ngga suring: tebranish so‘na boshlaydi va mexanik energiya asta-sekin issiqlikka aylanadi. "
        "So‘ng ishqalanishni o‘chirib, og‘ish burchagini oltmish gradusga oshiring: davr taxminan yetti foizga ortadi — davr formulasi faqat kichik burchaklarda aniq.",
    ],
    tasks=[
        r"Uzunlikni 0,2–1,0 m oralig‘ida besh xil qiymatga o‘zgartirib, har birida davrni «Hisoblagich» bilan o‘lchang. \(T^2(l)\) grafigini chizing va uning qiyaligidan \(g=4\pi^2l/T^2\) ni toping.",
        r"Erkin tushish tezlanishi ro‘yxatidan noma’lum sayyorani tanlang (bunda \(g\) ko‘rsatilmaydi) va mayatnik yordamida shu sayyoradagi \(g\) ni aniqlang; o‘lchash xatoligini baholang.",
        r"Amplitudani 10°, 30°, 50°, 70° qilib davrni o‘lchang va natijani \(T\approx T_0\left(1+\theta_0^2/16\right)\) tuzatmasi bilan solishtiring (\(\theta_0\) — radianlarda).",
        r"«Prujinali tebrangich» simulyatsiyasida turli massali yuklar uchun 10 ta tebranish vaqtini sekundomer bilan o‘lchang, \(T^2(m)\) grafigini chizing va \(T=2\pi\sqrt{m/k}\) dan prujina bikirligini toping.",
        r"«Arqondagi to‘lqin» simulyatsiyasida davriy tebranish rejimida chastotani o‘zgartirib, to‘lqin uzunligini chizg‘ich bilan o‘lchang va to‘lqin tezligi \(v=\lambda\nu\) o‘zgarmasligini tekshiring. Uchini mahkamlab, turg‘un to‘lqin hosil qiling va tugunlar orasidagi masofa \(\lambda/2\) ekanini ko‘rsating.",
        r"Vaščák «Majburiy tebranishlar» va «Rezonans» animatsiyalarida majburlovchi kuch chastotasi xususiy chastotaga yaqinlashganda amplituda qanday o‘zgarishini kuzating; so‘nish ortganda rezonans egri chizig‘i qanday o‘zgaradi?",
    ],
    links=[
        V("kv_tlumene_kmitani", "So‘nuvchi tebranishlar", "Qarshilik kuchi ortganda amplitudaning eksponensial kamayishi."),
        V("kv_nucene_kmitani", "Majburiy tebranishlar", "Davriy tashqi kuch ta’siridagi tebranishlar."),
        V("kv_rezonance", "Rezonans", "Majburlovchi chastota xususiy chastotaga tenglashganda amplitudaning keskin ortishi."),
        V("kv_doppler", "Doppler effekti", "Manba yoki kuzatuvchi harakatlanganda qabul qilinadigan chastotaning o‘zgarishi."),
        V("kv_zvuk", "Tovush to‘lqinlari", "Havodagi bo‘ylama to‘lqin: zichlanish va siyraklanish."),
    ],
)

# ============================ II. MOLEKULYAR FIZIKA VA TERMODINAMIKA ============================
SIMX[8] = dict(
    title="Virtual laboratoriya: molekulalar harakati va Maksvell taqsimoti",
    text="Idishdagi gaz zarralarining tezliklar va kinetik energiyalar taqsimotini gistogrammalarda kuzating, uning temperatura va zarra massasiga bog‘liqligini o‘lchang; "
         "qo‘shimcha simulyatsiyalarda diffuziya va moddaning agregat holatlarini molekulyar darajada o‘rganing.",
    sims=[
        P("gas-properties", "Gaz molekulalarining energiyasi", "Gas Properties", q="initialScreen=3", desc=
          "«Energiya» ekranida idishdagi og‘ir va yengil zarralarning tezliklar va kinetik energiyalar gistogrammalari, o‘rtacha tezlik, temperatura va bosim ko‘rsatiladi; "
          "gazni isitish, sovutish va zarralararo to‘qnashuvlarni o‘chirish mumkin."),
        P("diffusion", "Diffuziya", "Diffusion", desc=
          "To‘siq bilan ajratilgan ikki gazning aralashishi: zarralar massasi, o‘lchami va temperaturasini o‘zgartirib, diffuziya tezligini solishtiring."),
        P("states-of-matter", "Moddaning agregat holatlari", "States of Matter", desc=
          "Atom va molekulalarning qattiq, suyuq va gaz holatlaridagi harakati, fazaviy o‘tishlar va molekulalararo o‘zaro ta’sir potensiali."),
    ],
    steps=[
        "«Energiya» ekranida o‘ng paneldagi «Zarralar» bo‘limida «Og‘ir» qatoridagi strelkalar yoki pastdagi nasos dastagi bilan idishga taxminan yuz ellikta og‘ir zarra kiriting. "
        "Zarralar betartib harakatlanadi, bir-biri va devorlar bilan to‘qnashadi.",
        "Chapdagi «Tezlik» gistogrammasini kuzating: zarralarning tezliklari turlicha. Taqsimot avval ortadi, eng ehtimolli tezlikdan so‘ng asta kamayadi — bu Maksvell taqsimoti. "
        "«O‘rtacha tezlik» panelida o‘rtacha tezlik ko‘rsatiladi.",
        "Pastdagi chelak dastagini yuqoriga surib, gazni isiting: temperatura ortadi, gistogramma o‘ngga siljiydi va yoyiladi. O‘rtacha tezlik absolyut temperaturaning kvadrat ildiziga proporsional ortadi.",
        "Gazni sovuting va «Kinetik energiya» gistogrammasini oching: molekulalarning o‘rtacha kinetik energiyasi faqat temperaturaga bog‘liq va uch ikkinchi k T ga teng.",
        "Idishga xuddi shuncha yengil zarra qo‘shing va gistogrammada ikkala turni alohida ko‘rsating. Bir xil temperaturada yengil zarralar tezroq harakatlanadi, "
        "lekin ikkala turning o‘rtacha kinetik energiyasi bir xil.",
        "Chelak yonidagi kichik oq tugma bilan zarralarni olib tashlang, «To‘qnashuvlar» belgisini o‘chiring va zarralarni qayta kiriting. "
        "Zarralar o‘zaro to‘qnashmasa, ularning tezliklari deyarli bir xil qoladi va gistogramma tor cho‘qqi bo‘ladi: Maksvell taqsimotini molekulalararo to‘qnashuvlar o‘rnatadi.",
    ],
    tasks=[
        r"Temperaturani taxminan 200, 300, 400 va 600 K ga keltirib, o‘rtacha tezlikni yozib oling. \(\langle v\rangle^2(T)\) grafigi to‘g‘ri chiziq ekanini tekshiring va \(\langle v\rangle=\sqrt{8kT/(\pi m)}\) dan zarra massasini toping.",
        r"Og‘ir va yengil zarralar aralashmasida bir xil temperaturada o‘rtacha tezliklar nisbatini o‘lchang va \(\sqrt{m_1/m_2}\) bilan solishtiring (simulyatsiyada og‘ir zarra 28 a.m.b., yengili 4 a.m.b.).",
        r"Tezliklar gistogrammasidan eng ehtimolli tezlikni toping va \(v_{eh}=\sqrt{2kT/m}\) bilan solishtiring. \(v_{eh}\), \(\langle v\rangle\) va \(v_{kv}=\sqrt{3kT/m}\) nisbatlarini hisoblang.",
        r"Idishdagi zarralar soni \(N\) va o‘rtacha kinetik energiyadan foydalanib, gazning ichki energiyasini \(U=\tfrac32NkT\) bo‘yicha hisoblang; temperatura ikki marta ortganda \(U\) necha marta ortadi?",
        r"«Diffuziya» simulyatsiyasida turli massali gazlarni ajratib turgan to‘siqni olib tashlang: qaysi gaz tezroq tarqaladi? Temperatura ortganda diffuziya tezligi qanday o‘zgaradi? Natijani molekulalar tezligi bilan tushuntiring.",
        r"«Moddaning agregat holatlari» simulyatsiyasida qattiq, suyuq va gaz holatlarida molekulalar harakatini solishtiring; molekulalararo potensial grafigida muvozanat masofasi va bog‘lanish energiyasini ko‘rsating.",
    ],
    links=[
        V("mf_brownuv_pohyb", "Broun harakati", "Katta zarraning suyuqlik molekulalari zarbalari ostidagi tartibsiz harakati."),
        V("mf_rozdeleni_rychlosti", "Maksvell taqsimoti", "Gaz molekulalarining tezliklar bo‘yicha taqsimoti va uning temperaturaga bog‘liqligi."),
        V("mf_difuze", "Diffuziya", "Ikki gazning molekulalar harakati tufayli aralashishi."),
        V("mf_atomy", "Atomlarning o‘zaro ta’siri", "Masofaga bog‘liq tortishish va itarish kuchlari."),
        V("mf_teplotni_stupnice", "Temperatura shkalalari", "Selsiy, Kelvin va Farengeyt shkalalari orasidagi bog‘lanish."),
    ],
)

SIMX[9] = dict(
    title="Virtual laboratoriya: ideal gaz qonunlari va izojarayonlar",
    text="Idishdagi gazning bosimi, hajmi, temperaturasi va zarralar sonini o‘zgartirib, Boyl–Mariott, Gey-Lyussak va Sharl qonunlarini hamda Mendeleyev–Klapeyron tenglamasini tajribada tekshiring.",
    sims=[
        P("gas-properties", "Ideal gaz", "Gas Properties", q="initialScreen=1", desc=
          "«Ideal gaz» ekranida idishga og‘ir va yengil zarralar kiritiladi; termometr, manometr, idish kengligi o‘lchagichi va devor bilan to‘qnashuvlar hisoblagichi mavjud. "
          "«Doimiy ushlab turing» bo‘limi hajm, temperatura yoki bosimni o‘zgarmas saqlaydi."),
        P("gases-intro", "Gazlar: kirish", "Gases Intro", desc=
          "Gaz qonunlarini soddalashtirilgan ko‘rinishda o‘rganish uchun: hajm, temperatura, bosim va zarralar soni orasidagi bog‘lanishlar."),
    ],
    steps=[
        "«Ideal gaz» ekranida pastdagi nasos dastagini ikki-uch marta bosib, idishga og‘ir zarralar kiriting. Termometr temperaturani kelvinda, manometr bosimni atmosferada ko‘rsatadi. "
        "O‘ng paneldagi «Kenglik» ni yoqing: idish hajmi uning kengligiga proporsional.",
        "«Doimiy ushlab turing» bo‘limida «Temperatura (T)» ni tanlang. Chap devor dastagini o‘ngga surib, hajmni ikki marta kamaytiring: bosim ikki marta ortadi. "
        "O‘zgarmas temperaturada bosim va hajm ko‘paytmasi o‘zgarmaydi — bu Boyl–Mariott qonuni.",
        "Endi «Hajm (V)» ni tanlang va chelak dastagi bilan gazni isiting: hajm o‘zgarmaydi, bosim esa absolyut temperaturaga proporsional ortadi — bu Sharl qonuni.",
        "Bosimni o‘zgarmas saqlash uchun hajm o‘zgaradigan rejimni — «Bosim» va yonida V belgisi bor bandni tanlang va gazni isiting: devor o‘zi siljiydi, hajm absolyut temperaturaga proporsional ortadi. Bu Gey-Lyussak qonuni.",
        "«Hech biri» ni tanlang, hajm va temperaturani o‘zgartirmasdan nasos bilan zarralar sonini ikki marta oshiring: bosim ham ikki marta ortadi. "
        "Demak, bosim zarralar konsentratsiyasi va temperaturaga proporsional: p teng n k T.",
        "«Hisoblagich» ni yoqing va uni ishga tushiring: u ma’lum vaqt ichida devorga urilgan zarralarni sanaydi. Gaz bosimi aynan shu zarbalar natijasi: "
        "temperatura ortganda zarbalar soni ham, har bir zarbaning kuchi ham ortadi.",
    ],
    tasks=[
        r"Izotermik jarayon: \(T\) ni o‘zgarmas saqlab, idish kengligini besh xil qiymatga o‘zgartiring va bosimni yozib oling. \(pV=\mathrm{const}\) ekanini va \(p(1/V)\) grafigi to‘g‘ri chiziq ekanini tekshiring.",
        r"Izoxorik jarayon: \(V\) ni o‘zgarmas saqlab, temperaturani 150–600 K oralig‘ida o‘zgartiring. \(p(T)\) grafigini chizing va uni \(p=0\) gacha davom ettirib, absolyut nol temperaturani baholang.",
        r"Izobarik jarayon: bosim o‘zgarmas rejimda \(V(T)\) bog‘lanishni o‘lchang va \(V/T=\mathrm{const}\) ni tekshiring. Bu jarayonda gaz bajargan ishni \(A=p\Delta V\) orqali ifodalang.",
        r"Bir xil \(V\), \(T\) va zarralar sonida avval faqat og‘ir, so‘ng faqat yengil zarralardan iborat gaz bosimini solishtiring. Bosim nima uchun zarra massasiga bog‘liq emas? Javobni \(p=nkT\) bilan asoslang.",
        r"Dalton qonuni: og‘ir zarralar bosimi \(p_1\) va yengil zarralar bosimi \(p_2\) ni alohida o‘lchang, so‘ng ularni bitta idishda aralashtiring. Aralashma bosimi \(p=p_1+p_2\) ekanini tekshiring.",
        r"Vaščák «Nisbiy namlik» va «Shudring nuqtasi» animatsiyalari yordamida havo temperaturasi pasayganda nisbiy namlik qanday o‘zgarishini va shudring nuqtasi qanday aniqlanishini tushuntiring; \(\varphi=p/p_{t}\cdot100\%\).",
    ],
    links=[
        V("mf_izotermicky_dej", "Izotermik jarayon", "O‘zgarmas temperaturada bosim va hajm bog‘lanishi (p–V diagramma)."),
        V("mf_izobaricky_dej", "Izobarik jarayon", "O‘zgarmas bosimda hajmning temperaturaga bog‘liqligi."),
        V("mf_izochoricky_dej", "Izoxorik jarayon", "O‘zgarmas hajmda bosimning temperaturaga bog‘liqligi."),
        V("mf_avogadro", "Avogadro qonuni", "Bir xil sharoitda teng hajmdagi gazlarda molekulalar soni teng."),
        V("mf_rel_vlhkost", "Nisbiy namlik", "Havodagi suv bug‘i bosimining to‘yingan bug‘ bosimiga nisbati."),
        V("mf_rosny_bod", "Shudring nuqtasi", "Havo sovutilganda bug‘ning to‘yinish holatiga kelish temperaturasi."),
    ],
)

SIMX[10] = dict(
    title="Virtual laboratoriya: termodinamikaning birinchi qonuni",
    text="Gazga issiqlik bering, uni siqing va kengaytiring: ichki energiya, bajarilgan ish va issiqlik miqdori orasidagi bog‘lanishni kuzating; adiabatik siqishda temperatura nima uchun ortishini tushuntiring. "
         "Ikkinchi simulyatsiyada energiyaning turli shakllarga aylanishi va issiqlik uzatilishini o‘rganing.",
    sims=[
        P("gas-properties", "Gaz: issiqlik va ish", "Gas Properties", q="initialScreen=2", desc=
          "«Tadqiqot» ekranida idish devorini harakatlantirib gazni siqish va kengaytirish, chelak orqali issiqlik berish yoki olish mumkin; temperatura, bosim va devor tezligi kuzatiladi."),
        P("energy-forms-and-changes", "Energiya shakllari va o‘zgarishlari", "Energy Forms and Changes", desc=
          "Temir, g‘isht, suv va moyni isitish va sovutish, issiqlik uzatilishi; energiya manbalari, o‘zgartirgichlar va iste’molchilardan energiya zanjirlarini yig‘ish."),
    ],
    steps=[
        "«Tadqiqot» ekranida nasos dastagini bosib, idishga og‘ir zarralar kiriting va temperaturani yozib oling. Bu ekranda hajm, temperatura va bosim o‘zgarmas ushlanmaydi.",
        "Chelak dastagini yuqoriga suring: gazga issiqlik miqdori beriladi, zarralar tezlashadi, temperatura va ichki energiya ortadi. "
        "Hajm o‘zgarmagani uchun gaz ish bajarmaydi — barcha issiqlik ichki energiyaga aylanadi.",
        "Chelakni neytral holatga qaytaring va chap devor dastagini tez o‘ngga suring, ya’ni gazni siqing. Harakatlanayotgan devorga urilgan zarralar kattaroq tezlik bilan qaytadi: "
        "tashqi kuchlar gaz ustida ish bajaradi va temperatura ortadi. Issiqlik almashinuvisiz bu jarayon adiabatik deyiladi.",
        "Endi devorni chapga tortib, gazni kengaytiring: zarralar uzoqlashayotgan devorga urilib, sekinlashib qaytadi. Gaz ish bajaradi, ichki energiya va temperatura kamayadi — adiabatik kengayishda gaz soviydi.",
        "Termodinamikaning birinchi qonunini yodga oling: gazga berilgan issiqlik miqdori ichki energiyaning o‘zgarishi va gaz bajargan ish yig‘indisiga teng. "
        "Siqishda ish manfiy, kengayishda musbat.",
        "Devorni juda sekin harakatlantirib, siqish va kengaytirishni takrorlang. Sekin jarayonda zarralarga beriladigan energiya kamroq, lekin temperatura baribir o‘zgaradi — "
        "adiabatik jarayonda bosim hajmga izotermikdagidan kuchliroq bog‘liq: p V gamma darajada o‘zgarmas.",
    ],
    tasks=[
        r"Gazni o‘zgarmas hajmda isitib, temperaturani \(\Delta T\) ga oshiring. Bir atomli ideal gaz uchun ichki energiya o‘zgarishi \(\Delta U=\tfrac32\nu R\Delta T\) va berilgan issiqlik \(Q=\Delta U\) ekanini tushuntiring.",
        r"Gazni bir necha marta tez siqib, har gal hajm va temperaturani yozib oling. \(TV^{\gamma-1}=\mathrm{const}\) (bir atomli gaz uchun \(\gamma=5/3\)) bog‘lanishni tekshiring.",
        r"Xuddi shu hajm o‘zgarishini «Ideal gaz» ekranida o‘zgarmas temperatura rejimida bajaring va bosimni adiabatik holat bilan solishtiring. p–V diagrammada izoterma va adiabata qanday farq qiladi?",
        r"Gaz kengayganda bajarilgan ish p–V diagrammadagi yuzaga teng ekanini tushuntiring va izobarik kengayish uchun \(A=p\Delta V\), izotermik kengayish uchun \(A=\nu RT\ln(V_2/V_1)\) formulalarini taqqoslang.",
        r"«Energiya shakllari va o‘zgarishlari» simulyatsiyasida bir xil isitgich bilan temir va suvni isiting: qaysi birining temperaturasi tezroq ortadi? Natijani solishtirma issiqlik sig‘imi \(Q=cm\Delta T\) bilan tushuntiring.",
        r"Vaščák «To‘rt taktli dvigatel» animatsiyasida har bir takt uchun gaz bajargan ish va olingan issiqlikni ko‘rsating; sikl foydali ish koeffitsienti \(\eta=A/Q_1\) nimaga bog‘liq?",
    ],
    links=[
        V("mf_adiabaticky_dej", "Adiabatik jarayon", "Issiqlik almashinuvisiz siqish va kengayish: p–V diagramma."),
        V("mf_joule", "Issiqlikning mexanik ekvivalenti", "Joul tajribasi: mexanik ish ichki energiyaga aylanadi."),
        V("mf_kalorimetr", "Kalorimetr", "Issiqlik balansi tenglamasi va solishtirma issiqlik sig‘imini aniqlash."),
        V("mf_vnitrni_energie", "Ichki energiya", "Ichki energiyani ish va issiqlik uzatish orqali o‘zgartirish."),
        V("mf_ctyrtakt", "To‘rt taktli dvigatel", "Ichki yonuv dvigatelining ish sikli."),
    ],
)

SIMX[11] = dict(
    title="Virtual laboratoriya: gidrostatika va Arximed kuchi",
    text="Turli materialdan yasalgan jismlarni suyuqlikka botirib, Arximed kuchini siqib chiqarilgan suyuqlik og‘irligi bilan solishtiring; suzish shartini va zichlikni aniqlash usulini o‘rganing. "
         "Ikkinchi simulyatsiyada suyuqlik ichidagi bosimning chuqurlik, zichlik va atmosfera bosimiga bog‘liqligini o‘lchang.",
    sims=[
        P("buoyancy", "Suzuvchanlik (Arximed qonuni)", "Buoyancy", q="initialScreen=3", desc=
          "Besh ekran: «Taqqoslash», «O‘rganish», «Laboratoriya», «Shakllar», «Ilovalar». Jism massasi, hajmi va materialini, suyuqlik zichligi va erkin tushish tezlanishini o‘zgartirib, "
          "og‘irlik, suzuvchanlik va kontakt kuchlarini, siqib chiqarilgan suyuqlik hajmi va og‘irligini kuzating."),
        P("under-pressure", "Suyuqlikdagi bosim", "Under Pressure", lang="en", desc=
          "Turli shakldagi idishlarda suyuqlik bosimini manometr bilan o‘lchang; chuqurlik, suyuqlik zichligi, erkin tushish tezlanishi va atmosfera bosimini o‘zgartirish mumkin."),
    ],
    steps=[
        "«Laboratoriya» ekranida chap pastdagi «Kuchlar» panelida «Gravitatsiya», «Suzuvchanlik» va «Kontakt» belgilari hamda «Kuch qiymati» yoqilgan bo‘lsin. "
        "Hovuz ustida ikki kilogramm massali, besh litr hajmli yog‘och jism turibdi.",
        "Jismni sichqoncha bilan suvga botirib qo‘yib yuboring: u qisman botgan holda suzadi. Muvozanatda suzuvchanlik kuchi og‘irlik kuchiga teng — taxminan o‘n to‘qqiz butun olti nyuton.",
        "Chapdagi «Siqib chiqarilgan suyuqlik» panelini kuzating: jism siqib chiqargan suv idishga oqib tushadi va tarozida tortiladi. "
        "Siqib chiqarilgan suvning og‘irligi Arximed kuchiga teng — bu Arximed qonuni.",
        "O‘ng yuqoridagi ro‘yxatdan boshqa materialni, masalan g‘ishtni tanlang: jism zichligi suvnikidan katta bo‘lgani uchun u cho‘kadi. "
        "Endi jismni to‘liq botib turganda ham Arximed kuchi siqib chiqarilgan hajmdagi suv og‘irligiga teng — u faqat hajmga bog‘liq, massaga emas.",
        "Pastdagi «Suyuqlik zichligi» ni oshiring yoki ro‘yxatdan boshqa suyuqlikni tanlang: zichroq suyuqlikda xuddi shu jism kamroq botadi, chunki bir xil Arximed kuchi uchun kamroq hajm kerak.",
        "Chapdagi dinamometrni jismga ilib, uni havoda va suvda torting. Ikki ko‘rsatish ayirmasi Arximed kuchini beradi; bundan jism hajmini va zichligini hisoblash mumkin.",
    ],
    tasks=[
        r"Yog‘och jism uchun suzib yurganda botgan hajm ulushini o‘lchang («% Suv ostida» panelidan) va uni \(\rho_{jism}/\rho_{suyuqlik}\) bilan solishtiring. Turli materiallar uchun takrorlang.",
        r"Dinamometr bilan jismning havodagi og‘irligi \(P_1\) va suvdagi og‘irligi \(P_2\) ni o‘lchang. Jism zichligini \(\rho=\rho_s\,P_1/(P_1-P_2)\) formula bilan hisoblang va jadvaldagi qiymat bilan solishtiring.",
        r"Bir xil hajmdagi, lekin turli massali jismlar uchun to‘liq botganda Arximed kuchini o‘lchang: u massaga bog‘liqmi? Suyuqlik zichligini 0,7; 1,0; 1,3 kg/L qilib, \(F_A=\rho gV\) bog‘lanishni tekshiring.",
        r"Erkin tushish tezlanishini o‘zgartiring (masalan, Oy yoki Yupiter): suzayotgan jismning botish chuqurligi o‘zgaradimi? Javobingizni kuchlar tenglamasi bilan asoslang.",
        r"«Suyuqlikdagi bosim» simulyatsiyasida manometrni turli chuqurliklarga qo‘yib, \(p(h)\) grafigini chizing. Grafik qiyaligidan suyuqlik zichligini toping va atmosfera bosimi yoqilgan/o‘chirilgan holatlarni solishtiring: \(p=p_0+\rho gh\).",
        r"Turli shakldagi idishlarda bir xil chuqurlikdagi bosimni solishtiring (gidrostatik paradoks) va Vaščák «Bernulli qonuni» animatsiyasida quvur torayganda oqim tezligi va bosim qanday o‘zgarishini \(p+\rho v^2/2=\mathrm{const}\) bilan tushuntiring.",
    ],
    links=[
        V("mech_pascal", "Paskal qonuni", "Suyuqlikka berilgan bosimning barcha yo‘nalishda bir xil uzatilishi; gidravlik press."),
        V("mech_hydrotlak", "Gidrostatik bosim", "Bosimning chuqurlik va suyuqlik zichligiga bog‘liqligi."),
        V("mech_paradox", "Gidrostatik paradoks", "Idish shakliga bog‘liq bo‘lmagan tub bosimi."),
        V("mech_bernoulli", "Bernulli qonuni", "Quvurning tor joyida tezlik ortadi, statik bosim kamayadi."),
        V("mech_kridlo", "Ko‘taruvchi kuch", "Samolyot qanoti atrofidagi oqim va ko‘tarish kuchining hosil bo‘lishi."),
        V("mf_kapilarni_tlak", "Kapillyar bosim", "Sirt taranglik va kapillyar naychada suyuqlikning ko‘tarilishi."),
    ],
)

# ============================ III. ELEKTR VA MAGNETIZM ============================
SIMX[12] = dict(
    title="Virtual laboratoriya: elektrostatik maydon va potensial",
    text="Nuqtaviy zaryadlar maydonining kuchlanganligi va potensialini o‘lchang, superpozitsiya prinsipini va ekvipotensial chiziqlarning kuch chiziqlariga perpendikulyarligini tekshiring; "
         "qo‘shimcha simulyatsiyalarda Kulon qonunini va yassi kondensator sig‘imini o‘rganing.",
    sims=[
        P("charges-and-fields", "Zaryadlar va maydonlar", "Charges and Fields", desc=
          "Musbat va manfiy nuqtaviy zaryadlarni joylashtirib, elektr maydon kuchlanganligi vektorlari, potensial taqsimoti va ekvipotensial chiziqlarni kuzating; "
          "maydon datchigi, potensial o‘lchagich va o‘lchov lentasi bilan miqdoriy o‘lchashlar bajaring."),
        P("coulombs-law", "Kulon qonuni", "Coulomb's Law", desc=
          "Ikki zaryad orasidagi o‘zaro ta’sir kuchini zaryadlar kattaligi va ular orasidagi masofaga bog‘liq holda o‘lchang; makroskopik va atom masshtablari."),
        P("capacitor-lab-basics", "Kondensator laboratoriyasi", "Capacitor Lab: Basics", desc=
          "Yassi kondensator plastinalarining yuzi va oralig‘ini o‘zgartirib, sig‘im, zaryad, plastinalar orasidagi maydon va to‘plangan energiyani o‘lchang; kondensatorni lampochka orqali zaryadsizlantiring."),
    ],
    steps=[
        "Pastdagi qutidan bitta «+1 nC» zaryadni ishchi maydon markaziga sudrab qo‘ying va o‘ng paneldagi «Elektr maydon» hamda «Setka» belgilarini yoqing. "
        "Strelkalar maydon kuchlanganligi yo‘nalishini ko‘rsatadi: musbat zaryaddan radial tashqariga. Zaryaddan uzoqlashgan sari strelkalar xiralashadi — maydon susayadi.",
        "Sariq «Datchik» ni sudrab chiqaring va o‘lchov lentasi yordamida uni zaryaddan bir metr masofaga qo‘ying: datchik taxminan to‘qqiz volt taqsim metr ko‘rsatadi. "
        "Datchikni ikki metrga uzoqlashtiring: kuchlanganlik to‘rt marta kamayadi. Nuqtaviy zaryad maydoni masofa kvadratiga teskari proporsional.",
        "Ikkinchi zaryad — «−1 nC» ni birinchisidan ikki metr narida joylashtiring: elektr dipol hosil bo‘ladi va strelkalar musbat zaryaddan manfiy zaryad tomon yo‘naladi. "
        "Datchikni zaryadlar o‘rtasiga qo‘ying: har bir zaryad bu yerda to‘qqiz volt taqsim metr maydon hosil qiladi, ular bir tomonga yo‘nalgani uchun qo‘shiladi — taxminan o‘n sakkiz. Bu superpozitsiya prinsipi.",
        "«Kuchlanish» belgisini yoqing: rang potensialni ko‘rsatadi — musbat zaryad atrofida qizil, manfiy zaryad atrofida ko‘k. "
        "Potensial o‘lchagichni zaryadlar o‘rtasiga qo‘ying: potensial nolga teng, chunki ikki zaryadning bu nuqtadagi potensiallari teng va qarama-qarshi ishorali.",
        "Potensial o‘lchagichdagi qalam tugmasini bosing: shu nuqtadan o‘tuvchi ekvipotensial chiziq chiziladi. Bir necha nuqtada takrorlang: "
        "ekvipotensial chiziqlar maydon strelkalariga hamma joyda perpendikulyar, zaryadlar yaqinida esa zichroq joylashadi.",
        "Potensial o‘lchagichni maydon yo‘nalishi bo‘ylab yarim metrga siljiting va potensial qanchaga kamayganini yozib oling. Uni masofaga bo‘lsangiz, shu joydagi datchik ko‘rsatishiga yaqin son chiqadi: "
        "maydon kuchlanganligi potensialning masofa bo‘yicha kamayish tezligiga teng.",
    ],
    tasks=[
        r"Bitta \(q=+1\) nC zaryad maydonini 0,5; 1; 1,5; 2 va 3 m masofalarda «Datchik» bilan o‘lchang. \(E(1/r^2)\) grafigini chizing va uning qiyaligidan Kulon doimiysi \(k=1/(4\pi\varepsilon_0)\approx9\cdot10^9\) N·m²/Kl² ni toping.",
        r"\(+1\) nC va \(+4\) nC zaryadlar orasidagi masofa \(d\). Ularni tutashtiruvchi to‘g‘ri chiziqda maydon nolga teng bo‘lgan nuqtani hisoblang va datchik bilan toping (javob: kichik zaryaddan \(d/3\) masofada).",
        r"Dipol (\(\pm1\) nC, oraliq 2 m) uchun bir nechta ekvipotensial chiziq chizing va ularning maydon strelkalariga perpendikulyarligini ko‘rsating. Zaryadni ekvipotensial chiziq bo‘ylab ko‘chirishda nima uchun ish bajarilmaydi?",
        r"Nuqtaviy zaryad potensialini \(\varphi=kq/r\) bo‘yicha 1, 2 va 3 m da hisoblang va potensial o‘lchagich ko‘rsatishi bilan solishtiring. Bir xil potensiallar farqi bilan chizilgan ekvipotensial chiziqlar zaryadga yaqinlashgan sari nima uchun zichlashadi?",
        r"«Kulon qonuni» simulyatsiyasida zaryadlarni o‘zgarmas qoldirib, masofani ikki va uch marta oshiring; \(F\propto1/r^2\) ekanini tekshiring. Zaryadlardan biri ikki marta oshirilsa yoki ishorasi almashtirilsa, kuch qanday o‘zgaradi?",
        r"«Kondensator laboratoriyasi» da plastinalar yuzi \(S\) va oralig‘i \(d\) ni o‘zgartirib sig‘imni o‘lchang va \(C=\varepsilon_0S/d\) bilan solishtiring. Zaryadlangan kondensator manbadan uzilgach \(d\) ikki marta oshirilsa, kuchlanish va energiya \(W=q^2/(2C)\) qanday o‘zgaradi?",
    ],
    links=[
        V("elpole_coulomb", "Kulon qonuni", "Ikki nuqtaviy zaryadning o‘zaro ta’sir kuchi."),
        V("elpole_pole", "Zaryadlar va maydonlar", "Zaryadlar sistemasining kuch chiziqlari."),
        V("elpole_vodicizolant", "O‘tkazgich va dielektrik", "Elektr maydonda o‘tkazgich va izolyatorning o‘zini tutishi."),
        V("elpole_kondenzatory", "Kondensatorlar", "Kondensator zaryadi, kuchlanishi va sig‘imi."),
        V("elpole_vandegraaff", "Van de Graaf generatori", "Elektrostatik generatorda zaryadning to‘planishi."),
    ],
)

SIMX[13] = dict(
    title="Virtual laboratoriya: o‘zgarmas tok zanjirlari",
    text="Galvanik element, rezistor, lampochka, kalit va o‘lchov asboblaridan zanjir yig‘ib, Om qonunini, ketma-ket va parallel ulash qonuniyatlarini, Kirxgof qoidalarini va to‘la zanjir uchun Om qonunini tajribada tekshiring; "
         "qo‘shimcha simulyatsiyalarda o‘tkazgich qarshiligining uzunlik, kesim yuzi va solishtirma qarshilikka bog‘liqligini o‘rganing.",
    sims=[
        P("circuit-construction-kit-dc", "O‘zgarmas tok zanjirlari", "Circuit Construction Kit: DC", q="initialScreen=2", desc=
          "Ikki ekran: «Kirish» va «Laboratoriya». Simlar, galvanik elementlar, rezistorlar, lampochkalar va kalitlardan istalgan zanjirni yig‘ing, voltmetr va ampermetr bilan o‘lchang, "
          "elektronlar harakatini kuzating. «Laboratoriya» ekranida manbaning ichki qarshiligini ham o‘zgartirish mumkin."),
        P("resistance-in-a-wire", "O‘tkazgich qarshiligi", "Resistance in a Wire", desc=
          "Simning solishtirma qarshiligi, uzunligi va kesim yuzini o‘zgartirib, qarshilikning bu kattaliklarga bog‘liqligini kuzating."),
        P("ohms-law", "Om qonuni", "Ohm's Law", desc=
          "Kuchlanish va qarshilikni o‘zgartirib, tok kuchining qanday o‘zgarishini tenglamadagi harflar o‘lchami orqali ko‘rgazmali kuzating."),
    ],
    steps=[
        "«Laboratoriya» ekranida chapdagi ro‘yxatdan galvanik element, rezistor va uchta simni ishchi maydonga sudrab chiqaring. Ularning uchlarini bir-biriga tekkizib, yopiq zanjir yig‘ing — elektronlar harakatlana boshlaydi. "
        "O‘ng panelda «Qiymatlar» belgisini yoqing: galvanik element kuchlanishi to‘qqiz volt, rezistor qarshiligi o‘n om.",
        "O‘ngdagi asboblar qutisidan «Voltmetr» ni sudrab chiqarib, uning qizil va qora uchlarini rezistorning ikki uchiga tekkizing: voltmetr to‘qqiz voltni ko‘rsatadi. "
        "«Ampermetr» ni simlardan biri ustiga qo‘ying: tok kuchi nol butun to‘qqiz amper. Bu zanjir qismi uchun Om qonuni: tok kuchi kuchlanishning qarshilikka nisbatiga teng.",
        "Rezistorni bosing va pastda paydo bo‘lgan slayder bilan qarshilikni yigirma omga oshiring: tok kuchi ikki marta kamayadi. "
        "Endi ikkinchi rezistorni birinchisiga ketma-ket ulang: tok ikkala rezistordan bir xil o‘tadi, kuchlanish esa qarshiliklarga proporsional taqsimlanadi va ularning yig‘indisi manba kuchlanishiga teng.",
        "Rezistorlarni parallel ulang: ularning uchlarini ikkita umumiy tugunga biriktiring. Ampermetr bilan tugunga kiruvchi va undan chiquvchi toklarni o‘lchang: kiruvchi tok chiquvchi toklar yig‘indisiga teng — "
        "bu Kirxgofning birinchi qoidasi. Parallel ulanganda umumiy qarshilik eng kichik qarshilikdan ham kichik bo‘ladi.",
        "Istalgan yopiq kontur bo‘ylab voltmetr bilan har bir elementdagi kuchlanishni o‘lchang va ishorasini hisobga olib qo‘shing: rezistorlardagi kuchlanishlar yig‘indisi galvanik element kuchlanishiga teng — "
        "bu Kirxgofning ikkinchi qoidasi.",
        "O‘ng paneldagi «Boshqa sozlamalar» bo‘limida «Manbaning ichki qarshiligi» slayderini oshiring. Endi tashqi qarshilik kamaysa, galvanik element qisqichlaridagi kuchlanish ham kamayadi: "
        "kuchlanishning bir qismi manbaning o‘zida tushadi. Bu to‘la zanjir uchun Om qonuni: tok kuchi EYuKning tashqi va ichki qarshiliklar yig‘indisiga nisbatiga teng.",
    ],
    tasks=[
        r"Bitta rezistorli zanjirda qarshilikni 5, 10, 20 va 40 Ω ga o‘zgartirib, tok kuchini o‘lchang. \(I(1/R)\) grafigini chizing va uning qiyaligidan manba kuchlanishini toping.",
        r"\(R_1=10\) Ω va \(R_2=20\) Ω rezistorlarni avval ketma-ket, so‘ng parallel ulang. Ikkala holatda umumiy tokni o‘lchab, \(R_{\text{ket}}=R_1+R_2\) va \(R_{\text{par}}=R_1R_2/(R_1+R_2)\) formulalarini tekshiring.",
        r"Ikki galvanik element va uchta rezistordan ikki konturli zanjir yig‘ing. Kirxgof qoidalari bo‘yicha tenglamalar tuzib, tarmoqlardagi toklarni hisoblang va ampermetr ko‘rsatishlari bilan solishtiring.",
        r"Manbaning ichki qarshiligini bir necha omga oshirib, tashqi qarshilikning to‘rt-besh qiymatida qisqichlardagi kuchlanish \(U\) va tok \(I\) ni o‘lchang. \(U(I)\) grafigidan EYuK va ichki qarshilik \(r\) ni toping: \(U=\varepsilon-Ir\).",
        r"Xuddi shu o‘lchashlardan tashqi zanjirda ajralayotgan quvvat \(P=I^2R\) ni hisoblang va u \(R=r\) bo‘lganda eng katta bo‘lishini ko‘rsating. Bu holatda manbaning foydali ish koeffitsienti nimaga teng? (javob: 50 %)",
        r"«O‘tkazgich qarshiligi» simulyatsiyasida \(\rho\), \(l\) va \(S\) ni navbat bilan o‘zgartirib, \(R=\rho l/S\) bog‘lanishni tekshiring. Uzunligi 10 m, kesimi 1 mm² bo‘lgan mis sim (\(\rho=1{,}7\cdot10^{-8}\) Ω·m) qarshiligini hisoblang (javob: 0,17 Ω).",
    ],
    links=[
        V("ele_ohm", "Om qonuni", "Tok kuchining kuchlanish va qarshilikka bog‘liqligi."),
        V("ele_odpory", "Rezistorlarni ulash", "Ketma-ket va parallel ulangan rezistorlar."),
        V("ele_kirchhoff", "Kirxgof qoidalari", "Tarmoqlangan zanjirdagi toklar va kuchlanishlar."),
        V("ele_vnitrni_odpor", "Manbaning ichki qarshiligi", "Yuklama o‘zgarganda qisqichlardagi kuchlanishning o‘zgarishi."),
        V("ele_odpor_teplota", "Qarshilikning temperaturaga bog‘liqligi", "Metallar qarshiligining temperatura koeffitsiyenti."),
    ],
)

SIMX[14] = dict(
    title="Virtual laboratoriya: gaz razryadi va atomlarning uyg‘onishi",
    text="Qizdirilgan katoddan chiqqan elektronlar elektr maydonda tezlashib, gaz atomlari bilan to‘qnashadi. Atomlarning uyg‘onishi va nurlanishini, gaz razryadi lampalarining chiziqli spektri "
         "hamda turli gazlarning rangi qanday paydo bo‘lishini kuzating.",
    sims=[
        J("discharge-lamps", "discharge-lamps", "Gaz razryadi lampalari", "Neon Lights &amp; Other Discharge Lamps",
          "Ikki varaq: «One Atom» (bitta atom) va «Multiple Atoms» (ko‘p atomli trubka). Qizdirilgan katoddan chiqqan elektronlar batareya kuchlanishi ta’sirida tezlashadi va vodorod, "
          "simob, natriy yoki neon atomlarini uyg‘otadi; energiya sathlari diagrammasi va spektrometr chiqarilgan fotonlarni ko‘rsatadi."),
    ],
    steps=[
        "Java simulyatsiyasi birinchi marta yarim daqiqagacha yuklanishi mumkin. «One Atom» varag‘ida trubka ichida bitta vodorod atomi bor. "
        "Chapdagi qizdirilgan elektroddan elektronlar ajralib chiqadi — bu termoelektron emissiya. Yuqoridagi batareya kuchlanishi ularni o‘ngdagi elektrod tomon tezlatadi.",
        "«Electron Production» panelida «Single» ni tanlang va «Fire electron» tugmasini bosing. Elektron atom bilan to‘qnashganda o‘ngdagi energiya sathlari diagrammasida "
        "«Energy at collision» strelkasi uning energiyasini ko‘rsatadi. Bu energiya birinchi va ikkinchi sathlar farqidan katta bo‘lsa, atom uyg‘onadi va asosiy holatga qaytishda foton chiqaradi.",
        "Batareya ustidagi slayder bilan kuchlanishni kamaytiring, toki to‘qnashuv energiyasi ikkinchi sathga yetmay qolsin. Endi to‘qnashuvlar elastik: atom uyg‘onmaydi va foton chiqmaydi. "
        "Gaz faqat elektronlar atomni uyg‘otish yoki ionlash uchun yetarli energiya olganda yorug‘lanadi.",
        "Kuchlanishni eng katta qiymatga oshiring, «Continuous» ni tanlang va «Options» bo‘limida «Spectrometer» belgisini yoqing. "
        "Spektrometr chiqarilgan fotonlarni to‘lqin uzunligi bo‘yicha sanaydi: tutash emas, bir necha aniq chiziqdan iborat chiziqli spektr hosil bo‘ladi.",
        "«Atom Type» ro‘yxatidan «Neon», so‘ng «Mercury» ni tanlang va har safar spektrometrdagi «Reset» tugmasi bilan yangi spektr yig‘ing. "
        "Har bir gazning spektral chiziqlari o‘ziga xos: neon lampalarining qizg‘ish rangi va simob lampalarining ultrabinafsha nurlanishi shu bilan tushuntiriladi.",
        "«Multiple Atoms» varag‘iga o‘ting: trubkada ko‘plab atomlar bor — bu gaz razryadi lampasining modeli. "
        "Elektronlar oqimi va kuchlanishni oshirsangiz, bir vaqtda uyg‘ongan atomlar va chiqariladigan fotonlar ko‘payadi, ya’ni lampa yorqinroq nurlanadi.",
    ],
    tasks=[
        r"Termoelektron emissiya to‘yinish tokining zichligi Richardson–Deshman formulasi \(j=AT^2e^{-A_{\text{ch}}/(kT)}\) bilan ifodalanadi. Volfram uchun \(A_{\text{ch}}=4{,}5\) eV bo‘lsa, katod temperaturasi 2000 K dan 2500 K gacha ko‘tarilganda \(j\) necha marta ortadi? (javob: ≈ 290 marta)",
        r"Vakuum diodda anod toki kichik kuchlanishlarda Boguslavskiy–Lengmyur qonuniga bo‘ysunadi: \(I=BU^{3/2}\). Anod kuchlanishi 4 marta oshirilsa, tok necha marta ortadi? To‘yinish toki nimaga bog‘liq va nima uchun anod kuchlanishiga bog‘liq emas?",
        r"Vodorod atomining birinchi uyg‘onish energiyasi \(E_2-E_1=10{,}2\) eV. Simulyatsiyada atom elektrodlar orasida turgani uchun elektron to‘qnashuvgacha batareya kuchlanishining faqat bir qismidan o‘tadi. Atomni uyg‘otadigan eng kichik batareya kuchlanishini tajribada toping va natijani tushuntiring.",
        r"Vodorod uchun spektrometrda ko‘rinadigan chiziqlarning to‘lqin uzunliklarini yozib oling va Balmer formulasi \(1/\lambda=R\left(1/2^2-1/n^2\right)\), \(R=1{,}097\cdot10^7\) m⁻¹ bilan solishtiring: 656, 486 va 434 nm chiziqlar qaysi \(n\) ga mos keladi?",
        r"Simulyatsiyada elektronlar qizdirilgan katod hisobiga chiqadi, ya’ni razryad tashqi omilga bog‘liq. Mustaqil razryad paydo bo‘lishi uchun qanday jarayonlar (zarbali ionlash, ionlarning katoddan ikkilamchi elektron urib chiqarishi) zarur? Gaz razryadi volt-amper xarakteristikasining sohalarini tushuntiring.",
        r"Gaz razryadi plazmasida elektronlar konsentratsiyasi \(n=10^{16}\) m⁻³. Plazma chastotasi \(\omega_p=\sqrt{ne^2/(\varepsilon_0m_e)}\) ni hisoblang (javob: \(\approx5{,}6\cdot10^9\) rad/s). Chastotasi \(\omega_p\) dan kichik radioto‘lqinlar plazmadan (masalan, ionosferadan) nima uchun qaytadi?",
    ],
    links=[
        V("elplyn_va_charakteristika", "Gaz razryadining volt-amper xarakteristikasi", "Nomustaqil va mustaqil razryad sohalari."),
        V("elplyn_vyboj_nesam", "Gaz razryadi", "Ionlovchi omil ta’sirida gazda tok o‘tishi."),
        V("elplyn_ionizace", "Ionlash: elektroskopning razryadlanishi", "Ionlangan havoda zaryadning oqib ketishi."),
        V("elplyn_trubice", "Kruks trubkasidagi razryad sohalari", "Siyraklashgan gazdagi razryadning yorug‘ va qorong‘i sohalari."),
        V("elplyn_osciloskop", "Ossillograf", "Elektron nur trubkasida elektron dastasining og‘dirilishi."),
        V("elplyn_zarivka", "Lyuminessent lampa", "Simob bug‘idagi razryad va luminoforning nurlanishi."),
    ],
)

SIMX[15] = dict(
    title="Virtual laboratoriya: doimiy magnit va tokning magnit maydoni",
    text="Doimiy magnit va tokli g‘altak maydonini kompas va maydon o‘lchagich bilan o‘rganing: magnit induksiyasining masofaga, tok kuchiga va o‘ramlar soniga bog‘liqligini o‘lchang, "
         "o‘ng qo‘l qoidasini tekshiring. Tadqiqot topshiriqlarida Amper va Lorens kuchlarini hisoblang.",
    sims=[
        P("magnets-and-electromagnets", "Magnitlar va elektromagnitlar", "Magnets and Electromagnets", lang="en", desc=
          "Ikki ekran: «Bar Magnet» (polosali magnit) va «Electromagnet» (tokli g‘altak). Kompas ignalari maydon yo‘nalishini ko‘rsatadi, maydon o‘lchagich esa induksiya vektorining kattaligi, "
          "tashkil etuvchilari va burchagini o‘lchaydi; g‘altakni o‘zgarmas yoki o‘zgaruvchan tok manbaiga ulash mumkin."),
    ],
    steps=[
        "«Bar Magnet» ekranida polosali magnit atrofidagi ko‘plab kichik kompas ignalari maydon yo‘nalishini ko‘rsatadi: kuch chiziqlari magnitning shimoliy qutbidan chiqib, janubiy qutbiga kiradi. "
        "Ignalarning yorqinligi maydon kuchini bildiradi.",
        "«Field Meter» asbobini sudrab chiqaring va magnitdan asta-sekin uzoqlashtiring: magnit induksiyasi masofa ortishi bilan keskin kamayadi. "
        "Asbob induksiya vektorining kattaligi bilan birga uning tashkil etuvchilari va yo‘nalish burchagini ham ko‘rsatadi.",
        "«Flip Polarity» tugmasini bosing: qutblar almashadi va kompas ignalari teskari tomonga buriladi. «See Inside» belgisini yoqing: magnit ichida kuch chiziqlari janubiy qutbdan shimoliy qutbga yo‘nalgan, "
        "ya’ni magnit kuch chiziqlari yopiq — magnit zaryadlari mavjud emas.",
        "«Electromagnet» ekraniga o‘ting: g‘altak o‘zgarmas tok manbaiga ulangan. «Electrons» belgisini yoqib, o‘ramlardagi elektronlar harakatini kuzating. "
        "G‘altak maydoni polosali magnit maydoniga juda o‘xshaydi: tokli g‘altakning ham shimoliy va janubiy qutblari bor.",
        "Maydon o‘lchagichni g‘altak markaziga qo‘ying. Manba kuchlanishini, demak tok kuchini ikki marta oshiring — induksiya ham ikki marta ortadi. "
        "«Loops» sonini birdan ikkiga oshiring — induksiya yana ikki marta ortadi. G‘altak maydoni tok kuchi va o‘ramlar soniga proporsional.",
        "Kuchlanish ishorasini o‘zgartiring: tok yo‘nalishi va g‘altak qutblari almashadi. O‘ng qo‘l qoidasini tekshiring: to‘rt barmoq o‘ramlardagi tok yo‘nalishini ko‘rsatsa, bosh barmoq g‘altak ichidagi maydon yo‘nalishini ko‘rsatadi; "
        "tok yo‘nalishi elektronlar harakatiga qarama-qarshi ekanini unutmang. So‘ng «Current Source» bo‘limida o‘zgaruvchan tokni tanlang: maydon yo‘nalishi davriy ravishda almashadi.",
    ],
    tasks=[
        r"«Field Meter» bilan polosali magnit o‘qi bo‘ylab 5–6 nuqtada \(B(x)\) ni o‘lchang. Uzoq masofalarda \(B\propto1/x^3\) (magnit dipol maydoni) ekanini logarifmik grafikda tekshiring.",
        r"G‘altak markazidagi induksiyani manba kuchlanishi va o‘ramlar soniga bog‘liq holda o‘lchab, \(B\propto NI\) ekanini ko‘rsating. Uzun solenoid uchun \(B=\mu_0nI\) bo‘yicha \(n=1000\) m⁻¹, \(I=2\) A da induksiyani hisoblang (javob: ≈ 2,5 mT).",
        r"«Earth» belgisini yoqing: magnit Yer shari tasviri bilan almashadi. Yerning geografik shimoliy qutbi yaqinida magnitning qaysi qutbi joylashgan? Kompas ignasining shimoliy uchi nima uchun shimolni ko‘rsatadi?",
        r"Bio–Savar–Laplas qonunidan kelib chiqadigan formulalar bo‘yicha \(I=10\) A da to‘g‘ri tok maydonini \(r=5\) sm masofada \(\left(B=\mu_0I/(2\pi r)\right)\) va radiusi \(R=5\) sm bo‘lgan aylanma tok markazida \(\left(B=\mu_0I/(2R)\right)\) hisoblang (javob: 40 µT va 126 µT).",
        r"Uzunligi 20 sm, tok kuchi 5 A bo‘lgan o‘tkazgich \(B=0{,}1\) T bir jinsli maydonda kuch chiziqlariga perpendikulyar joylashgan. Amper kuchini hisoblang va yo‘nalishini chap qo‘l qoidasi bilan aniqlang (javob: 0,1 N).",
        r"\(U=100\) V potensiallar farqida tezlatilgan elektron \(B=1\) mT bir jinsli maydonga perpendikulyar uchib kiradi. Aylana radiusi \(R=mv/(eB)\) va aylanish davri \(T=2\pi m/(eB)\) ni hisoblang (javob: \(R\approx3{,}4\) sm, \(T\approx36\) ns). Vaščák «Gelmgols halqalari» animatsiyasida shu harakatni kuzating.",
    ],
    links=[
        V("mag_wehnelt", "Gelmgols halqalari: Lorens kuchi", "Magnit maydonda elektron dastasining aylana bo‘ylab harakati."),
        V("mag_vodic", "Tokli o‘tkazgichning magnit maydoni", "To‘g‘ri tok atrofidagi kuch chiziqlari va ularning yo‘nalishi."),
        V("mag_civka", "Tokli g‘altak", "G‘altak (induktivlik g‘altagi) va uning magnit maydoni."),
        V("ele_amper", "Amper qonuni", "Tokli o‘tkazgichlarning magnit maydon orqali o‘zaro ta’siri."),
        V("mag_fleming", "Fleming qoidalari", "Kuch, tok va maydon yo‘nalishlarini qo‘l qoidalari bilan aniqlash."),
        V("elplyn_magnet_elektron", "Katod nurlari magnit maydonda", "Elektronlar dastasiga Lorens kuchining ta’siri."),
    ],
)

SIMX[16] = dict(
    title="Virtual laboratoriya: elektromagnit induksiya",
    text="Magnitni g‘altakka kiritib-chiqarib, induksion EYuK paydo bo‘lish shartlarini, uning magnit oqimi o‘zgarish tezligiga va o‘ramlar soniga bog‘liqligini hamda Lens qoidasini tekshiring; "
         "ikkinchi simulyatsiyada transformator va generator ishlashini miqdoriy o‘rganing.",
    sims=[
        P("faradays-law", "Faradey qonuni", "Faraday's Law", desc=
          "Polosali magnitni bir yoki ikki g‘altak yonida va ichida harakatlantiring: lampochka yonishi va voltmetr ko‘rsatishi orqali induksion EYuK ning kattaligi va ishorasini kuzating; "
          "magnit kuch chiziqlarini ko‘rsatish mumkin."),
        P("faradays-electromagnetic-lab", "Faradeyning elektromagnit laboratoriyasi", "Faraday's Electromagnetic Lab", lang="en", desc=
          "Besh ekran: polosali magnit, qabul qiluvchi g‘altak, elektromagnit, transformator va generator. Induksion tokning magnit kuchi, harakat tezligi, o‘ramlar soni va yuziga bog‘liqligini o‘rganing."),
    ],
    steps=[
        "Sichqoncha bilan polosali magnitni g‘altak ichiga tez kiriting: lampochka yonadi va voltmetr strelkasi og‘adi. Magnitni g‘altak ichida to‘xtating — tok yo‘qoladi. "
        "Induksion tok faqat g‘altak orqali o‘tuvchi magnit oqimi o‘zgarganda paydo bo‘ladi.",
        "Endi magnitni g‘altakdan tortib chiqaring: voltmetr strelkasi qarama-qarshi tomonga og‘adi. Magnit oqimi ortganda va kamayganda induksion EYuK ishoralari har xil.",
        "Magnitni avval sekin, so‘ng tez harakatlantiring: tez harakatda strelka kattaroq og‘adi va lampochka yorqinroq yonadi. "
        "Induksion EYuK magnit oqimining o‘zgarish tezligiga proporsional — bu Faradey qonuni.",
        "Pastdagi «Kuch chiziqlari» belgisini yoqing va magnitni g‘altakka yaqinlashtiring: o‘ramlar ichidan o‘tadigan kuch chiziqlari, ya’ni magnit oqimi ortadi. "
        "Magnitni g‘altakdan uzoqroqda harakatlantirsangiz, oqim kam o‘zgaradi va EYuK kichik bo‘ladi.",
        "Pastdagi ikki g‘altak tasvirlangan tugma bilan ikki g‘altakli rejimni tanlang: yuqoridagi g‘altakda ikkita, pastdagisida to‘rtta o‘ram bor. Magnitni har bir g‘altakdan bir xil tezlikda o‘tkazib, voltmetr ko‘rsatishini solishtiring: "
        "o‘ramlari ko‘p g‘altakda EYuK katta — induksion EYuK o‘ramlar soniga proporsional.",
        "O‘ng pastdagi magnitni aylantirish tugmasi bilan qutblarni almashtiring va tajribani takrorlang: EYuK ishorasi teskari bo‘ladi. Lens qoidasi: induksion tok shunday yo‘nalganki, "
        "uning magnit maydoni o‘zini hosil qilgan magnit oqimining o‘zgarishiga qarshilik qiladi — yaqinlashayotgan magnitni itaradi, uzoqlashayotganini tortadi.",
    ],
    tasks=[
        r"Magnitni g‘altakka turli tezlikda kiritib, voltmetrning eng katta og‘ishini yozib oling. Natijani Faradey qonuni \(\varepsilon_i=-N\,\Delta\Phi/\Delta t\) bilan tushuntiring: tezlik ikki marta ortsa, EYuK qanday o‘zgaradi?",
        r"Radiusi 2 sm, o‘ramlari soni \(N=200\) bo‘lgan g‘altak ichidagi magnit induksiyasi 0,1 s ichida 0 dan 0,5 T gacha bir tekis ortdi. Induksion EYuK ni hisoblang (javob: ≈ 1,26 V).",
        r"Lens qoidasini energiyaning saqlanish qonuni bilan bog‘lab tushuntiring: agar induksion tok yaqinlashayotgan magnitni tortsa, nima bo‘lardi? Vaščák «Valtenxofen mayatnigi» animatsiyasida uyurmaviy toklar tebranishni qanday so‘ndirishini kuzating.",
        r"Induktivligi \(L=0{,}2\) H bo‘lgan g‘altakdagi tok 0,05 s ichida 4 A dan nolgacha bir tekis kamaydi. O‘zinduksiya EYuK ni va g‘altakda to‘plangan magnit maydon energiyasi \(W=LI^2/2\) ni hisoblang (javob: 16 V; 1,6 J).",
        r"Uzunligi \(l=0{,}5\) m, o‘ramlari soni \(N=1000\), kesim yuzi \(S=10\) sm² bo‘lgan solenoid induktivligini \(L=\mu_0N^2S/l\) bo‘yicha hisoblang (javob: ≈ 2,5 mH).",
        r"«Faradeyning elektromagnit laboratoriyasi» ning «Transformer» ekranida birlamchi g‘altak toki va ikkilamchi g‘altak o‘ramlari sonini o‘zgartirib, lampochka yorqinligini kuzating. O‘zaro induksiya hodisasini tushuntiring: transformator nima uchun faqat o‘zgaruvchan tokda ishlaydi?",
    ],
    links=[
        V("mag_indukce_accel", "Elektromagnit induksiya", "Magnit oqimi o‘zgarganda g‘altakda induksion tokning paydo bo‘lishi."),
        V("mag_lenz", "Lens qoidasi", "Induksion tok yo‘nalishi va magnitning halqa bilan o‘zaro ta’siri."),
        V("mag_indukce", "O‘zinduksiya", "Zanjir ulanganda va uzilganda induktiv g‘altakdagi tokning o‘zgarishi."),
        V("ac_waltenhofen", "Valtenxofen mayatnigi", "Uyurmaviy toklarning tebranishlarni so‘ndirishi."),
        V("mag_faraday_disk", "Faradey diski", "Magnit maydonda aylanayotgan diskda EYuK hosil bo‘lishi."),
    ],
)

SIMX[17] = dict(
    title="Virtual laboratoriya: tebranish konturi va elektromagnit to‘lqinlar",
    text="Zaryadlangan kondensatorni induktiv g‘altakka ulab, erkin elektromagnit tebranishlarni hosil qiling: tok va kuchlanish grafiklarini kuzating, davrni o‘lchab Tomson formulasini tekshiring, "
         "qarshilik qo‘shib so‘nuvchi tebranishlarni o‘rganing. Ikkinchi simulyatsiyada tebranayotgan zaryad elektromagnit to‘lqin nurlatishini kuzating.",
    sims=[
        P("circuit-construction-kit-ac", "Tebranish konturi (LC zanjir)", "Circuit Construction Kit: AC", q="initialScreen=2", desc=
          "Uch ekran: o‘zgaruvchan kuchlanish, «RLC zanjir» va laboratoriya. Kondensator, induktiv g‘altak, rezistor, galvanik element, o‘zgaruvchan tok manbai va kalitlardan zanjir yig‘ib, "
          "kuchlanish va tok kuchining vaqtga bog‘liq grafiklarini kuzating."),
        J("radio-waves", "radio-waves", "Radioto‘lqinlar", "Radio Waves &amp; Electromagnetic Fields",
          "Uzatuvchi antennadagi elektronni tebratib, atrofda elektromagnit maydon va to‘lqin hosil bo‘lishini hamda qabul qiluvchi antennadagi elektronning majburiy tebranishini kuzating."),
    ],
    steps=[
        "«RLC zanjir» ekranida chapdagi ro‘yxatdan «Galvanik element», «Capacitor» va bitta «Sim» ni ishchi maydonga sudrab chiqaring. Galvanik elementning bir uchini kondensatorga tekkizing, "
        "ikkinchi uchini sim orqali kondensatorning boshqa uchiga ulang: kondensator bir zumda to‘qqiz voltgacha zaryadlanadi. O‘ng panelda «Qiymatlar» ni yoqing — sig‘im nol butun o‘n farada.",
        "Galvanik element sim bilan tutashgan nuqtani bosing: yonida qaychi tasvirli sariq tugma paydo bo‘ladi. Uni bosib ulanishni uzing, so‘ng galvanik element kondensator bilan tutashgan nuqtani ham shu usulda uzing "
        "va galvanik elementni chetga olib qo‘ying. Kondensator zaryadini saqlab qoladi.",
        "«Induktor» ni sudrab chiqaring: uning bir uchini kondensatorning bo‘sh uchiga, ikkinchi uchini simning bo‘sh uchiga ulang — induktivlik besh genri. "
        "Zanjir yopilishi bilan elektronlar goh u tomonga, goh bu tomonga harakatlanadi: kondensator g‘altak orqali zaryadsizlanadi, so‘ng teskari ishora bilan qayta zaryadlanadi.",
        "O‘ngdagi asboblar qutisidan «Tok kuchi jadvali» ni sudrab chiqarib, datchigini simga qo‘ying: tok kuchi sinusoida bo‘ylab o‘zgaradi, amplitudasi taxminan bir butun uch amper. "
        "«Kuchlanish jadvali» ning uchlarini kondensator qisqichlariga tekkizing: kuchlanish ham sinusoidal, lekin tokka nisbatan chorak davrga siljigan — kuchlanish eng katta bo‘lganda tok nolga teng.",
        "«Sekundomer» ni yoqib, bir necha to‘liq tebranish vaqtini o‘lchang: davr taxminan to‘rt butun qirq to‘rt sekund. Bu Tomson formulasiga mos: davr ikki pi ko‘paytirilgan induktivlik va sig‘im ko‘paytmasining kvadrat ildiziga teng. "
        "Induktorni bosib, induktivlikni ikki yarim genriga kamaytiring: davr taxminan uch butun o‘n to‘rt sekundgacha qisqaradi.",
        "Simni uzib, zanjirga ketma-ket rezistor qo‘shing: tebranishlar so‘na boshlaydi, chunki elektromagnit energiya rezistorda issiqlikka aylanadi. "
        "Qarshilik qancha katta bo‘lsa, amplituda shuncha tez kamayadi; juda katta qarshilikda esa tebranish umuman yuzaga kelmaydi.",
    ],
    tasks=[
        r"\(C=0{,}1\) F va \(L=5\) H bo‘lganda davrni o‘lchang va Tomson formulasi \(T=2\pi\sqrt{LC}\) bilan solishtiring (javob: 4,44 s). \(L\) ni 1; 2,5; 5 va 10 H qilib, \(T^2(L)\) grafigi to‘g‘ri chiziq ekanini tekshiring.",
        r"Kondensator 9 V gacha zaryadlangan. Tok amplitudasini energiyaning saqlanishidan \(CU_0^2/2=LI_0^2/2\) hisoblang va grafikdagi qiymat bilan solishtiring (javob: \(I_0=U_0\sqrt{C/L}\approx1{,}27\) A).",
        r"Tebranish davomida kondensatordagi elektr maydon energiyasi va g‘altakdagi magnit maydon energiyasi qanday almashinadi? Ular qaysi paytlarda teng bo‘ladi? Prujinali mayatnik bilan o‘xshashlik jadvalini tuzing: \(q\leftrightarrow x\), \(L\leftrightarrow m\), \(1/C\leftrightarrow k\).",
        r"Ketma-ket rezistor qo‘shib, so‘nuvchi tebranishlarni kuzating. Ketma-ket ikki amplituda nisbatidan logarifmik dekrement \(\delta=\ln(A_n/A_{n+1})\) ni toping va uni \(\delta=RT/(2L)\) bilan solishtiring.",
        r"Kritik qarshilik \(R_{\text{kr}}=2\sqrt{L/C}\) ni hisoblang (javob: ≈ 14 Ω). \(R>R_{\text{kr}}\) bo‘lganda kondensator qanday zaryadsizlanadi? Simulyatsiyada tekshiring.",
        r"«Radioto‘lqinlar» simulyatsiyasida uzatuvchi antennadagi elektronni tebratib, qabul qiluvchi antennadagi elektron qanday kechikish bilan tebranishini kuzating. Elektromagnit to‘lqin tezligi \(c=1/\sqrt{\varepsilon_0\mu_0}\) ni hisoblang va \(\nu=100\) MHz uchun to‘lqin uzunligini toping (javob: 3 m).",
    ],
    links=[
        V("ele_elmg", "Elektromagnit tebranish konturi", "Kondensator va g‘altak orasida energiyaning almashinuvi."),
        V("opt_vlna", "Elektromagnit to‘lqin", "Elektr va magnit maydon kuchlanganlik vektorlarining tarqalishi."),
    ],
)

SIMX[18] = dict(
    title="Virtual laboratoriya: o‘zgaruvchan tok zanjirlari va rezonans",
    text="O‘zgaruvchan tok manbaiga rezistor, kondensator va induktiv g‘altakni navbat bilan ulab, tok va kuchlanish orasidagi faza siljishini, sig‘im va induktiv qarshiliklarning chastotaga bog‘liqligini o‘rganing; "
         "ketma-ket RLC zanjirda kuchlanishlar rezonansini toping. Ikkinchi simulyatsiyada o‘zgaruvchan tok generatorining ishlashini kuzating.",
    sims=[
        P("circuit-construction-kit-ac", "O‘zgaruvchan tok zanjirlari", "Circuit Construction Kit: AC", q="initialScreen=2", desc=
          "«RLC zanjir» ekranida o‘zgaruvchan tok manbai (amplitudasi 0–120 V, chastotasi 0,1–2 Hz), rezistor, kondensator va induktiv g‘altakdan zanjir yig‘ib, "
          "kuchlanish va tok kuchining vaqtga bog‘liq grafiklarini bir vaqtda kuzating."),
        P("generator", "Generator", "Generator", lang="en", desc=
          "Suv oqimi aylantirayotgan magnit g‘altakda o‘zgaruvchan EYuK hosil qiladi; aylanish tezligi, magnit kuchi va o‘ramlar sonining ta’sirini lampochka va voltmetr orqali kuzating."),
    ],
    steps=[
        "«RLC zanjir» ekranida chapdagi ro‘yxatdan ichida sinusoida tasvirlangan o‘zgaruvchan tok manbaini, «Rezistor» ni va simlarni sudrab chiqarib, yopiq zanjir yig‘ing. O‘ng panelda «Qiymatlar» ni yoqing. "
        "Manbani bossangiz, pastda «Kuchlanish» va «Chastota» slayderlari chiqadi: amplituda to‘qqiz volt, chastota nol butun besh gers.",
        "«Kuchlanish jadvali» ning uchlarini rezistorga tekkizing, «Tok kuchi jadvali» datchigini simga qo‘ying. Rezistorda tok va kuchlanish bir fazada o‘zgaradi: ikkalasi bir vaqtda eng katta qiymatga va nolga yetadi. "
        "Tok amplitudasi kuchlanish amplitudasining qarshilikka nisbatiga teng.",
        "Rezistor o‘rniga «Capacitor» ni ulang: endi tok kuchlanishdan chorak davr oldinda boradi. Manba chastotasini oshiring — tok amplitudasi ortadi, "
        "chunki kondensatorning sig‘im qarshiligi chastotaga teskari proporsional.",
        "Kondensator o‘rniga «Induktor» ni ulang: tok kuchlanishdan chorak davr orqada qoladi. Chastotani oshirsangiz, tok kamayadi — induktiv qarshilik chastotaga to‘g‘ri proporsional.",
        "Endi rezistor, kondensator va induktorni manbaga ketma-ket ulang. Chastotani nol butun bir gersdan boshlab asta-sekin oshirib, tok amplitudasini kuzating: taxminan nol butun yigirma ikki gersda tok eng katta bo‘ladi "
        "va kuchlanish bilan bir fazaga keladi. Bu kuchlanishlar rezonansi: induktiv va sig‘im qarshiliklari tenglashadi.",
        "Rezonansda kondensator va induktordagi kuchlanishlarni «Kuchlanish jadvali» bilan alohida o‘lchang: ular amplituda bo‘yicha teng va qarama-qarshi fazada, shuning uchun bir-birini yo‘qotadi. "
        "Rezistor qarshiligini ikki omga kamaytiring: tok ortadi, kondensator va induktordagi kuchlanishlar esa manba kuchlanishidan uch yarim marta katta bo‘ladi — rezonans o‘tkirlashadi.",
    ],
    tasks=[
        r"\(R=10\) Ω, \(L=5\) H, \(C=0{,}1\) F ketma-ket zanjir uchun \(f=0{,}5\) Hz da \(X_L\), \(X_C\), to‘la qarshilik \(Z=\sqrt{R^2+(X_L-X_C)^2}\) va tok amplitudasini hisoblang (javob: \(X_L\approx15{,}7\) Ω, \(X_C\approx3{,}2\) Ω, \(Z\approx16\) Ω, \(I_0\approx0{,}56\) A). Grafikdagi qiymat bilan solishtiring.",
        r"Rezonans chastotasini \(f_0=1/(2\pi\sqrt{LC})\) bo‘yicha hisoblang (javob: ≈ 0,225 Hz) va tajribada toping. Chastotaning 6–8 qiymati uchun \(I_0(f)\) rezonans egri chizig‘ini \(R=10\) Ω va \(R=2\) Ω da chizib, solishtiring.",
        r"Tok va kuchlanish grafiklaridagi vaqt siljishi \(\Delta t\) dan faza farqini \(\varphi=2\pi f\Delta t\) bo‘yicha toping va \(\tan\varphi=(X_L-X_C)/R\) bilan solishtiring.",
        r"Kuchlanish amplitudasi 9 V bo‘lsa, ta’sir etuvchi qiymat \(U=U_0/\sqrt2\) nimaga teng? 1-topshiriq sharoitida zanjirdagi o‘rtacha quvvat \(P=UI\cos\varphi\) ni hisoblang (javob: \(U\approx6{,}4\) V, \(P\approx1{,}6\) Vt).",
        r"Transformatorning birlamchi chulg‘amida 1100 o‘ram bo‘lib, unga 220 V berilgan; ikkilamchi chulg‘amda 55 o‘ram bor. Chiqish kuchlanishini toping (javob: 11 V). Elektr energiyasini uzoqqa uzatishda kuchlanish nima uchun oshiriladi? Liniyadagi isrof \(P_{\text{isrof}}=(P/U)^2R\) bilan asoslang.",
        r"«Generator» simulyatsiyasida aylanish tezligi, magnit kuchi va o‘ramlar sonini o‘zgartirib, voltmetr ko‘rsatishini kuzating. Aylanayotgan ramkadagi EYuK formulasi \(\varepsilon=NBS\omega\sin\omega t\) bu natijalarni qanday tushuntiradi?",
    ],
    links=[
        V("ac_rlc_ser", "Ketma-ket RLC zanjir", "Vektor diagramma, to‘la qarshilik va kuchlanishlar rezonansi."),
        V("ac_rlc_par", "Parallel RLC zanjir", "Toklar rezonansi va tarmoqlardagi toklar."),
        V("mag_alternator", "Generator va dinamo", "O‘zgaruvchan va o‘zgarmas tok generatorlarining tuzilishi."),
        V("mag_generator", "Uch fazali generator", "Uch fazali tok va fazalar siljishi."),
        V("ac_transformator", "Transformator", "O‘ramlar soni nisbati va kuchlanishning o‘zgarishi."),
    ],
)

# ============================ IV. OPTIKA ============================
SIMX[19] = dict(
    title="Virtual laboratoriya: yorug‘lik interferensiyasi",
    text="Ikki kogerent yorug‘lik manbaidan kelgan to‘lqinlarning qo‘shilishini kuzating: ekrandagi interferension manzaraning manbalar orasidagi masofa va to‘lqin uzunligiga bog‘liqligini o‘rganing, Yung tajribasini modellashtiring. "
         "Ikkinchi simulyatsiyada yakka zarralar ham interferension manzara hosil qilishini kuzating.",
    sims=[
        P("wave-interference", "To‘lqin interferensiyasi", "Wave Interference", q="initialScreen=2", desc=
          "To‘rt ekran: «To‘lqinlar», «Interferensiya», «Tirqishlar» va «Difraksiya». Suv, tovush va yorug‘lik to‘lqinlari uchun manbalar chastotasi, amplitudasi va oraliq masofasini o‘zgartiring; "
          "ekran va intensivlik grafigi, o‘lchov lentasi, sekundomer va to‘lqin datchigi mavjud."),
        P("quantum-wave-interference", "Kvant to‘lqin interferensiyasi", "Quantum Wave Interference", lang="en", desc=
          "Foton yoki elektronlarni birma-bir ikki tirqishdan o‘tkazib, detektor ekranida alohida nuqtalar asta-sekin interferension manzara hosil qilishini kuzating."),
    ],
    steps=[
        "«Interferensiya» ekranida o‘ng paneldagi lazer tasvirli tugmani bosing: manbalar yorug‘lik chiqaradigan lazerlarga aylanadi. "
        "Har bir lazerdagi yashil tugmani bosib, ikkala manbani yoqing, so‘ng «Ekran» va «Intensivlik» belgilarini yoqing.",
        "To‘lqinlar ekranga yetib borgach, unda navbatma-navbat yorug‘ va qorong‘i polosalar, intensivlik grafigida esa cho‘qqilar paydo bo‘ladi. "
        "Yorug‘ polosa yo‘llar farqi to‘lqin uzunliklarining butun soniga teng nuqtalarda, qorong‘i polosa esa yarim to‘lqin uzunliklarining toq soniga teng nuqtalarda hosil bo‘ladi.",
        "Bitta lazerni o‘chiring: polosalar yo‘qoladi va ekran deyarli bir tekis yoritiladi. Interferensiya uchun bir xil chastotali va fazalar farqi o‘zgarmas, ya’ni kogerent to‘lqinlar kerak.",
        "Lazerni qayta yoqing va «Oraliq masofa» ni bir ming besh yuz nanometrdan uch ming nanometrga oshiring: polosalar zichlashadi. "
        "Masofani kamaytirsangiz, polosalar kengayadi va soni kamayadi: polosalar orasidagi masofa manbalar oralig‘iga teskari proporsional.",
        "«Chastota» slayderini qizil rangdan binafsha rangga suring: to‘lqin uzunligi kamayadi va polosalar zichlashadi. Qizil yorug‘likda polosalar eng keng, binafsha yorug‘likda eng tor.",
        "«Tirqishlar» ekraniga o‘ting, lazer tugmasini tanlang, manbani yoqing va ro‘yxatdan ikki tirqishli to‘siqni tanlang: bitta yassi to‘lqin ikki tirqishdan o‘tib, ikkita kogerent manba hosil qiladi — bu Yung tajribasi. "
        "«Tirqishlar oralig‘i» ni o‘zgartirib, ekrandagi manzarani kuzating.",
    ],
    tasks=[
        r"«Interferensiya» ekranida o‘lchov lentasi bilan birinchi tartibli maksimumning ekrandagi o‘rni \(y\) va manbalardan ekrangacha masofa \(L\) ni o‘lchang. \(\sin\theta=y/\sqrt{L^2+y^2}\) ni hisoblab, \(d\sin\theta=\lambda\) shartini turli \(d\) uchun tekshiring.",
        r"Yung tajribasida \(d=0{,}5\) mm, ekrangacha masofa \(L=1\) m, \(\lambda=600\) nm bo‘lsa, polosa kengligi \(\Delta y=L\lambda/d\) ni hisoblang (javob: 1,2 mm). Qurilma suvga (\(n=1{,}33\)) botirilsa, polosa kengligi qanday o‘zgaradi? (javob: ≈ 0,9 mm)",
        r"Sindirish ko‘rsatkichi \(n=1{,}33\), qalinligi \(h=0{,}3\) µm bo‘lgan sovun pardasiga oq yorug‘lik tik tushmoqda. Qaytgan yorug‘likda qaysi ko‘rinadigan to‘lqin uzunligi kuchayadi? Shart: \(2hn=(m+\tfrac12)\lambda\) (javob: ≈ 532 nm — yashil).",
        r"Nyuton halqalari: egrilik radiusi \(R=1\) m bo‘lgan linza shisha plastinkada yotibdi, \(\lambda=589\) nm. Qaytgan yorug‘likdagi 5-qorong‘i halqa radiusini \(r_k=\sqrt{kR\lambda}\) bo‘yicha hisoblang (javob: ≈ 1,72 mm).",
        r"Bitta lazer yoqilganda va ikkalasi yoqilganda ekrandagi eng katta intensivlikni solishtiring. Nima uchun ikki kogerent manbada maksimumdagi intensivlik bitta manbanikidan 4 marta katta, o‘rtacha intensivlik esa faqat 2 marta katta? Energiyaning saqlanishi bilan izohlang.",
        r"«Kvant to‘lqin interferensiyasi» simulyatsiyasida zarralarni birma-bir yuboring: dastlab nuqtalar tartibsiz tushadi, ko‘p zarralardan so‘ng polosalar paydo bo‘ladi. Bu korpuskulyar-to‘lqin dualizmini qanday ko‘rsatadi? Tezligi \(10^6\) m/s bo‘lgan elektronning de Broyl to‘lqin uzunligini hisoblang (javob: ≈ 0,73 nm).",
    ],
    links=[
        V("opt_interference", "Yung tajribasi", "Ikki tirqishdan o‘tgan yorug‘likning interferensiyasi."),
        V("kv_skladani_kmitani_3", "Garmonik tebranishlarning qo‘shilishi", "Bir xil chastotali tebranishlar natijasining fazalar farqiga bog‘liqligi."),
    ],
)

SIMX[20] = dict(
    title="Virtual laboratoriya: yorug‘lik difraksiyasi",
    text="Lazer nurini doiraviy teshik, tor tirqish va ikki o‘lchamli panjaradan o‘tkazib, uzoqdagi ekranda Fraungofer difraksion manzarasini kuzating: "
         "manzaraning teshik o‘lchami va to‘lqin uzunligiga bog‘liqligini hamda panjara formulasini tekshiring.",
    sims=[
        P("wave-interference", "Yorug‘lik difraksiyasi", "Wave Interference", q="initialScreen=4", desc=
          "«Difraksiya» ekranida lazer nuri tanlangan shakldagi teshikdan (doira, to‘rtburchak, doira va kvadrat, nuqtalar panjarasi) o‘tadi: chapda teshik (masshtab 0,1 mm), "
          "o‘ngda uzoqdagi ekrandagi difraksion manzara (masshtab 10 mm) ko‘rsatiladi. To‘lqin uzunligi va teshik o‘lchamlarini o‘zgartirish mumkin."),
    ],
    steps=[
        "«Difraksiya» ekranida lazerning qizil tugmasini bosib, uni yoqing. Nur chap paneldagi to‘siqdagi teshikdan o‘tadi, o‘ng panelda esa uzoqdagi ekranda hosil bo‘lgan difraksion manzara ko‘rinadi. "
        "Masshtablarga e’tibor bering: teshik paneli — nol butun bir millimetr, manzara paneli — o‘n millimetr.",
        "Doiraviy teshik tanlangan: ekranda markaziy yorug‘ dog‘ va uni o‘rab turgan qorong‘i va yorug‘ halqalar bor. «Diametr» ni oshiring — dog‘ va halqalar kichrayadi. "
        "Diametrni kamaytirsangiz, manzara kengayadi: teshik qancha tor bo‘lsa, yorug‘lik shuncha katta burchakka og‘adi.",
        "«To‘lqin uzunligi» ni qizil rangga — taxminan yetti yuz nanometrga suring: halqalar kattalashadi; binafsha rangda esa kichrayadi. "
        "Difraksiya burchagi to‘lqin uzunligining teshik o‘lchamiga nisbatiga bog‘liq.",
        "Ikkinchi tugma — to‘rtburchak teshikni tanlang. «Eni» ni nol butun nol to‘rt millimetrgacha kamaytirib, «Bo‘yi» ni nol butun qirq millimetrga oshiring: bu tor tirqish. "
        "Manzara tirqishning tor tomoni bo‘ylab yoyiladi va markaziy maksimum yon maksimumlardan ikki marta keng bo‘ladi — bitta tirqishdagi Fraungofer difraksiyasi.",
        "To‘rtinchi tugma — nuqtalar panjarasini tanlang: bu ikki o‘lchamli difraksion panjara. Ekranda aniq, alohida maksimumlar to‘ri hosil bo‘ladi. "
        "«Oraliq masofa» ni kamaytiring: maksimumlar bir-biridan uzoqlashadi — panjara davri kichrayganda difraksiya burchagi ortadi.",
        "«Tartibsizlik» slayderini «Bor» tomonga suring: teshiklar tartibsiz joylashganda alohida maksimumlar yo‘qolib, yoyilgan dog‘ qoladi. "
        "Rentgen nurlarining kristallardagi difraksiyasi ham atomlarning tartibli joylashuviga asoslangan.",
    ],
    tasks=[
        r"Doiraviy teshik diametrini 0,05; 0,1; 0,2 va 0,4 mm qilib, markaziy dog‘ diametrini o‘lchang. Dog‘ o‘lchami \(1/D\) ga proporsional ekanini ko‘rsating: birinchi qorong‘i halqa \(\sin\theta_1=1{,}22\lambda/D\) shartiga mos.",
        r"Tor tirqish uchun ekrandagi minimumlar orasidagi masofalarni o‘lchang. Minimum sharti \(b\sin\varphi=k\lambda\) ga ko‘ra tirqish kengligi \(b\) ikki marta oshirilsa, markaziy maksimum kengligi qanday o‘zgaradi?",
        r"1 mm da 600 ta shtrix bo‘lgan difraksion panjaraga \(\lambda=500\) nm yorug‘lik tik tushmoqda. Kuzatiladigan eng katta tartibni va birinchi tartibli maksimum burchagini \(d\sin\varphi=k\lambda\) bo‘yicha toping (javob: \(k_{\max}=3\); \(\varphi_1\approx17{,}5^\circ\)).",
        r"Panjaraning ajrata olish qobiliyati \(R=\lambda/\Delta\lambda=kN\). Natriyning 589,0 va 589,6 nm chiziqlarini birinchi tartibda ajratish uchun panjarada kamida nechta shtrix bo‘lishi kerak? (javob: ≈ 982)",
        r"Radiusi \(r=1\) mm bo‘lgan doiraviy teshikka \(\lambda=500\) nm yassi to‘lqin tushmoqda; ekran \(L=1\) m masofada. Teshikka nechta Frenel zonasi sig‘adi va ekran markazi yorug‘ bo‘ladimi yoki qorong‘i? \(m=r^2/(L\lambda)\) (javob: 2 ta — qorong‘i).",
        r"Rentgen nurlari kristallda Vulf–Bregg sharti \(2d\sin\theta=k\lambda\) bo‘yicha qaytadi. Tekisliklar oralig‘i \(d=0{,}28\) nm, \(\lambda=0{,}154\) nm bo‘lsa, birinchi tartib uchun sirpanish burchagini toping (javob: ≈ 16°).",
    ],
    links=[
        V("opt_difrakce", "Difraksion panjara", "Panjara davri va to‘lqin uzunligining difraksion spektrga ta’siri."),
        V("kv_huygens", "Gyuygens–Frenel prinsipi", "To‘lqin frontining ikkilamchi manbalar orqali tarqalishi."),
        V("atom_dg", "Devisson–Jermer tajribasi", "Elektronlarning kristalldagi difraksiyasi — zarralarning to‘lqin xossasi."),
    ],
)

SIMX[21] = dict(
    title="Virtual laboratoriya: yorug‘lik dispersiyasi va prizma",
    text="Bir rangli va oq yorug‘likni prizmadan o‘tkazib, sinish burchagining to‘lqin uzunligiga bog‘liqligini — dispersiyani kuzating, prizmada spektr hosil bo‘lishini va eng kichik og‘ish burchagini o‘rganing. "
         "Tadqiqot topshiriqlarida spektral tahlil, Malyus va Bryuster qonunlarini qo‘llang.",
    sims=[
        P("bending-light", "Yorug‘likning sinishi: prizmalar", "Bending Light", q="initialScreen=2", desc=
          "«Prizmalar» ekranida turli shakldagi shaffof jismlar — prizmalar, yarim doira va linzalar — hamda bir rangli yoki oq yorug‘lik manbai bor. Muhit, jism materiali va to‘lqin uzunligini o‘zgartirib, "
          "nurlarning sinishi va qaytishini kuzating; burchaklarni transportir bilan o‘lchang."),
    ],
    steps=[
        "«Prizmalar» ekranida lazerning qizil tugmasini bosib, nurni yoqing. Pastdagi qutidan uchburchak prizmani sudrab chiqarib, nur yo‘liga qo‘ying: "
        "nur prizmaga kirishda va chiqishda ikki marta sinadi va prizma asosi tomon og‘adi.",
        "Lazer sozlamalarida oq yorug‘lik tugmasini tanlang: prizmadan chiqqan nur kamalak ranglariga ajraladi. Binafsha nur qizildan kuchliroq sinadi, "
        "chunki shishaning sindirish ko‘rsatkichi to‘lqin uzunligi kamayganda ortadi — bu yorug‘lik dispersiyasi.",
        "Yana bir rangli nurga qayting va to‘lqin uzunligi slayderini olti yuz ellik nanometrdan to‘rt yuz nanometrgacha suring: prizmadan chiqqan nurning og‘ish burchagi asta-sekin ortadi. "
        "«Transportir» ni yoqib, burchaklarni o‘lchang.",
        "Prizmani chetidagi aylantirish dastagi bilan sekin buring va chiqqan nur yo‘nalishini kuzating: og‘ish burchagi avval kamayadi, so‘ng yana ortadi. "
        "Eng kichik og‘ish holatida nur prizma ichida uning asosiga parallel o‘tadi.",
        "«Muhit» ni havodan suvga o‘zgartiring: prizma va muhitning sindirish ko‘rsatkichlari yaqinlashgani uchun nur kamroq sinadi va spektr torayadi. Sinish nisbiy sindirish ko‘rsatkichiga bog‘liq.",
        "«Qaytgan nurlar» belgisini yoqing: har bir chegarada nurning bir qismi qaytadi. Prizmani nur ichkaridan chiqish yog‘iga katta burchak ostida tushadigan qilib burang: "
        "endi to‘la ichki qaytish yuz beradi va nur bu yoqdan chiqmaydi.",
    ],
    tasks=[
        r"Prizmada qizil (650 nm) va binafsha (400 nm) nurlar uchun og‘ish burchaklarini «Transportir» bilan o‘lchang. Burchaklar farqidan shishaning dispersiyasi haqida xulosa chiqaring.",
        r"Sindirish burchagi \(A=60^\circ\) bo‘lgan prizmaning eng kichik og‘ish burchagi \(\delta_{\min}=37^\circ\). Sindirish ko‘rsatkichini \(n=\sin\frac{A+\delta_{\min}}{2}\big/\sin\frac{A}{2}\) bo‘yicha hisoblang (javob: ≈ 1,50).",
        r"Koshi formulasi \(n(\lambda)=a+b/\lambda^2\) da shisha uchun \(a=1{,}50\), \(b=4\cdot10^{3}\) nm². 400 va 700 nm uchun \(n\) ni hisoblang (javob: 1,525 va 1,508). Normal dispersiyada nima uchun binafsha nur kuchliroq sinadi?",
        r"Vodorod, natriy va simobning chiziqli spektrlari nima uchun har xil? Vaščák «Spektroskop» animatsiyasida spektroskop tuzilishini o‘rganing va noma’lum gazni spektri bo‘yicha qanday aniqlash mumkinligini tushuntiring.",
        r"Malyus qonuni: ikki polaroid o‘qlari orasidagi burchak 60°. Ikkinchi polaroiddan o‘tgan yorug‘lik intensivligi birinchisidan chiqqan intensivlikning qanday qismini tashkil qiladi? \(I=I_0\cos^2\varphi\) (javob: 25 %).",
        r"Bryuster qonuni \(\tan\alpha_B=n\): shisha (\(n=1{,}5\)) sirtidan qaytgan yorug‘lik to‘liq qutblangan bo‘lishi uchun tushish burchagi qanday bo‘lishi kerak? (javob: ≈ 56,3°). Bu holatda qaytgan va singan nurlar orasidagi burchak nimaga teng?",
    ],
    links=[
        V("opt_hranol", "Prizma", "Prizmada yorug‘likning sinishi va og‘ish burchagi."),
        V("atom_spektroskop", "Spektroskop", "Spektral tahlil: gazlarning chiziqli spektrlari."),
        V("opt_polarizace", "Yorug‘likning qutblanishi", "Tabiiy va qutblangan yorug‘lik, qutblanish tekisligi."),
        V("opt_polarizacefiltr", "Qutblantiruvchi filtr", "Polaroidlardan o‘tgan yorug‘likning ularning burilish burchagiga bog‘liqligi."),
    ],
)

SIMX[22] = dict(
    title="Virtual laboratoriya: linzalar va ko‘zgularda tasvir yasash",
    text="Yupqa linza va ko‘zguda buyumdan tasvir hosil bo‘lishini asosiy nurlar bilan kuzating: tasvir o‘rni va kattaligining buyum masofasiga bog‘liqligini o‘lchab, linza formulasini tekshiring. "
         "Ikkinchi simulyatsiyada sinish qonuni va to‘la ichki qaytishni o‘rganing.",
    sims=[
        P("geometric-optics", "Geometrik optika", "Geometric Optics", desc=
          "Ikki ekran: «Linza» va «Ko‘zgu». Qavariq va botiq linza (ko‘zgu) oldiga buyum qo‘yib, asosiy nurlar, haqiqiy va mavhum tasvirlarni kuzating; "
          "egrilik radiusi, sindirish ko‘rsatkichi va diametrni o‘zgartiring, chizg‘ichlar bilan masofalarni o‘lchang."),
        P("bending-light", "Yorug‘likning sinishi", "Bending Light", q="initialScreen=1", desc=
          "Ikki muhit chegarasida nurning qaytishi va sinishi: muhitlarning sindirish ko‘rsatkichi va tushish burchagini o‘zgartirib, sinish qonuni va to‘la ichki qaytishni tekshiring; "
          "transportir va intensivlik o‘lchagich mavjud."),
    ],
    steps=[
        "«Linza» ekranida qavariq linza oldida buyum — qalam turibdi. Pastdagi «Nurlar» bo‘limida «Asosiy» ni tanlang va «Fokus nuqtalari (F)» belgisini yoqing. "
        "Uchta asosiy nur ko‘rinadi: optik o‘qqa parallel nur sinib fokusdan o‘tadi, optik markazdan o‘tgan nur sinmaydi, fokusdan o‘tgan nur esa sinib optik o‘qqa parallel bo‘ladi.",
        "Nurlar kesishgan joyda haqiqiy tasvir hosil bo‘ladi. Egrilik radiusi sakson santimetr va sinish indeksi bir butun ellik bo‘lganda fokus nuqtalari linzadan sakson santimetr masofada. "
        "Qalamni linzadan ikki fokus masofasidan uzoqroqqa suring: tasvir haqiqiy, teskari va kichraygan.",
        "Qalamni ikki fokus masofasidagi nuqtaga qo‘ying: tasvir linzaning narigi tomonida xuddi shunday masofada hosil bo‘ladi va kattaligi buyumga teng. "
        "Buyumni fokus bilan ikki fokus masofasi orasiga surganda tasvir uzoqlashadi va kattalashadi — proyektor shu tamoyilda ishlaydi.",
        "Qalamni fokus nuqtasidan linzaga yaqinroq qo‘ying: singan nurlar tarqalib ketadi va haqiqiy tasvir yo‘qoladi. «Virtual tasvir» belgisini yoqing: "
        "nurlarning davomlari kesishgan joyda to‘g‘ri, kattalashgan mavhum tasvir ko‘rinadi — lupa shunday ishlaydi.",
        "«Sinish indeksi» ni oshiring — fokus masofasi qisqaradi; «Egrilik radiusi» ni oshiring — fokus masofasi ortadi. "
        "So‘ng linza shaklini botiqqa almashtiring: sochuvchi linzada tasvir buyum qayerda bo‘lmasin mavhum, to‘g‘ri va kichraygan.",
        "«Ko‘zgu» ekraniga o‘ting va botiq hamda qavariq ko‘zgularda xuddi shu tajribalarni takrorlang: ko‘zguda nurlar sinmaydi, qaytadi, "
        "lekin tasvir yasash qoidalari linzadagiga o‘xshash.",
    ],
    tasks=[
        r"Qavariq linza (\(F=80\) sm) uchun buyum masofasi \(d\) ni 120, 160, 200 va 240 sm qilib, tasvir masofasi \(f\) ni chizg‘ich bilan o‘lchang. Har holat uchun \(1/d+1/f\) ni hisoblab, linza formulasi \(1/d+1/f=1/F\) ni tekshiring.",
        r"Chiziqli kattalashtirishni o‘lchangan balandliklardan \(\Gamma=H/h\) va masofalardan \(\Gamma=f/d\) bo‘yicha toping. Buyum \(d=120\) sm da tursa, \(\Gamma\) nimaga teng? (javob: 2, tasvir teskari)",
        r"Simmetrik ikki yoqlama qavariq linza uchun \(1/F=(n-1)\cdot2/R\). Egrilik radiusi va sinish indeksini o‘zgartirib, fokus nuqtalari o‘rnini formula bilan solishtiring. \(n=1{,}5\), \(R=80\) sm uchun optik kuchni toping (javob: 1,25 dptr).",
        r"«Yorug‘likning sinishi» simulyatsiyasida transportir bilan tushish va sinish burchaklarini 4–5 juft uchun o‘lchang. \(\sin\alpha/\sin\beta\) nisbatini hisoblab, havo–suv chegarasi uchun \(n_{21}\approx1{,}33\) ekanini tekshiring.",
        r"Nurni optik zichroq muhitdan (suv, shisha) havoga o‘tkazing va tushish burchagini oshirib, singan nur yo‘qoladigan chegaraviy burchakni toping. Natijani \(\sin\alpha_0=1/n\) bilan solishtiring (javob: suv uchun ≈ 48,8°, shisha uchun ≈ 41,8°). Optik tolada to‘la ichki qaytish qanday qo‘llaniladi?",
        r"Fokus masofasi 5 sm bo‘lgan lupaning eng yaxshi ko‘rish masofasi (25 sm) uchun kattalashtirishi \(\Gamma=25/F\) nimaga teng? Ob’ektivi \(F_1=4\) mm, okulyari \(F_2=25\) mm, tubus uzunligi \(l=160\) mm bo‘lgan mikroskop kattalashtirishini \(\Gamma=250\,l/(F_1F_2)\) bo‘yicha toping (javob: 5; 400).",
    ],
    links=[
        V("opt_total", "To‘la ichki qaytish", "Chegaraviy burchak va optik tolada nurning tarqalishi."),
        V("opt_fermat", "Ferma prinsipi", "Yorug‘lik eng kam vaqt talab qiladigan yo‘l bo‘ylab tarqaladi."),
        V("opt_spojka", "Yig‘uvchi linza", "Yig‘uvchi linzada tasvir yasash."),
        V("opt_rozptylka", "Sochuvchi linza", "Sochuvchi linzada tasvir yasash."),
        V("opt_lupa", "Lupa", "Lupaning kattalashtirishi va mavhum tasvir."),
        V("opt_mikroskop", "Mikroskop", "Ob’ektiv va okulyar yordamida tasvir hosil bo‘lishi."),
    ],
)

# ============================ V. KVANT, ATOM VA YADRO FIZIKASI ============================
SIMX[23] = dict(
    title="Virtual laboratoriya: issiqlik nurlanishi va fotoeffekt",
    text="Absolyut qora jism nurlanish spektrining temperaturaga bog‘liqligini kuzatib, Vinning siljish qonuni va Stefan–Bolsman qonunini tekshiring. "
         "Ikkinchi simulyatsiyada fotoeffekt qonunlarini o‘rganing va Eynshteyn tenglamasidan Plank doimiysini aniqlang.",
    sims=[
        P("blackbody-spectrum", "Qora jism nurlanish spektri", "Blackbody Spectrum", desc=
          "Qora jism temperaturasini o‘zgartirib, nurlanish quvvati zichligining to‘lqin uzunligiga bog‘liqligini kuzating; cho‘qqi to‘lqin uzunligi, to‘liq intensivlik va nurlanish sohalari ko‘rsatiladi. "
          "Termometrda Sirius A, Quyosh, lampochka va Yer temperaturalari belgilangan."),
        P("photoelectric-effect", "Fotoeffekt", "Photoelectric Effect", lang="en", desc=
          "Metall plastinkani turli to‘lqin uzunligi va intensivlikdagi yorug‘lik bilan yoritib, fototok va urib chiqarilgan elektronlar energiyasini o‘lchang; "
          "tormozlovchi kuchlanish va metall turini o‘zgartirish mumkin."),
    ],
    hide=["photoelectric"],
    steps=[
        "Grafik qora jismning nurlanish quvvati zichligini to‘lqin uzunligiga bog‘liq holda ko‘rsatadi. Boshlang‘ich temperatura besh ming sakkiz yuz kelvin — Quyosh sirti temperaturasiga yaqin. "
        "«Qiymatlar» belgisini yoqing: egri chiziq cho‘qqisi taxminan nol butun besh mikrometrda, ya’ni ko‘rinadigan sohada.",
        "Kamera tugmasini bosib, shu egri chiziqni saqlang. So‘ng termometrdagi «Lampochka» belgisini bosing: temperatura taxminan uch ming kelvinga tushadi, "
        "cho‘qqi bir mikrometr atrofiga — infraqizil sohaga siljiydi va egri chiziq ancha pasayadi. Cho‘qqi to‘lqin uzunligi absolyut temperaturaga teskari proporsional — bu Vinning siljish qonuni.",
        "«Intensivlik» belgisini yoqing: egri chiziq ostidagi yuza — to‘liq nurlanish intensivligi son bilan ko‘rsatiladi. Temperaturani uch ming kelvindan olti ming kelvinga, ya’ni ikki marta oshiring: "
        "intensivlik o‘n olti marta ortadi. Bu Stefan–Bolsman qonuni: intensivlik temperaturaning to‘rtinchi darajasiga proporsional.",
        "«Nurlanish sohalari» belgisini yoqing va «Yer» belgisini bosing: uch yuz kelvin atrofida cho‘qqi taxminan o‘n mikrometrda — butunlay infraqizil sohada. "
        "Egri chiziqni ko‘rish uchun grafik o‘qlarini masshtablash tugmalaridan foydalaning. Xona temperaturasidagi jismlar ham nurlanadi, lekin bu nurlanish ko‘zga ko‘rinmaydi.",
        "«Sirius A» belgisini bosing: temperatura taxminan o‘n ming kelvin, cho‘qqi esa taxminan nol butun uch mikrometrga — ultrabinafsha sohaga siljiydi. "
        "Grafik tepasidagi ko‘k, yashil va qizil indikatorlarni hamda yulduz tasvirini kuzating: temperatura ortishi bilan yulduz rangi qizildan oq va havorang tusga o‘tadi.",
        "Klassik fizika qisqa to‘lqinlarda nurlanish cheksiz ortishini bashorat qilgan edi — bu «ultrabinafsha halokat» deb ataladi. "
        "Grafikdagi egri chiziq esa qisqa to‘lqinlarda nolga intiladi: buni faqat Plank gipotezasi, ya’ni energiya h nyu ulushlarda — kvantlarda nurlanadi degan faraz tushuntiradi.",
    ],
    tasks=[
        r"Temperaturaning 5–6 qiymati uchun cho‘qqi to‘lqin uzunligini «Qiymatlar» yordamida yozib oling. \(\lambda_{\max}(1/T)\) grafigining qiyaligidan Vin doimiysini toping (javob: \(b\approx2{,}9\cdot10^{-3}\) m·K).",
        r"«Intensivlik» ko‘rsatishlarini 3000, 4000, 5000 va 6000 K da yozib oling. \(\lg R\) ning \(\lg T\) ga bog‘liqligidan daraja ko‘rsatkichini toping va \(R=\sigma T^4\) dan Stefan–Bolsman doimiysini hisoblang (javob: \(\sigma\approx5{,}67\cdot10^{-8}\) Vt/(m²·K⁴)).",
        r"Quyosh nurlanishining cho‘qqisi 0,50 µm da. Quyosh sirti temperaturasini va sirtning 1 m² idan nurlanadigan quvvatni toping (javob: ≈ 5800 K; ≈ 64 MVt/m²).",
        r"Inson tanasi (\(T\approx310\) K) nurlanishining cho‘qqi to‘lqin uzunligini hisoblang (javob: ≈ 9,3 µm). Termal kameralar (teplovizorlar) nima uchun aynan shu sohada ishlaydi?",
        r"«Fotoeffekt» simulyatsiyasida yorug‘lik chastotasini o‘zgartirib, tormozlovchi kuchlanish \(U_t\) ni o‘lchang. \(eU_t(\nu)\) grafigining qiyaligidan Plank doimiysini, chastotalar o‘qi bilan kesishish nuqtasidan qizil chegarani toping: \(h\nu=A_{\text{ch}}+eU_t\).",
        r"Yorug‘lik intensivligi oshirilganda fototok va fotoelektronlarning eng katta kinetik energiyasi qanday o‘zgaradi? Natijani klassik to‘lqin nazariyasi bashorati bilan solishtiring. \(\lambda=400\) nm foton energiyasi va impulsini hisoblang (javob: ≈ 3,1 eV; \(\approx1{,}66\cdot10^{-27}\) kg·m/s).",
    ],
    links=[
        V("opt_certeleso", "Absolyut qora jism", "Nurlanish spektrining temperaturaga bog‘liqligi."),
        V("opt_model", "Absolyut qora jism modeli", "Kichik teshikli bo‘shliq — qora jismning amaliy modeli."),
        V("opt_fotoefekt", "Fotoeffekt", "Yorug‘lik ta’sirida metalldan elektronlarning chiqishi."),
        V("atom_compton", "Kompton effekti", "Rentgen fotonining elektronda sochilishi va to‘lqin uzunligining ortishi."),
    ],
)

SIMX[24] = dict(
    title="Virtual laboratoriya: ko‘rinadigan nurlanish va yorug‘lik manbalari",
    text="Turli temperaturadagi manbalar nurlanishining qancha qismi ko‘rinadigan sohaga to‘g‘ri kelishini kuzating: cho‘g‘lanma lampa va Quyosh spektrlarini solishtirib, "
         "yorug‘lik berish samaradorligi va rang temperaturasi tushunchalarini o‘rganing. Ikkinchi simulyatsiyada ko‘z rangni qanday sezishini kuzating.",
    sims=[
        P("blackbody-spectrum", "Qora jism nurlanish spektri", "Blackbody Spectrum", desc=
          "Qora jism temperaturasini o‘zgartirib, nurlanish spektrining ultrabinafsha, ko‘rinadigan va infraqizil sohalarga taqsimlanishini kuzating; to‘liq intensivlik va manba rangi ko‘rsatiladi."),
        P("color-vision", "Rangli ko‘rish", "Color Vision", lang="en", desc=
          "Ikki ekran: «Single Bulb» (filtrli bitta lampa) va «RGB Bulbs» (qizil, yashil va ko‘k lampalar). Kishi ko‘radigan rang yorug‘likning spektral tarkibiga qanday bog‘liqligini kuzating."),
    ],
    steps=[
        "«Nurlanish sohalari» belgisini yoqing: grafikda ko‘rinadigan yorug‘lik sohasi — taxminan nol butun to‘rtdan nol butun yetti mikrometrgacha — rangli polosa bilan belgilangan. "
        "Faqat shu sohadagi nurlanish ko‘zda yorug‘lik sezgisini uyg‘otadi; fotometrik kattaliklar — yorug‘lik oqimi, yorug‘lik kuchi va yoritilganlik — aynan shu qismni ko‘z sezgirligini hisobga olib o‘lchaydi.",
        "Termometrdagi «Quyosh» belgisini bosing: egri chiziq cho‘qqisi ko‘rinadigan sohaga to‘g‘ri keladi. Inson ko‘zi Quyosh nuriga moslashgan: "
        "kunduzgi ko‘rishda ko‘zning eng katta sezgirligi besh yuz ellik besh nanometrda, ya’ni yashil rangda.",
        "Kamera tugmasi bilan Quyosh egri chizig‘ini saqlang va «Lampochka» ni tanlang: nurlanishning katta qismi infraqizil sohaga to‘g‘ri keladi, ko‘rinadigan qismi esa kichik. "
        "Shuning uchun cho‘g‘lanma lampaning yorug‘lik berish samaradorligi past — bir vattga taxminan o‘n besh lyumen; zamonaviy yorug‘lik diodli lampalarda esa yuz lyumendan ortiq.",
        "Grafik tepasidagi ko‘k, yashil va qizil indikatorlarni kuzating: temperatura pasayganda ko‘k ulushi kamayadi va manba rangi sarg‘ish-qizg‘ish tus oladi. "
        "Yoritishda manbalar shu bilan — rang temperaturasi bilan tavsiflanadi: iliq oq lampalar taxminan ikki ming yetti yuz kelvin, kunduzgi yorug‘lik olti ming besh yuz kelvin atrofida.",
        "«Intensivlik» belgisini yoqing: bu barcha to‘lqin uzunliklari bo‘yicha to‘liq energetik nurlanish. Energetik kattaliklar barcha nurlanishni vattlarda o‘lchaydi, "
        "fotometrik kattaliklar — lyumen, kandela va lyuks — esa nurlanishni ko‘zning spektral sezgirligi bilan tortib hisoblaydi.",
        "Temperaturani asta-sekin oshirib, egri chiziqning ko‘rinadigan sohaga to‘g‘ri keladigan qismini kuzating: uning ulushi taxminan yetti ming kelvin atrofida eng katta bo‘ladi, "
        "juda yuqori temperaturada esa nurlanishning ko‘p qismi ultrabinafsha sohaga o‘tadi. Demak, issiqlik manbai uchun eng samarali temperatura Quyosh sirti temperaturasiga yaqin.",
    ],
    tasks=[
        r"Barcha yo‘nalishlarda bir tekis nurlanadigan manba uchun yorug‘lik oqimi \(\Phi=4\pi I\). Yorug‘lik kuchi 100 kd bo‘lgan lampaning to‘liq yorug‘lik oqimini toping (javob: ≈ 1257 lm).",
        r"Yoritilganlik qonuni \(E=I\cos\alpha/r^2\): 100 kd lampa stoldan 2 m balandlikda osilgan. Lampa tagidagi va undan gorizontal bo‘yicha 1,5 m uzoqlikdagi nuqtalarda yoritilganlikni toping (javob: 25 lk va 12,8 lk).",
        r"60 Vt li cho‘g‘lanma lampa ham, 9 Vt li yorug‘lik diodli lampa ham 800 lm beradi. Har birining yorug‘lik berish samaradorligi \(\eta=\Phi/P\) ni hisoblang (javob: ≈ 13 va ≈ 89 lm/Vt) va farqni simulyatsiyadagi spektrlar asosida tushuntiring.",
        r"Ko‘zning spektral sezgirligi \(V(\lambda)\) 555 nm da eng katta: bu to‘lqin uzunligida 1 Vt nurlanish 683 lm ga teng. 1 Vt qizil (650 nm, \(V\approx0{,}107\)) va 1 Vt yashil (555 nm) nurlanishning yorug‘lik oqimini solishtiring (javob: ≈ 73 lm va 683 lm).",
        r"Diametri 20 sm bo‘lgan sutsimon shar lampaning yorug‘lik kuchi 100 kd. Uning ravshanligini \(L=I/S_\perp\) bo‘yicha hisoblang, bu yerda \(S_\perp\) — kuzatish yo‘nalishiga tik proyeksiya yuzi (javob: ≈ 3200 kd/m²).",
        r"«Rangli ko‘rish» simulyatsiyasining «RGB Bulbs» ekranida qizil va yashil lampalarni yoqib, kishi qanday rangni ko‘rishini kuzating. Monitorlar nima uchun faqat uch xil rangli piksel bilan barcha ranglarni ko‘rsata oladi? «Single Bulb» ekranida filtr ishlatilganda nima o‘zgaradi?",
    ],
    links=[
        V("opt_osvetleni", "Yoritilganlik", "Yoritilganlikning masofa va tushish burchagiga bog‘liqligi."),
        V("opt_svtok", "Yorug‘lik oqimi", "Manbadan chiqayotgan yorug‘lik oqimi va fazoviy burchak."),
        V("opt_svitivost", "Yorug‘lik kuchi", "Yorug‘lik kuchi va uning birligi — kandela."),
    ],
)

SIMX[25] = dict(
    title="Virtual laboratoriya: Rezerford tajribasi va vodorod atomi modellari",
    text="Alfa zarrachalarning oltin folgada sochilishini Tomson va Rezerford modellari uchun solishtiring, yadro zaryadi va zarrachalar energiyasining sochilishga ta’sirini o‘rganing. "
         "Ikkinchi simulyatsiyada vodorod atomining turli modellarini tajriba — nurlanish spektri bilan tekshiring.",
    sims=[
        P("rutherford-scattering", "Rezerford sochilishi", "Rutherford Scattering", q="initialScreen=1", desc=
          "Ikki ekran: «Atomning Rezerford modeli» va Tomsonning «olxo‘rili puding» modeli. Alfa zarrachalar oqimini folgaga yo‘naltirib, ularning traektoriyalarini atom va yadro masshtabida kuzating; "
          "zarrachalar energiyasi, yadrodagi protonlar va neytronlar sonini o‘zgartirish mumkin."),
        P("models-of-the-hydrogen-atom", "Vodorod atomi modellari", "Models of the Hydrogen Atom", lang="en", desc=
          "Vodorod atomini yorug‘lik bilan nurlantirib, bilyard shari, olxo‘rili puding, klassik planetar, Bor, de Broyl va Shryodinger modellarining bashoratlarini spektrometr natijasi bilan solishtiring."),
    ],
    steps=[
        "«Atomning Rezerford modeli» ekranida chapdagi «Alfa zarrachalar» manbaidagi qizil tugmani bosing: alfa zarrachalar oqimi kuzatuv oynasiga yo‘naladi. "
        "O‘ng paneldagi «Izlar» belgisi yoqilgan bo‘lsin — zarrachalarning traektoriyalari chiziladi.",
        "Chap yuqoridagi birinchi tugma bilan atom miqyosini tanlang: kuzatuv oynasida bir necha oltin atomi ko‘rinadi, ularning yadrolari atom o‘lchamiga nisbatan juda kichik. "
        "Zarrachalarning aksariyati deyarli og‘masdan o‘tib ketadi, chunki atomning katta qismi bo‘shliqdan iborat.",
        "Ikkinchi tugma bilan yadro miqyosiga o‘ting: yadroga yaqin o‘tgan zarrachalar katta burchakka og‘adi, ayrimlari esa orqaga qaytadi. "
        "Bu musbat zaryad va deyarli butun massa juda kichik yadroda to‘planganini ko‘rsatadi.",
        "«Energiya» slayderini oshiring: zarrachalar yadroning itarishini yengib, kamroq og‘adi. Energiyani kamaytirsangiz, og‘ish burchaklari ortadi.",
        "«Protonlar» sonini yetmish to‘qqizdan yigirmaga kamaytiring: yadro zaryadi kamayadi va sochilish susayadi; yuzga oshirsangiz — kuchayadi. "
        "«Neytronlar» sonini o‘zgartiring: sochilish deyarli o‘zgarmaydi, chunki neytronlar zaryadsiz va kulon itarishida qatnashmaydi.",
        "Pastdagi navigatsiya panelidan ikkinchi ekran — Tomsonning «olxo‘rili puding» modeliga o‘ting va alfa zarrachalarni yuboring. Musbat zaryad atom hajmida tekis taqsimlangan bu modelda "
        "zarrachalar deyarli og‘maydi va orqaga qaytmaydi. Rezerford tajribasidagi katta burchakli sochilish bu modelni rad etdi.",
    ],
    tasks=[
        r"Rezerford formulasiga ko‘ra \(\theta\) burchakka sochilgan zarrachalar soni \(N(\theta)\propto\dfrac{Z^2}{E^2\sin^4(\theta/2)}\). Protonlar soni 79 dan 40 ga kamaytirilib, energiya ikki marta oshirilsa, katta burchakli sochilishlar soni taxminan necha marta kamayadi? (javob: ≈ 16 marta)",
        r"5 MeV energiyali alfa zarrachaning oltin yadrosiga (\(Z=79\)) markaziy to‘qnashuvda eng yaqin kelish masofasini \(r_{\min}=k\cdot2Ze^2/E\) bo‘yicha hisoblang (javob: ≈ 45 fm). Bu natija yadro o‘lchami haqida nima deydi?",
        r"Bor modelida vodorod atomi energiyasi \(E_n=-13{,}6/n^2\) eV. 3-sathdan 2-sathga o‘tishda chiqadigan foton to‘lqin uzunligini hisoblang (javob: ≈ 656 nm — Balmer seriyasining qizil chizig‘i).",
        r"Layman, Balmer va Pashen seriyalarining chegaraviy to‘lqin uzunliklarini hisoblang (javob: 91,2 nm; 365 nm; 820 nm). Ular spektrning qaysi sohalariga tushadi?",
        r"«Vodorod atomi modellari» simulyatsiyasida «Billiard Ball» (bilyard shari) va «Plum Pudding» (olxo‘rili puding) modellarini tanlab, atomni yorug‘lik bilan nurlantiring va spektrometr natijasini Bor modeli bilan solishtiring. Qaysi modellar tajribadagi chiziqli spektrni tushuntiradi?",
        r"Frank–Gers tajribasida simob bug‘i orqali o‘tgan tok anod kuchlanishi har 4,9 V ga ortganda keskin kamayadi. Bu nimani isbotlaydi? Uyg‘ongan simob atomi asosiy holatga qaytganda chiqadigan foton to‘lqin uzunligini toping (javob: ≈ 253 nm).",
    ],
    links=[
        V("atom_modely", "Atom modellari", "Tomson, Rezerford va Bor modellarining taqqoslanishi."),
        V("atom_rutheford", "Rezerford tajribasi", "Alfa zarrachalarning yupqa folgada sochilishi."),
        V("atom_vodik", "Atomning Bor modeli", "Statsionar orbitalar va elektronning sathlar orasidagi o‘tishlari."),
        V("atom_franckhertz", "Frank–Gers tajribasi", "Atom energiyasining diskretligini tajribada isbotlash."),
        V("atom_spektroskop", "Spektroskop", "Vodorod va boshqa gazlarning chiziqli spektrlari."),
    ],
)

SIMX[26] = dict(
    title="Virtual laboratoriya: radioaktiv yemirilish",
    text="Protonlar va neytronlardan yadro yig‘ib, uning barqarorligi va yarim yemirilish davrini aniqlang; alfa-, beta-minus va beta-plyus yemirilish hamda nuklon ajralib chiqishida yadro qanday o‘zgarishini "
         "siljish qoidasi bilan tekshiring. Qo‘shimcha simulyatsiyalarda alfa- va beta-yemirilish mexanizmini va yemirilish qonunini kuzating.",
    sims=[
        P("build-a-nucleus", "Yadro yaratish", "Build a Nucleus", q="initialScreen=1", desc=
          "Ikki ekran: «Yemirilish» va «Diagrammaga kirish». Protonlar va neytronlarni qo‘shib yoki olib, hosil bo‘lgan izotopning nomi, barqarorligi va yarim yemirilish davrini kuzating; "
          "mumkin bo‘lgan yemirilish turlarini bajarib, yadro qanday o‘zgarishini ko‘ring."),
        P("alpha-decay", "Alfa-yemirilish", "Alpha Decay", lang="en", desc=
          "Alfa zarrachaning yadrodan tunnel effekti orqali chiqishi; ko‘p yadroli namunada yemirilish qonuni va yarim yemirilish davrini kuzating."),
        P("beta-decay", "Beta-yemirilish", "Beta Decay", lang="en", desc=
          "Neytronning protonga aylanishida elektron va antineytrino chiqishi; bitta va ko‘p yadroli namunalarda yemirilishni kuzating."),
    ],
    steps=[
        "«Yemirilish» ekranida pastdagi strelkali tugmalar bilan yadroga nuklonlar qo‘shing: chapdagilari protonlar, o‘ngdagilari neytronlar sonini o‘zgartiradi, "
        "o‘rtadagi qo‘sh strelkali tugma esa bir yo‘la bitta proton va bitta neytron qo‘shadi. Ikkita proton va ikkita neytron qo‘shing: geliy-4 yadrosi, ya’ni alfa zarracha hosil bo‘ladi — u barqaror.",
        "O‘rtadagi tugma bilan yana to‘rt juft nuklon, so‘ng neytronlar tugmasi bilan yana ikkita neytron qo‘shing; har bir bosishdan keyin nuklon yadroga joylashguncha kuting. "
        "Uglerod-14 hosil bo‘ladi: yuqoridagi «Yarim yemirilish davri» shkalasida strelka bir butun sakkiz karra o‘n o‘n birinchi darajada sekundni, ya’ni taxminan besh ming yetti yuz yilni ko‘rsatadi.",
        "O‘ngdagi «Mavjud Yemirilishlar» panelida beta-minus yemirilish tugmasini bosing: bitta neytron protonga aylanadi va yadrodan elektron uchib chiqadi; u bilan birga ko‘rinmas antineytrino ham chiqadi. "
        "Uglerod-14 azot-14 ga aylanadi: massa soni o‘zgarmaydi, zaryad soni bittaga ortadi — bu siljish qoidasi.",
        "Endi oltita proton va beshta neytrondan uglerod-11 yarating: bu yadroda protonlar ortiqcha va beta-plyus yemirilish tugmasi faol. "
        "Uni bosing: proton neytronga aylanib, pozitron va neytrino chiqadi, yadro bor-11 ga aylanadi — zaryad soni bittaga kamayadi.",
        "To‘rtta proton va to‘rtta neytrondan berilliy-8 yarating: uning yarim yemirilish davri nihoyatda kichik, faol tugma esa alfa-yemirilish. "
        "Uni bosing: yadrodan alfa zarracha uchib chiqadi, massa soni to‘rttaga, zaryad soni ikkitaga kamayadi — berilliy-8 ikkita geliy-4 yadrosiga ajraladi.",
        "Ikkita proton va uchta neytrondan geliy-5 yarating: faol tugma — «Neytron ajralib chiqishi»; bunday yadroni yadro kuchlari ushlab tura olmaydi. "
        "Uchta proton va ikkita neytrondan iborat litiy-5 da esa «Proton ajralib chiqishi» faol bo‘ladi. Barqarorlik protonlar va neytronlar sonining nisbatiga bog‘liq.",
    ],
    tasks=[
        r"Uglerod-14 ning yarim yemirilish davri \(T_{1/2}=5730\) yil. Arxeologik namunada \(^{14}\)C faolligi tirik organizmdagidan 4 marta kam bo‘lsa, namunaning yoshi qancha? \(N=N_0\,2^{-t/T_{1/2}}\) (javob: ≈ 11 460 yil).",
        r"Yemirilish doimiysi \(\lambda=\ln2/T_{1/2}\). \(^{14}\)C uchun \(\lambda\) ni s⁻¹ da hisoblang va 1 g tirik organizm ugleroddagi (\(N\approx6\cdot10^{10}\) ta \(^{14}\)C yadrosi) faollik \(A=\lambda N\) ni toping (javob: \(\lambda\approx3{,}8\cdot10^{-12}\) s⁻¹; \(A\approx0{,}23\) Bk).",
        r"Siljish qoidasi bo‘yicha \(^{238}_{92}\)U ketma-ket bitta \(\alpha\)- va ikkita \(\beta^-\)-yemirilishdan keyin qanday yadroga aylanadi? (javob: \(^{234}_{92}\)U)",
        r"Simulyatsiyada yengil barqaror yadrolarda \(N\approx Z\), og‘ir yadrolarda esa \(N>Z\). Buning sababini yadro kuchlari va protonlarning kulon itarishi bilan tushuntiring. Neytronlari ortiqcha va protonlari ortiqcha yadro qaysi yemirilish turi bilan barqarorlikka yaqinlashadi?",
        r"«Alfa-yemirilish» simulyatsiyasida ko‘p yadroli namunani kuzating va qolgan yadrolar sonining vaqtga bog‘liq grafigidan yarim yemirilish davrini aniqlang. Nima uchun alohida yadroning qachon yemirilishini oldindan aytib bo‘lmaydi?",
        r"Beta-yemirilishda elektronlar energiyasi uzluksiz spektrga ega: bu fakt Pauliga neytrino gipotezasini ilgari surishga qanday asos bo‘ldi? Gamma-nurlanish uchun qo‘rg‘oshinning yarim susaytirish qatlami 1 sm bo‘lsa, 5 sm qalinlikdagi qatlam intensivlikni necha marta kamaytiradi? (javob: 32 marta)",
    ],
    links=[
        V("jadro_rozpad", "Radioaktiv yemirilish qonuni", "Yadrolar sonining vaqt bo‘yicha eksponensial kamayishi va yarim yemirilish davri."),
        V("jadro_zareni", "Radioaktiv nurlanish", "Alfa, beta va gamma nurlanishning xossalari."),
        V("jadro_rady", "Radioaktiv qatorlar", "Og‘ir yadrolarning ketma-ket yemirilish zanjirlari."),
    ],
)

SIMX[27] = dict(
    title="Virtual laboratoriya: yadro tuzilishi, barqarorlik va bo‘linish",
    text="Yadroni nuklonlardan yig‘ib, qobiq modelidagi energiya sathlarining to‘lishini va yadrolar diagrammasidagi barqarorlik yo‘lagini o‘rganing, sehrli sonlarning ma’nosini tushuning. "
         "Ikkinchi simulyatsiyada uran-235 ning neytron ta’sirida bo‘linishi, zanjir reaksiya va yadro reaktori ishini kuzating.",
    sims=[
        P("build-a-nucleus", "Yadro yaratish: yadrolar diagrammasi", "Build a Nucleus", q="initialScreen=2", desc=
          "«Diagrammaga kirish» ekranida nuklonlar yadro qobig‘i modelidagi energiya sathlarini to‘ldiradi, qisman yadrolar diagrammasida esa hosil bo‘lgan yadroning o‘rni va yemirilish turi ko‘rsatiladi; "
          "sehrli sonlar va to‘liq diagrammani ko‘rish mumkin."),
        J("nuclear-physics", "nuclear-fission", "Yadro bo‘linishi", "Nuclear Fission",
          "Uch varaq: bitta uran-235 yadrosining bo‘linishi, zanjir reaksiya va yadro reaktori modeli. Bo‘linish mahsulotlari, ajralgan neytronlar va energiyani kuzating, "
          "reaktorda boshqaruv sterjenlari bilan reaksiyani boshqaring."),
    ],
    steps=[
        "«Diagrammaga kirish» ekranida pastdagi tugma bilan bitta proton qo‘shing: vodorod yadrosi hosil bo‘ladi. «Yadro qobig‘i modeli» da proton eng pastki energiya sathiga joylashadi, "
        "«Qisman yadro diagrammasi» da esa hosil bo‘lgan yadroning katagi belgilanadi.",
        "Bitta neytron qo‘shing — deyteriy, yana bittasini qo‘shing — tritiy hosil bo‘ladi. Element o‘zgarmadi, chunki protonlar soni o‘zgarmagan: bular vodorodning izotoplari. "
        "Diagrammada tritiy katagi uning beta-minus yemirilishini bildiruvchi rangda — u beqaror.",
        "Protonlar va neytronlar qo‘shishni davom ettirib, ularning qobiq modelidagi joylashuvini kuzating: protonlar va neytronlar alohida sathlarni to‘ldiradi, "
        "har bir sathda faqat cheklangan sondagi nuklon joylasha oladi — xuddi atomdagi elektron qobiqlari kabi.",
        "«Sehrli sonlar» belgisini yoqing: diagrammada ikki va sakkiz sonlari ajratib ko‘rsatiladi. Protonlar yoki neytronlar soni sehrli songa teng bo‘lganda qobiq to‘ladi va yadro ayniqsa barqaror bo‘ladi: "
        "geliy-4 va kislorod-16 — ikki karra sehrli yadrolar.",
        "Diagrammadagi barqaror yadrolar diagonal bo‘ylab joylashgan — bu barqarorlik yo‘lagi. "
        "Yo‘lakdan neytronlar ortiqcha tomonda beta-minus, protonlar ortiqcha tomonda beta-plyus yemiriluvchi yadrolar joylashgan.",
        "«To‘liq Diagramma» tugmasini bosing: og‘ir yadrolarda barqarorlik yo‘lagi neytronlar tomon egiladi — protonlarning kulon itarishini kompensatsiya qilish uchun ko‘proq neytron kerak. "
        "Eng og‘ir yadrolar alfa-yemiriladi yoki bo‘linadi; uran-235 bo‘linishini ikkinchi simulyatsiyada kuzating.",
    ],
    tasks=[
        r"Geliy-4 yadrosining massa defekti va bog‘lanish energiyasini hisoblang: \(m_p=1{,}007276\) m.a.b., \(m_n=1{,}008665\) m.a.b., yadro massasi \(4{,}001506\) m.a.b., 1 m.a.b. = 931,5 MeV (javob: \(\Delta m\approx0{,}0304\) m.a.b.; ≈ 28,3 MeV; bir nuklonga ≈ 7,07 MeV).",
        r"Simulyatsiyadagi diagrammadan \(Z\le10\) bo‘lgan barqaror yadrolar uchun \(N/Z\) nisbatini toping. Og‘ir yadrolarda, masalan \(^{208}\)Pb da, bu nisbat nimaga teng va nima uchun ortadi? (javob: \(^{208}\)Pb uchun ≈ 1,54)",
        r"Tomchi modelidagi (Vaytszekker formulasi) hajmiy, sirt, kulon, asimmetriya va juftlik hadlarining fizik ma’nosini tushuntiring. Nima uchun solishtirma bog‘lanish energiyasi temir (\(A\approx56\)) atrofida eng katta?",
        r"\(^{235}\)U yadrosi bo‘linganda taxminan 200 MeV energiya ajraladi. 1 kg \(^{235}\)U to‘liq bo‘linganda qancha energiya ajraladi va u necha tonna ko‘mir (yonish issiqligi 29 MJ/kg) yonishiga teng? (javob: \(\approx8{,}2\cdot10^{13}\) J; ≈ 2800 t)",
        r"«Yadro bo‘linishi» simulyatsiyasida zanjir reaksiyani kuzating: har bir bo‘linishda 2–3 neytron ajraladi. Neytronlar ko‘payish koeffitsienti \(k<1\), \(k=1\) va \(k>1\) bo‘lganda reaksiya qanday kechadi? Reaktorda boshqaruv sterjenlari \(k\) ni qanday boshqaradi?",
        r"Quyoshda to‘rtta protondan geliy-4 hosil bo‘lishida ajraladigan energiyani atom massalari bo‘yicha hisoblang: \(\Delta E=(4m_{\text{H}}-m_{\text{He}})c^2\), \(m_{\text{H}}=1{,}007825\) m.a.b., \(m_{\text{He}}=4{,}002603\) m.a.b. (javob: ≈ 26,7 MeV). Termoyadro sintezi uchun nima sababdan million kelvinlab temperatura kerak?",
    ],
    links=[
        V("jadro_reakce", "Yadro reaksiyalari", "Yadro reaksiyalarida zaryad va massa sonining saqlanishi."),
        V("jadro_slunce", "Termoyadro reaksiyasi: Quyosh", "Quyoshda vodoroddan geliy hosil bo‘lishi."),
    ],
)
