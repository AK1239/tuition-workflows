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
S2 = 2.2  # upscale of photo crops


def annotate(photo, box, marks, name):
    im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB").crop(box)
    im = im.resize((int(im.width * S2), int(im.height * S2)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    rnd = random.Random(name)
    ox, oy = box[0], box[1]
    P = lambda x, y: ((x - ox) * S2, (y - oy) * S2)
    for m in marks:
        kind, x, y = m[0], m[1], m[2]
        if kind == "tick":
            s = (m[3] if len(m) > 3 else 26) * S2
            px, py = P(x, y)
            pts = [(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)]
            d.line(pts, fill=RED, width=int(5), joint="curve")
        elif kind == "cross":
            s = (m[3] if len(m) > 3 else 26) * S2
            px, py = P(x, y)
            d.line([(px, py), (px + s, py + s)], fill=RED, width=5)
            d.line([(px + s, py), (px, py + s)], fill=RED, width=5)
        elif kind == "text":
            size = int((m[4] if len(m) > 4 else 17) * S2)
            f = ImageFont.truetype(FONT, size)
            px, py = P(x, y)
            d.text((px, py), m[3], fill=RED, font=f)
        elif kind == "ring":
            px, py = P(x, y); r = m[3] * S2
            d.ellipse([px - r, py - r, px + r, py + r], outline=RED, width=4)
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
butan2ol = sk("m_butan2ol", 4, subs={1: [("u", "OH", 1)]}, caption="butan-2-ol")
meprop2ol = sk("m_meprop2ol", 3, subs={1: [("u", "OH", 1), ("d", "C", 1)]}, caption="2-methylpropan-2-ol")
dm22 = sk("m_dm22", 4, subs={1: [("u", "C", 1), ("d", "C", 1)]}, caption="2,2-dimethylbutane")
mepent3 = sk("m_mepent3", 5, subs={2: [("d", "C", 1)]}, caption="3-methylpentane")
row = lambda *a: "<div class='molrow'>" + "".join(a) + "</div>"

# ---- annotated photo crops
a_mcq = annotate("p4.jpg", (60, 165, 660, 420), [
    ("tick", 548, 262, 28),
    ("text", 362, 222, "B says butan-2-ol", 15),
    ("text", 345, 340, "2-methylpropan-2-ol", 15)], "mcq")
a_q1b = annotate("p5.jpg", (60, 200, 710, 520), [
    ("tick", 505, 255), ("tick", 365, 340), ("tick", 585, 440)], "q1b")
a_q2 = annotate("p5.jpg", (60, 590, 700, 880), [
    ("tick", 300, 700), ("tick", 322, 778), ("tick", 342, 812), ("tick", 405, 845)], "q2")
a_q3a = annotate("p4.jpg", (70, 440, 580, 830), [
    ("tick", 228, 505), ("cross", 392, 615, 26), ("text", 330, 650, "displayed, not structural", 15), ("tick", 262, 785)], "q3a")
a_q3b1 = annotate("p4.jpg", (70, 830, 600, 1050), [
    ("text", 362, 836, "propan-2-ol", 17), ("tick", 238, 936)], "q3b1")
a_q3b2 = annotate("p3.jpg", (70, 160, 420, 500), [
    ("cross", 338, 205, 26), ("tick", 205, 428)], "q3b2")
a_q3c = annotate("p3.jpg", (70, 500, 440, 940), [
    ("tick", 238, 585), ("cross", 352, 695, 26), ("text", 250, 790, "displayed, not structural", 15), ("tick", 238, 890)], "q3c")
a_q4 = annotate("p2.jpg", (0, 170, 720, 930), [
    ("tick", 615, 250), ("tick", 568, 350), ("tick", 592, 510),
    ("cross", 625, 672, 30), ("text", 515, 752, "2,2-dimethylbutane", 17),
    ("text", 120, 872, "3-methylpentane is missing", 24)], "q4")
a_q7 = annotate("p1.jpg", (50, 245, 720, 520), [
    ("tick", 668, 300), ("tick", 405, 298), ("tick", 400, 392), ("tick", 425, 455),
    ("text", 425, 405, "hept-1-ene", 17), ("text", 398, 482, "hept-3-ene", 17)], "q7")

M = lambda f: "file://" + f

# ---- question blocks
PB = "<div style='break-before:page'></div>"
blocks = []
blocks.append("<h3 class='sec'>Section A — Multiple choice</h3>")
blocks.append(qblock("MCQ Q1", "Organic Worksheet 1", "1 / 1", im(os.path.abspath(pdfimg('oc1', 2, 1)), cls="qi q8"),
    M(a_mcq), [
        ok("Answer <b>B</b> is correct (both alcohols are C₄H₁₀O, so they are isomers)."),
        no("Your first drawing is <b>butan-1-ol</b> (OH on the end carbon). Option B says <b>butan-2-ol</b>, with the OH on carbon 2. "
           "Both are isomers of 2-methylpropan-2-ol, so your letter still stands, but always draw exactly what the option says."),
        tp("Name it <b>2-methylprop<u>an</u>-2-ol</b> (not “prop-2-ol”). The first H on the top row looks like a “4”."),
    ],
    "<div class='lab'>CORRECTION — the two alcohols in option B</div>" + row(butan2ol, meprop2ol), imgw="50%"))

blocks.append(PB + "<h3 class='sec'>Section B — Structured questions</h3>")
blocks.append(qblock("Question 1", "Organic Worksheet 1 — part (b)", "1 / 1", im(os.path.abspath(pdfimg('oc1', 1, 1)), cls="qi"),
    M(a_q1b), [
        ok("<b>but-1-ene</b> — structure correct (C₄H₈) and the skeletal formula has the C=C on the first bond."),
        ok("<b>2-methylprop-1-ene</b> — correct branched chain isomer (also called 2-methylpropene). Neither shows E/Z isomerism."),
        tp("Good that you named both. Drawing the skeletal formula of the second one as well would make the pair easy to compare."),
    ], None, imgw="92%"))

blocks.append(PB); blocks.append(qblock("Question 2", "Organic Worksheet 1 — part (c)(i)", "4 / 4", im(os.path.abspath(pdfimg('oc1', 1, 2)), cls="qi"),
    M(a_q2), [
        ok("<b>Definition:</b> same molecular formula but different structural formulae."),
        ok("<b>chain</b> isomerism."), ok("<b>positional</b> isomerism."), ok("<b>functional group</b> isomerism."),
        tp("Tidy the wording: “compounds that have the same molecular formula but different structural formulae” (you wrote “group of group”). "
           "Write “functional group isomerism” in full."),
    ], None, imgw="88%"))

blocks.append(PB); blocks.append(qblock("Question 3", "Organic Worksheet 1", "6 / 9",
    "<p>Draw these structures (in skeletal formula) and for each write the <b>molecular formula</b> and the <b>structural formula</b>:</p>"
    "<ol type='a'><li>Pent-2-ene</li><li>2-methylpropan-2-ol</li><li>Pentan-2-one</li></ol>",
    M(a_q3a), [
        ok("<b>(a) Pent-2-ene</b> — C₅H₁₀ ✓ and skeletal ✓ (C=C between carbons 2 and 3)."),
        no("<b>Structural formula:</b> you drew the <u>displayed</u> formula (every bond and H). A structural formula is written in a line: <b>CH₃CH=CHCH₂CH₃</b>. Your drawing is accurate but does not answer what was asked — 0 marks."),
    ], None, imgw="88%"))
blocks.append("<div class='stu'><div class='lab'>(b) 2-methylpropan-2-ol — page 1</div><img src='" + M(a_q3b1) + "' style='width:80%'></div>")
blocks.append("<div class='stu'><div class='lab'>(b) 2-methylpropan-2-ol — continued</div><img src='" + M(a_q3b2) + "' style='width:62%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + ok("<b>(b) 2-methylpropan-2-ol</b> — C₄H₁₀O ✓; skeletal (central C with OH and three CH₃) ✓.")
    + no("<b>Structural formula:</b> displayed formula drawn instead of <b>(CH₃)₃COH</b> — 0 marks.")
    + tp("Spelling of the name: <b>propan</b>-2-ol, not “propa-2-ol”.") + "</div>")
blocks.append("<div class='stu'><div class='lab'>(c) Pentan-2-one</div><img src='" + M(a_q3c) + "' style='width:70%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + ok("<b>(c) Pentan-2-one</b> — C₅H₁₀O ✓; skeletal with a clear C=O double bond ✓.")
    + no("<b>Structural formula:</b> displayed formula drawn instead of <b>CH₃COCH₂CH₂CH₃</b> — 0 marks.") + "</div>")
blocks.append("<div class='fix'><div class='lab'>CORRECTION — structural formulae (written in a line)</div><b>(a)</b> pent-2-ene: CH₃CH=CHCH₂CH₃<br><b>(b)</b> 2-methylpropan-2-ol: (CH₃)₃COH &nbsp;(or CH₃C(OH)(CH₃)CH₃)<br><b>(c)</b> pentan-2-one: CH₃COCH₂CH₂CH₃</div>")

blocks.append(PB); blocks.append(qblock("Question 4", "Organic Worksheet 1", "6 / 10",
    "<p>Draw the chain isomers of hexane (draw all in skeletal formula, then name each as well).</p>",
    M(a_q4), [
        ok("<b>hexane</b> — displayed + skeletal + C₆H₁₄ ✓ (2 marks)."),
        ok("<b>2-methylpentane</b> — CH₃ on carbon 2 ✓ name ✓ (2 marks)."),
        ok("<b>2,3-dimethylbutane</b> — both CH₃ groups on carbons 2 and 3 ✓ name ✓ (2 marks)."),
        no("Fourth isomer: your <u>displayed</u> formula is a correct <b>2,2-dimethylbutane</b>, but you named it “1,2,2-trimethylpentane”. "
           "That name is not valid (no “1-methyl”, and it would be C₈H₁₈, not C₆H₁₄), and the skeletal is hard to read — 0 marks."),
        no("<b>3-methylpentane</b> is missing. Hexane has <b>5</b> isomers; you gave 4."),
        tp("Method: start with the longest chain (6 C, then 5 C, then 4 C) and move the CH₃ branch along the chain, "
           "then check each name’s carbon count equals 6."),
    ],
    "<div class='lab'>CORRECTION — the isomers you missed or mislabelled</div>" + row(dm22, mepent3)
    + "<div style='text-align:center;font-size:10pt'>2,2-dimethylbutane, (CH₃)₃CCH₂CH₃ &nbsp;|&nbsp; 3-methylpentane, CH₃CH₂CH(CH₃)CH₂CH₃</div>",
    imgw="50%"))

blocks.append(PB); blocks.append(qblock("Question 7 — part (a)", "Organic Worksheet 2 — “Re-attempt this”", "2 / 2",
    im(os.path.abspath(pdfimg('oc2', 4, 1)), cls="qi q7"),
    M(a_q7), [
        ok("<b>W = hept-2-ene, C₇H₁₄</b> — redrawn correctly with the C=C between carbons 2 and 3."),
        ok("<b>Isomer 1: hept-1-ene</b> — C=C on the end bond, 7 carbons ✓."),
        ok("<b>Isomer 2: hept-3-ene</b> — C=C between carbons 3 and 4 ✓."),
        tp("Label each isomer with its name, and draw the double bond as two equal parallel lines (the second line in (ii) is short and thick)."),
    ],
    "<div class='lab'>NOT ATTEMPTED — parts (b)(i), (b)(ii) and (c): model answers</div>"
    "<b>(b)(i)</b> Restricted rotation about the C=C bond (the π bond stops it rotating).<br>"
    "<b>(b)(ii)</b> W has two different groups on each carbon of the C=C (H and CH₃ on one; H and C₄H₉ on the other), "
    "but hept-1-ene has an =CH₂ end with two identical H atoms.<br>"
    "<b>(c)</b> W as drawn is the trans/E form, so the stereoisomer is the cis/Z form:" + cis_hept2ene("m_z2"),
    imgw="56%"))

rows = [("MCQ Q1", "Isomeric alcohols", "1 / 1"), ("Q1(b)", "Chain isomers of C₄H₈", "1 / 1"),
        ("Q2(c)(i)", "Structural isomerism — definition and types", "4 / 4"),
        ("Q3", "Pent-2-ene, 2-methylpropan-2-ol, pentan-2-one", "6 / 9"),
        ("Q4", "Isomers of hexane", "6 / 10"), ("Q7(a)", "Positional isomers of hept-2-ene", "2 / 2")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Organic Worksheet 1 — Introduction to Organic Chemistry</div>"
           "<div class='big'>20 / 27 &nbsp; <span>(74%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> skeletal formulae, molecular formulae, accurate displayed formulae, and the definition and types of structural isomerism.</p>"
           "<p><b>To work on:</b> (1) <b>structural formula means the line form</b> (CH₃CH₂…), not the displayed drawing; (2) naming — check every name against the drawing (propan, not prop; no “1-methyl”); "
           "(3) listing isomers systematically so none is missed (hexane has 5); (4) draw exactly what an MCQ option says.</p>"
           "<p><b>Not in the submission:</b> Worksheet 2 Q5 and Q6, and Q7(b)(i), (b)(ii) and (c).</p>"
           "<p style='font-size:9.5pt;color:#555'>Marks: MCQ and one-mark parts as printed; Q2 [4]; Q7(a) [2]. Q3 is out of 9 (skeletal, molecular and structural formula for each of 3 compounds); "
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
final = os.path.join(ROOT, "output", "Chemistry", "Organic Chemistry", "Kighe Organic Worksheet - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
