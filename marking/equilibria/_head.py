#!/usr/bin/env python3
"""Marked submission - Equilibria Worksheet. Run: python3 marking/equilibria/build_marking.py"""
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
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
M = lambda f: "file://" + f


def annotate(photo, box, marks, name, S=1.0):
    """box and marks in pixel coordinates of the photo."""
    im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB").crop(box)
    im = im.resize((int(im.width * S), int(im.height * S)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - box[0]) * S, (y - box[1]) * S)
    for m in marks:
        kind, x, y = m[0], m[1], m[2]
        px, py = P(x, y)
        if kind == "tick":
            s = (m[3] if len(m) > 3 else 34) * S
            d.line([(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)], fill=RED, width=int(5 * S + 1), joint="curve")
        elif kind == "cross":
            s = (m[3] if len(m) > 3 else 30) * S
            d.line([(px, py), (px + s, py + s)], fill=RED, width=int(5 * S + 1))
            d.line([(px + s, py), (px, py + s)], fill=RED, width=int(5 * S + 1))
        elif kind == "text":
            fo = ImageFont.truetype(FONT, int((m[4] if len(m) > 4 else 24) * S))
            d.text((px, py), m[3], fill=RED, font=fo)
    out = os.path.join(HERE, "marked", name + ".png")
    im.save(out)
    return out


def qcrop(page, name, y0=0, y1=1000):
    im = Image.open(os.path.join(HERE, "w-%d.png" % page)).convert("RGB")
    W, H = im.size
    im = im.crop((0, int(y0 / 1100 * H), W, int(y1 / 1100 * H)))
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bb = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > 40 else 0).getbbox()
    im = im.crop((max(bb[0] - 8, 0), max(bb[1] - 8, 0), min(bb[2] + 8, im.width), min(bb[3] + 8, im.height)))
    g = im.convert("L").point(lambda p: 0 if p > 235 else 255)
    px = g.load()
    blank = [all(px[x, y] == 0 for x in range(0, im.width, 2)) for y in range(im.height)]
    rows, y = [], 0
    while y < im.height:
        j = y
        if blank[y]:
            while j < im.height and blank[j]:
                j += 1
            rows.append((y, min(j, y + 14) if j - y > 28 else j))
        else:
            while j < im.height and not blank[j]:
                j += 1
            rows.append((y, j))
        y = j
    new = Image.new("RGB", (im.width, sum(b - a for a, b in rows)), (255, 255, 255))
    yy = 0
    for a, b in rows:
        new.paste(im.crop((0, a, im.width, b)), (0, yy)); yy += b - a
    out = os.path.join(HERE, name + ".png")
    new.save(out)
    return out


def qimg(path, w="100%"):
    return f"<img class='qi' style='max-width:{w}' src='{M(path)}'>"


def stu(img, w="100%", label="YOUR ANSWER — marked"):
    return f"<div class='stu'><div class='lab'>{label}</div><img src='{M(img)}' style='width:{w}'></div>"


def qh(label, src, score):
    return f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"


def mk(*items):
    return "<div class='mk'><div class='lab'>MARKING</div>" + "".join(items) + "</div>"


ok = lambda t: f"<div class='ok'><span>✓</span> {t}</div>"
no = lambda t: f"<div class='no'><span>✗</span> {t}</div>"
tp = lambda t: f"<div class='tp'><span>➜</span> {t}</div>"
row = lambda *a: "<div class='molrow'>" + "".join(a) + "</div>"


