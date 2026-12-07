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



# ---------- annotated crops (pixel coordinates, S upscales the small photos) ----------
mcq_marks = [("cross", 262, 180, 14), ("text", 300, 172, "D", 26),
             ("tick", 262, 205, 14),
             ("cross", 262, 233, 14), ("text", 300, 225, "C", 26),
             ("tick", 262, 261, 14),
             ("tick", 262, 289, 14),
             ("tick", 262, 316, 14),
             ("cross", 262, 340, 14), ("text", 300, 332, "D", 26)]
a_mcq = annotate("p1.png", (60, 160, 420, 375), mcq_marks, "mcq", 2.0)
a_q3a = annotate("p1.png", (40, 420, 607, 600), [("tick", 560, 436, 24), ("tick", 330, 575, 24), ("tick", 300, 548, 24), ("tick", 360, 523, 24)], "q3a", 1.6)
a_q3c1 = annotate("p1.png", (40, 600, 607, 910), [("tick", 385, 865, 24), ("tick", 420, 690, 22)], "q3c1", 1.6)
a_q3c2 = annotate("p2.png", (30, 140, 540, 262), [("tick", 400, 170, 22), ("tick", 330, 225, 22)], "q3c2", 1.8)
a_hi1 = annotate("p2.png", (30, 285, 540, 450), [("tick", 140, 325, 20), ("tick", 480, 410, 22)], "hi1", 1.8)
a_hi2 = annotate("p2.png", (30, 465, 540, 500), [("cross", 140, 470, 20), ("text", 200, 468, "not attempted: 0.054 mol H2, 0.392 mol HI", 17)], "hi2", 1.8)
a_hi3 = annotate("p2.png", (30, 520, 540, 700), [("tick", 420, 660, 22)], "hi3", 1.8)

q_a1 = qcrop(1, "q_a1", 160, 610)
q_a2 = qcrop(1, "q_a2", 672, 800)
q_b1 = qcrop(2, "q_b1", 100, 440)
q_b2 = qcrop(2, "q_b2", 535, 900)
q_c1 = qcrop(3, "q_c1", 105, 300)
q_c2 = qcrop(3, "q_c2", 380, 565)
q_c3 = qcrop(3, "q_c3", 625, 890)
q_s1 = qcrop(4, "q_s1", 175, 690)
q_s2 = qcrop(5, "q_s2", 100, 880)
q_h1 = qcrop(6, "q_h1", 140, 940)
q_h2 = qcrop(7, "q_h2", 100, 380)

blocks = []
blocks.append("<h3 class='sec'>Section A — Multiple choice</h3>")
blocks.append(qh("Your answers", "all 7 MCQs", "4 / 7") + stu(a_mcq, "62%", "YOUR ANSWERS — marked (correct letter shown for the wrong ones)"))
blocks.append(qh("MCQ 1", "Haber process graphs · 9701/11/MJ/24 Q14", "0 / 1") + qimg(q_a1, "72%")
    + mk(no("You left this blank (“?”). The correct answer is <b>D</b>."),
         ok("The reaction N₂ + 3H₂ ⇌ 2NH₃ has fewer moles of gas on the right, so a <b>higher pressure</b> increases the % NH₃ (the curves rise). It is exothermic, so a <b>higher temperature</b> lowers the % NH₃: the 400 °C curve must be <u>above</u> the 500 °C curve. Only D shows both."),
         tp("Mark scheme: D. Quick rule: pressure up gives the curve up; temperature up (exothermic) gives the curve down.")))
blocks.append(qh("MCQ 2", "Ca₅(PO₄)₃OH solubility · 9701/12/ON/24 Q13", "1 / 1") + qimg(q_a2, "80%")
    + mk(ok("<b>A (NH₃)</b> ✓. NH₃ is a base: NH₃ + H₂O ⇌ NH₄⁺ + OH⁻ adds OH⁻, so the equilibrium shifts to the left and <b>more solid</b> forms."),
         tp("The others remove OH⁻ or PO₄³⁻ (NH₄⁺ and CH₃CO₂H react with OH⁻) so the solid dissolves; NaCl has no effect. Mark scheme: A.")))
blocks.append(qh("MCQ 3", "N₂O₄ ⇌ 2NO₂ · 9701/11/MJ/25 Q10", "0 / 1") + qimg(q_b1, "72%")
    + mk(no("You chose <b>D</b>. The answer is <b>C</b>."),
         ok("K<sub>c</sub> only changes with <u>temperature</u>, so A and B (pressure) are out. K<sub>c</sub> rises from 0.115 to 1.70 × 10³, so the position moves to the <b>right</b>. The forward reaction is endothermic (ΔH = +58.0 kJ mol⁻¹), so heating favours it: the temperature <b>increases</b>."),
         tp("Rule: for an endothermic forward reaction, K<sub>c</sub> increases when T increases; for an exothermic one, K<sub>c</sub> decreases. Mark scheme: C.")))
blocks.append(qh("MCQ 4", "H₂ + I₂ ⇌ 2HI, new equilibrium · 9701/13/MJ/25 Q5", "1 / 1") + qimg(q_b2, "72%")
    + mk(ok("<b>C (1.11 mol dm⁻³)</b> ✓. The forward reaction is exothermic, so raising T shifts the equilibrium to the left: HI is the component that <b>falls</b>, from 0.98 to 0.80 (a drop of 0.18)."),
         ok("From 2HI → H₂ + I₂, H₂ rises by 0.18 / 2 = 0.09: 1.02 + 0.09 = <b>1.11 mol dm⁻³</b>. Mark scheme: C.")))
blocks.append(qh("MCQ 5", "Contact and Haber processes · 9701/12/ON/25 Q13", "1 / 1") + qimg(q_c1, "80%")
    + mk(ok("<b>D</b> ✓: a catalyst (V₂O₅) speeds up the forward and backward reactions equally, so the <u>position of equilibrium is unchanged</u>."),
         tp("<b>You asked: “what is homogeneous?”</b> A homogeneous catalyst is in the <u>same phase</u> as the reactants; a heterogeneous catalyst is in a <u>different phase</u>. The Haber process uses solid iron with gaseous reactants, so it is heterogeneous (C is wrong); V₂O₅ (s) in the Contact process is heterogeneous too."),
         tp("The other options: A is wrong, K<sub>p</sub> for the Haber process has units (Pa⁻²); B is wrong, K<sub>p</sub> depends only on temperature. Mark scheme: D.")))
blocks.append(qh("MCQ 6", "Which K<sub>p</sub> has no units · 9701/12/MJ/24 Q14", "1 / 1") + qimg(q_c2, "78%")
    + mk(ok("<b>A</b> ✓: K<sub>p</sub> = p(HI)² / (p(H₂) × p(I₂)); there are 2 moles of gas on each side, so the pressure units cancel. Mark scheme: A."),
         tp("Check B (4 → 2 moles: Pa⁻²), C (2 → 1: Pa⁻¹) and D (3 → 2: Pa⁻¹) by counting moles of gas on each side.")))
blocks.append(qh("MCQ 7", "SO₂ + O₂ ⇌ 2SO₃, mole fractions · 9701/12/MJ/25 Q4", "0 / 1") + qimg(q_c3, "72%")
    + mk(no("You left this blank (“?”). The correct answer is <b>D</b>."),
         ok("At equilibrium: SO₃ = 0.8 mol, so SO₂ = 1.0 − 0.8 = 0.2 mol and O₂ = 1.0 − 0.4 = 0.6 mol. Total = 0.2 + 0.6 + 0.8 = 1.6 mol. Mole fraction of SO₃ = 0.8 / 1.6 = <b>0.5</b>, which is less than 0.8 ✓."),
         tp("Why the others fail: A, SO₂ (0.2) is <u>less</u> than O₂ (0.6); B, K<sub>p</sub> has units of Pa⁻¹; C, a lower temperature favours the exothermic forward reaction, so <u>more</u> SO₃. Mark scheme: D.")))

blocks.append("<h3 class='sec'>Section B — Structured questions</h3>")
blocks.append(qh("Question 1", "Le Chatelier and Fe³⁺/SCN⁻ · 9701/21/MJ/24 Q3", "9 / 9") + qimg(q_s1, "78%") + stu(a_q3a, "78%", "(a) and (b) — your answers")
    + mk(ok("<b>(a) 2 / 2.</b> “if a change is made … the position of equilibrium moves to minimise that change” ✓ (M1: the equilibrium shifts; M2: to minimise the change)."),
         ok("<b>(b) 3 / 3.</b> more yellow / less red ✓; concentration of FeSCN²⁺ lower ✓; K<sub>c</sub> lower ✓ (the forward reaction is exothermic, so heating shifts it to the left)."),
         tp("Mark scheme (9701/21/MJ/24): appearance “paler red / more yellow / less orange”; [FeSCN²⁺] lower; K<sub>c</sub> lower.")))
blocks.append(qimg(q_s2, "78%") + stu(a_q3c1, "78%", "(c)(i) — your answer") + stu(a_q3c2, "78%", "(c)(ii) — your answer")
    + mk(ok("<b>(c)(i) 2 / 2.</b> initial [Fe³⁺] = 1.30 × 10⁻³ + 0.300 × 10⁻³ = 1.60 × 10⁻³ mol dm⁻³ ✓ (M1); × 25.0 / 1000 = <b>4.00 × 10⁻⁵ mol</b> ✓ (M2). Add the unit mol to the answer."),
         ok("<b>(c)(ii) 2 / 2.</b> K<sub>c</sub> = [FeSCN²⁺] / ([Fe³⁺][SCN⁻]) = 0.300 × 10⁻³ / (1.30 × 10⁻³)² = <b>178</b> ✓; units <b>mol⁻¹ dm³</b> ✓ (worked out from the unit fraction)."),
         tp("Mark scheme: initial amount 4.00 × 10⁻⁵ mol; K<sub>c</sub> = 178, units mol⁻¹ dm³.")))
blocks.append(qh("Question 2", "H₂ + I₂ ⇌ 2HI · 9701/24/MJ/25 Q3", "4 / 7") + qimg(q_h1, "78%") + stu(a_hi1, "78%", "(a)(i) and (a)(ii) — your answers") + stu(a_hi2, "78%", "(b) — your answer")
    + mk(ok("<b>(a)(i) 1 / 1.</b> 0.200 × 32.90 / 1000 = <b>6.58 × 10⁻³ mol</b> ✓."),
         ok("<b>(a)(ii) 2 / 2.</b> I₂ in 25.0 cm³ = 6.58 × 10⁻³ / 2 = 0.00329 mol ✓ (M1); × 1000 / 25.0 = <b>0.132 mol</b> ✓ (M2)."),
         no("<b>(b) 0 / 3.</b> Left blank. The I₂ falls from 0.200 to 0.154, so 0.046 mol of H₂ and I₂ reacted (M1). H₂ = 0.100 − 0.046 = <b>0.054 mol</b> (M2); HI = 0.300 + 2 × 0.046 = <b>0.392 mol</b> (M3) (the 1 : 1 : 2 ratio of the equation)."),
         tp("Mark scheme (9701/24/MJ/25): 0.00658; 0.132; 0.054 and 0.392.")))
blocks.append(qimg(q_h2, "78%") + stu(a_hi3, "78%", "(c) — your answer")
    + mk(ok("<b>(c) 1 / 1.</b> K<sub>c</sub> = n(HI)² / (n(H₂) × n(I₂)) (the volume cancels as there are 2 moles of gas on each side), so n(HI) = √(7.94 × 10² × 0.0772 × 0.0986) = <b>2.46 mol</b> ✓."),
         tp("Mark scheme: 2.46.")))

rows = [("MCQ 1–7", "Haber graphs, Ca₅(PO₄)₃OH, N₂O₄, HI, Contact/Haber, K<sub>p</sub> units, SO₃ mole fraction", "4 / 7"),
        ("Q1", "Le Chatelier; Fe³⁺ / SCN⁻ equilibrium", "9 / 9"),
        ("Q2", "H₂ + I₂ ⇌ 2HI: titration, amounts, K<sub>c</sub>", "4 / 7")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Equilibria Worksheet</div>"
           "<div class='big'>17 / 23 &nbsp; <span>(74%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> K<sub>c</sub> calculations and units (Fe³⁺/SCN⁻), the Le Chatelier definition and its application, and the HI calculation using K<sub>c</sub>.</p>"
           "<p><b>To work on:</b> (1) <b>link K<sub>c</sub> to temperature:</b> K<sub>c</sub> changes only with T, up for an endothermic forward reaction; "
           "(2) <b>ICE-style amounts for a gas equilibrium</b> (mole ratio from the equation, as in Q2(b) and MCQ 7); "
           "(3) learn the <b>homogeneous</b> (same phase) versus <b>heterogeneous</b> (different phase) catalyst; "
           "(4) the three questions marked “?” were left blank: attempt them, then check the model answers.</p>"
           "<p style='font-size:9.5pt;color:#555'>All answers checked against the Cambridge mark schemes: 9701/11/MJ/24, 9701/12/ON/24, 9701/11/MJ/25, 9701/13/MJ/25, 9701/12/ON/25, 9701/12/MJ/24, 9701/12/MJ/25, 9701/21/MJ/24 and 9701/24/MJ/25. "
           "The three “?” items (MCQ 1, MCQ 7 and Q2(b)) are marked 0 and counted.</p></div></div>")
EXTRA = open(os.path.join(ROOT, "marking", "organic-ws1b", "build_marking.py")).read().split('EXTRA = """')[1].split('"""')[0]
EXTRA += ".toc td.c{white-space:nowrap;width:22mm}.qi{max-height:92mm;width:auto;max-width:100%;display:block;margin:1mm auto}.qh{break-after:avoid}.sumtxt{font-size:9.5pt;margin-top:3mm}"
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Equilibria Worksheet — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(blocks) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk)
for m in msgs:
    print(" -", m)
outdir = os.path.join(ROOT, "output", "Chemistry", "Physical Chemistry")
os.makedirs(outdir, exist_ok=True)
final = os.path.join(outdir, "Equilibria Worksheet - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
