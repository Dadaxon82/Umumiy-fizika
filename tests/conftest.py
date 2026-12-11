"""pytest uchun umumiy sozlamalar: repozitoriya ildizi, gen/ modullari va sahifalar ro‘yxati."""
import contextlib
import io
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "gen"
if str(GEN) not in sys.path:
    sys.path.insert(0, str(GEN))


# Brauzer fixture'i bitta joyda ro‘yxatdan o‘tadi: bir jarayonda faqat bitta Playwright (sync) nusxasi ishlay oladi,
# test modullari uni alohida import qilsa, har biriga yangi nusxa ochilib xato beradi (test_sims_physics, test_tts_speech).
from simlib import sims  # noqa: E402,F401


def load_gen():
    """gen/ modullarini import qiladi (build.py import paytida fayl yozmaydi)."""
    with contextlib.redirect_stdout(io.StringIO()):
        import build  # noqa: F401
        import labs_a
        import labs_b
        import lab_intro
        import other
        import tours
    return {
        "build": build,
        "LECT": build.LECT,
        "LABS": labs_a.B + labs_b.B,
        "INTRO": lab_intro.INTRO,
        "other": other,
        "TOURS": tours.T,
        "SIMNAME": build.SIMNAME,
    }


@pytest.fixture(scope="session")
def gen():
    return load_gen()


def site_pages():
    """Saytning ildizidagi barcha HTML sahifalar (yordamchi `_*.html` fayllardan tashqari)."""
    return sorted(p for p in ROOT.glob("*.html") if not p.name.startswith("_"))


def model_pages():
    return sorted(ROOT.glob("*-modellari.html"))


def read(path):
    return Path(path).read_text(encoding="utf-8")
