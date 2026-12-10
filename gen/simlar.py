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

# SIMX[27] yo‘q: M27 da PhET o‘rniga o‘z 3D modeli — bolinish-modellari.html (gen/lec_atom.py dagi sim3d)
