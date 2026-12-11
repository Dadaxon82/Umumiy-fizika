# Animatsiyalar auditi — ANIMATION_AUDIT

Texnik topshiriq: [MASTER_PROMPT](../MASTER_PROMPT.md), 8-band. Fizik to‘g‘rilik: [SIMULATION_VALIDATION.md](SIMULATION_VALIDATION.md).

## 1. Ro‘yxat

| Tur | Soni | Qayerda |
|---|---:|---|
| 2D Canvas simulyatorlar | 36 (8 tasi uzluksiz animatsiyali: `projectile`, `newton`, `collision`, `rotation`, `oscill`, `induction`, `lens`, `decay`) | `js/sims.js` |
| 3D WebGL modellar | 29 sahifa, 131 sahna | `*-modellari.html`, Three.js r128 (`vendor/three/`) |
| Ma’ruzaga joylangan 3D | 27 ta iframe (ovozli namoyish tugmasi bilan) | `gen/build.py`, `js/app.js` (ko‘prik) |
| CSS animatsiyalar | tugma holatlari, «Tinglash» pulsi | `css/darslik.css`; `prefers-reduced-motion` da o‘chiriladi |

## 2. 8-band bo‘yicha tekshiruv

| Talab | Holat | Dalil |
|---|---|---|
| Fizik tezlik kadr chastotasiga bog‘liq emas | bajarilgan | 2D: dt = min(Δt, 0,1 s); brauzer testi har bir modelni 30 va 120 kadr/s da solishtiradi — 36/36 bir xil. 3D: dt = min(Δt, 0,05 s) |
| Mos integrator | bajarilgan | 2D: 25 ta yopiq formula, 10 ta analitik yechim, 1 ta yarim oshkor Eyler (`newton`). 3D: analitik 14, aralash 12, RK4 1, Eyler 1 (`molekula`, sifat ko‘rsatish uchun) |
| Fixed timestep | qisman | Analitik yechimlarda kerak emas. `molekula` Eyler bilan o‘zgaruvchan qadamda ishlaydi; qadam 0,05 s bilan cheklangan. Fixed timestep joriy qilinmadi |
| Grafik va animatsiya mosligi | bajarilgan | 2D: grafikdagi joriy nuqta va natija jadvali bitta holatdan olinadi; `test_sims_physics` jadvaldagi sonlarni etalon bilan solishtiradi |
| WebGL konteksti yo‘qolishi | bajarilgan | `WEBGL_lose_context` bilan sinovda 29/29 model kontekstni tiklab, sahnani qayta chizdi (Edge, Chromium, WebKit) |
| Fon animatsiyalari | qisman | 2D: model ekrandan chiqsa to‘xtaydi (`IntersectionObserver`); yashirin varaqda brauzer `requestAnimationFrame` ni to‘xtatadi. 3D: 3 ta sahifa `IntersectionObserver` ishlatadi, `visibilitychange` ishlovchisi hech birida yo‘q. Ekrandan tashqaridagi 3D iframe ning GPU yuklamasi o‘lchanmadi |
| To‘xtatish va harakatni kamaytirish | tuzatildi (A11Y-07) | 8 ta animatsiyali 2D modelga «Pauza / Davom ettirish» tugmasi qo‘shildi. `prefers-reduced-motion: reduce` da model to‘xtatilgan holda ochiladi. 29 ta 3D sahifaning hammasida `prefers-reduced-motion` hisobga olinadi |
| Memory leak, GPU/RAM yuklamasi | tekshirilmadi | Heap snapshot va uzoq muddatli xotira o‘lchovi qilinmadi |
| Kamera boshqaruvi, 3D masshtablar | qisman | Ekspert 3D sahnalarni o‘qib chiqdi; `koinot` dagi masofa siqilishi vizual. Kamera yo‘llari tekshirilmadi |
| Ovoz bilan sinxron harakat | qisman | Ko‘prik (`{k3d:'ping'}` → `{k3d:'ready'}`) 27/27 ishlaydi; bir vaqtda faqat bitta ovoz. Sinxronlik ko‘z bilan kuzatilmadi |

## 3. Tuzatishlar

| ID | Nima o‘zgardi | Commit |
|---|---|---|
| A11Y-07 | `js/sims.js` `build()`: `data-pause` tugmasi; `run` bayrog‘i animatsiya siklini boshqaradi; to‘xtatilgan modelda parametr o‘zgarsa bitta kadr qayta chiziladi; `prefers-reduced-motion: reduce` da boshlang‘ich holat — to‘xtatilgan | `ca8020d` |
| SIM-F3 | Induksiya modelida model vaqti va animatsiya tezligi ekranda ko‘rsatiladi | `b8357ee` |
| PERF-02 | Pastki «Tinglash» tugmasi shriftlar yuklangandan keyin qo‘shiladi: mobil ekranda 0,14–0,16 lik sahifa siljishi yo‘qoldi | `b4ef8ee` |
| A11Y-09 | 29 ta 3D sahifada WebGL sahna va grafik canvaslariga `role="img"` va matnli nom berildi (sahifa yoki kartochka sarlavhasi); sahna almashganda yangi grafiklar ham nomlanadi (`MutationObserver`) | `60b862f` |
| A11Y-12 | `main` dan kelgan 29 ta laboratoriya 3D sahifasiga ham xuddi shu skript qo‘shildi | `da063e0` |
| A11Y-10 | `koinot-modellari.html`: intro animatsiyasi paytida ko‘rinmas boshqaruv paneli Tab bilan fokuslanmaydi (`visibility:hidden`, so‘nish tugagach) | `e4878c1` |

## 4. Avtomatik testlar

`tests/e2e_browser.py`:

- `--only sims`: 36 model, chegaraviy parametrlar, 30 va 120 kadr/s.
- `--only models`: 29 sahifa, WebGL konteksti, uni yo‘qotish va tiklash, tiklangandan keyin kadr chizilishi, nomsiz canvas yo‘qligi.
- `--only motion`: 8 model × 2 holat:
  - oddiy rejimda harakat bor, «Pauza» da kadr 800 ms o‘zgarmaydi, «Davom ettirish» dan keyin yana harakatlanadi;
  - `reduced_motion='reduce'` rejimida model to‘xtatilgan holda va «Davom ettirish» yozuvi bilan ochiladi.
- `--only bridge`: 27 ta ma’ruza ichidagi 3D blok javob beradi.

`induction` modelida magnit 0,2 s o‘tadi va 0,4 s to‘xtab turadi. Shuning uchun «harakat bor» va «davom etdi» shartlari 1,5 s davomida har 100 ms da tekshiriladi. Pauzada kadr o‘zgarmasligi talabi esa yumshatilmagan.

## 5. Tavsiyalar

1. 3D sahifalarga `visibilitychange` va ma’ruza ichida `IntersectionObserver` asosida `{k3d:'pause'}` xabarini qo‘shish: ekrandan tashqaridagi iframe GPU ni band qilmaydi.
2. `molekula` (gaz molekulalari) uchun qat’iy qadamli (fixed timestep) integrator, masalan velocity Verlet.
3. Three.js r128 (2021) ni yangilash. Bu katta o‘zgarish: barcha 29 ta model qayta sinalishi kerak, shuning uchun alohida ish sifatida rejalashtirish tavsiya etiladi.
4. Uzoq muddatli xotira testi: model 10 daqiqa ishlaganda JS heap va WebGL resurslari o‘sishini o‘lchash.
