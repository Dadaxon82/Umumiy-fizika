# O‘zgarishlar jurnali — CHANGELOG

Branch: `audit/international-quality-upgrade`. Boshlang‘ich commit: `028fa3d0f83443eb3dcf5bfe6736bf780bb6c6d6` (`main`).

Har bir o‘zgarish alohida commit. Topilma ID lari [ISSUE_TRACKER.csv](ISSUE_TRACKER.csv) dagi qatorlarga mos keladi.

Saytning tuzilishi o‘zgarmadi:

- GitHub Pages dagi statik sahifalar;
- build — `gen/build.py`;
- yangi kutubxona yoki pullik xizmat qo‘shilmagan.

## Ilmiy mazmun

| Commit | O‘zgarish | ID |
|---|---|---|
| `7ba9b8e` | Mexanika (M1–M7): son qiymatlar, birliklar va ta’riflar aniqlashtirildi; M4 dagi 3D kuchlar modeli namoyishi: prujina bikrligi birligi va tortishish kuchi qiymati | MEX-01…09, 3DO-01…04 |
| `be4d846` | Molekulyar fizika va termodinamika (M8–M11) | MA-04, 05, 08–12 |
| `400cc66` | Elektr va magnetizm (M12–M18) | EL-01…09 |
| `7c5448d` | Optika (M19–M24), jumladan Malyus qonuni izohi va Ferma prinsipi | OPT-01…06 |
| `98a8f9d` | Atom va yadro fizikasi (M25–M27); ovozda 2,5 deb eshitiladigan iboralar | MA-01–03, 06, 07, 14–16, 3DO-18, TTS-07 |
| `a3d6d6e` | Atamalar lug‘ati: inglizcha ekvivalentlar | MA-13, 17 |
| `15226df` | Laboratoriya ishlari: formulalar, xatolik tarqalishi, namunaviy jadvallar | LAB-01…24 |
| `e950700` | Laboratoriya kirish qismi: Python namunasidagi sonlar «namunaviy» deb belgilandi | LAB-25 |
| `4cc69b4` | 4-, 22-, 24-, 26-ishlar: shisha zichligini yaxlitlash (2496), ampermetr aniqlik klassi shkala chegarasiga nisbatan, burchak va radius xatoligi hissasi (≈0,5 mkT), n̄ = 1,510 | LAB-27…30 |

## Simulyatorlar va 3D modellar

| Commit | O‘zgarish | ID |
|---|---|---|
| `fbc2e93` | 2D simulyatorlar va ovozli namoyishlar: fizik va raqamli tuzatishlar; kesh versiyasi `V = 24` | SIM-01…23 |
| `1d85a99` | 3D modellar: fizik aniqlik va matn | 3DA-02…08, 3DO-05, 13–17, 3DB-01, TTS-08 |
| `043704a` | «−0,00» ko‘rinishi olib tashlandi | SIM-F1 |
| `743e2b5` | Mayatnik: katta amplitudada aniq davr | SIM-F2 |
| `b8357ee` | Induksiya: animatsiya sekinlashtirilgani ko‘rsatiladi; ε_max aniq koeffitsiyent bilan | SIM-F3 |
| `183d362` | Bor modeli: a₀ = 0,0529177 nm (CODATA 2022) | SIM-F4 |
| `1987492` | Plank: ko‘rinadigan soha ulushi 380–760 nm bo‘yicha aniq integral | SIM-F5 |
| `49285e9` | Kapillyar: variant matnidagi σ hisobdagi qiymatga teng | SIM-F6 |
| `f825a12` | Frank–Gers: E₁ = 4,887 eV (NIST ASD), λ = 253,7 nm | SIM-F7 |
| `ca8020d` | 8 ta animatsiyali modelga «Pauza» tugmasi; `prefers-reduced-motion` da to‘xtatilgan holda ochiladi | A11Y-07 |
| `e9a4d56` | 24-lab 3D modeli (`main` dan kelgan): μ₀ izohidagi CODATA 2018 qiymati CODATA 2022 ga almashtirildi; kod (4π·10⁻⁷) va natijalar o‘zgarmadi | 3DL-01 |

## Ovoz

| Commit | O‘zgarish | ID |
|---|---|---|
| `19107ce` | `normUz`: τ, shtrix, «+», birliklar ko‘paytmasi, °C, kd, sr to‘g‘ri o‘qiladi | TTS-01…06, 09 |
| `75a9b09` | Formulaning o‘qilishi: LaTeX dagi shtrix «shtrix» deb o‘qiladi; yonma-yon harflar ko‘paytma sifatida alohida (Q = cmΔT → «ku teng se em delta te»; dm «detsimetr» emas); songa bog‘lanmagan birlik belgisi so‘z bilan; `tests/test_tts_speech.py` (21 holat); kesh versiyasi `V = 26` | TTS-10…12 |

O‘zgargan nutq matnlari uchun 243 ta yangi MP3 (yakuniy brauzer testi bo‘yicha) `main` ga birlashtirilgandan keyin `ovoz.yml` orqali yaratiladi (AUD-01).

## Foydalanish imkoniyati va unumdorlik

| Commit | O‘zgarish | ID |
|---|---|---|
| `2a41a1c` | Takroriy `id` (baho kalkulyatori) va sarlavha darajasi | A11Y-01, 02 |
| `b08c84b` | Matn ichidagi havolalar tagchiziqli; kod bloklari klaviatura bilan fokuslanadi; 4K ekranda gorizontal aylantirish yo‘q; label-in-name | A11Y-03…06 |
| `26dfcae` | Qorong‘i mavzuda faol til tugmasi kontrasti 3,67:1 → 5,17:1 | A11Y-08 |
| `b4ef8ee` | «Tinglash» tugmasi shriftlar yuklangach qo‘shiladi — mobil CLS | PERF-02 |
| `95b297e` | Asosiy shriftlar oldindan yuklanadi (`preload`) — CLS 0,21 → 0,001 | PERF-03 |
| `60b862f` | 29 ta 3D sahifada WebGL sahna va grafik canvaslariga matnli nom (`role="img"`, `aria-label`) | A11Y-09 |
| `e4878c1` | Koinot modeli: intro paytida ko‘rinmas panel klaviatura fokusini olmaydi | A11Y-10 |
| `aba095b` | Sticky sarlavha: klaviatura fokusi yuqori qatorda bo‘lsa, qator to‘liq ko‘rinadi | A11Y-11 |
| `2f12e3b` | O‘lchovga asoslangan zaxira shriftlar (`size-adjust`): sekin qurilmada shrift almashinuvidan sahifa siljimaydi — laboratoriya.html 1920 px da CLS 0,16–0,17 → ≤ 0,009; kesh versiyasi 25 | PERF-04 |
| `e2d71ab` | JetBrains Mono uchun ham o‘lchovga asoslangan zaxira shrift (Courier New, `size-adjust` 99,98 %): Chromium da mustaqil.html 360 px da CLS 0,1198 → 0; kesh versiyasi 27 | PERF-05 |
| `da063e0` | `main` dan kelgan 29 ta laboratoriya 3D sahifasida ham canvaslarga matnli nom (A11Y-09 dagi skriptning o‘zi) | A11Y-12 |

## Testlar va CI

| Commit | O‘zgarish |
|---|---|
| `708784e` | `tests/`: pytest to‘plami (build, kontent, konstantalar, statik HTML, audio manifest, laboratoriya kodlari, TTS qoidalari); Playwright brauzer testi; `.github/workflows/tests.yml`; `tests/README.md` |
| `2e88a1b`, `1b1b60f` | Brauzer testi: GitHub Pages yo‘li (`/Umumiy-fizika/`), 3D ko‘prik; uzilgan ulanishlar xato sifatida chiqarilmaydi |
| `3eb146b` | `tests/test_sims_physics.py`: 36 simulyatorning analitik etalon bilan fizik validatsiyasi (148 test) |
| `a4bb1b1` | CI: fizik validatsiya Chromium, Firefox, WebKit da; `tests/README.md` yangilandi |
| `35effb3`, `0091f66` | WebGL kontekstini yo‘qotish va tiklash; «Pauza» va reduced-motion; CLS chegarasi 0,1 |
| `7cbfedf` | KaTeX formulalari xatosiz chizilishi |
| `18d1adb` | axe-core yorug‘ va qorong‘i mavzuda |
| `eb28051`, `0b5c48d`, `2f22211` | Test savollari bo‘yicha ball hisoblash (100 % / 0 % / qisman / tozalash); klaviatura fokusi (ko‘rinishi, fokus belgisi, yopilmaganligi, «asosiy mazmunga o‘tish»); canvas nomlari |
| `418270e` | Test serverining ulanish navbati 128 (yuklama ostida ulanish rad etilmaydi); yo‘naltiruvchi sahifada manzil sahifa yuklanishi kutiladi (INF-02) |
| `75a9b09` | `tests/test_tts_speech.py`: formula va matnning nutqqa aylanishi (21 holat); brauzer fixture’i `conftest.py` da bir marta ro‘yxatdan o‘tadi |
| `5ea782c` | CI: `test_tts_speech.py` brauzerli job’da (Chromium, Firefox, WebKit) bajariladi |
| `cb674fa` | `test_constants.py`: CSS/JS dagi hex rang kodi (`#0e2216`) son deb o‘qilmaydi — `main` dan kelgan sahifalarda test `OverflowError` bilan yiqilardi (INF-03) |

## `main` bilan birlashtirish

Audit davomida `main` ga boshqa sessiya tayyorlagan va muallif tasdiqlagan 29 ta laboratoriya ishining 3D modeli qo‘shildi (`04ae0f6`, MP3 — `e3fc863`, 22-ish izohi — `5053ef5`). Pull Request konfliktsiz birlashishi uchun `main` audit branchiga birlashtirildi:

| Commit | O‘zgarish |
|---|---|
| `892c6e1` | Merge: konflikt faqat ikki manba qatorida — `gen/labs_a.py` (4-ish, 2496 kg/m³) va `gen/labs_b.py` (24-ish, ≈0,5 mkT); ikkalasida ham audit tuzatishi (`4cc69b4`) qoldirildi. 33 ta HTML sahifa `gen/build.py` bilan qayta yig‘ildi: 159 sahifa, 4005 havola, xato 0 |
| `25c8bc2` | `main` dagi `0f8cd8f` (annotatsiya, muallif so‘rovi) birlashtirildi; u `6eb2642` bilan bir xil, kod daraxti `da063e0` dagidek qoldi |

Bu 29 ta model auditning ekspert ko‘rigidan o‘tmagan: ular faqat avtomatik testlarda (konsol, WebGL, konstantalar, nutq qoidalari, WCAG) tekshirildi; shu testlar ikki tuzatish berdi: 3DL-01 (μ₀ izohi) va A11Y-12 (canvas nomlari) ([AUDIT_COVERAGE.csv](AUDIT_COVERAGE.csv)).

## Muallif so‘rovi bilan

| Commit | O‘zgarish |
|---|---|
| `6eb2642` | Annotatsiya: «Fan dasturini tuzuvchi: Meliqo‘ziyev D.J. — QDU Fizika va astronomiya kafedrasi o‘qituvchisi.» (avval ikki tuzuvchi va «PhD» ko‘rsatilgan edi). Xuddi shu o‘zgarish muallif roziligi bilan `main` ga alohida chiqarildi (`0f8cd8f`) |

## Hujjatlar

| Commit | O‘zgarish |
|---|---|
| `9ad1d48` | `docs/MASTER_PROMPT.md` (texnik topshiriq), `CLAUDE.md`, `docs/audit/AUDIT_PROGRESS.md`, README dagi havolalar |
| (oxirgi commitlar) | `docs/audit/`: ekspert hisobotlari, ISSUE_TRACKER.csv, AUDIT_COVERAGE.csv |
