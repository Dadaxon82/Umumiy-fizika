# Umumiy fizika — interaktiv ovozli elektron darslik

Qo‘qon davlat universiteti, Fizika va astronomiya kafedrasi · 60530100 — Kimyo (bakalavriat) · fan kodi **UMF11210** · 10 ECTS (300 soat: ma’ruza 54, laboratoriya 66, mustaqil ta’lim 180) · 2026/2027 o‘quv yili, 1–2-semestr.

Muallif: **Meliqo‘ziyev D.J.** Sayt: https://dadaxon82.github.io/Umumiy-fizika/

Darslik fan dasturidagi besh bo‘limni qamrab oladi: mexanika, molekulyar fizika va termodinamika, elektr va magnetizm, optika, atom va yadro fizikasi.

## Tarkibi

| Bo‘lim | Fayllar |
|---|---|
| 27 ta ma’ruza (M1–M27): maqsad va TN, reja, tayanch tushunchalar, nazariya (KaTeX formulalar), «Kimyogar uchun» izohlari, 2 ta ishlangan misol, interaktiv model va topshiriqlar, PhET havolalari, SI bilan ishlash topshirig‘i, tipik xato tushunchalar, 10 savolli test, blits-so‘rov, adabiyotlar | `lecture1.html` … `lecture27.html` |
| Laboratoriyaga kirish: o‘lchash xatoliklari (GUM, Styudent koeffitsiyentlari), bilvosita o‘lchash, grafik va eng kichik kvadratlar usuli, Python bilan ishlash, hisobot tuzilishi, 8 savolli test | `laboratoriya.html` |
| 29 ta laboratoriya ishi (33 mashg‘ulot): maqsad, jihozlar, nazariya, bajarish tartibi, namunaviy o‘lchash jadvali, noaniqlik bilan hisoblash, ishlaydigan Python (NumPy) kodi, nazorat savollari | `lab1.html` … `lab33.html` |
| 45 ta mustaqil ta’lim mavzusi (180 soat), 12 ta kimyo yo‘nalishidagi keys-stadi, talablar va akademik halollik | `mustaqil.html` |
| Baholash: JN 30 / ON 20 / YaN 50, TN–nazorat matritsasi, rubrikalar, baho kalkulyatori | `baholash.html` |
| Annotatsiya (uz/ru/en), bibliografik ma’lumot, fan ma’lumotlari, ta’lim natijalari TN1–TN10, xalqaro talablarga muvofiqlik | `annotatsiya.html` |
| O‘qituvchi uchun qo‘llanma, 2 × 15 haftalik taqvim | `oqituvchi.html` |
| Atamalar lug‘ati (141 atama, UZ–RU–EN), dasturiy vositalar va onlayn resurslar | `glossariy.html`, `vositalar.html` |
| 36 ta interaktiv model (brauzerda, ovozli namoyish bilan) | `simulyatorlar.html`, `js/sims.js` |
| 3D ilmiy model «Koinot tuzilishi va masshtablari» (Three.js): kirish parvozi (43 s) — sayyoralar va yo‘ldoshlar → Quyosh sistemasi → Somon yo‘li → Mahalliy guruh va Virgo superklasteri → qaytish; to‘rt masshtab, Quyosh/Yer sanoq sistemalari, UZ/RU/EN; M1 ma’ruzasining 5-bo‘limiga joylangan | `koinot-modellari.html` |
| 3D model «Otilgan jism harakati va aylanma kinematika» (Three.js): ikki sahna — gorizontga burchak ostida otish (Yer/Oy/Mars/Yupiter, havo qarshiligi, vₓ, v_y, a_τ, a_n, egrilik doirasi, o‘lchovlar jadvali) va aylanayotgan disk (φ, ω, ε, v = ωr, a_n = ω²r); M2 ma’ruzasining 5-bo‘limiga joylangan | `kinematika-modellari.html` |
| 3D model «Nyuton qonunlari» (Three.js): uch sahna — odam yashikni itaradi (kuch, massa, tinchlik va sirpanish ishqalanishi, aks ta’sir kuchi, harakatlanuvchi sanoq sistemasi, o‘lchovlar jadvali), qiya tekislik (og‘irlik kuchining tashkil etuvchilari, a = g(sin α − μ cos α)) va bir-birini itaruvchi ikki konkichi (F₁₂ = −F₂₁, p₁ + p₂ = 0); M3 ma’ruzasining 5-bo‘limiga joylangan | `nyuton-modellari.html` |
| 3D model «Elastiklik kuchi va butun olam tortishish qonuni» (Three.js): to‘rt sahna — prujina (Guk qonuni, parallel va ketma-ket ulash, kx²/2), liftdagi vazn (P = m(g + a), vaznsizlik), ikki shar orasidagi tortishish (F = Gm₁m₂/r²) va sun’iy yo‘ldosh orbitasi (kosmik tezliklar); M4 ma’ruzasining 5-bo‘limiga joylangan | `kuchlar-modellari.html` |
| 3D model «Impuls va energiyaning saqlanishi» (Three.js): besh sahna — havo yostiqli trekdagi markaziy to‘qnashuv (tiklanish koeffitsiyenti, massa markazi), bilyard sharlarining nomarkaziy zarbasi, ballistik mayatnik, raketa (Tsiolkovskiy formulasi) va energiya trassasi (potensial egri chiziq, ishqalanish); M5 ma’ruzasining 5-bo‘limiga joylangan | `saqlanish-modellari.html` |
| 3D model «Kuch momenti, inersiya momenti va impuls momenti» (Three.js): to‘rt sahna — aylanuvchi platforma (kuch momenti M = Fr sin α, kuch yelkasi, Iε = M, A = Mφ = Iω²/2, tormoz, o‘lchovlar jadvali), Oberbek mayatnigi (yuklar o‘qdan uzoqlashganda inersiya momenti d² ga chiziqli ortadi — Shteyner teoremasi, I(d²) grafigi; yaxlit disk-blok va yuk — ma’ruzadagi 1-misol), qiya tekislikdan dumalash (shar, silindr, sferik qobiq, halqa va brusok poygasi, a = g sin α/(1 + I/(mR²)), energiya taqsimoti) va aylanuvchi platformadagi odam (L = Iω saqlanishi, mushaklar ishi); M6 ma’ruzasining 5-bo‘limiga joylangan | `aylanma-modellari.html` |
| 3D model «Mayatniklar, tebranish energiyasi va to‘lqinlar» (Three.js): to‘rt sahna — prujinali tebrangich (T = 2π√(m/k), energiya, so‘nuvchi va majburiy tebranish, rezonans egri chizig‘i), matematik va fizik mayatnik (Yer, Oy, Mars, Yupiter; katta amplitudadagi davr, 20 ta tebranish sekundomeri), arqondagi ko‘ndalang to‘lqin (impulsning mahkamlangan va erkin uchdan qaytishi, turg‘un to‘lqin) va trubadagi tovush to‘lqini (zichlanish va siyraklanish; havo, suv, po‘lat; λ = v/ν); M7 ma’ruzasining 5-bo‘limiga joylangan | `tebranish-modellari.html` |
| 3D model «Molekulalar harakati va Maksvell taqsimoti» (Three.js): to‘rt sahna — Maksvell taqsimoti (tezliklar gistogrammasi, eng ehtimolli, o‘rtacha va o‘rtacha kvadratik tezlik, gazlar aralashmasi, to‘qnashuvlarsiz gaz), gaz bosimi (devorga zarbalar, 2m₀vₓ, p = nkT = ⅓nm₀⟨v²⟩), Broun harakati (⟨r²⟩ = 6Dt) va diffuziya (ikki gazning aralashishi, issiqlik muvozanati); M8 ma’ruzasining 5-bo‘limiga joylangan | `molekula-modellari.html` |
| 3D model «Ideal gaz qonunlari va izojarayonlar» (Three.js): to‘rt sahna — holat tenglamasi (pV = νRT, normal sharoit, kislorod ballon), izojarayonlar (izotermik, izobarik, izoxorik, adiabatik; p–V, p–T, V–T diagrammalar, gaz ishi), Dalton qonuni (p = p₁ + p₂) va havo namligi (φ, shudring nuqtasi, psixrometr); M9 ma’ruzasining 5-bo‘limiga joylangan | `gaz-qonunlari-modellari.html` |
| 3D model «Termodinamikaning birinchi qonuni» (Three.js): to‘rt sahna — erkinlik darajalari va ichki energiya (bir, ikki va ko‘p atomli gaz, U = (i/2)νRT, C<sub>V</sub>, C<sub>p</sub>, γ), porshenli silindrda to‘rt izojarayon (Q = ΔU + A, p–V diagramma), havo chaqmog‘i (adiabatik siqish va kengayish, TV^(γ−1) = const) va kalorimetrda issiqlik balansi; M10 ma’ruzasining 5-bo‘limiga joylangan | `termodinamika-modellari.html` |
| 3D model «Gidrostatika va Arximed kuchi» (Three.js): to‘rt sahna — gidrostatik bosim (membranali datchik va suyuqlikli manometr, p = p₀ + ρgh, Paskal qonuni, gidrostatik paradoks), gidravlik domkrat (F₂ = F₁S₂/S₁, F₁h₁ = F₂h₂), Arximed kuchi (dinamometr, to‘kilish idishi va tarozidagi stakan, gidrostatik tortish), suzish sharti (kublar, simob, po‘lat kema, aysberg); M11 ma’ruzasining 5-bo‘limiga joylangan | `gidrostatika-modellari.html` |
| 3D model «Elektrostatik maydon va potensial» (Three.js): to‘rt sahna — Kulon qonuni (ikki zaryadlangan shar, F(r) grafigi, vakuum, kerosin va suv, tekkizganda zaryadning saqlanishi, o‘lchovlar jadvali), kuch chiziqlari (3D kuch chiziqlari, tekislikdagi kuchlanganlik vektorlari, sinov nuqtasida superpozitsiya, maydon nolga teng nuqta), potensial relyefi (ekvipotensial va kuch chiziqlari, sinov zaryadini ko‘chirishda maydon ishi A = q₀Δφ, ekvipotensial bo‘ylab ish nolga teng), kondensator (yassi kondensator: C = εε₀S/d, manbaga ulangan yoki uzilgan, dielektrik plastina, energiya; ikki kondensatorni ketma-ket va parallel ulash); M12 ma’ruzasining 5-bo‘limiga joylangan | `elektrostatika-modellari.html` |
| 3D model «O‘zgarmas tok zanjirlari» (Three.js): to‘rt sahna — o‘tkazgichdagi tok (kristall panjara, erkin elektronlar, dreyf tezligi v = I/(neS), R = ρl/S, maydonning tarqalishi; mis, alyuminiy, temir, nixrom), ulash usullari va Kirxgof qoidalari (ketma-ket, parallel, aralash ulash, ampermetrlar va kuchlanishlar, lampochkani burab olish), to‘la zanjir uchun Om qonuni (ichki qarshilik, reostat, U(I) va P(R) grafiklari, FIK, qisqa tutashuv) va Joul–Lens qonuni (suvli stakanlardagi nixrom spirallar, Q = I²Rt, T(t) grafiklari); M13 ma’ruzasining 5-bo‘limiga joylangan | `zanjir-modellari.html` |
| 3D model «Gaz razryadi va atomlarning uyg‘onishi» (Three.js): to‘rt sahna — termoelektron emissiya (Richardson–Deshman formulasi, energiya diagrammasi, Richardson grafigi), vakuum diod («3/2» qonuni, to‘yinish, to‘g‘rilash), elektron zarbi bilan atomlarning uyg‘onishi (energiya sathlari, chiziqli spektr, Frank–Gers tajribasi) va gaz razryadining to‘liq VAX i (nomustaqil va mustaqil razryad, tlovchi va yoy razryadi); M14 ma’ruzasining 5-bo‘limiga joylangan | `razryad-modellari.html` |
| 3D ilmiy sayohat «Atom yadrosining modellari» (Three.js): 11 sahna, yadro laboratoriyasi, «Nuclear Detective» o‘yini; M25–M27 ma’ruzalarining 5-bo‘limiga joylangan | `yadro-modellari.html` |
| 3D ilmiy sayohat «Geometrik optika» (Three.js): kirish parvozi (kamalak), 7 sahna — kamalak, yupqa linza, linza formulasi, optik skam’ya, ko‘z va ko‘zoynak, to‘la ichki qaytish, qutblanish; yakuniy parvoz (suv 45°, ko‘zgu 45°, suv 15° → kosmos); M22 ma’ruzasining 5-bo‘limiga joylangan | `optika-modellari.html` |

Ko‘p mashg‘ulotli ishlarning ikkinchi sahifalari (`lab7`, `lab14`, `lab16`, `lab32`) va eski manzillar (`lectures/`, `labs/`, `yoriqnomalar/`) yangi sahifalarga avtomatik yo‘naltiriladi.

## Imkoniyatlar

- **O‘zbekcha ovozli o‘qish.** «Tinglash» tugmasi ma’ruza va laboratoriya matnlarini o‘qiydi: pauza, oldingi/keyingi xatboshi, tezlik, istalgan joydan boshlash. Formulalar so‘z bilan aytiladi. Ovoz oldindan tayyorlangan MP3 fayllardan (`audio/uz/`, Microsoft Edge neyron ovozi `uz-UZ-SardorNeural`) ijro etiladi; MP3 yo‘q joyda brauzer ovozi (Web Speech API) ishlatiladi.
- **Interaktiv modellar.** Har bir model parametrlarni surgich bilan o‘zgartirish, natijani SI birliklarida ko‘rish va «Ovozli namoyish» rejimida bosqichma-bosqich tushuntirishni beradi.
- **Yangi o‘zbek alifbosi** (Ö, Ğ, Ş, Ç): sahifalar yangi imloda ko‘rsatiladi, tarjima va ovoz uchun matn avtomatik 1995-yilgi lotin yozuviga qaytariladi; manba matnlar 1995-yilgi yozuvda saqlanadi (`gen/alifbo.py`, `js/alifbo.js`).
- **UZ / RU / EN** (Google Translate), kun/tun rejimi, chop etish uslubi, elektron doska va telefonlarga moslashuv.
- Shaxsiy ma’lumot to‘planmaydi: testlar brauzerning o‘zida tekshiriladi, hisob yaratilmaydi. Rasmiy topshiriqlar va baholash HEMIS’da.

## Mazmunni tahrirlash

Sahifalar `gen/` papkasidagi Python fayllaridan yaratiladi (HTML fayllarni qo‘lda tahrirlamang — keyingi qurishda ustidan yoziladi):

- `gen/lec_mex.py` (M1–M7), `gen/lec_mol.py` (M8–M11), `gen/lec_el.py` (M12–M18), `gen/lec_opt.py` (M19–M24), `gen/lec_atom.py` (M25–M27) — ma’ruzalar;
- `gen/lab_intro.py` — laboratoriyaga kirish; `gen/labs_a.py`, `gen/labs_b.py` — laboratoriya ishlari;
- `gen/other.py` — mustaqil ta’lim mavzulari, keys-stadilar, lug‘at, vositalar;
- `gen/tours.py` — modellarning ovozli namoyish bosqichlari;
- `gen/common.py` — sarlavha, menyu, adabiyotlar, xalqaro manbalar; `gen/build.py` — sahifa shablonlari va TN matritsasi.

`koinot-modellari.html` — alohida (generatorsiz) fayl: ikki sahna — galaktik masshtab (1 birlik = 100 yorug‘lik yili) va siqilgan Quyosh sistemasi; ikkinchi sahna kamerasi asosiy kameradan hosil qilinadi, logarifmik chuqurlik buferi va bloom ishlatiladi. Sayyoralar — JPL orbital elementlari va Kepler tenglamasi bo‘yicha bugungi sanadan; yo‘ldoshlar — sayyora ekvatori tekisligida; galaktika differensial aylanadi (Quyosh R₀ = 8,2 kpk, v ≈ 230 km/s). Teksturalar: Yer va Oy — `img/textures/` (three.js r128 namunalari), qolganlari protsedural. Boshlang‘ich masshtab: `#sayyoralar`, `#quyosh`, `#galaktika`, `#turkum` (kirish parvozisiz); `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi `sim3d` maydoni (`"app": "koinot-modellari.html"`, `note` — iframe ostidagi izoh). `steps` — «Ovozli namoyish» qadamlari: har biri (buyruq, izoh) juftligi; buyruqlar: `{"cmd": "level", "lv": "planets|ss|galaxy|cluster", "pk": …, "sub": "lg|sc"}`, `{"cmd": "obj", "obj": "moon"}`, `{"cmd": "geo", "on": true}`, ixtiyoriy `"spd"` (−1…1). Model buyruqlarni faqat shu saytdagi ota sahifadan `postMessage` orqali qabul qiladi.

`kinematika-modellari.html` — alohida (generatorsiz) fayl: sahnalar `#otish`, `#aylana` (kirish parvozisiz); `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi M2 `sim3d` maydoni (`"app": "kinematika-modellari.html"`, `hint` — «Ovozli namoyish» tugmasi yonidagi izoh). Buyruqlar (`steps`): `s` — `otish|aylana`; `v0, al, h0, pl (yer|oy|mars|yupiter), drag, k, vec (comp|tn|res), slow (0.25|0.5|1)`; `w, eps, r1, r2`; `shoot`, `clear`, `reset` (`true`).

`nyuton-modellari.html` — alohida (generatorsiz) fayl, kinematika modeli dvigateli asosida: sahnalar `#kuch`, `#qiya`, `#tasir` (kirish parvozisiz); `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi M3 `sim3d` maydoni (`"app": "nyuton-modellari.html"`); M3 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `kuch|qiya|tasir`; 1-sahna: `F, m, mus, muk, react, gal`; 2-sahna: `al, mu, qm, comp`; 3-sahna: `m1, m2, Ft, tau, push`; umumiy: `slow (0.25|0.5|1)`, `reset`, `rec` (`true`).

`kuchlar-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#prujina`, `#lift`, `#tortish`, `#orbita`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi M4 `sim3d` maydoni; M4 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `prujina|lift|tortish|orbita`; `mode (bir|par|ket), F, k1, k2`; `lm, la, stop`; `m1, m2, r`; `h, ov, v1, v2, launch`; umumiy: `slow (0.25|0.5|1)`, `rec`.

`saqlanish-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#toqnashuv`, `#bilyard`, `#mayatnik`, `#raketa`, `#energiya`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi M5 `sim3d` maydoni; M5 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `toqnashuv|bilyard|mayatnik|raketa|energiya`; `m1, m2, v1, v2, e, cm, vv, pp`; `bm1, bm2, bv, bb, be`; `pm, pv, pM`; `rm0, rmk, ru, rmu`; `shape (U|W), h, fr, ym, y0`; umumiy: `slow (0.25|0.5|1)`, `reset`, `go`, `rec`.

`aylanma-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#moment`, `#oberbek`, `#dumalash`, `#impuls`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi M6 `sim3d` maydoni; M6 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `moment|oberbek|dumalash|impuls`; 1-sahna: `F, r, al, mp, R, on, brake`; 2-sahna: `body (xoch|disk), m, rs, m0, d, M, series`; 3-sahna: `len, ang, mr, rr`; 4-sahna: `nu, arms (in|out), ra, fric`; umumiy: `slow (0.25|0.5|1)`, `reset`, `go` (yoki `start`), `rec` (`true`), `show` (`mtab|otab|plot|bars|dtab|itab` — o‘ng panelni shu jadval yoki grafikka suradi).

`tebranish-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#prujina`, `#mayatnik`, `#tolqin`, `#tovush`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mex.py` dagi M7 `sim3d` maydoni; M7 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `prujina|mayatnik|tolqin|tovush`; `m, k, A, b, drive, W`; `l, th, pm, pb, pl (yer|oy|mars|yupiter), phys, t20 (true yoki 1–8 — o‘lchov paytida vaqtni tezlashtirish)`; `wm (davriy|impuls), end (mahkam|erkin|cheksiz), v, nu, wa, gam`; `med (havo|suv|polat), f`; umumiy: `slow (0.25|0.5|1)`, `reset`, `go`, `rec`.

`molekula-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#maksvell`, `#bosim`, `#broun`, `#diffuziya`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mol.py` dagi M8 `sim3d` maydoni; M8 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `maksvell|bosim|broun|diffuziya`; `gas (H2|He|N2|O2|CO2), gas2, mix, T, N, coll, uni`; `Lx`; `R, show`; `mode (gaz|issiq), gasL, gasR, TL, TR, open` (`go`, `start` — xuddi shu); umumiy: `slow (0.25|0.5|1)`, `reset`, `rec` (joriy o‘lchovni parametrlar o‘zgarishidan oldin jadvalga yozadi), `pause`. Birliklar: koordinata nm, vaqt ps, ekrandagi 1 s = 25 ps; molekulalar — elastik qattiq sharlar (bir jinsli to‘r orqali juft to‘qnashuvlar).

`gaz-qonunlari-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#holat`, `#izo`, `#dalton`, `#namlik`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mol.py` dagi M9 `sim3d` maydoni; M9 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `holat|izo|dalton|namlik`; `preset (normal|ballon|havo|misol)`, `reset`; `gas (He|N2|O2|CO2), nu, V, T`; `pr (T|p|V|Q), i (3|5), x, go`; `p1, p2, mix, sep, show (all|N2|O2)`; `t, pv, tk, cool, look (xona|kozgu|psy)`; umumiy: `slow (0.25|0.5|1)`, `rec`.

`termodinamika-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#erkinlik`, `#porshen`, `#adiabata`, `#kalorimetr`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mol.py` dagi M10 `sim3d` maydoni; M10 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `erkinlik|porshen|adiabata|kalorimetr`; `T, nu, i (3|5|6), heat`; `proc (izoxorik|izobarik|izotermik|adiabatik), pi (3|5|6), pnu, T2, r`; `k, gas (havo|bir), wet, fast, slowc, expand`; `mat (al|cu|fe|pb), mb, tb, mw, tw, ck, leak, drop`; umumiy: `go` (joriy sahna jarayonini boshlash), `reset`, `slow (0.25|0.5|1)`, `rec` (jarayon tugagach yozadi).

`gidrostatika-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#bosim`, `#paskal`, `#arximed`, `#suzish`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_mol.py` dagi M11 `sim3d` maydoni; M11 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `bosim|paskal|arximed|suzish`; `liq (benzin|suv|dengiz|glitserin; suzishda yana simob), h (0–1 m), dir (yuqori|yon|past), atm, par`; `S1 (5–20 sm²), S2 (100–1000 sm²), F1 (50–500 N), mc (1000–2000 kg), pump, lower`; `mat (yogoch|muz|alyuminiy|temir|mis|qorgoshin), V (50–500 sm³), d (−3…12 sm), im (botish ulushi)`; `set (kub|kema|aysberg), rx (100–14000 kg/m³), t (2–30 mm), sel, drop`; umumiy: `slow (0.25|0.5|1)`, `reset`, `go`, `rec`.

`elektrostatika-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#kulon`, `#maydon`, `#potensial`, `#kondensator`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_el.py` dagi M12 `sim3d` maydoni; M12 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `kulon|maydon|potensial|kondensator`; 1-sahna: `q1, q2` (nC), `r` (sm), `muhit (vakuum|kerosin|suv)`, `dbl` (r ni 2 marta oshirish), `touch` (tekkizib ajratish); 2-sahna: `pre (bir|dipol|ikki|bt)`, `px, py` (sm), `probe (markaz|nol)`, `lines`, `vec`; 3-sahna: `pre`, `tx, ty` (sm), `to (A|B)`, `ab` (A → B), `equi` (ekvipotensial bo‘ylab), `relief`, `lines`; 4-sahna: `mode (bir|ikki)`, `S` (sm²), `d` (mm), `U` (V), `on` (manbaga ulangan), `diel (parafin|slyuda|shisha)`, `slab`, `join (ket|par)`, `C1, C2` (mkF); umumiy: `slow (0.25|0.5|1)`, `reset`, `go` (yoki `start`), `rec` (`true`), `show` (`kltab|plotF|mytab|pttab|kdtab` — o‘ng panelni shu jadval yoki grafikka suradi).

`zanjir-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#sim`, `#ulash`, `#tola`, `#joul`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_el.py` dagi M13 `sim3d` maydoni; M13 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `sim|ulash|tola|joul`; `mat (cu|al|fe|nicr), l, S, I, sw, mark`; `top (ser|par|mix), eb` (EYuK), `R1, R2, R3, off2`; `E, r, R`; `con (ser|par), U, h1, h2` (spirallar qarshiligi), `m, loss`; umumiy: `slow (0.25|0.5|1)`, `reset`, `go` (`start` — xuddi shu: kalitni ulaydi yoki isitishni boshlaydi), `rec` (joriy o‘lchovni jadvalga yozadi va panelni jadvalga suradi), `plot` (panelni grafikka suradi), `pause`. Birliklar SI; dreyf tezligi barcha metallar uchun n(Cu) = 8,5·10²⁸ m⁻³ bilan hisoblanadi va lupada issiqlik harakatiga nisbatan ~10⁹ marta kattalashtirilgan; «Joul–Lens» sahnasida 1 s = 1 min.

`razryad-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `#emissiya`, `#diod`, `#uygonish`, `#razryad`; `?embed=1` — ma’ruza ichidagi ko‘rinish. Ma’ruzaga ulash: `gen/lec_el.py` dagi M14 `sim3d` maydoni; M14 da PhET virtual laboratoriya bloki o‘rniga shu model turadi. Buyruqlar (`steps`): `s` — `emissiya|diod|uygonish|razryad`; `mat (W|Th|Ox), T, scan`; `Ua, Td, ac`; `gas (Hg|Na|H|Ne), Ug`; `E, R, g4 (Ne|Ar|Hg), ion`; umumiy: `slow (0.25|0.5|1)`, `reset`, `clr`, `rec`.

`optika-modellari.html` — alohida (generatorsiz) fayl, xuddi shu dvigatel asosida: sahnalar `kamalak, linza, formula, skamya, koz, tola, qutb`; `optika-modellari.html#linza` — kirish parvozisiz shu sahnadan; `?embed=1` — ma’ruza ichidagi ko‘rinish; `?solo=linza,skamya` — faqat shu sahnalar (kirish va yakuniy parvozsiz). Ma’ruzaga ulash: `gen/lec_opt.py` dagi `sim3d` maydoni, `app` kaliti bilan (`"app": "optika-modellari.html"`).

`yadro-modellari.html` — alohida (generatorsiz) fayl: to‘g‘ridan-to‘g‘ri tahrirlanadi. Sahnaga havola `yadro-modellari.html#tomchi` ko‘rinishida (sahnalar: atom, tarkib, kuchlar, tomchi, qobiq, sehrli, kollektiv, spin, gamma, taqqos, yakun, lab, detektiv); `?embed=1` — ma’ruza ichidagi ko‘rinish; `?embed=1&solo=atom` — faqat bitta sahna va uning o‘ng paneli; `?embed=1&solo=tarkib,kuchlar,…` — faqat shu sahnalar, chap yuqorida ◀ ro‘yxat ▶ almashtirgichi bilan (M26: `gamma,lab,sehrli`; M27). `?tour=atom` — 25-ma’ruza uchun «Atom modellari» sayohati: kirish parvozi, Tomson, Rezerford, Bor, Zommerfeld va kvant-mexanik model sahnalari (`tour:'atom'`, yadro sayohatiga kirmaydi), oxirida yakuniy parvoz. Ma’ruzaga ulash: `gen/lec_atom.py` dagi `sim3d` maydoni (`tour` — sayohat nomi, `solo` — bitta sahna nomi yoki sahnalar ro‘yxati, aks holda `default` + `scenes` + `poster` tugmalari — hozir hech bir ma’ruzada ishlatilmaydi).

O‘zgartirgandan so‘ng repozitoriya ildizida:

```bash
python gen/build.py .            # barcha sahifalarni qayta yaratish
python tools/check_pages.py .    # ichki havolalar, #ankorlar va fayl nomlari registrini tekshirish
```

## Ovoz fayllari

GitHub’ga (`main`) yuklangach `.github/workflows/ovoz.yml` faqat yangi yoki o‘zgargan xatboshilar uchun MP3 yaratadi. Ovozni almashtirish: Actions → «Ovoz (o‘zbekcha MP3)» → Run workflow → `uz-UZ-SardorNeural` (erkak) yoki `uz-UZ-MadinaNeural` (ayol).

Hajmi: `audio/uz/` da ~1500 ta MP3 (~100 MB, har biri o‘rtacha ~70 KB). Matn o‘zgarganda faqat o‘sha xatboshilar qayta ovozlanadi; eski MP3 lar o‘chiriladi, lekin git tarixida qoladi. Ovozni almashtirish barcha MP3 larni qayta yaratadi va tarixga yana ~100 MB qo‘shadi (GitHub Pages uchun tavsiya etilgan chegara — 1 GB), shuning uchun ovozni zarurat bo‘lmasa almashtirmang.

Lokal (Python 3.10+, `pip install edge-tts playwright` va `python -m playwright install chromium`):

```bash
python tools/tts_extract.py . audio/uz/texts.json
TTS_PARALLEL=8 python tools/tts_generate.py audio/uz
```

Playwright brauzeri o‘rnatilmagan bo‘lsa, kompyuterdagi Edge yoki Chrome ishlatiladi: `CHROME_PATH="C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"`.

## GitHub Pages

Settings → Pages → Source: **Deploy from a branch**, Branch: **main**, Folder: **/ (root)** → Save. Sayt statik (HTML/CSS/JS); barcha kutubxonalar saytning o‘zida: KaTeX (`vendor/katex/`), Three.js r128 (`vendor/three/`), shriftlar Inter, Figtree, JetBrains Mono, STIX Two Text (`vendor/fonts/`) — sayt va 3D modellar internetsiz ham ishlaydi (tarjima va PhET havolalaridan tashqari).

KaTeX va Three.js — MIT litsenziyasi (`vendor/katex/LICENSE`, `vendor/three/LICENSE`), shriftlar — SIL Open Font License 1.1 (`vendor/fonts/LICENSE-*.txt`). PhET simulyatorlari Kolorado universiteti saytida ochiladi; ulardan 9 tasi hali Java’da (CheerpJ emulyatsiyasi) ishlaydi va ro‘yxatlarda «Java, kompyuterda oching» deb belgilangan (`gen/build.py` dagi `PHET_JAVA`).

## Litsenziya

© 2026 Meliqo‘ziyev D.J.

- **Darslik mazmuni** — matnlar (jumladan `gen/lec_*.py`, `gen/labs_*.py`, `gen/lab_intro.py`, `gen/other.py`, `gen/tours.py` dagilari), barcha HTML sahifalar, `img/hero-lab.webp`, `img/favicon.svg` va ovoz fayllari (`audio/`) — [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): muallifni ko‘rsatib, notijorat maqsadda erkin foydalanish va o‘zgartirish mumkin; o‘zgartirilgan nusxa shu litsenziyada tarqatiladi.
- **Dastur kodi** — `gen/build.py`, `gen/common.py`, `gen/alifbo.py`, `js/`, `css/`, `tools/`, `.github/` — MIT (`LICENSE-CODE`).
- **Uchinchi tomon fayllari** (`vendor/`, `img/textures/`) o‘z litsenziyalarida qoladi (yuqoriga qarang). Muallif surati (`img/muallif.webp`) litsenziyaga kirmaydi.

Batafsil: `LICENSE`.
