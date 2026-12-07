#!/usr/bin/env python3
"""Marked submission: question -> your answer (photo, ticked) -> comments -> correction where needed.
Run:  python3 marking/organic-ws1b/build_marking.py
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


# ---- drawings for corrections
butan2ol = sk("n_butan2ol", 4, subs={1: [("u", "OH", 1)]}, caption="butan-2-ol")
meprop2ol = sk("n_meprop2ol", 3, subs={1: [("u", "OH", 1), ("d", "C", 1)]}, caption="2-methylpropan-2-ol")
but1ene = sk("n_but1ene", 4, {(0, 1)}, caption="but-1-ene")
mepropene = sk("n_mepropene", 3, {(0, 1)}, subs={1: [("d", "C", 1)]}, caption="2-methylpropene")
row = lambda *a: "<div class='molrow'>" + "".join(a) + "</div>"

# ---- annotated crops (coordinates in 850x1100 page space)
a_mcq = annotate("w-2.png", (70, 105, 680, 335), [("cross", 595, 262, 22), ("text", 560, 215, "B", 30)], "mcq")
a_q1b = annotate("w-1.png", (30, 175, 760, 480), [("cross", 700, 330, 26), ("text", 545, 290, "stereoisomers, not chain", 15)], "q1b")
a_q2 = annotate("w-1.png", (90, 525, 710, 815), [
    ("cross", 640, 575, 20), ("text", 520, 600, "= stereoisomer", 15),
    ("tick", 322, 722), ("tick", 342, 749), ("tick", 330, 787)], "q2")
a_q3 = annotate("w-2.png", (80, 395, 760, 590), [
    ("tick", 303, 452), ("tick", 360, 442), ("tick", 640, 444),
    ("tick", 392, 492), ("tick", 436, 496), ("tick", 566, 494),
    ("tick", 215, 548), ("tick", 400, 558), ("tick", 480, 535)], "q3")
a_q4 = annotate("w-2.png", (30, 575, 450, 1100), [
    ("tick", 405, 640), ("tick", 345, 708), ("tick", 345, 830), ("tick", 275, 942), ("tick", 330, 1068),
    ("text", 150, 585, "skeletal: no CH3/CH2 labels", 13)], "q4")
q5q = annotate("w-3.png", (100, 100, 740, 290), [], "q5q")
a_q7 = annotate("w-3.png", (100, 285, 740, 565), [
    ("tick", 305, 378), ("tick", 612, 385)], "q7")

M = lambda f: "file://" + f
PB = "<div style='break-before:page'></div>"
blocks = []
blocks.append("<h3 class='sec'>Section A — Multiple choice</h3>")
blocks.append(qblock("MCQ Q1", "Organic Worksheet 1", "0 / 1", im(os.path.abspath(pdfimg('oc1', 2, 1)), cls="qi q8"),
    M(a_mcq), [
        no("You chose <b>C</b>: pentan-1-ol is C₅H₁₂O but 2-methylpropan-2-ol is C₄H₁₀O. Different molecular formulae, so they are <u>not</u> isomers."),
        ok("The correct answer is <b>B</b>: butan-2-ol and 2-methylpropan-2-ol are both C₄H₁₀O (different structures, same formula)."),
        tp("Method: write the molecular formula of <u>both</u> alcohols in every option and only then pick. Isomers must have the <b>same</b> formula."),
    ],
    "<div class='lab'>CORRECTION — the two alcohols in option B</div>" + row(butan2ol, meprop2ol), imgw="50%"))

blocks.append(PB + "<h3 class='sec'>Section B — Structured questions</h3>")
blocks.append(qblock("Question 1", "Organic Worksheet 1 — part (b)", "0 / 1", im(os.path.abspath(pdfimg('oc1', 1, 1)), cls="qi"),
    M(a_q1b), [
        no("You drew <b>cis-but-2-ene</b> and <b>trans-but-2-ene</b>. These are <u>stereoisomers</u> of each other (E/Z), and the question says the pair must <b>not</b> exhibit stereoisomerism. They are also not chain isomers."),
        ok("Correct answer: <b>but-1-ene</b>, CH₂=CHCH₂CH₃, and <b>2-methylpropene</b>, CH₂=C(CH₃)₂. Both are C₄H₈ with different carbon chains (straight vs branched), and neither has two different groups on each C of the C=C."),
        tp("Chain isomers differ in the <u>carbon skeleton</u> (straight vs branched). Cis/trans isomers have the same skeleton and differ in space."),
    ],
    "<div class='lab'>CORRECTION</div>" + row(but1ene, mepropene), imgw="92%"))

blocks.append(PB); blocks.append(qblock("Question 2", "Organic Worksheet 1 — part (c)(i)", "3 / 4", im(os.path.abspath(pdfimg('oc1', 1, 2)), cls="qi"),
    M(a_q2), [
        no("<b>Definition:</b> “same molecular formula but different arrangement of atoms in space” describes <b>stereoisomers</b>. Structural isomers have the same molecular formula but <b>different structural formulae</b> (different bonding/connectivity) — 0 marks."),
        ok("<b>chain</b> isomerism."), ok("<b>position(al)</b> isomerism."), ok("<b>functional group</b> isomerism."),
        tp("Learn the pair: structural = different <u>structural formulae</u>; stereo = different arrangement <u>in space</u>. Write “functional group isomerism” in full."),
    ], None, imgw="88%"))

blocks.append(PB); blocks.append(qblock("Question 3", "Organic Worksheet 1", "9 / 9",
    "<p>Draw these structures (in skeletal formula) and for each write the <b>molecular formula</b> and the <b>structural formula</b>:</p>"
    "<ol type='a'><li>Pent-2-ene</li><li>2-methylpropan-2-ol</li><li>Pentan-2-one</li></ol>",
    M(a_q3), [
        ok("<b>(a) Pent-2-ene</b> — C₅H₁₀ ✓, skeletal ✓ (C=C between carbons 2 and 3), structural formula <b>CH₃CH=CHCH₂CH₃</b> ✓. Displayed formula also correct."),
        ok("<b>(b) 2-methylpropan-2-ol</b> — C₄H₁₀O ✓, skeletal ✓ (central C with OH and three CH₃), structural formula CH₃C(OH)(CH₃)CH₃ ✓ (= (CH₃)₃COH)."),
        ok("<b>(c) Pentan-2-one</b> — C₅H₁₀O ✓, skeletal with C=O on carbon 2 ✓, structural formula <b>CH₃COCH₂CH₂CH₃</b> ✓."),
        tp("Well done: you wrote the structural formulae in the line form, which is what the question asks. Keep the skeletal drawing clean (the (a) skeleton is small — make the C=C clearer)."),
    ], None, imgw="100%"))

blocks.append(PB); blocks.append(qblock("Question 4", "Organic Worksheet 1", "10 / 10",
    "<p>Draw the chain isomers of hexane (draw all in skeletal formula, then name each as well).</p>",
    M(a_q4), [
        ok("<b>hexane</b> — displayed + skeletal ✓ (2 marks)."),
        ok("<b>2-methylpentane</b> — CH₃ on carbon 2 ✓ (2 marks)."),
        ok("<b>3-methylpentane</b> — CH₃ on carbon 3 ✓ (2 marks)."),
        ok("<b>2,2-dimethylbutane</b> — two CH₃ on carbon 2 ✓ (2 marks)."),
        ok("<b>2,3-dimethylbutane</b> — CH₃ on carbons 2 and 3 ✓ (2 marks)."),
        tp("All 5 isomers found and named — complete. In a skeletal formula do <u>not</u> write CH₃/CH₂/H on the corners; the zigzag alone shows the carbons (you may label a substituent such as OH or Cl)."),
    ], None, imgw="62%"))

blocks.append(PB); blocks.append(qblock("Question 5 — part (a)", "Organic Worksheet 1", "2 / 2",
    "<img class='qi q7' src='" + M(q5q) + "'>",
    M(a_q7), [
        ok("<b>W = hept-2-ene, C₇H₁₄.</b>"),
        ok("<b>Hept-1-ene</b> — 7 carbons with the C=C on the end bond ✓ (not E/Z)."),
        ok("<b>Hept-3-ene</b> — C=C between carbons 3 and 4 ✓ (this is the one that shows E/Z isomerism)."),
        tp("Draw the double bond as two clear, equal parallel lines; yours is easy to miss in the box. Your displayed hept-1-ene underneath is correct, but only the skeletal was required."),
    ], None, imgw="82%"))

rows = [("MCQ Q1", "Isomeric alcohols", "0 / 1"), ("Q1(b)", "Chain isomers of C₄H₈", "0 / 1"),
        ("Q2(c)(i)", "Structural isomerism — definition and types", "3 / 4"),
        ("Q3", "Pent-2-ene, 2-methylpropan-2-ol, pentan-2-one", "9 / 9"),
        ("Q4", "Isomers of hexane", "10 / 10"), ("Q5(a)", "Positional isomers of hept-2-ene", "2 / 2")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Organic Worksheet 1 — Introduction to Organic Chemistry</div>"
           "<div class='big'>24 / 27 &nbsp; <span>(89%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> drawing and naming structures — all 5 hexane isomers found, molecular and structural formulae correct, positional isomers of hept-2-ene.</p>"
           "<p><b>To work on:</b> (1) <b>structural isomers vs stereoisomers</b> — different structural formulae vs different arrangement in space; "
           "(2) <b>chain isomers vs cis/trans</b> — chain isomers differ in the carbon skeleton, so but-2-ene cis/trans cannot be the answer; "
           "(3) MCQ isomers: write the molecular formula of every option before choosing; (4) no CH₃/CH₂ labels in skeletal formulae.</p>"
           "<p style='font-size:9.5pt;color:#555'>Marks: MCQ and one-mark parts as printed; Q2 [4]; Q5(a) [2]. Q3 is out of 9 (skeletal, molecular and structural formula for each of 3 compounds); "
           "Q4 is out of 10 (skeletal + name for each of the 5 isomers). The Q3 and Q4 totals are my own scheme — adjust if you mark differently.</p></div></div>")

EXTRA = """
.q7{max-height:74mm;width:auto}.q8{max-height:42mm;width:auto}
.toc td.n{width:24mm;white-space:nowrap}
.cover .big{font-size:34pt;font-weight:bold;color:#c62828;margin:0 0 8mm;font-family:'Bradley Hand','Noteworthy',cursive}
.cover .big span{font-size:20pt}
.sumtxt{width:80%;margin:8mm auto 0;text-align:left;font-size:11.5pt}
.score{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#c62828;font-size:17pt}
.qh{gap:6mm}.qh .src{flex:1;text-align:right}
.stu{break-inside:avoid;margin:2mm 0;border:1px solid #bbb;border-radius:2mm;padding:1.5mm;background:#fafafa;text-align:center}
.stu img{display:block;margin:0 auto;border-radius:1mm}
.lab{font-size:8pt;font-weight:bold;letter-spacing:.09em;color:#555;text-align:left;margin-bottom:1mm}
.mk{break-inside:avoid;margin:2mm 0 3mm;padding:1.5mm 3mm;border-left:4px solid #6b7280;background:#f3f4f6;font-size:10.5pt}
.mk .lab{color:#555}
.ok,.no,.tp{margin:.8mm 0;padding-left:6mm;text-indent:-6mm}
.ok span{color:#2e8b3d;font-weight:bold}.no span{color:#c62828;font-weight:bold}.tp span{color:#1b2a6b;font-weight:bold}
.fix{break-inside:avoid;background:#eaf6ea;border-left:4px solid #2e8b3d;padding:2mm 3.5mm 2.5mm;margin:2mm 0 5mm;font-size:10.5pt}
.fix .lab{color:#2e8b3d}
"""
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Organic Worksheet 1 — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(blocks) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk)
for m in msgs:
    print(" -", m)
final = os.path.join(ROOT, "output", "Chemistry", "Organic Chemistry", "Organic Worksheet 1 - Marked (2).pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
