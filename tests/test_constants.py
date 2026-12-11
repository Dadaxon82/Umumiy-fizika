"""Fizik konstantalar CODATA 2022 / SI 2019 qiymatlariga mosligi.

Manba fayllardagi (gen/*.py, js/*.js, *-modellari.html) daraja ko‘rinishidagi barcha sonlar topiladi:
  JS/Python:  6.674e-11      matn:  6,67·10⁻¹¹      LaTeX:  6{,}67\\cdot10^{-11}
Son biror konstantaga yaqin bo‘lsa (odatda ±1,5 %), uning mantissasi CODATA qiymatini xuddi shu xona aniqligigacha
yaxlitlaganga teng bo‘lishi shart: 6,67·10⁻¹¹ va 6,674·10⁻¹¹ to‘g‘ri, 6,62·10⁻³⁴ (h uchun) noto‘g‘ri — 6,63 bo‘lishi kerak.
Shuningdek R, u, mₚ, mₙ va Ridberg energiyasining o‘nli yozuvlari tekshiriladi.
"""
import re
from decimal import ROUND_HALF_UP, Decimal

from conftest import ROOT

# (nom, qiymat, nisbiy oyna) — CODATA 2022 (NIST, 2024), SI 2019 aniq qiymatlari, IAU 2012/2015 astronomik qiymatlar
CONST = [
    ("G", 6.67430e-11, .015), ("h", 6.62607015e-34, .015), ("ħ", 1.054571817e-34, .015),
    ("e", 1.602176634e-19, .015), ("k_B", 1.380649e-23, .015), ("N_A", 6.02214076e23, .015),
    ("ε₀", 8.8541878188e-12, .015), ("μ₀", 1.25663706127e-6, .015), ("1/(4πε₀)", 8.9875517862e9, .015),
    ("m_e", 9.1093837139e-31, .015), ("m_p", 1.67262192595e-27, .015), ("m_n", 1.67492750056e-27, .015),
    ("u", 1.66053906892e-27, .015), ("m_α", 6.6446573450e-27, .015), ("c", 2.99792458e8, .01),
    ("σ", 5.670374419e-8, .015), ("b (Vin)", 2.897771955e-3, .015), ("R∞", 1.0973731568157e7, .015),
    ("R_H", 1.09677583e7, .015), ("a₀", 5.29177210544e-11, .015), ("λ_C", 2.42631023538e-12, .015),
    ("e/m_e", 1.75882000838e11, .015), ("μ_B", 9.2740100657e-24, .015), ("F", 9.648533212e4, .005),
    ("M_Quyosh", 1.98892e30, .015), ("M_Yer", 5.9722e24, .015), ("AB (au)", 1.495978707e11, .015),
    ("yorug‘lik yili", 9.4607304725808e15, .015), ("parsek", 3.0856775814913673e16, .015),
    ("Loshmidt n₀", 2.686780111e25, .015), ("p_atm", 1.01325e5, .005),
]

SUPMAP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
RX = [
    re.compile(r"(?<![\w.#])(\d+(?:\.\d+)?)[eE]([+-]?\d+)(?![\w.])"),                         # 6.674e-11 (#0e2216 — hex rang, son emas)
    re.compile(r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*[·×]\s*10([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)"),            # 6,67·10⁻¹¹
    re.compile(r"(?<![\d.,}])(\d+(?:(?:\{,\}|[.,])\d+)?)\s*\\(?:cdot|times)\s*10\^\{?([+\-−]?\d+)\}?"),  # LaTeX
]
# o‘nli yozuvdagi konstantalar: (nom, qiymat, regex) — guruh 1 — son
DECIMAL = [
    ("R", 8.314462618, re.compile(r"\bR\w*\s*=\s*(8[.,]3\d*)")),
    ("u·c² (MeV)", 931.49410372, re.compile(r"(?<![\d.,])(931(?:[.,]\d+)?)\s*(?:MeV|МэВ)")),
    ("m_p·c² (MeV)", 938.27208943, re.compile(r"(?<![\d.,])(938(?:[.,]\d+)?)\s*(?:MeV|МэВ)")),
    ("m_n·c² (MeV)", 939.56542194, re.compile(r"(?<![\d.,])(939(?:[.,]\d+)?)\s*(?:MeV|МэВ)")),
    ("Ry (eV)", 13.605693123, re.compile(r"(?<![\d.,])(13[.,]6\d*)\s*eV")),
]

# Ataylab yoki boshqa kattalik sifatida ishlatilgan, tekshirilib tasdiqlangan yozuvlar: (fayl, matn, sabab)
ALLOW = [
    ("gen/labs_b.py", "1{,}0972\\cdot10^7",
     "vodorod spektri laboratoriyasi: namunaviy o‘lchashlardan topilgan regressiya qiyaligi (tajriba natijasi), jadval qiymati emas"),
]


def sources():
    files = sorted((ROOT / "gen").glob("*.py")) + sorted((ROOT / "js").glob("*.js")) + sorted(ROOT.glob("*-modellari.html"))
    for f in files:
        txt = f.read_text(encoding="utf-8")
        if f.suffix == ".py":
            txt = txt.replace("\\\\", "\\")  # Python satrlaridagi \\cdot → \cdot
        yield f, txt


def mantissa_ok(m_str, exp, ref):
    m = m_str.replace("{,}", ".").replace(",", ".")
    d = len(m.split(".")[1]) if "." in m else 0
    ref_m = Decimal(repr(ref)) / (Decimal(10) ** exp)
    expected = ref_m.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return Decimal(m) == expected, expected


def nearest(value):
    best = None
    for name, ref, tol in CONST:
        rel = abs(value / ref - 1)
        if rel < tol and (best is None or rel < best[3]):
            best = (name, ref, tol, rel)
    return best


def find_bad():
    bad = []
    for f, txt in sources():
        for rx in RX:
            for mt in rx.finditer(txt):
                m_str, e_str = mt.group(1), mt.group(2).translate(SUPMAP).replace("−", "-")
                try:
                    exp = int(e_str)
                    value = float(m_str.replace("{,}", ".").replace(",", ".")) * 10.0 ** exp
                except ValueError:
                    continue
                if value == 0:
                    continue
                hit = nearest(value)
                if not hit:
                    continue
                ok, expected = mantissa_ok(m_str, exp, hit[1])
                if not ok:
                    line = txt.count("\n", 0, mt.start()) + 1
                    bad.append((f.relative_to(ROOT).as_posix(), line, mt.group(0), hit[0], f"{expected}·10^{exp}"))
        for name, ref, rx in DECIMAL:
            for mt in rx.finditer(txt):
                m_str = mt.group(1)
                ok, expected = mantissa_ok(m_str, 0, ref)
                if not ok:
                    line = txt.count("\n", 0, mt.start()) + 1
                    bad.append((f.relative_to(ROOT).as_posix(), line, mt.group(0), name, str(expected)))
    allowed = {(a, b) for a, b, _ in ALLOW}
    return [b for b in bad if (b[0], b[2]) not in allowed]


def test_constants_match_codata():
    bad = find_bad()
    msg = "\n".join(f"{f}:{ln}: «{s}» — {name}, CODATA bo‘yicha {exp}" for f, ln, s, name, exp in bad)
    assert not bad, f"{len(bad)} ta konstanta CODATA 2022 ga mos emas:\n{msg}"


if __name__ == "__main__":
    for b in find_bad():
        print(b)
