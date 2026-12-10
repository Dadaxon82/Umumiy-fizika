"""Ovozli o‘qish (TTS) uchun manba matn qoidalari (MASTER PROMPT, 9-band).

Nutq matnining o‘zi (formulalar so‘zga aylantirilgandan keyin) brauzer testida tekshiriladi: tests/e2e_browser.py
har bir sahifaning YAF_TTS.items() matnlarida o‘qilmaydigan belgilar qolmaganini ko‘radi.
"""
import re

import pytest

from conftest import ROOT

FILES = sorted((ROOT / "gen").glob("*.py")) + sorted((ROOT / "js").glob("*.js")) + sorted(ROOT.glob("*-modellari.html"))

RULES = [
    ("yarim-yemirilish",
     re.compile(r"(?i)(?<![\w‘’'])(\d+|bir|bitta|ikki|ikkita|uch|uchta|to‘rt|to‘rtta|besh|beshta)(\s+ta)?\s+yarim\s+yemirilish"),
     "«ikki yarim yemirilish davri» quloqqa «2,5 ta yemirilish davri» bo‘lib eshitiladi; "
     "«yarim yemirilish davri ikki marta o‘tgach» yoki «2T½» deb yozing"),
]


@pytest.mark.parametrize("rule", RULES, ids=[r[0] for r in RULES])
def test_narration_rule(rule):
    name, rx, why = rule
    hits = []
    for f in FILES:
        txt = f.read_text(encoding="utf-8")
        for m in rx.finditer(txt):
            hits.append(f"{f.relative_to(ROOT).as_posix()}:{txt.count(chr(10), 0, m.start()) + 1}: «{m.group(0)}»")
    assert not hits, f"{why}\n" + "\n".join(hits)
