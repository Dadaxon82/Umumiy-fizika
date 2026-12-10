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
# SIMX[2] yo‘q: M2 da PhET o‘rniga o‘z 3D modeli — kinematika-modellari.html (gen/lec_mex.py dagi sim3d)

# SIMX[3] yo‘q: M3 da PhET o‘rniga o‘z 3D modeli — nyuton-modellari.html (gen/lec_mex.py dagi sim3d)

# SIMX[4] yo‘q: M4 da PhET o‘rniga o‘z 3D modeli — kuchlar-modellari.html (gen/lec_mex.py dagi sim3d)

# SIMX[5] yo‘q: M5 da PhET o‘rniga o‘z 3D modeli — saqlanish-modellari.html (gen/lec_mex.py dagi sim3d)

# SIMX[6] yo‘q: M6 da PhET o‘rniga o‘z 3D modeli — aylanma-modellari.html (gen/lec_mex.py dagi sim3d)

# SIMX[7] yo‘q: M7 da PhET o‘rniga o‘z 3D modeli — tebranish-modellari.html (gen/lec_mex.py dagi sim3d)

# ============================ II. MOLEKULYAR FIZIKA VA TERMODINAMIKA ============================
# SIMX[8] yo‘q: M8 da PhET o‘rniga o‘z 3D modeli — molekula-modellari.html (gen/lec_mol.py dagi sim3d)

# SIMX[9] yo‘q: M9 da PhET o‘rniga o‘z 3D modeli — gaz-qonunlari-modellari.html (gen/lec_mol.py dagi sim3d)

# SIMX[10] yo‘q: M10 da PhET o‘rniga o‘z 3D modeli — termodinamika-modellari.html (gen/lec_mol.py dagi sim3d)

# SIMX[11] yo‘q: M11 da PhET o‘rniga o‘z 3D modeli — gidrostatika-modellari.html (gen/lec_mol.py dagi sim3d)

# ============================ III. ELEKTR VA MAGNETIZM ============================
# SIMX[12] yo‘q: M12 da PhET o‘rniga o‘z 3D modeli — elektrostatika-modellari.html (gen/lec_el.py dagi sim3d)

# SIMX[13] yo‘q: M13 da PhET o‘rniga o‘z 3D modeli — zanjir-modellari.html (gen/lec_el.py dagi sim3d)

# SIMX[14] yo‘q: M14 da PhET o‘rniga o‘z 3D modeli — razryad-modellari.html (gen/lec_el.py dagi sim3d)

# SIMX[15] yo‘q: M15 da PhET o‘rniga o‘z 3D modeli — magnit-modellari.html (gen/lec_el.py dagi sim3d)

# SIMX[16] yo‘q: M16 da PhET o‘rniga o‘z 3D modeli — induksiya-modellari.html (gen/lec_el.py dagi sim3d)

# SIMX[17] yo‘q: M17 da PhET o‘rniga o‘z 3D modeli — kontur-modellari.html (gen/lec_el.py dagi sim3d)

# SIMX[18] yo‘q: M18 da PhET o‘rniga o‘z 3D modeli — ozgaruvchan-modellari.html (gen/lec_el.py dagi sim3d)

# ============================ IV. OPTIKA ============================
# SIMX[19] yo‘q: M19 da PhET o‘rniga o‘z 3D modeli — interferensiya-modellari.html (gen/lec_opt.py dagi sim3d)

# SIMX[20] yo‘q: M20 da PhET o‘rniga o‘z 3D modeli — difraksiya-modellari.html (gen/lec_opt.py dagi sim3d)

# SIMX[21] yo‘q: M21 da PhET o‘rniga o‘z 3D modeli — dispersiya-modellari.html (gen/lec_opt.py dagi sim3d)

# SIMX[22] yo‘q: M22 da PhET o‘rniga o‘z 3D modeli — kozgu-linza-modellari.html (gen/lec_opt.py dagi sim3d)

# ============================ V. KVANT, ATOM VA YADRO FIZIKASI ============================
# SIMX[23] yo‘q: M23 da PhET o‘rniga o‘z 3D modeli — nurlanish-modellari.html (gen/lec_opt.py dagi sim3d)

# SIMX[24] yo‘q: M24 da PhET o‘rniga o‘z 3D modeli — fotometriya-modellari.html (gen/lec_opt.py dagi sim3d)

# SIMX[25] yo‘q: M25 da PhET o‘rniga o‘z 3D modeli — rezerford-modellari.html (gen/lec_atom.py dagi sim3d)

# SIMX[26] yo‘q: M26 da PhET o‘rniga o‘z 3D modeli — yemirilish-modellari.html (gen/lec_atom.py dagi sim3d)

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
