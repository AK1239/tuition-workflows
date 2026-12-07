#!/usr/bin/env python3
"""Marked submission - Kinematics worksheet (physics). Run: python3 marking/physics-kin/build_marking.py"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "marked"), exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(HERE))
ORG = os.path.join(ROOT, "chemistry", "organic")
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
os.chdir(ORG)
from render import CSS, FOOTER            # noqa
import build as B                         # noqa
from PIL import Image, ImageDraw, ImageFont, ImageChops

RED = (200, 28, 28)
INK = (27, 42, 107)
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
M = lambda f: "file://" + f


def annotate(photo, box, marks, name, S=1.0):
    """photo: scan page png; box + mark coords in 820-wide view space."""
    im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB")
    k = im.width / 820.0
    im = im.crop(tuple(int(v * k) for v in box))
    w, h = im.size
    im = im.resize((int(w * S), int(h * S)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = k * S
    P = lambda x, y: ((x - box[0]) * f, (y - box[1]) * f)
    for m in marks:
        kind, x, y = m[0], m[1], m[2]
        px, py = P(x, y)
        if kind == "tick":
            s = (m[3] if len(m) > 3 else 24) * f
            d.line([(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)], fill=RED, width=int(4 * f + 1), joint="curve")
        elif kind == "cross":
            s = (m[3] if len(m) > 3 else 22) * f
            d.line([(px, py), (px + s, py + s)], fill=RED, width=int(4 * f + 1))
            d.line([(px + s, py), (px, py + s)], fill=RED, width=int(4 * f + 1))
        elif kind == "text":
            fo = ImageFont.truetype(FONT, int((m[4] if len(m) > 4 else 17) * f))
            d.text((px, py), m[3], fill=RED, font=fo)
    out = os.path.join(HERE, "marked", name + ".png")
    im.save(out)
    return out


def qcrop(page, name, y0=None, y1=None, hi=False):
    """crop printed question from worksheet page; y in 850x1100 space; trims whitespace; drops footer."""
    f = os.path.join(HERE, "q", ("hi-%02d.png" if hi else "w-%02d.png") % page)
    im = Image.open(f).convert("RGB")
    W, H = im.size
    ys0 = int((y0 or 0) / 1100 * H)
    ys1 = int((y1 or 1000) / 1100 * H)
    im = im.crop((0, ys0, W, ys1))
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > 40 else 0).getbbox()
    pad = 8
    im = im.crop((max(bbox[0] - pad, 0), max(bbox[1] - pad, 0), min(bbox[2] + pad, W), min(bbox[3] + pad, im.height)))
    out = os.path.join(HERE, "q", name + ".png")
    im.save(out)
    return out


def qimg(path, w="100%"):
    return f"<img class='qi' style='max-width:{w};max-height:none' src='{M(path)}'>"


def qblock(label, src, score, qhtml, img, comments, fix=None, imgw="100%"):
    h = [f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"]
    h.append(f"<div class='qb'>{qhtml}</div>")
    if img:
        h.append(f"<div class='stu'><div class='lab'>YOUR ANSWER — marked</div><img src='{M(img)}' style='width:{imgw}'></div>")
    h.append("<div class='mk'><div class='lab'>MARKING</div>" + "".join(comments) + "</div>")
    if fix:
        h.append(f"<div class='fix'>{fix}</div>")
    return "".join(h)


ok = lambda t: f"<div class='ok'><span>✓</span> {t}</div>"
no = lambda t: f"<div class='no'><span>✗</span> {t}</div>"
tp = lambda t: f"<div class='tp'><span>➜</span> {t}</div>"
ms = lambda t: f"<div class='lab' style='margin-top:1.5mm'>MARK SCHEME — {t}</div>"

# ---------- drawings (handwritten look, inline SVG) ----------
def svg(w, h, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' style='display:block;margin:2mm auto;max-width:70%'>"
            f"<g fill='none' stroke='#1b2a6b' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round' font-family=\"Bradley Hand, Noteworthy, cursive\">{body}</g></svg>")

T = lambda x, y, s, size=15: f"<text x='{x}' y='{y}' fill='#1b2a6b' stroke='none' font-size='{size}' font-weight='bold'>{s}</text>"
aircraft_path = svg(330, 150,
    "<line x1='20' y1='130' x2='310' y2='130' stroke-width='1.6'/>"
    "<circle cx='40' cy='20' r='4' fill='#1b2a6b'/>"
    "<path d='M40 20 C120 20 200 50 260 130'/>"
    "<path d='M40 20 L40 130' stroke-dasharray='4 4' stroke-width='1'/>"
    + T(52, 12, "release, 42 m/s horizontal", 12) + T(262, 120, "ground", 12))
block_graph = svg(300, 150,
    "<line x1='50' y1='20' x2='50' y2='120'/><line x1='50' y1='120' x2='270' y2='120'/>"
    "<path d='M46 28 L50 20 L54 28'/><line x1='50' y1='55' x2='250' y2='55'/><line x1='250' y1='20' x2='250' y2='120' stroke-dasharray='4 4' stroke-width='1'/>"
    + T(4, 55, "v", 15) + T(36, 136, "tX", 12) + T(244, 136, "tY", 12) + T(120, 44, "constant, non-zero", 12) + T(140, 140, "time", 12))
parcel_arrow = svg(330, 150,
    "<path d='M30 20 C140 25 230 60 290 130'/><circle cx='30' cy='20' r='4' fill='#1b2a6b'/>"
    "<circle cx='160' cy='42' r='3' fill='#1b2a6b'/><line x1='160' y1='46' x2='160' y2='100' stroke='#c81c1c' stroke-width='2.6'/><path d='M154 92 L160 102 L166 92' stroke='#c81c1c' stroke-width='2.6'/>"
    + T(168, 40, "X", 14) + T(168, 98, "acceleration = g, vertically down", 12))
