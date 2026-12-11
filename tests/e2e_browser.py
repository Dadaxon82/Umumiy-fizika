"""Brauzerdagi uchdan-uchga (E2E) tekshiruv: Playwright + haqiqiy brauzer.

Ishga tushirish (repozitoriya ildizidan):
    python tests/e2e_browser.py --browser msedge                  # tizimdagi Microsoft Edge
    python tests/e2e_browser.py --browser chromium firefox webkit # avval: python -m playwright install
    python tests/e2e_browser.py --axe axe.min.js                  # qo‘shimcha: axe-core bilan WCAG tekshiruvi

Tekshiruvlar:
  pages       har bir HTML sahifa xatosiz yuklanadi: console.error, sahifa istisnosi, 4xx/5xx javob yo‘q;
  tts         o‘zbekcha sahifalardagi nutq matnlari (YAF_TTS.items) uchun MP3 manifestda bor; nutq matnida
              o‘qib bo‘lmaydigan belgilar (LaTeX qoldig‘i, yunon harfi, daraja belgisi) qolmagan;
  sims        36 ta 2D simulyator standart, eng kichik va eng katta parametrlarda chekli natija beradi (NaN/∞ yo‘q),
              shuningdek kadr tezligiga bog‘liqlik (30 va 120 kadr/s) o‘lchanadi;
  models      3D model sahifalarida WebGL konteksti yaratiladi;
  bridge      ma’ruza ichidagi 3D iframe «ping → ready» ko‘prigi ishlaydi;
  audio       bir vaqtda faqat bitta ovoz: sahifani o‘qish paytida namoyish boshlansa, oldingi ovoz to‘xtaydi;
  responsive  360 px dan 3840 px gacha kengliklarda gorizontal toshib ketish yo‘q;
  axe         (ixtiyoriy) axe-core: WCAG 2.0/2.1/2.2 A va AA qoidalari bo‘yicha buzilishlar.
Natija --out papkasiga <brauzer>.json bo‘lib yoziladi; muvaffaqiyatsiz tekshiruv bo‘lsa chiqish kodi 1.
"""
import argparse
import functools
import http.server
import json
import re
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEY_PAGES = ["index.html", "lecture1.html", "lecture12.html", "lecture26.html", "laboratoriya.html", "lab1.html",
             "simulyatorlar.html", "baholash.html", "glossariy.html", "mustaqil.html", "vositalar.html",
             "koinot-modellari.html"]
VIEWPORTS = [(360, 740), (375, 812), (768, 1024), (1366, 768), (1920, 1080), (3840, 2160)]
HARD_RESIDUE = re.compile(r"[\\{}^_$α-ωΑ-Ω⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺₀₁₂₃₄₅₆₇₈₉½¼¾⅓⅔]")
# nutq matnida ruxsat etilgan belgilar: lotin va kirill harflari, raqamlar (TTS ularni o‘zi o‘qiydi), tinish belgilari
OTHER_SYMBOL = re.compile(r"[^A-Za-z0-9\s.,;:!?'‘’ʻ`\"«»“”()\-–—/…ЁёА-Яа-яЎўҚқҒғҲҳ]")


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript",
                      ".wasm": "application/wasm", ".webp": "image/webp"}

    def log_message(self, *args):
        pass

    def translate_path(self, path):
        # GitHub Pages loyiha sayti /Umumiy-fizika/ ostida ishlaydi; 404.html shu mutlaq yo‘llardan foydalanadi
        if path.startswith(PREFIX):
            path = "/" + path[len(PREFIX):]
        return super().translate_path(path)


PREFIX = "/Umumiy-fizika/"


class QuietServer(http.server.ThreadingHTTPServer):
    daemon_threads = True
    # Standart navbat (5) protsessor band bo‘lganda to‘lib qoladi va Windows yangi ulanishni rad etadi (ERR_CONNECTION_REFUSED)
    request_queue_size = 128

    def handle_error(self, request, client_address):
        if isinstance(sys.exc_info()[1], ConnectionError):
            return  # brauzer sahifa yopilganda so‘rovni uzdi — bu server xatosi emas
        super().handle_error(request, client_address)


def serve(root):
    srv = QuietServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_port}{PREFIX}"


def pages():
    return sorted(p.name for p in ROOT.glob("*.html") if not p.name.startswith("_"))


REFRESH_RE = re.compile(r'<meta http-equiv="refresh" content="\d+;\s*url=([^"]+)"', re.I)


def redirect_target(name):
    """Yo‘naltiruvchi sahifa (meta refresh) bo‘lsa — manzil sahifa nomi, aks holda None."""
    m = REFRESH_RE.search((ROOT / name).read_text(encoding="utf-8", errors="replace"))
    return m.group(1) if m else None


def launch(pw, name):
    if name == "msedge":
        return pw.chromium.launch(channel="msedge", args=["--autoplay-policy=no-user-gesture-required"])
    if name == "chromium":
        return pw.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    if name == "firefox":
        return pw.firefox.launch(firefox_user_prefs={"media.autoplay.default": 0})
    return pw.webkit.launch()


def mp3_router(sample):
    def handle(route):
        local = ROOT / "audio" / "uz" / route.request.url.rsplit("/", 1)[-1].split("?")[0]
        if local.exists():
            route.fulfill(path=str(local), content_type="audio/mpeg")
        elif sample:
            route.fulfill(path=str(sample), content_type="audio/mpeg")
        else:
            route.continue_()
    return handle


class Watch:
    """Sahifadagi xatolarni yig‘adi."""

    def __init__(self, page, base):
        self.console, self.errors, self.bad, self.external = [], [], [], set()
        page.on("console", lambda m: m.type == "error" and self.console.append(m.text[:300]))
        page.on("pageerror", lambda e: self.errors.append(str(e)[:300]))
        page.on("response", self._resp)
        page.on("requestfailed", lambda r: self._local(r.url) and self.bad.append(f"FAILED {r.url}"))
        self.base = base

    def _local(self, url):
        return url.split("/")[2:3] == self.base.split("/")[2:3]

    def _resp(self, r):
        if not r.url.startswith(("http:", "https:")):
            return
        if not self._local(r.url):
            self.external.add(r.url.split("/")[2])
        elif r.status >= 400:
            self.bad.append(f"{r.status} {r.url[len(self.base):] if r.url.startswith(self.base) else r.url}")


SPEECH_JS = "() => window.YAF_TTS ? YAF_TTS.items().map(o => [o.h, o.t]) : null"

SIMS_JS = r"""async () => {
  const S = window.YAF_SIMS; if (!S) return {error: 'YAF_SIMS topilmadi'};
  const BAD = /NaN|Infinity|undefined|null/;
  const val = (p, w) => { if (p.type === 'sel') return w === 'min' ? p.opts[0] : w === 'max' ? p.opts[p.opts.length - 1] : p.v;
    const v = w === 'min' ? p.min : w === 'max' ? p.max : p.v; return p.log ? 10 ** v : v; };
  const mk = () => { const c = document.createElement('canvas'); c.style.cssText = 'width:640px;height:400px;position:fixed;left:-9999px';
    c.width = 640; c.height = 400; document.body.appendChild(c); return c; };
  const num = s => { const m = String(s).replace(/−/g, '-').match(/-?\d+(?:[.,]\d+)?(?:\s*[·×]\s*10([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+))?/);
    if (!m) return null; let x = parseFloat(m[0].replace(',', '.'));
    if (m[1]) { const e = m[1].replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]/g, c => '0123456789-+'['⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺'.indexOf(c)]); x *= 10 ** +e; } return x; };
  const run = (sim, P, frames, dt) => { const c = mk(); let r = null, err = null;
    try { r = sim.draw(c, P, 0); for (let i = 0; i < frames; i++) r = sim.draw(c, P, dt); } catch (e) { err = String(e); }
    c.remove(); return {r, err}; };
  const out = {};
  for (const [key, sim] of Object.entries(S)) {
    const def = Object.fromEntries(sim.params.map(p => [p.k, val(p, 'v')]));
    const sets = [['standart', def]];
    for (const w of ['min', 'max']) sets.push([`hammasi ${w}`, Object.fromEntries(sim.params.map(p => [p.k, val(p, w)]))]);
    for (const p of sim.params) for (const w of ['min', 'max']) sets.push([`${p.k}=${w}`, {...def, [p.k]: val(p, w)}]);
    const fails = []; let readout = null;
    for (const [name, P] of sets) {
      const {r, err} = run(sim, P, sim.anim ? 120 : 0, 1 / 60);
      if (name === 'standart') readout = r;
      if (err) fails.push(`${name}: istisno ${err}`);
      else for (const [k, v] of Object.entries(r || {})) if (BAD.test(String(v))) fails.push(`${name}: «${k}» = ${v}`);
    }
    let fps = null;
    if (sim.anim) { const a = run(sim, def, 60, 1 / 30).r || {}, b = run(sim, def, 240, 1 / 120).r || {}; fps = {};
      for (const k of Object.keys(a)) { const x = num(a[k]), y = num(b[k]); if (x !== null && y !== null && (x || y))
        fps[k] = {fps30: a[k], fps120: b[k], rel: Math.abs(x - y) / Math.max(Math.abs(x), Math.abs(y))}; } }
    out[key] = {title: sim.title, anim: !!sim.anim, stat: !!sim.stat, readout, fails, fps};
  }
  return out;
}"""

# sahifa o‘zi yaratgan kontekst turini yozib boradi: getContext('webgl2') ni test chaqirsa, kontekstsiz canvasda yangisi yaratilib qolardi
CTX_INIT = r"""(() => { const g = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function (t, ...a) { const r = g.call(this, t, ...a); if (r && !this.__ctx) this.__ctx = t; return r; }; })();"""

# KaTeX throwOnError:false bilan chaqiriladi: xato formula konsolga chiqmaydi, .katex-error bo‘lib chiziladi
KATEX_JS = r"""() => ({n: document.querySelectorAll('.katex').length,
  err: [...document.querySelectorAll('.katex-error')].slice(0, 5).map(e => (e.getAttribute('title') || '') + ' | ' + e.textContent.slice(0, 80)),
  nerr: document.querySelectorAll('.katex-error').length,
  raw: [...document.querySelectorAll('main p, main li, main td, main h2, main h3, main dd')].filter(e => /\\\(|\\\)|\$\$/.test(e.textContent)).length})"""

MODEL_JS = r"""() => { const cs = [...document.querySelectorAll('canvas')];
  const c = cs.find(x => /webgl/.test(x.__ctx || '')); if (!c) return {canvas: cs.length, webgl: false};
  const gl = c.getContext(c.__ctx); c.setAttribute('data-e2e-gl', '');
  return {canvas: cs.length, webgl: !!gl && !gl.isContextLost(), type: c.__ctx, w: c.width, h: c.height}; }"""

# WebGL konteksti yo‘qolsa (GPU drayveri qayta ishga tushsa va h.k.) model tiklanishi kerak (three.js hodisalari)
CTXLOSS_JS = r"""async () => { const wait = ms => new Promise(r => setTimeout(r, ms));
  const c = document.querySelector('canvas[data-e2e-gl]'); if (!c) return {ok: false, why: 'WebGL canvas yo‘q'};
  const gl = c.getContext(c.__ctx), ext = gl.getExtension('WEBGL_lose_context');
  if (!ext) return {ok: null, why: 'WEBGL_lose_context kengaytmasi yo‘q'};
  const lost = new Promise(r => c.addEventListener('webglcontextlost', () => r(true), {once: true}));
  ext.loseContext(); const wasLost = await Promise.race([lost, wait(2000).then(() => false)]);
  await wait(300);   // tiklashga ruxsat hodisa ishlovchilari (three.js preventDefault) tugagandan keyin beriladi
  const back = new Promise(r => c.addEventListener('webglcontextrestored', () => r(true), {once: true}));
  ext.restoreContext(); const restored = await Promise.race([back, wait(3000).then(() => false)]);
  await wait(1000);
  return {ok: wasLost && restored && !gl.isContextLost(), lost: wasLost, restored, sel: c.id ? '#' + c.id : 'canvas'}; }"""

# o‘zi boshlanadigan harakat to‘xtatiladi (WCAG 2.2.2), «Harakatni kamaytirish» da model to‘xtatilgan holda ochiladi
MOTION_JS = r"""async (reduce) => { const wait = ms => new Promise(r => setTimeout(r, ms));
  const b = document.querySelector('.sim-box[data-sim="' + window.__simKey + '"]'); if (!b) return {ok: false, why: 'model yo‘q'};
  b.scrollIntoView({block: 'center'}); await wait(500);
  const pb = b.querySelector('[data-pause]'), cv = b.querySelector('canvas'), snap = () => cv.toDataURL();
  if (!pb) return {ok: false, why: 'Pauza tugmasi yo‘q'};
  // ba’zi modellarda kadr sikl oxirida ataylab to‘xtab turadi (induction: o‘tish 0,2 s + 0,4 s pauza), shuning uchun
  // «o‘zgardi» 1,5 s gacha har 100 ms da tekshiriladi
  const changed = async (ref, ms) => { const end = performance.now() + ms; while (performance.now() < end) { await wait(100); if (snap() !== ref) return true; } return false; };
  const r = {label0: pb.textContent};
  if (reduce) { const a = snap(); await wait(800); r.still = snap() === a; r.ok = r.still && /Davom|Давом/.test(r.label0); return r; }
  r.moving = await changed(snap(), 1500);
  pb.click(); await wait(200); const p = snap(); await wait(800); r.pausedStill = snap() === p; r.label1 = pb.textContent;
  pb.click(); r.resumed = await changed(p, 1500);
  r.ok = r.moving && r.pausedStill && r.resumed && r.label0 !== r.label1; return r; }"""

# faqat «namoyish» tugmasi (data-tour3d) bor 3D bloklar ko‘prik orqali boshqariladi
BRIDGE_SEL = "[...document.querySelectorAll('.sim3d')].filter(b => b.querySelector('[data-tour3d]')).map(b => b.querySelector('iframe')).filter(Boolean)"
BRIDGE_JS = r"""async (i) => { const f = """ + BRIDGE_SEL + r"""[i]; if (!f) return null;
  f.scrollIntoView(); const src = f.getAttribute('src');
  const ok = await new Promise(res => { let n = 0;
    const on = e => { if (e.source === f.contentWindow && e.data && e.data.k3d === 'ready') { removeEventListener('message', on); clearInterval(t); res(true); } };
    addEventListener('message', on);
    const t = setInterval(() => { try { f.contentWindow.postMessage({k3d: 'ping'}, location.origin); } catch (e) {}
      if (++n > 80) { clearInterval(t); removeEventListener('message', on); res(false); } }, 250); });
  return {src, ok}; }"""

AUDIO_INIT = r"""(() => { window.__media = new Set(); window.__speak = 0;
  const play = HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play = function () { window.__media.add(this); return play.apply(this, arguments); };
  if (window.speechSynthesis) { const sp = speechSynthesis.speak.bind(speechSynthesis);
    speechSynthesis.speak = u => { window.__speak++; return sp(u); }; } })();"""

AUDIO_STATE = r"""() => ({media: [...window.__media].filter(a => !a.paused && !a.ended).length,
  speaking: !!(window.speechSynthesis && speechSynthesis.speaking), utterances: window.__speak})"""

OVERFLOW_JS = r"""() => { const W = document.documentElement.clientWidth, sw = document.documentElement.scrollWidth;
  const wide = sw > W + 1 ? [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect();
    return r.right > W + 1 && r.width > 0 && getComputedStyle(e).position !== 'fixed'; }).slice(0, 5)
    .map(e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : '')) : [];
  return {W, sw, wide}; }"""

# Layout shift (CLS): Lighthouse hamma siljishni hisoblaydi, shuning uchun hadRecentInput ham qo‘shiladi
LS_INIT = r"""(() => { window.__cls = 0; window.__clsSrc = [];
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) { window.__cls += e.value;
    if (e.value > 0.01) window.__clsSrc.push([+e.value.toFixed(3), (e.sources || []).map(x => x.node && x.node.className ? String(x.node.className).split(' ')[0] : '?').join(',')]); } })
    .observe({type: 'layout-shift', buffered: true}); } catch (e) { window.__cls = null; } })();"""

AXE_JS = r"""async () => { const r = await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']},
  resultTypes: ['violations']});
  return {version: axe.version, violations: r.violations.map(v => ({id: v.id, impact: v.impact, help: v.help, n: v.nodes.length,
    nodes: v.nodes.slice(0, 4).map(n => n.target.join(' '))}))}; }"""

# O‘z-o‘zini tekshirish testi: hammasi to‘g‘ri → 100 %, hammasi noto‘g‘ri → 0 %, qisman → «javob berilgan 3/n», tozalash.
QUIZ_JS = r"""() => [...document.querySelectorAll('.quiz')].map(qz => {
  const qs = [...qz.querySelectorAll('.q')], n = qs.length, res = qz.querySelector('.quiz-result');
  const pick = f => qs.forEach((q, i) => { const ins = q.querySelectorAll('input'), v = f(+q.dataset.a, i, ins.length);
    if (v !== null) ins[v].click(); });
  const check = () => { qz.querySelector('[data-check]').click(); return res.textContent; };
  const reset = () => qz.querySelector('[data-reset-quiz]').click();
  const cls = c => qs.every(q => q.classList.contains(c));
  pick(a => a); const all = check(), allRight = cls('right');
  reset(); const cleared = !qz.querySelector('input:checked') && res.textContent === '' && !qs.some(q => q.matches('.right,.wrong'));
  pick((a, i, k) => (a + 1) % k); const wrong = check(), allWrong = cls('wrong');
  reset(); pick((a, i) => i < 3 ? a : null); const part = check(); reset();
  return {n, all, allRight, cleared, wrong, allWrong, part};
})"""

# Klaviatura fokusi: element ko‘rinadi, fokus belgisi bor (outline yoki box-shadow) va boshqa element bilan to‘liq yopilmagan
# (WCAG 2.1.1, 2.4.7, 2.4.11). iframe ichidagi fokus o‘sha hujjatning o‘zida tekshirilmaydi.
FOCUS_JS = r"""async () => {
  const e = document.activeElement;
  if (!e || e === document.body || e === document.documentElement) return {tag: 'BODY'};
  // sahifada scroll-behavior: smooth — fokusdan keyingi silliq aylantirish tugashini kutamiz:
  // element joyi va sahifa aylantirilishi 300 ms o‘zgarmasin (ko‘pi bilan 2 s)
  const sleep = ms => new Promise(res => setTimeout(res, ms));
  const settle = async () => {
    const t0 = performance.now(); let last = '', since = t0;
    await sleep(100);
    while (performance.now() - t0 < 2000) {
      const q = e.getBoundingClientRect(), k = [q.left, q.top, scrollX, scrollY].join(',');
      if (k !== last) { last = k; since = performance.now(); } else if (performance.now() - since >= 300) break;
      await sleep(50);
    }
  };
  const visible = () => { const q = e.getBoundingClientRect();
    return q.width > 0 && q.height > 0 && q.bottom > 0 && q.right > 0 && q.top < innerHeight && q.left < innerWidth; };
  await settle();
  let late = false;
  if (!visible()) { await sleep(1500); await settle(); late = visible(); }   // WebKit fokusdagi aylantirishni kechroq boshlaydi
  const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
  const ind = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || cs.boxShadow !== 'none';
  const inView = visible();
  let seen = 0;
  if (inView) for (const [x, y] of [[.5, .5], [.1, .1], [.9, .1], [.1, .9], [.9, .9]]) {
    const px = Math.min(Math.max(r.left + r.width * x, 0), innerWidth - 1), py = Math.min(Math.max(r.top + r.height * y, 0), innerHeight - 1);
    const t = document.elementFromPoint(px, py); if (t && (t === e || e.contains(t) || t.contains(e))) seen++;
  }
  return {tag: e.tagName, id: e.id, cls: typeof e.className === 'string' ? e.className.slice(0, 40) : '',
          text: (e.getAttribute('aria-label') || e.textContent || e.value || '').trim().slice(0, 30),
          ind, inView, late, obscured: inView && e.tagName !== 'IFRAME' && seen === 0, skip: e.classList.contains('skip-link'),
          inMain: !!e.closest('main')};
}"""


def check_pages(ctx, base, names, manifest, report, sample):
    res, speech = {}, {}
    for name in names:
        page = ctx.new_page()
        page.route("**/audio/uz/*.mp3", mp3_router(sample))
        w = Watch(page, base)
        try:
            page.goto(base + name, wait_until="load", timeout=90000)
            target = redirect_target(name)
            if target:   # yo‘naltiruvchi sahifa: tekshiruv manzil sahifa yuklanib, formulalar chizilgandan keyin bajariladi
                page.wait_for_url("**/" + target, wait_until="load", timeout=90000)
            page.wait_for_timeout(2500 if name.endswith("-modellari.html") else 900)
            items = page.evaluate(SPEECH_JS)
            katex = page.evaluate(KATEX_JS)
        except Exception as e:  # noqa: BLE001
            w.errors.append(f"yuklanmadi: {e}"[:300])
            items, katex = None, None
        entry = {"console": w.console, "errors": w.errors, "bad": w.bad, "external": sorted(w.external), "katex": katex}
        if items is not None:
            missing = sorted({h for h, _ in items if h not in manifest})
            entry["tts"] = {"items": len(items), "missing": missing}
            for h, t in items:
                speech[h] = t
        res[name] = entry
        page.close()
    report["pages"] = res
    residue = {}
    for h, t in speech.items():
        for ch in set(HARD_RESIDUE.findall(t)):
            residue.setdefault(ch, []).append(t[:160])
    report["speech"] = {"unique_texts": len(speech), "missing_mp3": sorted(h for h in speech if h not in manifest),
                        "hard_residue": {k: {"n": len(v), "examples": v[:3]} for k, v in sorted(residue.items())}}
    other = {}
    for t in speech.values():
        for ch in OTHER_SYMBOL.findall(t):
            ex = other.setdefault(ch, {"n": 0, "examples": []})
            ex["n"] += 1
            if len(ex["examples"]) < 3:
                i = t.index(ch)
                ex["examples"].append(t[max(0, i - 60):i + 40])
    report["speech"]["other_symbols"] = dict(sorted(other.items(), key=lambda kv: -kv[1]["n"]))
    report["speech"]["texts"] = speech


def run_browser(pw, name, args, manifest):
    srv, base = serve(ROOT)
    browser = launch(pw, name)
    report = {"browser": name, "version": browser.version, "base": base, "date": time.strftime("%Y-%m-%d %H:%M")}
    ctx = browser.new_context(viewport={"width": 1366, "height": 768})
    names = pages() if args.pages == "all" else KEY_PAGES
    t0 = time.time()
    if "pages" in args.only:
        check_pages(ctx, base, names, manifest, report, args.sample_mp3)
    if "sims" in args.only:
        page = ctx.new_page()
        page.goto(base + "simulyatorlar.html", wait_until="load")
        report["sims"] = page.evaluate(SIMS_JS)
        page.close()
    if "models" in args.only:
        report["models"] = {}
        for p in sorted(ROOT.glob("*-modellari.html")):
            page = ctx.new_page()
            page.add_init_script(CTX_INIT)
            w = Watch(page, base)
            page.goto(base + p.name, wait_until="load", timeout=90000)
            page.wait_for_timeout(2500)
            m = page.evaluate(MODEL_JS)
            if m.get("webgl"):
                cv = page.locator("canvas[data-e2e-gl]").first
                before = len(cv.screenshot())
                m["ctxloss"] = page.evaluate(CTXLOSS_JS)
                after = len(cv.screenshot())
                # bir xil rangli (bo‘sh) kadr PNG da juda kichik bo‘ladi: tiklangandan keyin sahna yana chizilishi kerak
                m["ctxloss"]["png_ratio"] = round(after / max(before, 1), 2)
                m["ctxloss"]["ok"] = bool(m["ctxloss"].get("ok")) and m["ctxloss"]["png_ratio"] >= 0.3
            # WCAG 1.1.1: sahifadagi har bir canvas (3D sahna va grafiklar) matnli nomga ega
            m["unlabeled"] = page.evaluate("() => [...document.querySelectorAll('canvas')].filter(c => !(c.getAttribute('aria-label') || '').trim()).length")
            report["models"][p.name] = {**m, "errors": w.errors + w.console}
            page.close()
    if "motion" in args.only:
        report["motion"] = {}
        page = ctx.new_page()
        page.goto(base + "lecture1.html", wait_until="load")
        anim = page.evaluate("() => Object.keys(window.YAF_SIMS || {}).filter(k => YAF_SIMS[k].anim)")
        page.close()
        for reduce in (False, True):
            c2 = browser.new_context(viewport={"width": 1366, "height": 900}, reduced_motion="reduce" if reduce else "no-preference")
            for key in anim:
                host = next((p.name for p in sorted(ROOT.glob("*.html")) if f'data-sim="{key}"' in p.read_text(encoding="utf-8")), None)
                if not host:
                    report["motion"][f"{key}{'@reduce' if reduce else ''}"] = {"ok": False, "why": "sahifa topilmadi"}
                    continue
                page = c2.new_page()
                page.add_init_script(f"window.__simKey = {json.dumps(key)};")
                page.goto(base + host, wait_until="load", timeout=90000)
                report["motion"][f"{key}{'@reduce' if reduce else ''}"] = {"page": host, **page.evaluate(MOTION_JS, reduce)}
                page.close()
            c2.close()
    if "bridge" in args.only:
        report["bridge"] = {}
        for p in sorted(ROOT.glob("lecture*.html"), key=lambda x: int(re.sub(r"\D", "", x.name))):
            page = ctx.new_page()
            page.goto(base + p.name, wait_until="load", timeout=90000)
            n = page.evaluate("() => " + BRIDGE_SEL + ".length")
            report["bridge"][p.name] = [page.evaluate(BRIDGE_JS, i) for i in range(n)]
            page.close()
    if "audio" in args.only:
        page = ctx.new_page()
        page.add_init_script(AUDIO_INIT)
        page.route("**/audio/uz/*.mp3", mp3_router(args.sample_mp3))
        page.goto(base + "lecture1.html", wait_until="load")
        page.click(".voice-btn[data-read]")
        page.wait_for_timeout(2500)
        reading = page.evaluate(AUDIO_STATE)
        page.locator("[data-tour]").first.scroll_into_view_if_needed()
        page.click("[data-tour]")
        page.wait_for_timeout(2500)
        both = page.evaluate(AUDIO_STATE)
        page.click("[data-tour]")
        page.wait_for_timeout(800)
        stopped = page.evaluate(AUDIO_STATE)
        report["audio"] = {"reading": reading, "after_tour_start": both, "after_tour_stop": stopped,
                           "ok": (both["media"] + int(both["speaking"])) <= 1 and stopped["media"] == 0 and not stopped["speaking"]
                           and (reading["media"] + int(reading["speaking"])) >= 1}
        page.close()
    if "responsive" in args.only:
        report["responsive"] = {}
        shots = Path(args.out) / f"shots-{name}"
        shots.mkdir(parents=True, exist_ok=True)
        for w_, h_ in VIEWPORTS:
            c2 = browser.new_context(viewport={"width": w_, "height": h_})
            for pg in KEY_PAGES:
                page = c2.new_page()
                page.add_init_script(LS_INIT)
                page.goto(base + pg, wait_until="load", timeout=90000)
                page.wait_for_timeout(1200)
                report["responsive"][f"{pg}@{w_}x{h_}"] = {**page.evaluate(OVERFLOW_JS),
                                                         "cls": page.evaluate("() => window.__cls === null ? null : +window.__cls.toFixed(4)"),
                                                         "cls_src": page.evaluate("() => window.__clsSrc")}
                if pg in ("index.html", "lecture1.html", "simulyatorlar.html") and w_ in (375, 1366):
                    page.screenshot(path=str(shots / f"{pg[:-5]}-{w_}.png"))
                page.close()
            c2.close()
    if args.axe and "axe" in args.only:
        report["axe"] = {}
        for theme in ("light", "dark"):   # sayt standart holatda yorug‘ mavzuda ochiladi; qorong‘i mavzu kontrasti alohida
            for pg in KEY_PAGES + ["lecture5.html", "lab14.html", "annotatsiya.html", "oqituvchi.html", "404.html"]:
                page = ctx.new_page()
                if theme == "dark":
                    page.add_init_script("try { localStorage.setItem('yaf-theme', 'dark'); } catch (e) {}")
                page.goto(base + pg, wait_until="load", timeout=90000)
                page.wait_for_timeout(800)
                page.add_script_tag(path=str(args.axe))
                report["axe"][pg if theme == "light" else f"{pg}@dark"] = {**page.evaluate(AXE_JS), "theme": page.evaluate("() => document.documentElement.dataset.theme")}
                page.close()
    if "quiz" in args.only:
        report["quiz"] = {}
        for pg in [p for p in names if p.startswith("lecture")] + ["laboratoriya.html"]:
            page = ctx.new_page()
            page.goto(base + pg, wait_until="load", timeout=90000)
            report["quiz"][pg] = page.evaluate(QUIZ_JS)
            page.close()
    if "keyboard" in args.only:
        report["keyboard"] = {}
        for pg in KEY_PAGES + ["lecture5.html", "lab14.html", "annotatsiya.html", "oqituvchi.html", "404.html"]:
            page = ctx.new_page()
            page.goto(base + pg, wait_until="load", timeout=90000)
            page.wait_for_timeout(2500)   # yuklanish pardasi (masalan, koinot-modellari #loader) yo‘qolsin
            seq = []
            for _ in range(25):
                page.keyboard.press("Tab")
                seq.append(page.evaluate(FOCUS_JS))
            has_skip = page.evaluate("() => !!document.querySelector('.skip-link')")
            skip_ok = None
            # WebKit (Safari kabi) sukut bo‘yicha Tab bilan havolalarga o‘tmaydi (Option+Tab kerak) — u yerda bu tekshiruv qo‘llanmaydi
            tabs_links = name != "webkit"
            if has_skip and tabs_links:   # «Asosiy mazmunga o‘tish»: Enter dan keyin keyingi Tab <main> ichiga tushadi (WCAG 2.4.1)
                page.goto(base + pg, wait_until="load", timeout=90000)
                page.wait_for_timeout(600)   # yo‘naltiruvchi sahifalar (meta refresh) o‘z manziliga o‘tib bo‘lsin
                page.keyboard.press("Tab")
                page.keyboard.press("Enter")
                page.keyboard.press("Tab")
                skip_ok = page.evaluate(FOCUS_JS).get("inMain")
            report["keyboard"][pg] = {"url": page.url.replace(base, ""), "seq": seq, "has_skip": has_skip, "skip_ok": skip_ok, "tabs_links": tabs_links,
                                      "distinct": len({(x["tag"], x.get("id"), x.get("text")) for x in seq})}
            page.close()
    report["seconds"] = round(time.time() - t0, 1)
    browser.close()
    srv.shutdown()
    return report


def summarize(r, strict_audio):
    fails = []
    for name, e in r.get("pages", {}).items():
        bad = [b for b in e["bad"] if not (b.startswith("404 audio/uz/") and not strict_audio)]
        if e["console"] or e["errors"] or bad:
            fails.append(f"pages {name}: {(e['errors'] + e['console'] + bad)[:3]}")
        k = e.get("katex") or {}
        if k.get("nerr") or k.get("raw"):
            fails.append(f"katex {name}: {k.get('nerr')} ta xato formula, {k.get('raw')} ta chizilmagan ajratgich {k.get('err')}")
    sp = r.get("speech", {})
    if sp.get("hard_residue"):
        fails.append(f"speech: o‘qilmaydigan belgilar {list(sp['hard_residue'])}")
    if strict_audio and sp.get("missing_mp3"):
        fails.append(f"tts: {len(sp['missing_mp3'])} ta matnning MP3 si yo‘q")
    for k, s in (r.get("sims") or {}).items():
        if isinstance(s, dict) and s.get("fails"):
            fails.append(f"sims {k}: {s['fails'][:3]}")
    for k, m in (r.get("models") or {}).items():
        if not m.get("webgl") or m.get("errors"):
            fails.append(f"models {k}: webgl={m.get('webgl')} {m.get('errors', [])[:2]}")
        if m.get("unlabeled"):
            fails.append(f"models {k}: {m['unlabeled']} ta canvasda aria-label yo‘q (WCAG 1.1.1)")
        if m.get("ctxloss") and m["ctxloss"].get("ok") is False:
            fails.append(f"models {k}: WebGL konteksti tiklanmadi {m['ctxloss']}")
    for k, mo in (r.get("motion") or {}).items():
        if not mo.get("ok"):
            fails.append(f"motion {k}: {mo}")
    for k, lst in (r.get("bridge") or {}).items():
        for b in lst:
            if b and not b["ok"]:
                fails.append(f"bridge {k}: {b['src']}")
    if "audio" in r and not r["audio"]["ok"]:
        fails.append(f"audio: {r['audio']}")
    for k, o in (r.get("responsive") or {}).items():
        if o["sw"] > o["W"] + 1:
            fails.append(f"responsive {k}: scrollWidth {o['sw']} > {o['W']} {o['wide']}")
        if (o.get("cls") or 0) >= 0.1:   # Core Web Vitals: «yaxshi» chegarasi 0,1
            fails.append(f"responsive {k}: CLS {o['cls']} ≥ 0,1 {o.get('cls_src')}")
    for k, a in (r.get("axe") or {}).items():
        for v in a["violations"]:
            fails.append(f"axe {k}: {v['id']} ({v['impact']}, {v['n']} ta) {v['nodes'][:2]}")
    for pg, lst in (r.get("quiz") or {}).items():
        if not lst:
            fails.append(f"quiz {pg}: test topilmadi")
        for q in lst:
            n = q["n"]
            ok = (f"{n}/{n} (100%)" in q["all"] and q["allRight"] and q["cleared"] and f"0/{n} (0%)" in q["wrong"]
                  and q["allWrong"] and re.search(rf"\b3/{n}\b", q["part"]) and re.search(r"\b3\b\D*$", q["part"]))
            if not ok:
                fails.append(f"quiz {pg}: {q}")
    for pg, kb in (r.get("keyboard") or {}).items():
        bad = [x for x in kb["seq"] if x["tag"] not in ("BODY", "IFRAME") and not (x["ind"] and x["inView"] and not x["obscured"])]
        if bad:
            fails.append(f"keyboard {pg}: fokus belgisi yo‘q, ko‘rinmaydi yoki yopilgan: {bad[:3]}")
        if kb["has_skip"] and kb.get("tabs_links", True) and (not kb["seq"][0].get("skip") or not kb["skip_ok"]):
            fails.append(f"keyboard {pg}: «asosiy mazmunga o‘tish» havolasi birinchi emas yoki ishlamaydi")
        if kb["distinct"] < min(10, len(kb["seq"])) and not any(x["tag"] == "BODY" for x in kb["seq"]):
            fails.append(f"keyboard {pg}: fokus tsikli juda qisqa ({kb['distinct']} ta element)")
    return fails


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--browser", nargs="+", default=["msedge"], choices=["msedge", "chromium", "firefox", "webkit"])
    ap.add_argument("--pages", choices=["all", "key"], default="all")
    ap.add_argument("--only", nargs="+", default=["pages", "sims", "models", "motion", "bridge", "audio", "responsive", "axe", "quiz", "keyboard"])
    ap.add_argument("--axe", type=Path, help="axe.min.js fayli (axe-core)")
    ap.add_argument("--sample-mp3", type=Path, help="sparse nusxada MP3 bo‘lmasa, audio testida shu fayl beriladi")
    ap.add_argument("--strict-audio", action="store_true", help="MP3 si yo‘q nutq matnini xato deb hisoblash")
    ap.add_argument("--out", default=str(ROOT / "e2e-report"))
    args = ap.parse_args()
    from playwright.sync_api import sync_playwright
    manifest = set(json.loads((ROOT / "audio" / "uz" / "manifest.json").read_text(encoding="utf-8"))["files"])
    Path(args.out).mkdir(parents=True, exist_ok=True)
    total = 0
    with sync_playwright() as pw:
        for b in args.browser:
            r = run_browser(pw, b, args, manifest)
            r["fails"] = summarize(r, args.strict_audio)
            (Path(args.out) / f"{b}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[{b} {r['version']}] {len(r['fails'])} ta muammo, {r['seconds']} s")
            for f in r["fails"][:60]:
                print("  -", f)
            total += len(r["fails"])
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
