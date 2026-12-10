"""Build va havolalar: generator natijasi repozitoriyadagi HTML bilan bir xil bo‘lishi va ichki havolalar ishlashi.

Bu test tuzatishlar HTML ga qo‘lda emas, manba fayllarga (gen/*.py) kiritilganini kafolatlaydi: aks holda keyingi
build tuzatishni o‘chirib yuboradi (MASTER PROMPT, 5-band).
"""
import os
import subprocess
import sys

from conftest import ROOT

ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}


def test_build_matches_committed_html(tmp_path):
    r = subprocess.run([sys.executable, str(ROOT / "gen" / "build.py"), str(tmp_path)],
                       capture_output=True, text=True, encoding="utf-8", env=ENV, timeout=600)
    assert r.returncode == 0, r.stderr[-2000:]
    built = sorted(tmp_path.rglob("*.html"))
    assert len(built) >= 66, f"generator kutilganidan kam sahifa yaratdi: {len(built)}"
    differ = [str(p.relative_to(tmp_path)) for p in built
              if (ROOT / p.relative_to(tmp_path)).read_bytes() != p.read_bytes()]
    assert not differ, f"repozitoriyadagi HTML generator natijasidan farq qiladi (build qiling): {differ[:15]}"


def test_internal_links_and_anchors():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_pages.py"), str(ROOT)],
                       capture_output=True, text=True, encoding="utf-8", env=ENV, timeout=600)
    out = r.stdout + r.stderr
    assert "xato: 0" in out, out[-3000:]
