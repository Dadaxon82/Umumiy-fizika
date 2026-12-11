"""Ovozli o‘qish: formula (LaTeX) va matnni nutq matniga aylantirish (js/app.js: tex2words, normUz).

Har bir holat odam o‘qiganidek natijani tekshiradi (MASTER PROMPT, 9-band):
  * shtrix «shtrix» deb o‘qiladi (1/F = 1/d + 1/d′);
  * formulada yonma-yon yozilgan harflar ko‘paytma, har biri alohida o‘qiladi: Q = cmΔT → «ku teng se em delta te»,
    √(2gh) → «2 ge ha»; «2 em» «2 metr» bo‘lib ketmaydi;
  * indeks ichidagi so‘z (F_ishq, T_kr), \\text{} dagi birlik va izotop belgisi bo‘linmaydi;
  * songa bog‘lanmagan birlik belgisi so‘z bilan o‘qiladi (mm bo‘limli → millimetr bo‘limli), lekin matndagi
    m·g ko‘paytmasi «milligramm» deb o‘qilmaydi.
Brauzer `sims` fixture’i (tests/simlib.py, conftest.py orqali) bilan bir xil: bir jarayonda faqat bitta Playwright
nusxasi ishlay oladi. Sahifa — lecture1.html.
"""
import pytest

TEX = [
    # (nom, LaTeX, nutqda bo‘lishi kerak, nutqda bo‘lmasligi kerak)
    ("shtrix", r"\frac{1}{F}=\frac{1}{d}+\frac{1}{d'}", "bo‘lingan de shtrix", None),
    ("shtrix-prime", r"x^\prime=x-vt", "iks shtrix teng iks minus ve te", None),
    ("issiqlik-miqdori", r"Q=cm\Delta T", "ku teng se em delta te", None),
    ("torrichelli", r"v=\sqrt{2gh}", "kvadrat ildiz ostida 2 ge ha", "gh"),
    ("indeks-matn", r"F_\text{ishq}=\mu mg", "ef ishq teng myu em ge", "i es ha"),
    ("indeks-kr", r"T_\text{kr}", "te kr", "ka er"),
    ("indeks-qavsli", r"\lambda_{kr}=hc/A", "lyambda kr teng ha se", None),
    ("kinetik-energiya", r"E_k=\frac{p^2}{2m}", "bo‘lingan 2 em", "metr"),
    ("reaktiv-kuch", r"F=u\frac{dm}{dt}", "u de em, bo‘lingan de te", "detsimetr"),
    ("birlik-text", r"m=5\,\text{kg}", "em teng 5 kilogramm", None),
    ("bregg", r"2d\sin\theta=k\lambda", "2 de sinus teta teng ka lyambda", None),
    ("izotop", r"^{99m}\text{Tc}", "texnetsiy-99 metastabil", None),
    ("funksiya-indeks", r"v_{\max}=\omega A", "ve maksimal teng omega a", None),
]

TXT = [
    ("birlik-yolgiz", "asosiy shkala (mm bo‘limli)", "(millimetr bo‘limli)", None),
    ("birlik-takrorsiz", "kilogramm (kg)", "kilogramm (kg)", "kilogramm (kilogramm)"),
    ("matn-mg", "og‘irlik kuchi mg", "kuchi mg", "milligramm"),
    ("matn-son-harf", "v = √(2gh)", "2 ge ha", None),
    ("matn-birlik", "2 m uzunlik, 3D model", "2 metr uzunlik, 3D model", None),
]


@pytest.fixture(scope="module")
def speech(sims):
    base = sims.page.url.split("/tests/")[0]
    page = sims.page.context.browser.new_page()   # o‘sha brauzer, yangi kontekst
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(f"{base}/lecture1.html")
    page.wait_for_function("() => window.YAF_TTS && YAF_TTS.tex2words && YAF_TTS.uzSpeech")
    yield page, errors
    page.close()


def _check(out, want, avoid):
    assert want in out, f"kutilgan «{want}», nutq: «{out}»"
    if avoid:
        assert avoid not in out, f"«{avoid}» bo‘lmasligi kerak, nutq: «{out}»"
    assert "⁢" not in out, f"ko‘rinmas ko‘paytma belgisi (U+2062) nutqda qolgan: «{out!r}»"


@pytest.mark.parametrize("name, tex, want, avoid", TEX, ids=[c[0] for c in TEX])
def test_formula_speech(speech, name, tex, want, avoid):
    page, _ = speech
    _check(page.evaluate("t => YAF_TTS.uzSpeech(YAF_TTS.tex2words(t, 'uz'))", tex), want, avoid)


@pytest.mark.parametrize("name, text, want, avoid", TXT, ids=[c[0] for c in TXT])
def test_text_speech(speech, name, text, want, avoid):
    page, _ = speech
    _check(page.evaluate("t => YAF_TTS.uzSpeech(t)", text), want, avoid)


@pytest.mark.parametrize("lang, want", [("ru", "x штрих равно x минус v t"), ("en", "x prime equals x minus v t")])
def test_other_languages(speech, lang, want):
    page, _ = speech
    assert page.evaluate("([t, l]) => YAF_TTS.tex2words(t, l)", [r"x^\prime=x-vt", lang]) == want
    out = page.evaluate("([t, l]) => YAF_TTS.tex2words(t, l)", [r"Q=cm\Delta T", lang])
    assert "⁢" not in out and " c m " in out, out


def test_no_page_errors(speech):
    _, errors = speech
    assert not errors, errors
