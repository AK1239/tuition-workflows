#!/usr/bin/env python3
"""Marked submission - Alkenes Worksheet. Run: python3 marking/alkenes/build_marking.py"""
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

# ---------- annotated student photos ----------
a_mcq = annotate("p1.jpg", (110, 300, 960, 980), [
    ("tick", 215, 320), ("tick", 215, 405), ("tick", 215, 490), ("tick", 345, 565),
    ("text", 200, 600, "no answer (B)", 22),
    ("text", 650, 648, "no letter (C)", 22),
    ("tick", 435, 785), ("tick", 720, 742), ("tick", 750, 835),
    ("text", 580, 922, "no answer (D)", 22)], "mcq", 0.95)
a_d1 = annotate("p1.jpg", (90, 985, 960, 1230), [
    ("tick", 300, 1045), ("tick", 445, 1040), ("tick", 880, 1005)], "d1", 0.95)
a_d2 = annotate("p2.jpg", (130, 110, 700, 260), [("tick", 400, 232)], "d2", 1.0)
a_3a = annotate("p2.jpg", (130, 290, 960, 560), [("tick", 650, 355)], "q3a", 0.95)
a_3b = annotate("p2.jpg", (130, 430, 960, 815), [
    ("tick", 560, 480), ("tick", 880, 650), ("text", 790, 530, "(ii)  4 / 4", 24),
    ("tick", 190, 745), ("text", 215, 782, "no mention of the +I effect of alkyl groups", 20)], "q3b", 0.95)
a_5a = annotate("p2.jpg", (130, 795, 960, 965), [("tick", 915, 840), ("text", 650, 925, "4 / 4", 24)], "q5a", 0.95)
a_5c = annotate("p2.jpg", (130, 975, 960, 1240), [
    ("tick", 580, 996), ("tick", 880, 1080), ("text", 330, 1205, "δ+ and δ– missing on Br–Br", 20)], "q5c", 0.95)
a_8d = annotate("p3.jpg", (180, 215, 960, 350), [("tick", 790, 332)], "q8d", 0.95)
a_2c = annotate("p3.jpg", (180, 360, 960, 740), [
    ("tick", 830, 440), ("text", 760, 372, "scribbled Br", 18),
    ("tick", 635, 598)], "q2c", 0.95)
a_2c3 = annotate("p3.jpg", (180, 780, 960, 930), [
    ("cross", 232, 818, 26),
    ("text", 270, 872, "says WHAT differs, not WHY (tertiary vs secondary, +I)", 20)], "q2c3", 0.95)
a_6 = annotate("p3.jpg", (180, 925, 960, 1100), [
    ("tick", 600, 940), ("tick", 460, 985), ("tick", 700, 1030),
    ("text", 590, 1066, "add: steam", 20)], "q6", 0.95)
a_9 = annotate("p4.jpg", (100, 130, 960, 470), [
    ("tick", 880, 170), ("text", 160, 285, "missing: +I effect of alkyl groups", 20),
    ("tick", 850, 345), ("text", 860, 400, "3 / 3", 22)], "q9", 0.95)
a_11 = annotate("p4.jpg", (100, 490, 960, 830), [
    ("tick", 560, 650), ("tick", 850, 640), ("tick", 660, 730)], "q11", 0.95)
a_12 = annotate("p4.jpg", (100, 830, 960, 1070), [
    ("tick", 600, 855), ("tick", 290, 905), ("tick", 270, 955)], "q12", 0.95)

Q = lambda *a, **k: qcrop(*a, **k)
qs = {
 "m1": Q(1, "q_m1", 190, 590), "m2": Q(2, "q_m2", 110, 600), "m3": Q(2, "q_m3", 625, 820),
 "m4": Q(3, "q_m4", 110, 355), "m5": Q(3, "q_m5", 390, 560), "m6": Q(3, "q_m6", 595, 830),
 "m7": Q(4, "q_m7", 120, 370), "m8": Q(4, "q_m8", 405, 565), "m9": Q(5, "q_m9", 110, 170),
 "m10": Q(5, "q_m10", 210, 515),
 "d": Q(6, "q_d", 140, 680), "q3": Q(7, "q_3", 100, 710), "q5a": Q(8, "q_5a", 120, 385),
 "q5c": Q(8, "q_5c", 425, 755), "q8": Q(9, "q_8", 100, 280), "q2": Q(10, "q_2", 100, 650),
 "q2b": Q(10, "q_2b", 650, 900), "q6": Q(11, "q_6", 110, 345), "q9": Q(12, "q_9", 100, 560),
 "q11": Q(13, "q_11", 110, 520), "q12": Q(14, "q_12", 110, 625)}
SM = "<div class='sm'>"
def qi(k, w="70%"):
    return qimg(qs[k], w)

blocks = []
blocks.append("<h3 class='sec'>Multiple choice</h3>")
MC = [
 ("m1", (110, 305, 600, 390), [("tick", 215, 320)], "1 / 1", "9701/11/MJ/24 Q29",
  [ok("<b>Your answer A ✓ — correct answer A.</b> Excess cold dilute acidified MnO₄⁻ adds two OH across <u>each</u> C=C (a diol at both double bonds); the alcohol OH is untouched.")]),
 ("m2", (110, 392, 600, 440), [("tick", 215, 405)], "1 / 1", "9701/12/ON/23 Q30",
  [ok("<b>Your answer A ✓ — correct answer A.</b> The first HBr puts Br on the tertiary carbon (the C with the methyl); the second goes to C2 of the terminal C=C.")]),
 ("m3", (110, 435, 960, 520), [("tick", 215, 490)], "1 / 1", "9701/12/MJ/23 Q31",
  [ok("<b>Your answer C ✓ — correct answer C.</b> Methylpropene gives a <b>tertiary</b> cation; propene secondary; ethene primary. Your small drawings show exactly this.")]),
 ("m4", (110, 525, 600, 600), [("tick", 345, 565)], "1 / 1", "9701/12/MJ/22 Q30",
  [ok("<b>Your answer B ✓ — correct answer B.</b> Br on the tertiary carbon of the C=C and on C5 (2,5-dibromo-2-methylhexane).")]),
 ("m5", (110, 600, 600, 645), [("text", 200, 610, "no answer (B)", 22)], "0 / 1", "9701/11/MJ/21 Q21",
  [no("<b>No answer written — correct answer B.</b> CH₃CH=CH–CH(CH₃)₂ splits into <b>ethanoic acid</b> and <b>2-methylpropanoic acid</b>: two different acids. A gives an acid + a ketone, C one diacid, and D is symmetrical so gives one acid.")]),
 ("m6", (110, 645, 960, 725), [("text", 650, 648, "no letter (C)", 22)], "0 / 1", "9701/11/MJ/21 Q29",
  [no("<b>No letter written — correct answer C.</b> Propene + HCl gives 2-chloropropane. A gives 1,2-dibromopropane, B propane-1,2-diol, D propan-2-ol. Your working (1,2-dibromo; 1,2-diol; 2-chloropropane) points to C: always write the letter, the examiner marks the letter.")]),
 ("m7", (110, 735, 560, 835), [("tick", 435, 785)], "1 / 1", "9701/11/ON/20 Q21",
  [ok("<b>Your answer D ✓ — correct answer D.</b> 2-methylbut-1-ene has two identical H on one C=C carbon (no geometric isomers) and gives 2-bromo-2-methylbutane, not the 1-bromo product: neither student is right.")]),
 ("m8", (560, 725, 960, 805), [("tick", 720, 742)], "1 / 1", "9701/12/MJ/20 Q25",
  [ok("<b>Your answer A ✓ — correct answer A.</b> But-1-ene is cleaved to CO₂ (from =CH₂) and propanoic acid.")]),
 ("m9", (560, 805, 960, 895), [("tick", 750, 835)], "1 / 1", "9701/11/ON/19 Q20",
  [ok("<b>Your answer A ✓ — correct answer A.</b> Br₂ adds to give CHClBr–CCl₂Br, which has a chiral carbon (H, Cl, Br, CCl₂Br).")]),
 ("m10", (110, 905, 960, 960), [("text", 580, 922, "no answer (D)", 22)], "0 / 1", "9701/11/ON/19 Q22",
  [no("<b>No answer written — correct answer D.</b> The ring C=C is cleaved: the carbon carrying the methyl becomes a ketone C=O and the other becomes COOH. Ring D, C(CH₃)=CH–CH(CH₃)–CH₂–CH₂, gives CH₃C(=O)CH₂CH₂CH(CH₃)COOH, the product shown.")]),
]
for i, (k, box, marks, sc, src, mkt) in enumerate(MC, 1):
    img = annotate("p1.jpg", box, marks, "mc%d" % i, 0.95)
    blocks.append("<div style='break-inside:avoid'>" + qh("MCQ %d" % i, src, sc) + qimg(qs[k], "55%") + stu(img, "80%", "YOUR ANSWER — marked") + mk(*mkt) + "</div>")

blocks.append("<h3 class='sec'>Structured questions</h3>")
blocks.append(qh("Question 1", "Hydration of propene: carbocations · 9701/21/MJ/21 Q6(d)", "4 / 4") + qi("d", "82%") + stu(a_d1, "90%", "(d)(i) your answer — marked") + stu(a_d2, "80%", "(d)(ii) your answer — marked")
    + mk(ok("<b>(d)(i) structures 2 / 2.</b> more stable = secondary CH₃C⁺HCH₃ (the + on the middle carbon); less stable = primary CH₃CH₂C⁺H₂ (+ on the end carbon). Skeletal form accepted."),
         ok("<b>(d)(i) explanation 1 / 1.</b> two alkyl (R) groups on the positive carbon donate electrons (positive inductive effect), so the cation is more stable ✓."),
         ok("<b>(d)(ii) 1 / 1.</b> propan-2-ol ✓."),
         tp("The same question appears again as Q6(d) at the end of the worksheet (“same question”): counted once. Mark scheme 9701/21/MJ/21 Q6(d)(i): CH₃C⁺(H)CH₃ more stable; CH₃CH₂C⁺H₂ less stable; greater +I effect of two alkyl groups.")))
blocks.append(qh("Question 2", "Propene + HBr: addition and mechanism · 9701/22/MJ/25 Q3(a)", "6 / 7") + qi("q3", "82%")
    + stu(a_3a, "90%", "(a)(i) your answer") + stu(a_3b, "90%", "(a)(ii), (iii) your answers — marked")
    + mk(ok("<b>(i) 1 / 1.</b> two (or more) molecules react to form <b>one</b> product ✓."),
         ok("<b>(ii) 4 / 4.</b> arrow from C=C to H ✓; dipole δ+H–Brδ– and arrow from H–Br bond to Br ✓; secondary carbocation ✓; lone-pair arrow from :Br⁻ to C⁺ ✓ (and the product 2-bromopropane)."),
         ok("<b>(iii) 1 / 2.</b> 2-bromopropane is formed from the more stable (secondary) carbocation ✓."),
         no("The second mark needs the <b>reason</b> it is more stable: the (positive) inductive effect of more alkyl groups (two methyl groups) on the C⁺. “Br attaches to the carbon with fewer hydrogens” is Markovnikov’s rule, which only states the outcome."),
         tp("Mark scheme (9701/22/MJ/25 Q3(a)(iii)): M1 more stable intermediate / carbocation; M2 positive inductive effect of more alkyl groups (2 methyl groups rather than 1 ethyl).")))
blocks.append(qh("Question 3", "2-methylpropene + HBr, and ethene + Br₂", "9 / 10") + qi("q5a", "82%") + stu(a_5a, "90%", "(ii) your answer — marked")
    + mk(ok("<b>HBr + 2-methylpropene 4 / 4.</b> arrow from C=C to H ✓; dipoles δ+ δ– and bond arrow to Br ✓; tertiary carbocation ✓; lone-pair arrow from :Br⁻ to C⁺ ✓; product 2-bromo-2-methylpropane ✓.")))
blocks.append(qi("q5c", "82%") + stu(a_5c, "90%", "(c) your answers — marked")
    + mk(ok("<b>(i) 2 / 2.</b> electrophilic addition ✓ (the full name needs both words)."),
         ok("<b>(ii) 3 / 4.</b> arrow from C=C to Br ✓; arrow from the Br–Br bond ✓; carbocation intermediate ✓; arrow from :Br⁻ lone pair to C⁺ ✓; product 1,2-dibromoethane ✓."),
         no("The question says “include <b>partial charges</b>”: Br–Br must be drawn <b>δ+ Br–Br δ–</b> (the approaching π bond induces the dipole). That mark is lost.")))
blocks.append(qh("Question 4", "Hot concentrated manganate(VII) and compound J", "2 / 2") + qi("q8", "82%") + stu(a_8d, "90%")
    + mk(ok("<b>(d) 2 / 2.</b> J = 2-methylpent-2-ene, (CH₃)₂C=CHCH₂CH₃. Cleaving the C=C: the =CH end becomes a <b>carboxylic acid</b> (propanoic acid, CH₃CH₂COOH) and the =C(CH₃)₂ end becomes a <b>ketone</b> (propanone, CH₃COCH₃) ✓, with skeletal and condensed formulae.")))
blocks.append(qh("Question 5", "C and D with HBr · 9701/21/ON/23 Q4(c)", "4 / 6") + qi("q2", "82%") + stu(a_2c, "90%", "(i), (ii) your answers — marked") + qi("q2b", "82%") + stu(a_2c3, "90%", "(iii) your answer — marked")
    + mk(ok("<b>(i) 3 / 3.</b> arrow from C=C to H of H–Brδ ✓ with dipole and bond arrow; tertiary carbocation (+ on the carbon with the methyl) ✓; lone-pair arrow from :Br⁻ to C⁺ ✓."),
         tp("Your final structure has a smudged “Br” on the top bond as well as the Br at the bottom: cross out any stray label so the product clearly has <u>one</u> Br (on the carbon with the two methyl groups)."),
         ok("<b>(ii) 1 / 1.</b> F = 2-bromo-3-methylbutane (CH₃CHBrCH(CH₃)₂), which is chiral (4 different groups on C2) ✓, with the correct name, skeletal formula and equation."),
         no("<b>(iii) 0 / 2.</b> “Different positions of the double bond, so different products / carbocations” only restates the question. The scheme wants: C forms a <b>tertiary</b> and a secondary carbocation, D forms a secondary and a primary carbocation; alkyl groups have a positive inductive effect, so the more alkyl groups, the more stable the carbocation (the tertiary one is more stable); so the major products differ. Any two points = 1 mark, any four = 2."),
         tp("Mark scheme: 9701/21/ON/23 Q4(c)(i)–(iii).")))
blocks.append(qh("Question 6", "Hydration of propene · 9701/21/MJ/21 Q6(a), (b)", "3 / 3") + qi("q6", "82%") + stu(a_6, "90%")
    + mk(ok("<b>(a) 1 / 1.</b> hydration (electrophilic addition) ✓. The scheme says “addition”."),
         ok("<b>(b) 2 / 2.</b> catalyst H₃PO₄ ✓ (phosphoric(V) acid or sulfuric acid); conditions: high temperature and pressure ✓ (scheme: steam / heat (and pressure))."),
         tp("Say <b>steam</b> in the conditions: propene reacts with steam (H₂O(g)) at about 300 °C, 60–70 atm."),
         tp("Part (d) of this question is the same as Question 1 (counted once).")))
blocks.append(qh("Question 7", "HI + propene · 9701/22/ON/21 Q1(g)", "4 / 5") + qi("q9", "82%") + stu(a_9, "90%", "your answers — marked")
    + mk(ok("<b>(i) 2-iodopropane ✓ (1 / 2).</b> You say it forms the secondary carbocation (✓ M1: formed from the more stable secondary carbocation)."),
         no("M2 missing: the carbocation is more stable because of the (positive) inductive effect of the <b>two alkyl groups</b> (you gave this reason in Question 1, but it must be written here too). “Fewer hydrogens” is not an explanation."),
         ok("<b>(ii) 3 / 3.</b> arrow from C=C to H and from H–I bond to I ✓ (M1); lone-pair arrow from :I⁻ to C⁺ ✓ (M2); secondary carbocation and 2-iodopropane ✓ (M3). You have overwritten an “I” with an “H” on the product: neater to rub it out cleanly so the examiner reads only one atom."),
         tp("Mark scheme 9701/22/ON/21 Q1(g)(i), (ii): M1 formed from a more stable (secondary) carbocation; M2 greater +I effect of two alkyl groups; mechanism M1–M3 as above.")))
blocks.append(qh("Question 8", "But-1-ene + steam: intermediate ions", "4 / 4") + qi("q11", "82%") + stu(a_11, "90%", "your answers — marked")
    + mk(ok("<b>(i) 2 / 2.</b> secondary ion CH₃CH₂C⁺HCH₃ ✓ and primary ion CH₃CH₂CH₂C⁺H₂ ✓ (the two intermediates that give butan-2-ol and butan-1-ol)."),
         ok("<b>(ii) 2 / 2.</b> the secondary ion is more stable ✓ because it has two alkyl groups donating electrons (+I effect) to the positive carbon ✓. You wrote “more stable” instead of circling: write the ring too.")))
blocks.append(qh("Question 9", "2-methylbut-1-ene with manganate(VII) · 9701/21/MJ/20 Q6(b), (c)", "3 / 3") + qi("q12", "82%") + stu(a_12, "90%", "your answers — marked")
    + mk(ok("<b>(b)(i) 1 / 1.</b> hot and concentrated ✓ (acidified manganate(VII))."),
         ok("<b>(b)(ii) 1 / 1.</b> oxidation ✓."),
         ok("<b>(c) 1 / 1.</b> X = HCOOH (methanoic acid), which is oxidised on to CO₂ + H₂O ✓."),
         tp("Mark scheme 9701/21/MJ/20 Q6(b)(i) hot AND concentrated; (b)(ii) oxidation; (c) HCO₂H or HCOOH.")))

rows = [("MCQ 1–10", "Seven correct; Q5, Q6 and Q10 not answered (0)", "7 / 10"),
        ("Q1", "Hydration of propene: carbocations", "4 / 4"), ("Q2", "Propene + HBr: addition and mechanism", "6 / 7"),
        ("Q3", "2-methylpropene + HBr; ethene + Br₂", "9 / 10"), ("Q4", "Compound J + hot MnO₄⁻", "2 / 2"),
        ("Q5", "C and D + HBr", "4 / 6"), ("Q6", "Hydration of propene: type, catalyst, conditions", "3 / 3"),
        ("Q7", "HI + propene", "4 / 5"), ("Q8", "But-1-ene + steam: intermediates", "4 / 4"), ("Q9", "2-methylbut-1-ene + MnO₄⁻", "3 / 3")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Alkenes Worksheet</div>"
           "<div class='big'>46 / 52 &nbsp; <span>(88%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> every MCQ she answered is correct; accurate mechanisms (curly arrows, dipoles, lone pairs, carbocations); Markovnikov and oxidative cleavage understood.</p>"
           "<p><b>To work on:</b> (1) <b>write the answer letter</b> in every MCQ (Q5, Q6 and Q10 had none and score 0); "
           "(2) when asked to <b>explain</b> why a carbocation is more stable, always give the reason: the <b>positive inductive effect (+I) of more alkyl groups</b> (Q2(iii), Q7(i)); "
           "(3) explain why C and D give different products in terms of <b>tertiary vs secondary vs primary</b> carbocations (Q5(iii)); "
           "(4) put <b>δ+ / δ–</b> on Br–Br in the bromine mechanism; say <b>steam</b> for hydration conditions.</p>"
           "<p><b>Not answered:</b> MCQ 5, 6 and 10 are marked wrong (0); the correct answers (B, C, D) are in the document. "
           "The propene hydration question appears twice (Question 1 and Q6(d)); it is counted once.</p>"
           "<p style='font-size:9.5pt;color:#555'>Answers checked against the Cambridge mark schemes: MCQ 9701/11/MJ/24, 12/ON/23, 12/MJ/23, 12/MJ/22, 11/MJ/21, 11/ON/20, 12/MJ/20, 11/ON/19; "
           "structured 9701/21/MJ/21, 22/MJ/25, 21/ON/23, 22/ON/21, 21/MJ/20. "
           "</p></div></div>")
EXTRA = open(os.path.join(ROOT, "marking", "organic-ws1b", "build_marking.py")).read().split('EXTRA = """')[1].split('"""')[0]
EXTRA += ".toc td.c{white-space:nowrap;width:22mm}.qi{max-height:92mm;width:auto;max-width:100%;display:block;margin:1mm auto}.qh{break-after:avoid}.sumtxt{font-size:8.4pt;margin-top:1mm}.toc td{padding-top:.6mm;padding-bottom:.6mm}.cover h1{margin-top:0}.cover .big{margin:2mm 0}.sumtxt p{margin:1.6mm 0}.mq .qi{max-height:50mm}.sec{margin:4mm 0 2mm}"
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Alkenes Worksheet — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(blocks) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk)
for m in msgs:
    print(" -", m)
os.makedirs(os.path.join(ROOT, "output", "Chemistry", "Organic Chemistry"), exist_ok=True)
final = os.path.join(ROOT, "output", "Chemistry", "Organic Chemistry", "Alkenes Worksheet - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
