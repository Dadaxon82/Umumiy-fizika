"""Fizik validatsiya: 36 ta 2D modelning (js/sims.js) ekrandagi natijalari mustaqil analitik etalon bilan solishtiriladi.

Etalon formulalar darslik nazariyasidan va standart darsliklardan (Halliday–Resnick–Walker; Young–Freedman;
OpenStax University Physics) olingan; konstantalar — CODATA 2022, spektral ma'lumot — NIST ASD. Erkin tushish
tezlanishi modellar e'lon qilgan qiymatda olinadi (interfeysda «g = 9,81 m/s²»). Ruxsat etilgan xatolik
simlib.close() da asoslangan. Ishga tushirish va brauzer tanlash: tests/README.md.
"""
import math

import numpy as np
import pytest

from simlib import NUM, close, find, parse_nums  # sims fixture'i conftest.py da ro‘yxatdan o‘tgan

COVERED = set()   # testlar tekshirgan modellar — oxirgi test 36 tasining hammasi qamralganini tasdiqlaydi


@pytest.fixture(autouse=True)
def _cover(request):
    key = request.node.originalname.removeprefix("test_")
    COVERED.add(ALIAS.get(key, key))


ALIAS = {"rolling": "rotation", "math_pendulum": "oscill", "physical_pendulum": "oscill", "spring_oscillator": "oscill",
         "gas_processes": "gas", "malus_brewster": "malus", "thin_lens": "lens", "photoeffect": "photo",
         "hydrogen_spectrum": "bohr", "franck_hertz": "franck", "decay_constants": "decay", "decay_statistics": "decay",
         "binding_energy": "binding", "induction_faraday": "induction", "vacdiode_laws": "vacdiode"}

g = 9.81
h, c, e, kB, NA, R = 6.62607015e-34, 299792458.0, 1.602176634e-19, 1.380649e-23, 6.02214076e23, 8.314462618
me, kC, mu0 = 9.1093837139e-31, 8.9875517862e9, 1.25663706127e-6
HC = h * c / e * 1e9          # 1239,84 eV·nm
R_H = 1.0967758340e7          # vodorod uchun Ridberg doimiysi (keltirilgan massa bilan), 1/m
b_wien, sigma = 2.897771955e-3, 5.670374419e-8
DAY, YEAR = 86400.0, 365.25 * 86400.0   # yil — Yuliy yili (IUPAC: a = 365,25 d)


def lab_num(option, name):
    """'Mis (E = 120 GPa)' → 120.0 (variant matnidagi kattalik)."""
    nums = parse_nums(option.split(name + " = ", 1)[1])
    return nums[0][0]


# ---------------- Mexanika ----------------
@pytest.mark.parametrize("L,res,step", [(23.47, "0,1", 0.1), (23.47, "0,05", 0.05), (7.82, "0,05", 0.05)])
def test_vernier(sims, L, res, step):
    """Nonius ko'rsatishi — o'lchanayotgan uzunlikka eng yaqin bo'lim: L_o'q = N + kΔ; farq ishorasi bilan (o'qish − haqiqiy)."""
    r = sims.run("vernier", L=L, res=res)
    rd = round(L / step) * step
    N = math.floor(rd + 1e-9)
    k = round((rd - N) / step)
    close(r, "Asosiy shkala", N)
    close(r, "Mos tushgan nonius", k)
    close(r, "N + k·Δ", N + k * step)
    close(r, "Asbob xatoligi", step)
    close(r, "Haqiqiy qiymatdan farq", N + k * step - L)
    assert abs(N + k * step - L) <= step / 2 + 1e-9


@pytest.mark.parametrize("x0,v0,a,t", [(0, 8, -2, 6), (-5, -3, 2, 5), (2, 4, 0, 3)])
def test_kinem(sims, x0, v0, a, t):
    r = sims.run("kinem", x0=x0, v0=v0, a=a, t=t)
    x = x0 + v0 * t + a * t * t / 2
    close(r, "x(t)", x)
    close(r, "v(t)", v0 + a * t)
    close(r, "Δx", x - x0)
    ts = -v0 / a if a else -1
    if 0 < ts < t:
        xs = v0 * ts + a * ts * ts / 2
        s = abs(xs) + abs((x - x0) - xs)
        close(r, "burilish", ts)
    else:
        s = abs(x - x0)
    close(r, "Bosib o", s)


@pytest.mark.parametrize("v0,al,h0,pl,gg,ph", [(20, 45, 0, "Yer", 9.81, 0), (30, 60, 10, "Mars", 3.71, 0), (12, 30, 25, "Oy", 1.62, 30)])
def test_projectile(sims, v0, al, h0, pl, gg, ph):
    r = sims.run("projectile", v0=v0, al=al, h0=h0, pl=pl, ph=ph)
    a = math.radians(al)
    vx, vy = v0 * math.cos(a), v0 * math.sin(a)
    T = (vy + math.sqrt(vy * vy + 2 * gg * h0)) / gg
    close(r, "Uchish vaqti", T)
    close(r, "Uchish uzoqligi", vx * T)
    close(r, "Maksimal balandlik", h0 + vy * vy / (2 * gg))
    close(r, "tushish tezligi", math.sqrt(v0 * v0 + 2 * gg * h0))
    close(r, "vₓ", vx)
    (x, dx, ex), (z, dz, ez) = parse_nums(find(r, "Tushish nuqtasi"))[:2]
    assert abs(math.hypot(x, z) - vx * T) <= 0.1 + 2e-4 * vx * T


@pytest.mark.parametrize("al,mu,m", [(30, 0.2, 1), (45, 0.5, 3), (10, 0.5, 2)])
def test_newton(sims, al, mu, m):
    r = sims.run("newton", al=al, mu=mu, m=m)
    a = math.radians(al)
    N, Fp = m * g * math.cos(a), m * g * math.sin(a)
    slides = math.tan(a) > mu
    close(r, "Tayanch reaksiyasi", N)
    close(r, "Qiya bo", Fp)
    close(r, "Ishqalanish kuchi", mu * N if slides else Fp)   # tinch holatda — tinchlikdagi ishqalanish = mg·sin α
    close(r, "Tezlanish a", g * (math.sin(a) - mu * math.cos(a)) if slides else 0.0)
    close(r, "Kritik burchak", math.degrees(math.atan(mu)))
    if slides:
        close(r, "Pastga yetish vaqti", math.sqrt(2 * 2 / (g * (math.sin(a) - mu * math.cos(a)))))


@pytest.mark.parametrize("F,L0,d,mat", [(100, 1.5, 0.5, "Po‘lat"), (200, 2, 1, "Mis"), (50, 0.8, 0.3, "Alyuminiy"), (20, 1, 2, "Qo‘rg‘oshin")])
def test_spring(sims, F, L0, d, mat):
    E = lab_num(sims.option("spring", "mat", mat), "E") * 1e9
    r = sims.run("spring", F=F, L0=L0, d=d, mat=mat)
    S = math.pi * (d * 1e-3) ** 2 / 4
    close(r, "Kesim yuzasi", S * 1e6)
    close(r, "Mexanik kuchlanish", F / S / 1e6)
    close(r, "Nisbiy deformatsiya", F / S / E)
    close(r, "Absolyut uzayish", F / S / E * L0 * 1e3)
    close(r, "Bikrlik", E * S / L0 / 1e3)


@pytest.mark.parametrize("F,l,b,hh,mat", [(10, 0.6, 15, 3, "Po‘lat"), (20, 0.8, 20, 5, "Alyuminiy"), (5, 0.4, 10, 2, "Mis")])
def test_beam(sims, F, l, b, hh, mat):
    E = lab_num(sims.option("beam", "mat", mat), "E") * 1e9
    r = sims.run("beam", F=F, l=l, b=b, hh=hh, mat=mat)
    I = b * hh ** 3 / 12                       # mm⁴
    f = F * l ** 3 / (48 * E * I * 1e-12)      # m: o'rtasidan yuklangan, ikki tayanchli sterjen
    close(r, "Inersiya momenti", I)
    close(r, "Egilish strelasi", f * 1e3)
    close(r, "Yung moduli", E / 1e9)
    close(r, "Bikrlik F/f", F / (f * 1e3))


@pytest.mark.parametrize("m1,m2,v1,v2,k", [(1, 2, 3, -1, 1), (2, 1, 2, -1, 0), (1.5, 0.5, 1, -2, 0.5), (0.4, 4, 4, 0, 1), (1, 2, -1, 2, 1)])
def test_collision(sims, m1, m2, v1, v2, k):
    """Markaziy to'qnashuv, tiklanish koeffitsiyenti k: u₁,₂ impuls saqlanishi va u₂ − u₁ = k(v₁ − v₂) dan.
    2-jism oldinda turadi, shuning uchun v₁ ≤ v₂ da to'qnashuv bo'lmaydi va tezliklar o'zgarmaydi."""
    r = sims.run("collision", m1=m1, m2=m2, v1=v1, v2=v2, k=k)
    M, p = m1 + m2, m1 * v1 + m2 * v2
    if v1 > v2:
        u1, u2 = (p - m2 * k * (v1 - v2)) / M, (p + m1 * k * (v1 - v2)) / M
    else:
        u1, u2 = v1, v2
    E0, E1 = (m1 * v1 ** 2 + m2 * v2 ** 2) / 2, (m1 * u1 ** 2 + m2 * u2 ** 2) / 2
    close(r, "u₁", u1)
    close(r, "u₂", u2)
    close(r, "Impuls p", p)
    close(r, "energiya: oldin", E0)
    close(r, "energiya: keyin", E1)
    close(r, "Ichki energiyaga", E0 - E1)
    assert E0 - E1 >= -1e-12


@pytest.mark.parametrize("sh,kk", [("Halqa", 1.0), ("Disk", 0.5), ("Shar", 0.4), ("Sferik qobiq", 2 / 3)])
@pytest.mark.parametrize("hgt,al", [(1, 20), (0.5, 45)])
def test_rolling(sims, sh, kk, hgt, al):
    r = sims.run("rotation", sh=sh, hgt=hgt, al=al)
    s = math.sin(math.radians(al))
    a = g * s / (1 + kk)
    close(r, "Tezlanish a", a)
    close(r, "Pastdagi tezlik", math.sqrt(2 * g * hgt / (1 + kk)))
    close(r, "Tushish vaqti", math.sqrt(2 * (hgt / s) / a))
    close(r, "Aylanma energiya ulushi", kk / (1 + kk))
    close(r, "I_c", kk * 1 * 0.1 ** 2)
    close(r, "Shteyner", (kk + 1) * 0.1 ** 2)


_GL_X, _GL_W = np.polynomial.legendre.leggauss(64)


def exact_period(T0, th0):
    """Katta amplitudali mayatnik davri: T = 2T₀K(k)/π, k = sin(θ₀/2); K(k) = ∫₀^{π/2} dφ/√(1 − k²sin²φ)
    64 nuqtali Gauss–Lejandr kvadraturasi bilan hisoblanadi (model AGM usulini ishlatadi — etalon undan mustaqil)."""
    phi = (_GL_X + 1) * math.pi / 4
    K = math.pi / 4 * float(np.sum(_GL_W / np.sqrt(1 - math.sin(th0 / 2) ** 2 * np.sin(phi) ** 2)))
    return T0 * 2 * K / math.pi


@pytest.mark.parametrize("L,A0", [(1, 10), (2.5, 5), (1, 60), (0.5, 45), (0.1, 30)])
def test_math_pendulum(sims, L, A0):
    r = sims.run("oscill", type="Matematik", L=L, A0=A0, b=0)
    T0 = 2 * math.pi * math.sqrt(L / g)
    close(r, "Davr T₀", T0)
    close(r, "Chastota ν", 1 / T0)
    close(r, "Siklik chastota", 2 * math.pi / T0)
    th0 = math.radians(A0)
    close(r, "katta amplituda, aniq", exact_period(T0, th0))
    close(r, "T ≈ T₀(1 + θ₀²/16)", T0 * (1 + th0 ** 2 / 16))
    close(r, "Keltirilgan uzunlik", L)
    close(r, "g = 4π", g)


@pytest.mark.parametrize("L,A0", [(1, 10), (1.5, 40)])
def test_physical_pendulum(sims, L, A0):
    """Uchidan osilgan bir jinsli sterjen: keltirilgan uzunlik 2L/3."""
    r = sims.run("oscill", type="Fizik", L=L, A0=A0, b=0)
    T0 = 2 * math.pi * math.sqrt(2 * L / 3 / g)
    close(r, "Davr T₀", T0)
    close(r, "Keltirilgan uzunlik", 2 * L / 3)
    close(r, "katta amplituda, aniq", exact_period(T0, math.radians(A0)))


@pytest.mark.parametrize("m,kk", [(0.5, 20), (2, 200), (0.05, 2)])
def test_spring_oscillator(sims, m, kk):
    r = sims.run("oscill", type="Prujinali", m=m, kk=kk, b=0)
    T0 = 2 * math.pi * math.sqrt(m / kk)
    close(r, "Davr T₀", T0)
    close(r, "Chastota ν", 1 / T0)


# ---------------- Molekulyar fizika va termodinamika ----------------
@pytest.mark.parametrize("gas,T", [("N₂", 300), ("H₂", 1000), ("CO₂", 2000), ("Xe", 100)])
def test_maxwell(sims, gas, T):
    M = lab_num(sims.option("maxwell", "gas", gas), "M") * 1e-3
    r = sims.run("maxwell", gas=gas, T=T)
    close(r, "Eng ehtimolli", math.sqrt(2 * R * T / M))
    close(r, "rtacha tezlik", math.sqrt(8 * R * T / (math.pi * M)))
    close(r, "rtacha kvadratik", math.sqrt(3 * R * T / M))
    close(r, "3kT/2, J", 1.5 * kB * T)
    close(r, "⟨E_k⟩, meV", 1.5 * kB * T / e * 1e3)


@pytest.mark.parametrize("pr", ["Izotermik", "Izobarik", "Izoxorik", "Adiabatik"])
@pytest.mark.parametrize("iopt,i", [("Bir", 3), ("Ikki", 5)])
def test_gas_processes(sims, pr, iopt, i):
    n, T1, x = 0.5, 300, 2
    r = sims.run("gas", pr=pr, i=iopt, n=n, T1=T1, x=x)
    V1 = 0.01
    p1, gam, Cv = n * R * T1 / V1, (i + 2) / i, i / 2 * R
    if pr == "Izotermik":
        V2, T2, p2, A = x * V1, T1, p1 / x, n * R * T1 * math.log(x)
    elif pr == "Izobarik":
        V2, T2, p2, A = x * V1, x * T1, p1, p1 * (x - 1) * V1
    elif pr == "Izoxorik":
        V2, T2, p2, A = V1, x * T1, x * p1, 0.0
    else:
        V2, T2, p2 = x * V1, T1 * x ** (1 - gam), p1 * x ** (-gam)
        A = n * Cv * (T1 - T2)
    dU = n * Cv * (T2 - T1)
    close(r, "p₁", p1 / 1e3)
    close(r, "V₂", V2 * 1e3)
    close(r, "p₂", p2 / 1e3)
    close(r, "T₂", T2)
    close(r, "Gaz bajargan ish", A, abs_=1e-9)
    close(r, "Ichki energiya", dU, abs_=1e-9)
    close(r, "Issiqlik miqdori", dU + A, abs_=1e-9)
    close(r, "γ", gam)


@pytest.mark.parametrize("mat", ["Alyuminiy", "Mis", "Temir", "Qo‘rg‘oshin"])
def test_calorimeter(sims, mat):
    c2 = lab_num(sims.option("calorimeter", "mat", mat), "c")
    m1, t1, m2, t2, Ck, cw = 0.2, 20, 0.1, 100, 40, 4186
    r = sims.run("calorimeter", mat=mat, m1=m1 * 1e3, t1=t1, m2=m2 * 1e3, t2=t2, Ck=Ck)
    a1, a2 = cw * m1 + Ck, c2 * m2
    th = (a1 * t1 + a2 * t2) / (a1 + a2)
    close(r, "Muvozanat temperaturasi", th)
    close(r, "Jism bergan issiqlik", a2 * (t2 - th))
    close(r, "Suv olgan issiqlik", cw * m1 * (th - t1))
    close(r, "Kalorimetr olgan", Ck * (th - t1))
    close(r, "c = (c_s", c2)


RHO_LIQ = {"Suv": 998.2, "Etil spirti": 789.3, "Glitserin": 1261.0, "Simob": 13546.0}   # 20 °C, kg/m³ (CRC Handbook)


@pytest.mark.parametrize("liq", list(RHO_LIQ))
@pytest.mark.parametrize("rr,d", [(0.5, 2), (1.5, 3)])
def test_capillary(sims, liq, rr, d):
    """Laplas (Δp = 2σ|cos θ|/r), Jyuren (h = 2σcosθ/(ρgr)) va Teyt (m = πdσ/g) formulalari; σ, θ — variant matnidagi qiymat.
    Model ichidagi zichlik Jyuren formulasidan teskari topiladi va 20 °C dagi ma'lumotnoma qiymati bilan solishtiriladi."""
    opt = sims.option("capillary", "liq", liq)
    sg, th = lab_num(opt, "σ"), math.radians(lab_num(opt, "θ"))
    r = sims.run("capillary", liq=liq, r=rr, d=d)
    close(r, "Laplas bosimi", 2 * sg * abs(math.cos(th)) / (rr * 1e-3))
    hh = parse_nums(find(r, "tarilish balandligi"))[0][0] * 1e-3
    rho = 2 * sg * math.cos(th) / (hh * g * rr * 1e-3)
    assert abs(rho - RHO_LIQ[liq]) / RHO_LIQ[liq] < 0.005, f"{liq}: Jyuren formulasidan ρ = {rho:.0f} kg/m³"
    close(r, "Tomchi massasi", math.pi * d * 1e-3 * sg / g * 1e6)


@pytest.mark.parametrize("body,liq,dip,V", [("Alyuminiy", "Suv", 100, 40), ("Temir", "Glitserin", 50, 80), ("Mis", "Kerosin", 100, 20), ("Shisha", "Sho‘r", 70, 60)])
def test_archimedes(sims, body, liq, dip, V):
    rb = lab_num(sims.option("archimedes", "body", body), "ρ")
    rl = lab_num(sims.option("archimedes", "liq", liq), "ρ")
    r = sims.run("archimedes", body=body, liq=liq, dip=dip, V=V)
    P1, FA = rb * V * 1e-6 * g, rl * V * 1e-6 * dip / 100 * g
    close(r, "Havodagi og", P1)
    close(r, "Arximed kuchi", FA)
    close(r, "Suyuqlikdagi og", P1 - FA)
    if dip == 100:
        close(r, "ρ_j = ρ_s", rb)


# ---------------- Elektr va magnetizm ----------------
@pytest.mark.parametrize("q1,q2,d,eps", [(5, -5, 10, 1), (3, 7, 5, 1), (-4, -2, 20, 81), (8, -2, 2, 2)])
def test_coulomb(sims, q1, q2, d, eps):
    r = sims.run("coulomb", q1=q1, q2=q2, d=d, eps=eps)
    k, Q1, Q2, dm = kC / eps, q1 * 1e-9, q2 * 1e-9, d / 100
    close(r, "Kulon kuchi", k * abs(Q1 * Q2) / dm ** 2)
    close(r, "rtadagi maydon", k * abs(Q1 - Q2) / (dm / 2) ** 2 / 1e3)
    close(r, "rtadagi potensial", k * (Q1 + Q2) / (dm / 2), abs_=1e-9)
    close(r, "energiyasi W", k * Q1 * Q2 / dm)
    kind = find(r, "Ta’sir turi")
    assert ("tort" in kind) == (q1 * q2 < 0), kind


@pytest.mark.parametrize("Cl,Rl,U0", [(2, 1, 12), (0.5, -0.5, 5), (3, 2, 24)])
def test_capacitor(sims, Cl, Rl, U0):
    r = sims.run("capacitor", C=Cl, R=Rl, U0=U0)
    C, Rr = 10 ** Cl * 1e-6, 10 ** Rl * 1e3
    close(r, "Vaqt doimiysi", Rr * C)
    close(r, "Zaryad q", C * U0 * 1e3)
    close(r, "Energiya W", C * U0 ** 2 / 2 * 1e3)
    close(r, "tok ε/R", U0 / Rr * 1e3)
    close(r, "ketma-ket / parallel", C / 2 * 1e6, idx=0)
    close(r, "ketma-ket / parallel", 2 * C * 1e6, idx=1)


@pytest.mark.parametrize("E,r_,R_", [(12, 1, 5), (4.5, 0.5, 0.5), (24, 5, 30)])
def test_circuit(sims, E, r_, R_):
    r = sims.run("circuit", E=E, r=r_, R=R_)
    I = E / (R_ + r_)
    close(r, "Tok kuchi I", I)
    close(r, "Tashqi kuchlanish", I * R_)
    close(r, "Tashqi quvvat", I * I * R_)
    close(r, "Maksimal quvvat", E * E / (4 * r_))
    close(r, "FIK", R_ / (R_ + r_))
    close(r, "Qisqa tutashuv", E / r_)


@pytest.mark.parametrize("E1,E2,R1,R2,R3", [(6, 6, 10, 20, 10), (12, 3, 5, 50, 20), (0, 9, 100, 10, 30)])
def test_kirchhoff(sims, E1, E2, R1, R2, R3):
    r = sims.run("kirchhoff", E1=E1, E2=E2, R1=R1, R2=R2, R3=R3)
    A = np.array([[1, 1, -1], [R1, 0, R3], [0, R2, R3]], float)
    I1, I2, I3 = np.linalg.solve(A, [0, E1, E2])
    close(r, "I₁, mA", I1 * 1e3)
    close(r, "I₂, mA", I2 * 1e3)
    close(r, "I₃, mA", I3 * 1e3)
    for lab in ("1-qoida", "2-qoida", "Quvvat balansi"):
        close(r, lab, 0.0, abs_=1e-9)


@pytest.mark.parametrize("Rx,R0,l1", [(120, 100, 50), (300, 100, 75), (20, 200, 9.1)])
def test_wheatstone(sims, Rx, R0, l1):
    r = sims.run("wheatstone", Rx=Rx, R0=R0, l1=l1)
    close(r, "l₁/l₂", l1 / (100 - l1))
    close(r, "(o‘lchangan)", R0 * l1 / (100 - l1))
    close(r, "Muvozanat nuqtasi", 100 * Rx / (Rx + R0))


def test_vacdiode_laws(sims):
    """Richardson–Deshman: j(T₂)/j(T₁) = (T₂/T₁)²·exp(−W/k·(1/T₂ − 1/T₁)); «3/2» qonuni: I(4U)/I(U) = 8."""
    kev = kB / e
    j1 = close(sims.run("vacdiode", U=80, T=2100), "Richardson", 6e5 * 2100 ** 2 * math.exp(-4.5 / (kev * 2100)), rel=0.01)
    j2 = close(sims.run("vacdiode", U=80, T=2500), "Richardson", 6e5 * 2500 ** 2 * math.exp(-4.5 / (kev * 2500)), rel=0.01)
    assert abs(j2 / j1 - (2500 / 2100) ** 2 * math.exp(-4.5 / kev * (1 / 2500 - 1 / 2100))) < 0.01 * j2 / j1
    i1 = parse_nums(find(sims.run("vacdiode", U=10, T=2500), "3/2"))[0][0]
    i4 = parse_nums(find(sims.run("vacdiode", U=40, T=2500), "3/2"))[0][0]
    assert abs(i4 / i1 - 8) < 0.01


@pytest.mark.parametrize("mode,I,r_,N", [("To‘g‘ri", 1.5, 5, 1), ("Doiraviy", 0.5, 8, 30), ("Tangens", 0.3, 10, 20)])
def test_bfield(sims, mode, I, r_, N):
    rr = sims.run("bfield", mode=mode, I=I, r=r_, N=N, Bh=26)
    B = mu0 * I / (2 * math.pi * r_ / 100) if mode.startswith("To") else mu0 * N * I / (2 * r_ / 100)
    close(rr, "Magnit induksiya B", B * 1e6)
    close(rr, "Lorens kuchi", e * 1e6 * B)
    if mode == "Tangens":
        close(rr, "Strelka og", math.degrees(math.atan(B / 26e-6)))
        close(rr, "B_g =", 26.0)
        close(rr, "Optimal", 2 * r_ / 100 * 26e-6 / (mu0 * N))


@pytest.mark.parametrize("v,N,B0,t", [(1, 300, 0.2, 0.05), (2, 600, 0.4, 0.035), (0.5, 100, 0.1, 0.18)])
def test_induction_faraday(sims, v, N, B0, t):
    """Magnit dipol halqaning o'qida: Φ(x) = B₀πa²/(1 + x²/a²)^{3/2}; ε = −N·dΦ/dt (Faradey qonuni)."""
    a, xR = 0.02, 0.1
    phi = lambda x: B0 * math.pi * a * a / (1 + (x / a) ** 2) ** 1.5
    r = sims.run("induction", v=v, N=N, B0=B0, steps=round(t / 0.005), dt=0.005)
    tm = close(r, "Vaqt t", min(t * min(1, 0.6 / v + 0.3), 2 * xR / v))   # model vaqti; animatsiya sekinlashtirilishi mumkin
    ks = min(1, 0.6 / v + 0.3)
    assert find(r, "Animatsiya tezligi").startswith("1×") == (ks >= 1)   # matn alifbo konvertoridan o‘tadi
    x, dx = -xR + v * tm, 1e-7
    emf = -N * v * (phi(x + dx) - phi(x - dx)) / (2 * dx)
    xs = np.linspace(-xR, xR, 400001)
    emax = np.max(np.abs(-N * v * np.gradient(phi(xs), xs)))
    close(r, "Oniy EYuK", emf, rel=0.002)    # t ekranda 3 xona bilan — undan kelib chiqadigan noaniqlik
    close(r, "Maksimal EYuK", emax)
    close(r, "Maksimal oqim", phi(0) * 1e3)
    close(r, "tish vaqti", 2 * xR / v)


@pytest.mark.parametrize("Ll,Cl,Rr", [(1, 0, 2), (0, -1, 10), (2, 2, 100), (1.5, 1, 0)])
def test_rlc(sims, Ll, Cl, Rr):
    r = sims.run("rlc", L=Ll, C=Cl, R=Rr)
    L, C = 10 ** Ll * 1e-3, 10 ** Cl * 1e-6
    T, w0, beta = 2 * math.pi * math.sqrt(L * C), 1 / math.sqrt(L * C), Rr / (2 * L)
    close(r, "Tomson formulasi", T * 1e3)
    close(r, "Xususiy chastota", 1 / T)
    close(r, "β = R/2L", beta)
    close(r, "lqin qarshiligi", math.sqrt(L / C))
    if Rr > 0:
        close(r, "Asllik Q", math.sqrt(L / C) / Rr)
    mode = find(r, "Rejim").lower()
    assert ("aperiod" in mode) == (beta > w0), mode


@pytest.mark.parametrize("f,R_,L,C,U", [(50, 40, 200, 100, 220), (35.6, 10, 200, 100, 100), (400, 150, 5, 20, 12)])
def test_ac(sims, f, R_, L, C, U):
    r = sims.run("ac", f=f, R=R_, L=L, C=C, U=U)
    w = 2 * math.pi * f
    XL, XC = w * L * 1e-3, 1 / (w * C * 1e-6)
    Z = math.hypot(R_, XL - XC)
    I, phi = U / Z, math.atan2(XL - XC, R_)
    close(r, "X_L", XL)
    close(r, "X_C", XC)
    close(r, "To‘la qarshilik", Z)
    close(r, "Tok I", I)
    close(r, "Faza siljishi", math.degrees(phi))
    close(r, "Quvvat koeffitsiyenti", math.cos(phi))
    close(r, "Aktiv quvvat", U * I * math.cos(phi))
    close(r, "Rezonans chastotasi", 1 / (2 * math.pi * math.sqrt(L * 1e-3 * C * 1e-6)))


# ---------------- Optika ----------------
@pytest.mark.parametrize("lam,d,L,b", [(600, 0.5, 1, 0.05), (450, 0.2, 2.5, 0.08), (700, 1, 0.5, 0.02)])
def test_young(sims, lam, d, L, b):
    r = sims.run("young", lam=lam, d=d, L=L, b=b)
    close(r, "Polosalar kengligi", lam * 1e-9 * L / (d * 1e-3) * 1e3)
    close(r, "Markaziy difraksion", 2 * lam * 1e-9 * L / (b * 1e-3) * 1e3)
    close(r, "polosalar soni", round(2 * d / b), abs_=0.5)


@pytest.mark.parametrize("lam,n,L", [(532, 300, 0.5), (650, 600, 1), (400, 1200, 0.3)])
def test_grating(sims, lam, n, L):
    r = sims.run("grating", lam=lam, n=n, L=L)
    d = 1e-3 / n
    s1 = lam * 1e-9 / d
    close(r, "Panjara davri", d * 1e6)
    close(r, "1-tartib burchagi", math.degrees(math.asin(s1)))
    if 2 * s1 <= 1:
        close(r, "2-tartib burchagi", math.degrees(math.asin(2 * s1)))
    close(r, "k_max", math.floor(d / (lam * 1e-9)))
    close(r, "1-tartib x₁", L * math.tan(math.asin(s1)) * 100)


def fresnel(n1, n2, th):
    ci = math.cos(th)
    st = n1 / n2 * math.sin(th)
    if st >= 1:
        return 1.0, 1.0
    ct = math.sqrt(1 - st * st)
    rs = (n1 * ci - n2 * ct) / (n1 * ci + n2 * ct)
    rp = (n2 * ci - n1 * ct) / (n2 * ci + n1 * ct)
    return rs * rs, rp * rp


@pytest.mark.parametrize("phi,n,th", [(30, 1.5, 56), (60, 1.33, 0), (90, 2.4, 70), (0, 1.8, 30)])
def test_malus_brewster(sims, phi, n, th):
    r = sims.run("malus", phi=phi, n=n, th=th)
    c2 = math.cos(math.radians(phi)) ** 2
    Rs, Rp = fresnel(1.0, n, math.radians(th))
    close(r, "I / I₀", c2, abs_=1e-9)
    close(r, "Tabiiy yorug", c2 / 2, abs_=1e-9)
    close(r, "Bryuster burchagi", math.degrees(math.atan(n)))
    close(r, "R_s(θ)", Rs)
    close(r, "R_p(θ)", Rp, abs_=1e-9)
    close(r, "qutblanish darajasi", (Rs - Rp) / (Rs + Rp), abs_=1e-9)


@pytest.mark.parametrize("f,d,hb", [(15, 40, 3), (10, 5, 2), (-20, 30, 4), (20, 30, 1)])
def test_thin_lens(sims, f, d, hb):
    r = sims.run("lens", f=f, d=d, hb=hb)
    dp = f * d / (d - f)
    G = -dp / d
    close(r, "Tasvirgacha masofa", dp)
    close(r, "kattalashtirish", G)
    close(r, "Tasvir balandligi", G * hb)
    close(r, "Optik kuch", 100 / f)
    kind = find(r, "Tasvir")
    assert ("haqiqiy" in kind) == (dp > 0) and ("mavhum" in kind) == (dp < 0), kind
    assert ("teskari" in kind) == (G < 0), kind


@pytest.mark.parametrize("n1,n2,th", [(1, 1.5, 40), (1.5, 1, 30), (1.5, 1, 60), (1.33, 2.4, 70)])
def test_snell(sims, n1, n2, th):
    r = sims.run("snell", n1=n1, n2=n2, th=th)
    s2 = n1 / n2 * math.sin(math.radians(th))
    Rs, Rp = fresnel(n1, n2, math.radians(th))
    if s2 < 1:
        close(r, "Sinish burchagi", math.degrees(math.asin(s2)))
    else:
        assert not parse_nums(find(r, "Sinish burchagi")), "to‘la ichki qaytishda sinish burchagi bo‘lmasligi kerak"
    close(r, "Nisbiy sindirish", n2 / n1)
    if n1 > n2:
        close(r, "Kritik burchak", math.degrees(math.asin(n2 / n1)))
    close(r, "Qaytish koeffitsiyenti R", (Rs + Rp) / 2)
    close(r, "2-muhitda", c / n2 / 1e8)


def planck(lam, T):
    return 2 * h * c * c / lam ** 5 / np.expm1(h * c / (lam * kB * T))


@pytest.mark.parametrize("T", [1000, 3000, 5800, 10000])
def test_planck(sims, T):
    r, texts = sims.run("planck", T=T, texts=True)
    close(r, "Vin qonuni", b_wien / T * 1e9)
    close(r, "Stefan", sigma * T ** 4 / 1e6)
    lam = np.linspace(380e-9, 760e-9, 4001)          # ko‘rinadigan soha ma’ruzalardagi ta’rif bo‘yicha: 380–760 nm
    frac = np.trapezoid(planck(lam, T), lam) * math.pi / (sigma * T ** 4)
    close(r, "Ko‘rinadigan sohadagi ulush", frac, rel=0.01)
    # Grafik o'qi «B_λ, kW/(sr·m²·nm)»: o'q belgilari (o'ngga tekislangan sonlar) eng baland egri chiziq maksimumiga mos bo'lishi kerak
    T3 = 1.25 * T
    bmax = planck(b_wien / T3, T3) * 1e-12            # W/(sr·m³) → kW/(sr·m²·nm)
    assert "B_λ, kW/(sr·m²·nm)" in [t for t, *_ in texts]
    yticks = [parse_nums(t)[0][0] for t, x, y, al in texts if al == "right" and NUM.fullmatch(t)]
    assert len(yticks) >= 3, texts
    ytop = max(yticks)
    assert 0.3 * bmax <= ytop <= 1.2 * bmax, f"y o'qining eng katta belgisi {ytop:g}, kutilgan ~{bmax:.3g} kW/(sr·m²·nm)"


@pytest.mark.parametrize("lam,met", [(400, "Kaliy"), (250, "Rux"), (600, "Seziy"), (550, "Kaliy"), (200, "Platina")])
def test_photoeffect(sims, lam, met):
    A = lab_num(sims.option("photo", "met", met), "A")
    r = sims.run("photo", lam=lam, met=met, U=-5)
    E = HC / lam
    Uz = max(0.0, E - A)
    close(r, "Foton energiyasi", E)
    close(r, "Chastota ν", c / (lam * 1e-9) / 1e14)
    close(r, "Qizil chegara", HC / A)
    close(r, "Tormozlovchi kuchlanish", Uz, abs_=1e-9)
    close(r, "E_k,max", Uz, abs_=1e-9)
    close(r, "v_max", math.sqrt(2 * Uz * e / me) / 1e3, abs_=1e-9)
    if Uz < 5:   # U = −5 V tormozlovchi kuchlanish U_z dan katta — fototok nolga teng
        close(r, "Fototok", 0.0, abs_=1e-9)


@pytest.mark.parametrize("I1,I2,x,al", [(100, 25, 1, 0), (300, 50, 0.7, 30), (40, 160, 1.5, 60)])
def test_photometry(sims, I1, I2, x, al):
    r = sims.run("photometry", I1=I1, I2=I2, x=x, al=al)
    D, ca = 2.0, math.cos(math.radians(al))
    xs = D / (1 + math.sqrt(I2 / I1))
    close(r, "E₁ = I₁cos", I1 * ca / x ** 2)
    close(r, "E₂ = I₂cos", I2 * ca / (D - x) ** 2)
    close(r, "Muvozanat nuqtasi", xs)
    close(r, "I₂/I₁", I2 / I1)
    close(r, "To‘la oqim", 4 * math.pi * I1)


# ---------------- Atom va yadro fizikasi ----------------
@pytest.mark.parametrize("nl,nu,ser", [(1, 2, "Layman"), (2, 3, "Balmer"), (3, 4, "Pashen"), (2, 7, "Balmer"), (4, 5, "Brekett")])
def test_hydrogen_spectrum(sims, nl, nu, ser):
    """Vodorod atomi (keltirilgan massa bilan): 1/λ = R_H(1/n₁² − 1/n₂²); E = hc/λ — ikkalasi bir xil foton uchun."""
    r = sims.run("bohr", nl=nl, nu=nu)
    inv = R_H * (1 / nl ** 2 - 1 / nu ** 2)
    assert ser in find(r, "Seriya")
    close(r, "To‘lqin uzunligi", 1e9 / inv)
    close(r, "Foton energiyasi", h * c * inv / e)
    close(r, "Chastota ν", c * inv / 1e14)
    close(r, "Orbita radiusi", 0.0529177 * nu ** 2)
    close(r, "ionlanish energiyasi", h * c * R_H / e / nu ** 2)


def test_franck_hertz(sims):
    """Simob atomining 6s6p ³P₁ sathi: 39 412,300 sm⁻¹ (NIST ASD) → E₁ = 4,8865 eV, λ(vakuum) = 253,728 nm."""
    E1, lam = 39412.300e2 * HC * 1e-9, 1e9 / 39412.300e2
    r = sims.run("franck", U=12)
    close(r, "qo‘zg‘alish energiyasi", E1)
    close(r, "ΔU", E1)
    close(r, "Nurlanish λ", lam)


def _half_life(opt):
    v = lab_num(opt, "T½")
    return v * (DAY if "sutka" in opt else YEAR)


@pytest.mark.parametrize("iso,M", [("Yod-131", 131), ("Radon-222", 222), ("Kobalt-60", 60), ("Seziy-137", 137), ("Radiy-226", 226), ("Uglerod-14", 14)])
def test_decay_constants(sims, iso, M):
    T = _half_life(sims.option("decay", "iso", iso))
    lam = math.log(2) / T
    r = sims.run("decay", iso=iso)
    close(r, "Yemirilish doimiysi", lam, rel=1e-3)   # yil uzunligi ta'rifidagi farq (365,25 / 365,2422 d) ≤ 2·10⁻⁵
    close(r, "rtacha yashash vaqti", 1 / math.log(2))
    close(r, "1 mkg izotop aktivligi", lam * 1e-6 / M * NA, rel=1e-3)


def test_decay_statistics(sims):
    """Monte-Karlo yemirilish: t = T½ da qolgan yadrolar soni binomial taqsimotga bo'ysunishi kerak (N₀ = 900, p = 1/2)."""
    N0, runs = 900, 40
    model, theory = [], set()
    for _ in range(runs):
        th, mo = [v for v, _, _ in parse_nums(find(sims.run("decay", N0=N0, sp=1, steps=50, dt=0.02), "Qolgan yadrolar"))[:2]]
        theory.add(th)
        model.append(mo)
    assert theory == {N0 / 2}
    mean, var = np.mean(model), np.var(model, ddof=1)
    assert abs(mean - N0 / 2) < 5 * math.sqrt(N0 * 0.25 / runs), f"o'rtacha {mean}"
    assert 0.35 < var / (N0 * 0.25) < 2.0, f"dispersiya {var:.1f}, kutilgan {N0 * 0.25}"


@pytest.mark.parametrize("A,ref", [(56, 8.7903), (120, 8.5045), (208, 7.8675), (238, 7.5701)])
def test_binding_energy(sims, A, ref):
    """Tomchi modeli formulasi A ≥ 40 da AME2020 tajriba qiymatlaridan ~1,5 % dan kam farq qiladi."""
    r = sims.run("binding", A=A)
    ba = close(r, "E_bog‘/A", ref, rel=0.015)
    close(r, "To‘liq bog‘lanish energiyasi", ba * A, rel=2e-3)
    close(r, "Massa defekti", ba * A / 931.49410372, rel=2e-3)
    q = parse_nums(find(r, "bo‘linishida"))[0][0]
    assert 180 <= q <= 215, q


def test_all_sims_covered(sims):
    """Har bir 2D model (YAF_SIMS) kamida bitta etalon test bilan tekshirilgan; sahifada JavaScript xatosi yo'q."""
    keys = set(sims.keys())
    assert len(keys) == 36, sorted(keys)
    assert keys <= COVERED, f"etalon testi yo'q modellar: {sorted(keys - COVERED)}"
    assert not sims.errors, sims.errors
