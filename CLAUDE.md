# CLAUDE.md — «Umumiy fizika» bilan ishlashning doimiy qoidalari

Bu fayl AI yordamchilar (Claude Code va boshqalar) hamda yangi ishtirokchilar uchun doimiy ko‘rsatmalar.

- **Asosiy texnik topshiriq:** [docs/MASTER_PROMPT.md](docs/MASTER_PROMPT.md) (MASTER PROMPT, 2026-12-11). Har qanday katta ishni shu hujjat talablariga solishtiring.
- **Audit holati va keyingi vazifalar:** [docs/audit/AUDIT_PROGRESS.md](docs/audit/AUDIT_PROGRESS.md). Har sessiya boshida o‘qing, har bosqichdan keyin yangilang.

## Loyiha

- Statik sayt: GitHub Pages, `main` branchning ildizi. Server, pullik API yoki obuna xizmati qo‘shilmaydi.
- Muallif: Meliqo‘ziyev D.J. (Qo‘qon davlat universiteti, Fizika va astronomiya kafedrasi).
- Fan: 60530100 — Kimyo, fan kodi UMF11210, 10 ECTS.
- Muallif bilan va hujjatlarda o‘zbek tilida yoziladi.

## Git

- `main` ga **faqat muallifning aniq ruxsati bilan** merge qilinadi. Ish alohida branchda olib boriladi (joriy audit: `audit/international-quality-upgrade`).
- Force push qilinmaydi, tarix o‘chirilmaydi. Har bir mantiqiy o‘zgarish alohida commit bo‘ladi.
- `main` ga push qilish:
  - saytni yangilaydi (GitHub Pages);
  - `.github/workflows/ovoz.yml` ni ishga tushiradi: yangi yoki o‘zgargan matnlar uchun MP3 yaratiladi, eskilari o‘chiriladi.

## Manba fayllar

| Nima | Qayerda tahrirlanadi |
|---|---|
| Generator yaratadigan sahifalar: `lecture*.html`, `lab*.html`, `index.html`, `laboratoriya.html`, `mustaqil.html`, `baholash.html`, `annotatsiya.html`, `glossariy.html`, `vositalar.html`, `simulyatorlar.html`, `oqituvchi.html`, `404.html` | Faqat `gen/*.py`, keyin `python gen/build.py .`. HTML ni qo‘lda tahrirlamang — keyingi buildda ustidan yoziladi |
| Ma’ruzalar | `gen/lec_mex.py` (M1–M7), `gen/lec_mol.py` (M8–M11), `gen/lec_el.py` (M12–M18), `gen/lec_opt.py` (M19–M24), `gen/lec_atom.py` (M25–M27) |
| Laboratoriyalar | `gen/lab_intro.py`, `gen/labs_a.py`, `gen/labs_b.py` |
| Mustaqil ta’lim, lug‘at, vositalar | `gen/other.py` |
| 2D simulyatorlarning ovozli namoyishi | `gen/tours.py` |
| Shablonlar, menyu, adabiyotlar | `gen/common.py`, `gen/build.py` |
| 3D modellar (`*-modellari.html`) | To‘g‘ridan-to‘g‘ri, har biri alohida fayl. Ovozli namoyish qadamlari tegishli `gen/lec_*.py` dagi `sim3d` → `steps` da |
| JS va CSS | `js/app.js` (interfeys, ovoz, testlar, 3D ko‘prik), `js/sims.js` (2D simulyatorlar), `js/alifbo.js`, `css/` |
| Eski manzillardan yo‘naltirishlar | `labs/`, `lectures/`, `yoriqnomalar/` |
| Uchinchi tomon kutubxonalari | `vendor/` (KaTeX, Three.js r128, shriftlar) — o‘zgartirilmaydi |

JS yoki CSS o‘zgarsa, `gen/common.py` dagi `V` (kesh versiyasi) ni bittaga oshiring va qayta build qiling.

## Har bir o‘zgarishdan keyin

```bash
python gen/build.py .            # sahifalarni qayta yaratish
python tools/check_pages.py .    # ichki havolalar, ankorlar, fayl nomlari registri
python -m pytest tests -q        # ilmiy, kontent va statik testlar (tests/README.md)
python tests/e2e_browser.py      # brauzer testlari (Playwright), kerak bo‘lganda
```

Natijalar `docs/audit/TEST_REPORT.md` va `docs/audit/AUDIT_PROGRESS.md` ga yoziladi. Testni chetlab o‘tish, natijani yashirish yoki test o‘tishi uchun kutilgan qiymatni asossiz o‘zgartirish taqiqlanadi.

## Ilmiy qoidalar

- **Manbalar:** konstantalar — CODATA 2022 (NIST), birliklar — BIPM SI Brochure (9-nashr), noaniqlik — JCGM 100:2008 (GUM), yadro ma’lumotlari — AME2020/NUBASE2020.
- Ilmiy ma’lumot va konstantani o‘ylab topmang. Shubhali joyni `docs/audit/AUDIT_PROGRESS.md` ga yozing.
- Nazariy matn, koddagi hisoblash, ekrandagi natija, grafik va ovozli izoh bir xil fizik mazmunga ega bo‘lishi shart.
- Laboratoriyalardagi namunaviy o‘lchash jadvallari o‘quv maqsadida tuzilgan. Ular haqiqiy tajriba natijasi sifatida ko‘rsatilmaydi.
- Vaqt yoki masofa vizual maqsadda masshtablansa, bu foydalanuvchiga yoziladi.

## Ovoz

- Manba matnlar 1995-yilgi lotin imlosida, ‘ va ’ belgilari bilan yoziladi. Sahifalar yangi alifboda avtomatik ko‘rsatiladi (`gen/alifbo.py`, `js/alifbo.js`).
- Ovozli namoyish matnlarida:
  - son va birliklar so‘z bilan yoziladi;
  - N/m — «nyuton taqsim metr» (nyuton metr emas);
  - darajalar «o‘nning … darajasi» deb o‘qiladi;
  - «ikki», «bir», «bitta» so‘zlarini «yarim yemirilish davri» oldiga qo‘ymang (2,5 yoki 1,5 davr deb eshitiladi).
- MP3 ni qo‘lda tahrirlamang va ovozni almashtirmang: hamma MP3 qayta yaratiladi va tarixga ~200 MB qo‘shiladi (2026-12-11: 2275 ta MP3, 205 MB).
- Haqiqatan tinglanmagan audio faylni «tekshirilgan» deb belgilamang. Avtomatik tekshiruv (mavjudligi, davomiyligi) tinglash o‘rnini bosmaydi.

## 3D modellar

- `?embed=1` ma’ruza ichidagi ko‘rinish. Protokol:
  - ota sahifa `{k3d:'ping'}` yuboradi, model `{k3d:'ready'}` bilan javob beradi;
  - buyruqlar `{k3d:1, …}` ko‘rinishida va faqat shu origindagi ota oynadan qabul qilinadi.
- Kirish animatsiyasi paytida kelgan buyruq yo‘qolmasligi kerak (`endIntro()` qoidasi, README ga qarang).
- `tools/check_pages.py` har qanday `src="…"` (jumladan `data-src`) ni fayl havolasi deb tekshiradi. Boshqa ma’lumot atributini ishlating (masalan `data-manba`).

## O‘zgartirilmaydigan narsalar

- Tasdiqlangan fan dasturi, mavzular ketma-ketligi va o‘quv yuklamasi.
- Baholash taqsimoti JN 30 / ON 20 / YaN 50 — tasdiqlangan hujjatsiz o‘zgartirilmaydi.
- Mualliflik ma’lumotlari va litsenziyalar: mazmun — CC BY-NC-SA 4.0, kod — MIT (`LICENSE`, `LICENSE-CODE`).
  - `vendor/` va `img/textures/` o‘z litsenziyalarida qoladi.
  - `img/muallif.webp` litsenziyaga kirmaydi.
- To‘g‘ri ishlayotgan funksiyalar va mavjud dizayn konsepsiyasi.
- Rasmiy akkreditatsiya, sertifikat yoki QS/THE bahosi da’vo qilinmaydi. Loyihadagi 100 ballik baho — ichki ekspert metodikasi.
