"""js/sims.js modellarini testlarda chaqirish va ekrandagi qiymatlarni etalon bilan solishtirish (test_sims_physics.py uchun).

Har bir model `YAF_SIMS[kalit].draw(canvas, P, dt)` orqali chiziladi va ekrandagi ko'rsatkichlar lug'atini qaytaradi.
Slayder qiymatlari foydalanuvchi interfeysidagi kabi uzatiladi: `log: true` slayderda P = 10^qiymat.

Brauzer: `BROWSER` muhit o'zgaruvchisi (chromium | firefox | webkit | msedge | chrome); berilmasa chromium, keyin
msedge, keyin chrome sinab ko'riladi. Brauzer yoki Playwright bo'lmasa testlar o'tkazib yuboriladi; CI da
`REQUIRE_BROWSER=1` — o'tkazib yuborish o'rniga xato.

Ruxsat etilgan xatolik (`close`):
  * ekranda ko'rsatilgan oxirgi xonaning yarmi (yaxlitlash xatosi);
  * qo'shimcha nisbiy 2·10⁻⁴ — modellarda ayrim konstantalar 4 xonali yaxlitlangan (g = 9,81; k = 8,988·10⁹; b = 2,898·10⁻³),
    etalon esa CODATA 2022 qiymatlari bilan hisoblanadi.
"""
import functools
import http.server
import os
import re
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
REQUIRE_BROWSER = os.environ.get("REQUIRE_BROWSER") == "1"

SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
NUM = re.compile(r"[−-]?\d+(?:,\d+)?(?:·10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?")

JS_RUN = r"""({key, over, steps, dt, texts}) => {
  const s = YAF_SIMS[key], P = {};
  s.params.forEach(p => { const v = (over && p.k in over) ? over[p.k] : p.v; P[p.k] = p.type === 'sel' ? v : (p.log ? 10 ** v : +v); });
  const cv = document.createElement('canvas'); cv.style.cssText = 'width:900px;height:480px;display:block'; document.body.appendChild(cv);
  const orig = CanvasRenderingContext2D.prototype.fillText, rec = [];
  if (texts) CanvasRenderingContext2D.prototype.fillText = function (t, x, y) { rec.push([String(t), x, y, this.textAlign]); return orig.apply(this, arguments); };
  let r;
  try { r = s.draw(cv, P, 0); for (let i = 0; i < steps; i++) r = s.draw(cv, P, dt); }
  finally { CanvasRenderingContext2D.prototype.fillText = orig; cv.remove(); }
  return { read: r || {}, texts: rec };
}"""


def parse_nums(text):
    """'1,23·10⁻⁴; −5,0' → [(1.23e-4, 2, -4), (-5.0, 1, 0)] — (qiymat, kasr xonalari, daraja)."""
    out = []
    for m in NUM.finditer(str(text)):
        t = m.group().replace("−", "-")
        mant, _, exp = t.partition("·10")
        e = int(exp.translate(SUP)) if exp else 0
        dec = len(mant.split(",")[1]) if "," in mant else 0
        out.append((float(mant.replace(",", ".")) * 10 ** e, dec, e))
    return out


class SimRunner:
    def __init__(self, page, errors):
        self.page, self.errors = page, errors
        self._params = {}

    def keys(self):
        return self.page.evaluate("() => Object.keys(YAF_SIMS)")

    def params(self, key):
        if key not in self._params:
            self._params[key] = self.page.evaluate(
                "k => YAF_SIMS[k].params.map(p => ({k: p.k, l: p.l, type: p.type || 'range', min: p.min, max: p.max, step: p.step, v: p.v, log: !!p.log, opts: p.opts || null}))", key)
        return self._params[key]

    def option(self, key, pk, prefix):
        """Tanlov (select) parametrining matni prefiks bo'yicha: option('photo', 'met', 'Seziy')."""
        p = next(p for p in self.params(key) if p["k"] == pk)
        hits = [o for o in p["opts"] if o.startswith(prefix)]
        assert len(hits) == 1, f"{key}.{pk}: '{prefix}' bo'yicha {len(hits)} ta variant: {p['opts']}"
        return hits[0]

    def run(self, key, steps=0, dt=0.02, texts=False, **over):
        for p in self.params(key):
            if p["type"] == "sel" and p["k"] in over and over[p["k"]] not in p["opts"]:
                over[p["k"]] = self.option(key, p["k"], over[p["k"]])
        res = self.page.evaluate(JS_RUN, {"key": key, "over": over, "steps": steps, "dt": dt, "texts": texts})
        return (res["read"], res["texts"]) if texts else res["read"]


def find(read, label):
    """Ko'rsatkichni nomi bo'yicha topadi: avval to'liq mos nom, keyin nomning bir qismi (yagona bo'lishi shart)."""
    if label in read:
        return read[label]
    hits = [k for k in read if label in k]
    assert len(hits) == 1, f"«{label}» bo'yicha {len(hits)} ta ko'rsatkich topildi: {list(read)}"
    return read[hits[0]]


def close(read, label, expected, idx=0, rel=2e-4, abs_=0.0):
    """Ekrandagi `label` ko'rsatkichining idx-sonini etalon `expected` bilan solishtiradi."""
    text = find(read, label)
    nums = parse_nums(text)
    assert len(nums) > idx, f"«{label}»: son topilmadi: {text!r}"
    v, dec, e = nums[idx]
    tol = 0.5 * 10 ** (-dec) * 10 ** e + rel * abs(expected) + abs_
    assert abs(v - expected) <= tol, f"«{label}» = {text!r}: kutilgan {expected:.6g} (±{tol:.2g}), farq {v - expected:.3g}"
    return v


# ---------------- pytest fixturelari ----------------
class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def _launch(pw):
    name = os.environ.get("BROWSER", "").strip().lower()
    errors = []
    for n in ([name] if name else ["chromium", "msedge", "chrome"]):
        try:
            if n in ("msedge", "chrome"):
                return pw.chromium.launch(channel=n)
            if n in ("chromium", "firefox", "webkit"):
                return getattr(pw, n).launch()
            errors.append(f"{n}: noma'lum brauzer")
        except Exception as e:  # brauzer o'rnatilmagan
            errors.append(f"{n}: {str(e).splitlines()[0]}")
    raise RuntimeError("; ".join(errors))


@pytest.fixture(scope="session")
def sims():
    """Repozitoriyani statik serverda ochib, tests/harness.html orqali YAF_SIMS ni chaqiruvchi yordamchi."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        if REQUIRE_BROWSER:
            raise
        pytest.skip("Playwright o'rnatilmagan (pip install playwright)")
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_Quiet, directory=str(ROOT)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    pw = sync_playwright().start()
    try:
        browser = _launch(pw)
    except Exception as e:
        pw.stop()
        httpd.shutdown()
        if REQUIRE_BROWSER:
            raise
        pytest.skip(f"Brauzer topilmadi: {e}")
    page = browser.new_page(viewport={"width": 1200, "height": 800})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(f"http://127.0.0.1:{httpd.server_address[1]}/tests/harness.html")
    page.wait_for_function("() => window.YAF_SIMS && Object.keys(window.YAF_SIMS).length >= 36")
    yield SimRunner(page, errors)
    browser.close()
    pw.stop()
    httpd.shutdown()
