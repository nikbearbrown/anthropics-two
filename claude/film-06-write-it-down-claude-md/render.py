#!/usr/bin/env python3
"""Render all 14 Manim scenes at 1920x1080/24fps into media/videos/scenes/1080p24/.

Uses the film venv's Manim 0.18.1. Skips scenes whose output already exists
and is non-empty. Run from anywhere; FILM is fixed below.
"""
import subprocess, sys
from pathlib import Path

FILM = Path("/home/hatch/workspace/claude-build/film-06")
VENV_PY = "/home/hatch/workspace/venvs/film/bin/python"
OUT = FILM / "media/videos/scenes/1080p24"
OUT.mkdir(parents=True, exist_ok=True)

SCENES = [
    "M01_Bidea", "M02_Bdefs", "M03_B01", "M04_B02", "M05_B03", "M06_B04",
    "M07_B05", "M08_B06", "M09_B07", "M10_B08", "M11_B09", "M12_B10",
    "M13_B11", "M14_BvdtHtfOut",
]

def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    return float(r.stdout.strip()) if r.returncode == 0 else 0.0

failed = []
for cls in SCENES:
    out = OUT / f"{cls}.mp4"
    if out.exists() and out.stat().st_size > 0:
        print(f"skip {cls} ({dur(out):.1f}s exists)")
        continue
    print(f"render {cls} ...", flush=True)
    r = subprocess.run(
        [VENV_PY, "-m", "manim", "render", "-qm", "-r", "1920,1080",
         "--fps", "24",
         "--format=mp4", "--media_dir", str(FILM / "media"),
         str(FILM / "scenes.py"), cls],
        capture_output=True, text=True, cwd=str(FILM))
    # with --fps 24 manim writes to media/videos/scenes/1080p24/<Class>.mp4
    # (without it -qm defaults to 30fps and the files land in 1080p30)
    if r.returncode != 0:
        print(f"FAILED {cls}")
        print(r.stderr[-1500:])
        failed.append(cls)
        continue
    if out.exists():
        print(f"ok {cls} ({dur(out):.1f}s)")
    else:
        print(f"FAILED {cls}: no output at {out}")
        print(r.stdout[-800:])
        failed.append(cls)

if failed:
    print("FAILURES:", failed)
    sys.exit(1)
print("ALL 14 SCENES RENDERED")
