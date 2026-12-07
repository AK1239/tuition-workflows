#!/usr/bin/env python3
"""Marked submission - Organic Worksheet 2. Run: python3 marking/organic-ws2/build_marking.py"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "marked"), exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(HERE))
ORG = os.path.join(ROOT, "chemistry", "organic")
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
os.chdir(ORG)
from common import *                      # noqa  (sk, cis_hept2ene)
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

hept1 = sk("n2_hept1", 7, {(0, 1)}, caption="hept-1-ene")
hept3 = sk("n2_hept3", 7, {(2, 3)}, caption="hept-3-ene")

# ---------- annotated crops (pixel coordinates) ----------
a_q9 = annotate("p2.jpg", (150, 135, 900, 315), [("tick", 330, 150), ("tick", 800, 140), ("tick", 730, 255)], "q9", 0.9)
a_iso = annotate("p2.jpg", (150, 330, 1000, 660), [("tick", 900, 365), ("tick", 940, 480), ("tick", 940, 590, 30)], "iso", 0.85)
a_q1 = annotate("p2.jpg", (100, 660, 1000, 840), [
    ("cross", 640, 690), ("text", 200, 805, "a free radical is a SPECIES with an unpaired electron", 22),
    ("tick", 300, 715, 28), ("tick", 700, 750, 28), ("tick", 640, 785, 28)], "q1", 0.9)
a_q2 = annotate("p2.jpg", (100, 840, 1000, 1045), [
    ("tick", 560, 870), ("tick", 560, 915),
    ("cross", 1000, 925), ("cross", 800, 960),
    ("text", 330, 1008, "•CHCl2 is a radical: both equations need the dot", 22)], "q2", 0.9)
a_q5 = annotate("p2.jpg", (100, 1030, 1000, 1250), [("tick", 560, 1205, 30)], "q5", 0.9)
a_q3a = annotate("p1.jpg", (60, 520, 1200, 700), [
    ("cross", 260, 548), ("text", 400, 545, "Al2O3 / aluminium oxide (catalyst)", 22),
    ("tick", 1010, 600, 30), ("text", 330, 660, "why? C=C / π bond (addition) — missing", 20)], "q3a", 0.8)
a_q3b = annotate("p1.jpg", (60, 680, 1280, 880), [
    ("tick", 245, 700, 28), ("tick", 640, 750, 28), ("tick", 770, 805, 28),
    ("cross", 760, 835), ("text", 520, 870, "•C2H4Br + Br2 → C2H4Br2 + Br•", 20)], "q3b", 0.8)
a_q3c = annotate("p1.jpg", (60, 895, 700, 960), [("tick", 330, 905, 28)], "q3c", 0.9)

q_q9 = qcrop(1, "q_q9", 90, 530)
q_iso = qcrop(2, "q_iso", 90, 620)
q_q1 = qcrop(3, "q_q1", 100, 440)
q_q2 = qcrop(3, "q_q2", 530, 920)
q_w = qcrop(4, "q_w", 130, 900)
q_c3 = qcrop(5, "q_c3", 90, 830)
q_c3b = qcrop(6, "q_c3b", 100, 240)

blocks = []
blocks.append("<h3 class='sec'>Organic Worksheet 2</h3>")
blocks.append(qh("Question 1", "Bromobutane isomers · 9701/22/MJ/22 Q4(a)", "3 / 3") + qimg(q_q9, "82%") + stu(a_q9, "82%")
    + mk(ok("<b>(a)(i)</b> 1-bromobutane and 2-bromobutane, both drawn correctly (displayed) and named ✓ (M1, M2)."),
         ok("<b>(a)(ii)</b> positional isomerism ✓."),
         tp("The mark scheme accepts any correct form; a displayed formula is fine, as is CH₃(CH₂)₂CH₂Br or CH₃CH₂CH(Br)CH₃.")))
blocks.append(qh("Question 2", "Isomerism · 9701/23/MJ/18 Q2(a), (b)(i)", "6 / 6") + qimg(q_iso, "82%") + stu(a_iso, "86%")
    + mk(ok("<b>(a)(i) 2 / 2.</b> “same molecular … but different structural formula” ✓. Write “molecular <u>formula</u>” in full: you left the word out."),
         ok("<b>(a)(ii) 2 / 2.</b> same structural formula, different arrangement of atoms in space ✓."),
         ok("<b>(b)(i) 2 / 2.</b> two identical H atoms on one carbon of the C=C (no E/Z), and no chiral carbon (no optical isomers) ✓."),
         tp("Mark scheme (9701/23/MJ/18): (i) same molecular formula; different structural formulae. (ii) same structural formula; different arrangement of atoms in space. (b)(i) two H on one C=C carbon / C1; no chiral carbon.")))
blocks.append(qh("Question 3", "Chlorine and ethane · 9701/21/ON/24 Q2(b)", "3 / 4") + qimg(q_q1, "82%") + stu(a_q1, "86%")
    + mk(no("<b>(i) 0 / 1.</b> “An atom with unpaired electrons” is too narrow: a free radical is a <b>species</b> (an atom or group of atoms, e.g. C₂H₅•) with one or more unpaired electrons."),
         ok("<b>(ii) 1 / 1.</b> UV light ✓."),
         ok("<b>(iii) 2 / 2.</b> Cl• + C₂H₆ → C₂H₅• + HCl and C₂H₅• + Cl₂ → C₂H₅Cl + Cl• ✓, with the radical dots shown."),
         tp("Mark scheme: (i) a species with one or more unpaired electrons; (ii) ultraviolet; (iii) the two equations above.")))
blocks.append(qh("Question 4", "Chlorine and methane · 9701/21/MJ/23 Q3(d)", "2 / 4") + qimg(q_q2, "82%") + stu(a_q2, "86%")
    + mk(ok("<b>(d)(i) 1 / 1.</b> UV light ✓."),
         ok("<b>Initiation 1 / 1.</b> Cl₂ → 2Cl• ✓."),
         no("<b>Propagation 0 / 1.</b> CH₂Cl₂ + Cl• → <b>•CHCl₂</b> + HCl. The product is a free radical, so it needs its dot; “CHCl₂” without the dot is a different (non-radical) species."),
         no("<b>Termination 0 / 1.</b> •CHCl₂ + Cl• → CHCl₃: the •CHCl₂ must show its dot too."),
         tp("Mark scheme (9701/21/MJ/23): (i) ultraviolet light; initiation Cl₂ → 2Cl•; propagation CH₂Cl₂ + Cl• → CHCl₂• + HCl; termination CHCl₂• + Cl• → CHCl₃. Every radical needs its dot.")))
blocks.append(qh("Question 5", "Isomers of W · “Re-attempt this”", "1 / 1")
    + qimg(q_w, "82%")
    + stu(a_q5, "86%")
    + mk(ok("<b>(b)(i) 1 / 1.</b> restricted rotation about the C=C bond ✓."),
         tp("Parts (a), (b)(ii) and (c) were not attempted (4 marks, not counted in the score)."),
         tp("<b>Note for Akil:</b> I could not find this question in the 9701 papers 2016–2025 that I checked, so these model answers are my own (same as in the Q&A bank).")))
blocks.append("<div class='fix'><div class='lab'>NOT ATTEMPTED — model answers (W = hept-2-ene, C₇H₁₄)</div>"
    "<b>(a)</b> the two positional isomers:" + row(hept1, hept3)
    + "hept-1-ene (no stereoisomers) and hept-3-ene (shows E/Z).<br>"
      "<b>(b)(ii)</b> W has two different groups on each carbon of the C=C (H and CH₃; H and C₄H₉), whereas hept-1-ene has an =CH₂ end with two identical H atoms.<br>"
      "<b>(c)</b> the stereoisomer of W (the cis / Z form):" + cis_hept2ene("n2_z2") + "</div>")
blocks.append(qh("Question 6", "Cracking, bromine and ethane · 9701/23/MJ/25 Q3 and Hydrocarbons worksheet", "6 / 9") + qimg(q_c3, "82%")
    + stu(a_q3a, "86%", "(a) your answers") + stu(a_q3b, "86%", "(b) your answers") + stu(a_q3c, "60%", "C₄H₈ + H₂ — your answer")
    + mk(no("<b>(a)(i) 0 / 1.</b> You wrote “H₂O (steam)”. The compound heated with the long-chain hydrocarbons (catalytic cracking) is <b>Al₂O₃ / aluminium oxide</b>."),
         ok("<b>Bromine test 1 / 2.</b> Orange bromine water goes colourless with an alkene and does not change with an alkane ✓ (the “how”)."),
         no("But “explain how <u>and why</u>” also needs the reason: the alkene has a C=C double bond (π bond) which reacts with bromine in an addition reaction; alkanes have only C–C and C–H σ bonds."),
         ok("<b>(b)(i) 1 / 1.</b> UV light ✓."),
         ok("<b>(b)(ii) 2 / 2.</b> free radical substitution ✓."),
         ok("<b>(b)(iii) 1 / 1.</b> C₂H₅• + C₂H₅• → C₄H₁₀ ✓ (butane)."),
         no("<b>(b)(iv) 0 / 1.</b> C₂H₄Br + Br₂ → C₂H₄Br₂ + Br•: the reactant •C₂H₄Br is a radical, so it needs its dot. (Or use C₂H₅Br + Br• → •C₂H₄Br + HBr.)"),
         tp("Mark scheme (9701/23/MJ/25): (a)(i) Al₂O₃ / aluminium oxide; (b)(i) nickel / platinum. The bromine and ethane parts are from the Hydrocarbons worksheet mark scheme (see the Q&A bank).")))
blocks.append(qimg(q_c3b, "82%")
    + mk(ok("<b>C₄H₈ + H₂ → C₄H₁₀: nickel catalyst 1 / 1</b> ✓ (platinum also accepted).")))

rows = [("Q1", "Bromobutane isomers", "3 / 3"), ("Q2", "Structural and stereoisomerism", "6 / 6"),
        ("Q3", "Free radical: ethane + chlorine", "3 / 4"), ("Q4", "Chlorine + methane: initiation, propagation, termination", "2 / 4"),
        ("Q5", "Isomers of W (b)(i) only", "1 / 1"), ("Q6", "Cracking, bromine test, ethane + bromine, hydrogenation", "6 / 9")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Organic Worksheet 2 — Isomerism and Free-Radical Substitution</div>"
           "<div class='big'>21 / 27 &nbsp; <span>(78%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> the isomer drawings and names, the definitions of structural and stereoisomerism, the conditions (UV light, nickel), and writing the propagation equations for ethane + chlorine.</p>"
           "<p><b>To work on:</b> (1) <b>show the radical dot on every radical</b> in every equation (•CHCl₂, •C₂H₄Br); "
           "(2) learn the exact definition: a free radical is a <b>species</b> with an unpaired electron; "
           "(3) “explain how and why” needs both the observation and the reason (C=C / π bond); "
           "(4) cracking uses a catalyst, <b>Al₂O₃</b>, not steam.</p>"
           "<p><b>Not attempted (4 marks, not counted):</b> Q5 (a), (b)(ii) and (c). Model answers are in the document.</p>"
           "<p style='font-size:9.5pt;color:#555'>Answers checked against the Cambridge mark schemes 9701/22/MJ/22, 9701/23/MJ/18, 9701/21/ON/24, 9701/21/MJ/23 and 9701/23/MJ/25. "
           "<b>Own answers, no mark scheme found:</b> Q5 (W) model answers, and the bromine-test and ethane + bromine parts follow the Hydrocarbons worksheet mark scheme already in the Q&A bank. "
           "Borderline marks: Q3(i) “atom” (0) and Q2(a)(i) missing “formula” (2). Marks are as printed; adjust if you mark differently.</p></div></div>")
EXTRA = open(os.path.join(ROOT, "marking", "organic-ws1b", "build_marking.py")).read().split('EXTRA = """')[1].split('"""')[0]
EXTRA += ".toc td.c{white-space:nowrap;width:22mm}.qi{max-height:92mm;width:auto;max-width:100%;display:block;margin:1mm auto}.qh{break-after:avoid}.sumtxt{font-size:9.5pt;margin-top:3mm}"
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Organic Worksheet 2 — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(blocks) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk)
for m in msgs:
    print(" -", m)
final = os.path.join(ROOT, "output", "Chemistry", "Organic Chemistry", "Organic Worksheet 2 - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
