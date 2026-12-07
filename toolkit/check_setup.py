#!/usr/bin/env python3
"""Is this PC ready? Run:  python3 toolkit/check_setup.py"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
FONTS = "/System/Library/Fonts/Supplemental/"
missing = []


def need(good, name, how):
    print(("  ok       " if good else "  MISSING  ") + name + ("" if good else f"  ->  {how}"))
    if not good:
        missing.append(name)


print("Checking this PC")
need(sys.platform == "darwin", "macOS", "the toolkit uses macOS fonts and paths")
need(sys.version_info >= (3, 9), "Python 3.9 or newer", "brew install python")
try:
    import PIL  # noqa: F401
    need(True, "Pillow", "")
except ImportError:
    need(False, "Pillow", "pip3 install pillow")
for tool in ("pdfinfo", "pdftotext", "pdffonts", "pdfimages", "pdftoppm", "pdftohtml"):
    need(shutil.which(tool), tool, "brew install poppler")
import build  # noqa: E402  (standard library only at import time, plus render.py)
need(os.path.exists(build.CHROME), "Google Chrome", "install it in /Applications")
for font in ("GillSans.ttc", "Bradley Hand Bold.ttf"):
    need(os.path.exists(FONTS + font), font, "add it with Font Book")

if not missing:                      # real test: print one page and read it back
    with tempfile.TemporaryDirectory() as d:
        html, pdf = os.path.join(d, "t.html"), os.path.join(d, "t.pdf")
        with open(html, "w") as f:
            f.write("<p style=\"font-family:'Gill Sans'\">test</p>")
        build.to_pdf(html, pdf)
        fonts = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout
        need("Gill" in fonts, "test page prints in Gill Sans", "check Chrome and the font")

print("\nReady." if not missing else f"\n{len(missing)} problem(s) to fix first.")
sys.exit(1 if missing else 0)
