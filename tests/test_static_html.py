"""HTML sahifalarning statik tekshiruvi: WCAG 2.2 AA ning avtomatik tekshiriladigan qismi va xavfsizlik (OWASP).

Dinamik (JavaScript yaratadigan) elementlar brauzer testida (tests/e2e_browser.py, axe-core) tekshiriladi.
"""
import collections
import re
from html.parser import HTMLParser

import pytest

from conftest import ROOT, model_pages, read, site_pages

PAGES = site_pages()
OWN_JS = sorted((ROOT / "js").glob("*.js"))


class Page(HTMLParser):
    """Sahifa elementlarini, matnini va <label> bog‘lanishlarini yig‘adi."""

    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.elems, self.ids, self.label_for = [], [], collections.Counter(), set()
        self.lang = self.title = None
        self._in_title = False
        self.headings = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._in_title, self.title = True, ""
        if "id" in a:
            self.ids[a["id"]] += 1
        if tag == "label" and a.get("for"):
            self.label_for.add(a["for"])
        el = {"tag": tag, "a": a, "text": "", "in_label": any(e["tag"] == "label" for e in self.stack),
              "in_script": any(e["tag"] in ("script", "template") for e in self.stack)}
        self.elems.append(el)
        if re.fullmatch(r"h[1-6]", tag) and not el["in_script"]:
            self.headings.append(int(tag[1]))
        if tag not in self.VOID:
            self.stack.append(el)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        for e in self.stack:
            e["text"] += data


_cache = {}


def parse(p):
    if p not in _cache:
        pg = Page()
        pg.feed(read(p))
        _cache[p] = pg
    return _cache[p]


def name_of(el):
    a = el["a"]
    return (el["text"].strip() or a.get("aria-label", "").strip() or a.get("title", "").strip()
            or a.get("aria-labelledby", "").strip() or a.get("value", "").strip())


@pytest.mark.parametrize("p", PAGES, ids=[p.name for p in PAGES])
def test_page_basics(p):
    pg = parse(p)
    problems = []
    if not (pg.lang or "").strip():
        problems.append("<html lang> yo‘q (WCAG 3.1.1)")
    if not (pg.title or "").strip():
        problems.append("<title> bo‘sh (WCAG 2.4.2)")
    vp = [e["a"].get("content", "") for e in pg.elems if e["tag"] == "meta" and e["a"].get("name") == "viewport"]
    if not p.name.startswith(("lab7", "lab14", "lab16", "lab32")) and pg.lang:
        if not vp and "http-equiv" not in read(p)[:600]:
            problems.append("viewport meta yo‘q")
    for c in vp:
        if re.search(r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b", c):
            problems.append(f"kattalashtirish taqiqlangan: {c} (WCAG 1.4.4)")
    dup = [i for i, n in pg.ids.items() if n > 1]
    if dup:
        problems.append(f"takroriy id: {dup[:8]} (HTML yaroqliligi; yorliq, ARIA va #langar havolalarini buzadi — WCAG 1.3.1, 4.1.2)")
    assert not problems, problems


@pytest.mark.parametrize("p", PAGES, ids=[p.name for p in PAGES])
def test_accessible_names(p):
    pg = parse(p)
    bad = []
    for e in pg.elems:
        if e["in_script"]:
            continue
        t, a = e["tag"], e["a"]
        if t == "img" and "alt" not in a:
            bad.append(f"<img src={a.get('src', '')[:40]}> alt yo‘q (1.1.1)")
        elif t == "iframe" and not a.get("title", "").strip():
            bad.append(f"<iframe src={a.get('src', '')[:40]}> title yo‘q (4.1.2)")
        elif t == "button" and not name_of(e):
            bad.append(f"<button class={a.get('class', '')[:30]}> nomsiz (4.1.2)")
        elif t == "a" and "href" in a and not name_of(e) and "<img" not in e["text"]:
            bad.append(f"<a href={a['href'][:40]}> matnsiz havola (2.4.4)")
        elif t in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit", "button", "reset"):
            labelled = e["in_label"] or a.get("aria-label") or a.get("aria-labelledby") or a.get("title") \
                or (a.get("id") and a["id"] in pg.label_for)
            if not labelled:
                bad.append(f"<{t} {a.get('type', '')} name={a.get('name', '')}> yorlig‘i yo‘q (1.3.1/4.1.2)")
    assert not bad, bad[:20]


@pytest.mark.parametrize("p", PAGES, ids=[p.name for p in PAGES])
def test_heading_order(p):
    h = parse(p).headings
    skips = [(h[i - 1], h[i]) for i in range(1, len(h)) if h[i] > h[i - 1] + 1]
    assert not skips, f"sarlavha darajalari sakrab o‘tgan: {skips[:10]} (WCAG 1.3.1)"


def test_reduced_motion_supported():
    css = "".join(read(p) for p in (ROOT / "css").glob("*.css"))
    assert "prefers-reduced-motion" in css, "CSS da prefers-reduced-motion yo‘q (WCAG 2.3.3)"


# ---------------- Xavfsizlik (OWASP) ----------------

def scripts_of(p):
    txt = read(p)
    if p.suffix == ".js":
        return txt
    return "\n".join(re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", txt, re.S))


@pytest.mark.parametrize("p", OWN_JS + model_pages(), ids=[p.name for p in OWN_JS + model_pages()])
def test_no_dynamic_code_execution(p):
    code = scripts_of(p)
    hits = re.findall(r"\beval\s*\(|new\s+Function\s*\(|document\.write\s*\(|setTimeout\s*\(\s*['\"]", code)
    assert not hits, f"{p.name}: xavfli dinamik kod: {hits}"


@pytest.mark.parametrize("p", OWN_JS + model_pages(), ids=[p.name for p in OWN_JS + model_pages()])
def test_message_handlers_check_origin(p):
    code = scripts_of(p)
    if not re.search(r"addEventListener\(\s*['\"]message['\"]|onmessage\s*=", code):
        pytest.skip("message tinglovchisi yo‘q")
    assert re.search(r"\.origin\s*[!=]==?|origin\s*!==|\.source\s*!==", code), \
        f"{p.name}: postMessage manbasi (origin/source) tekshirilmaydi"


# HTTPS ni qo‘llamaydigan tashqi saytlarga oddiy havolalar (resurs yuklanmaydi, faqat foydalanuvchi o‘tadi).
# 2026-12-11 da tekshirilgan: https://hyperphysics.phy-astr.gsu.edu TLS ulanishini rad etadi, http ishlaydi.
HTTP_ONLY_LINKS = {"http://hyperphysics.phy-astr.gsu.edu"}


@pytest.mark.parametrize("p", PAGES, ids=[p.name for p in PAGES])
def test_external_links_and_mixed_content(p):
    txt = read(p)
    bad = []
    for tag in re.findall(r"<a\b[^>]*target=\"_blank\"[^>]*>", txt):
        if not re.search(r"rel=\"[^\"]*noopener|rel=\"[^\"]*noreferrer", tag):
            bad.append("target=_blank rel=noopener siz: " + tag[:80])
    for url in re.findall(r"\bsrc=\"(http://[^\"]+)\"|<link\b[^>]*href=\"(http://[^\"]+)\"", txt):
        bad.append("aralash kontent — http:// orqali yuklanadigan resurs: " + "".join(url)[:80])
    for url in re.findall(r"<a\b[^>]*href=\"(http://[^\"]+)\"", txt):
        if url.rstrip("/") not in HTTP_ONLY_LINKS:
            bad.append("https mavjud bo‘lsa, havolani https ga o‘tkazing: " + url[:80])
    assert not bad, bad[:10]
