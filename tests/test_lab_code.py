"""Laboratoriya ishlaridagi Python (NumPy) kodlari haqiqiy muhitda ishga tushiriladi (MASTER PROMPT, 11-band).

Har bir kod alohida jarayonda, grafiklar ekranga chiqmasligi uchun matplotlib Agg rejimida bajariladi.
Kod xatosiz tugashi va kamida bitta natija chop etishi kerak.
"""
import html
import os
import subprocess
import sys

import pytest

from conftest import load_gen

LABS = load_gen()["LABS"]


def code_of(lab):
    code = lab["code"]
    if isinstance(code, (list, tuple)):
        code = "\n".join(code)
    return html.unescape(code)


@pytest.mark.parametrize("lab", LABS, ids=[f"lab{b['n']}" for b in LABS])
def test_lab_code_runs(lab, tmp_path):
    pytest.importorskip("numpy")
    src = tmp_path / f"lab{lab['n']}.py"
    src.write_text(code_of(lab), encoding="utf-8")
    env = {**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([sys.executable, str(src)], cwd=tmp_path, capture_output=True, text=True,
                       encoding="utf-8", env=env, timeout=120)
    assert r.returncode == 0, f"lab{lab['n']} kodi xato bilan tugadi:\n{r.stderr[-1500:]}"
    assert r.stdout.strip(), f"lab{lab['n']} kodi hech narsa chop etmadi"
