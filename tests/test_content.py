"""Mazmun tuzilmasi va testlar sifati (MASTER PROMPT, 10–12-bandlar).

Manbada (gen/*.py) to‘g‘ri javob har doim birinchi variant; build.py variantlarni har ma’ruza uchun belgilangan
urug‘ (seed) bilan aralashtiradi. Shu sababli javob o‘rinlari tayyor HTML bo‘yicha ham tekshiriladi.
"""
import collections
import re

from conftest import ROOT, read

LECTURE_KEYS = ["title", "goal", "outcomes", "plan", "terms", "theory", "chem", "example",
                "simtask", "mistakes", "quiz", "blits", "refs"]
LAB_KEYS = ["title", "goal", "equip", "theory", "steps", "table", "calc", "code", "questions"]


def norm(s):
    return re.sub(r"\s+", " ", str(s)).strip().lower()


def test_lectures_have_all_sections(gen):
    missing = [(L["n"], k) for L in gen["LECT"] for k in LECTURE_KEYS if not L.get(k)]
    assert not missing, f"bo‘sh yoki yo‘q bo‘limlar: {missing}"
    few = [(L["n"], len(L["example"])) for L in gen["LECT"] if len(L["example"]) < 2]
    assert not few, f"ishlangan misollar 2 tadan kam: {few}"


def test_labs_have_all_sections(gen):
    missing = [(b["n"], k) for b in gen["LABS"] for k in LAB_KEYS if not b.get(k)]
    assert not missing, f"laboratoriyada bo‘sh yoki yo‘q bo‘limlar: {missing}"
    sess = sorted(s for b in gen["LABS"] for s in b["sess"])
    assert sess == list(range(1, 34)), "33 ta mashg‘ulot 1..33 bo‘lishi kerak"


def all_quizzes(gen):
    for L in gen["LECT"]:
        for i, q in enumerate(L["quiz"], 1):
            yield f"M{L['n']}.{i}", q
    for i, q in enumerate(gen["INTRO"]["quiz"], 1):
        yield f"Lab0.{i}", q


def test_quiz_items_well_formed(gen):
    bad = []
    for qid, q in all_quizzes(gen):
        text, opts, ans, expl = q[0], q[1], q[2], (q[3] if len(q) > 3 else "")
        if not str(text).strip():
            bad.append((qid, "savol bo‘sh"))
        if len(opts) != 4:
            bad.append((qid, f"variantlar soni {len(opts)}"))
        if len({norm(o) for o in opts}) != len(opts):
            bad.append((qid, "bir xil variantlar"))
        if not (isinstance(ans, int) and 0 <= ans < len(opts)):
            bad.append((qid, f"javob indeksi {ans}"))
        if not str(expl).strip():
            bad.append((qid, "tushuntiruvchi izoh (feedback) yo‘q"))
    assert not bad, bad
    assert sum(1 for L in gen["LECT"] for _ in L["quiz"]) == 270


def test_no_duplicate_questions(gen):
    seen = collections.defaultdict(list)
    for qid, q in all_quizzes(gen):
        seen[norm(q[0])].append(qid)
    for L in gen["LECT"]:
        for i, b in enumerate(L["blits"], 1):
            seen["blits " + norm(b)].append(f"M{L['n']}.b{i}")
    dup = {k: v for k, v in seen.items() if len(v) > 1}
    assert not dup, f"takroriy savollar: {list(dup.values())}"


def test_rendered_answer_positions_balanced():
    """Tayyor sahifalarda to‘g‘ri javob o‘rinlari (A–D) taxminan teng taqsimlangan bo‘lishi kerak."""
    cnt = collections.Counter()
    for p in sorted(ROOT.glob("lecture*.html")) + [ROOT / "laboratoriya.html"]:
        quiz = re.search(r'<div class="quiz">(.*?)<div class="quiz-result"', read(p), re.S)
        assert quiz, f"{p.name}: test topilmadi"
        cnt.update(int(a) for a in re.findall(r'<div class="q" data-a="(\d)"', quiz.group(1)))
    total = sum(cnt.values())
    assert total == 278, total
    shares = {k: round(v / total, 3) for k, v in sorted(cnt.items())}
    assert all(.15 <= s <= .35 for s in shares.values()) and len(shares) == 4, shares


def test_rendered_feedback_present():
    """Har bir savolda «To‘g‘ri javob: X. izoh» ko‘rinishidagi feedback bo‘lishi kerak."""
    missing = []
    for p in sorted(ROOT.glob("lecture*.html")):
        html = read(p)
        n_q = len(re.findall(r'<div class="q" data-a=', html))
        n_fb = len(re.findall(r'<div class="fb">', html))
        if n_fb < n_q:
            missing.append((p.name, n_q, n_fb))
    assert not missing, missing
