#!/usr/bin/env python3
"""Marked submission: question -> your answer (photo, ticked) -> comments -> correction where needed.
Run:  python3 marking/organic-ws1/build_marking.py
"""
import os, sys, shutil, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "marked"), exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(HERE))
ORG = os.path.join(ROOT, "chemistry", "organic")
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
os.chdir(ORG)
from common import *                      # noqa  (sk, pdfimg, cis_hept2ene ...)
from render import CSS, FOOTER            # noqa
import build as B                         # noqa  (to_pdf, check)
from PIL import Image, ImageDraw, ImageFont

RED = (200, 28, 28)
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
S2 = 1.0


def annotate(photo, box, marks, name, S=1.7):
    im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB")
    k = im.width / 850.0
    im = im.crop(tuple(int(v * k) for v in box))
    im = im.resize((int((box[2] - box[0]) * S), int((box[3] - box[1]) * S)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - box[0]) * S, (y - box[1]) * S)
    for m in marks:
        kind, x, y = m[0], m[1], m[2]
        px, py = P(x, y)
        if kind == "tick":
            s = (m[3] if len(m) > 3 else 20) * S
            d.line([(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)], fill=RED, width=5, joint="curve")
        elif kind == "cross":
            s = (m[3] if len(m) > 3 else 20) * S
            d.line([(px, py), (px + s, py + s)], fill=RED, width=5)
            d.line([(px + s, py), (px, py + s)], fill=RED, width=5)
        elif kind == "text":
            f = ImageFont.truetype(FONT, int((m[4] if len(m) > 4 else 14) * S))
            d.text((px, py), m[3], fill=RED, font=f)
    out = os.path.join(HERE, "marked", name + ".png")
    im.save(out)
    return out



def qblock(label, src, score, qhtml, img, comments, fix=None, imgw="100%"):
    h = [f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"]
    h.append(f"<div class='qb'>{qhtml}</div>")
    h.append(f"<div class='stu'><div class='lab'>YOUR ANSWER — marked</div><img src='{img}' style='width:{imgw}'></div>")
    h.append("<div class='mk'><div class='lab'>MARKING</div>" + "".join(comments) + "</div>")
    if fix:
        h.append(f"<div class='fix'>{fix}</div>")
    return "".join(h)


ok = lambda t: f"<div class='ok'><span>✓</span> {t}</div>"
no = lambda t: f"<div class='no'><span>✗</span> {t}</div>"
tp = lambda t: f"<div class='tp'><span>➜</span> {t}</div>"

