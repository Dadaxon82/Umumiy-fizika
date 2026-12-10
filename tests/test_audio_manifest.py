"""Ovoz fayllari: manifest va repozitoriyadagi MP3 lar bir-biriga mos bo‘lishi (MASTER PROMPT, 9-band).

Sahifadagi har bir nutq matnining MP3 si borligi brauzer testida (tests/e2e_browser.py) tekshiriladi:
u `YAF_TTS.items()` xeshlarini shu manifest bilan solishtiradi.
"""
import json
import re
import subprocess

from conftest import ROOT

MANIFEST = ROOT / "audio" / "uz" / "manifest.json"


def tracked_mp3():
    out = subprocess.run(["git", "ls-files", "audio/uz"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return {re.sub(r"^audio/uz/|\.mp3$", "", f) for f in out.split() if f.endswith(".mp3")}


def test_manifest_structure():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert m.get("voice") == "uz-UZ-SardorNeural"
    files = m["files"]
    assert len(files) == len(set(files)), "manifestda takroriy xeshlar bor"
    bad = [h for h in files if not re.fullmatch(r"[0-9a-f]{8}", h)]
    assert not bad, bad[:5]


def test_manifest_matches_files():
    files = set(json.loads(MANIFEST.read_text(encoding="utf-8"))["files"])
    mp3 = tracked_mp3()
    missing, orphan = sorted(files - mp3), sorted(mp3 - files)
    assert not missing, f"manifestda bor, lekin MP3 yo‘q: {missing[:10]}"
    assert not orphan, f"manifestga kirmagan MP3: {orphan[:10]}"
