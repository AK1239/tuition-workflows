#!/usr/bin/env python3
"""Marked submission - Alkenes Worksheet 2. Run: python3 marking/alkenes-ws2/build_marking.py
Pages: pdftoppm -r 200 -png <student pdf> marking/alkenes-ws2/photos/p"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
A = lambda page, box, marks, name: job.annotate("p-%d.png" % page, box, marks, name, scale=0.8)
T = lambda x, y, t, s=32: ("text", x, y, t, s)
tick = lambda x, y: ("tick", x, y, 46)
cross = lambda x, y: ("cross", x, y, 38)

# ---------- annotated pages ----------
s1a = A(1, (190, 350, 1500, 585), [tick(1370, 430), cross(1385, 485), T(940, 515, "WHY? (C=C, addition)")], "1a")
s1c = A(1, (190, 690, 1500, 1305), [tick(1160, 725), tick(930, 1020), T(960, 1130, "no curly arrows, no δ+ δ– on Br–Br"),
                                    T(960, 1180, "no Br- with lone pair")], "1c")
s1d = A(1, (75, 1435, 1500, 1835), [tick(1030, 1610), cross(1050, 1700), T(1105, 1745, "no bonds at the two ends")], "1d")
s2i = A(2, (230, 690, 1450, 950), [tick(990, 800)], "2i")
s2ii = A(2, (230, 960, 1450, 1325), [tick(560, 1180), tick(1305, 1275), T(1030, 1125, "2-oxo (not oxy)")], "2ii")
s3i = A(3, (190, 360, 1500, 700), [tick(870, 520), cross(900, 620), T(950, 630, "no curly arrows")], "3i")
s3ii = A(3, (190, 840, 1500, 1135), [tick(640, 920), tick(640, 1095)], "3ii")
s3iv = A(3, (190, 1225, 1500, 1520), [cross(580, 1440), T(640, 1440, "5 bonds on C", 30), tick(1100, 1440),
                                      T(1160, 1440, "mirror image idea", 30)], "3iv")
s4i = A(4, (180, 300, 1450, 450), [tick(1240, 365)], "4i")
s4ii = A(4, (180, 700, 1450, 940), [tick(850, 790), cross(960, 850), T(620, 885, "no curly arrows, no δ+ δ– on H–Br")], "4ii")
s4iii = A(4, (180, 1140, 1450, 1360), [tick(1000, 1250), cross(1010, 1300), T(1065, 1305, "why more stable? +I", 30)], "4iii")
s5i = A(5, (340, 540, 1510, 620), [tick(745, 590), tick(1445, 570)], "5i")
s5ii = A(5, (280, 770, 1450, 950), [cross(760, 840), cross(520, 905), T(830, 880, "this only repeats the question")], "5ii")
s5iii = A(5, (280, 1040, 1450, 1380), [tick(620, 1100), tick(620, 1170), tick(650, 1335)], "5iii")


# ---------- question crops (heights in 200 dpi pixels) ----------
def Q(page, name, top, bottom):
    return job.crop_page("photos/p-%d.png" % page, name, top, bottom, height=2200)


def blank(page, name, top, bottom, keep_x=None):
    """question crop with the student's blue ink removed."""
    from PIL import Image
    im = Image.open(job.path("photos", "p-%d.png" % page)).convert("RGB").crop((0, top, 1700, bottom))
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            if b - r > 14:
                px[x, y] = (255, 255, 255)
    out = job.path("q", name + ".png")
    squeeze(im).save(out)
    return out


q1a = blank(1, "q1a", 270, 575)
q1c = blank(1, "q1c", 615, 1300)
q1d = Q(1, "q1d", 1335, 1425)
q2h = blank(2, "q2h", 215, 692)
q2ii = Q(2, "q2ii", 950, 1015)
q3b = blank(3, "q3b", 230, 700)
q3c = blank(3, "q3c", 780, 1195)
q4i = blank(4, "q4i", 200, 470)
q4ii = blank(4, "q4ii", 480, 940)
q5 = blank(5, "q5", 225, 540)
q6 = Q(6, "q6", 200, 1100)


# ---------- model drawings ----------
def left0(mol):
    """elec_add spaces its stages assuming a molecule starts at x = 0."""
    atoms, bonds = mol
    x0 = min(a[0] for a in atoms)
    return [[x - x0, y, l] for x, y, l in atoms], bonds


H = L
ethene = ([[0, 0, "C"], [H, 0, "C"], [-H * .5, -H * .87, "H"], [-H * .5, H * .87, "H"], [H * 1.5, -H * .87, "H"], [H * 1.5, H * .87, "H"]],
          [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)])
bromoethyl = ([[0, 0, "C"], [H * 1.2, 0, "C"], [-H, 0, "H"], [0, -H, "H"], [0, H, "Br"], [H * 2.2, 0, "H"], [H * 1.2, H, "H"]],
              [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1), (1, 6, 1)])
dibromo = ([[0, 0, "C"], [H * 1.2, 0, "C"], [-H, 0, "H"], [0, -H, "H"], [0, H, "Br"], [H * 2.2, 0, "H"], [H * 1.2, H, "H"], [H * 1.2, -H, "Br"]],
           [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1), (1, 6, 1), (1, 7, 1)])
m_ethene = elec_add("w2eth", left0(ethene), 0, 1, 1, left0(bromoethyl), left0(dibromo), X="Br", Y="Br").svg()


def four(a, b, c, d, double=False, gap=1.5):
    """two central carbons: a above and b below the left one, c above and d below the right one."""
    g = H * gap
    atoms = [[0, 0, "C"], [g, 0, "C"], [-H * .6, -H * .9, a], [-H * .6, H * .9, b], [g + H * .6, -H * .9, c], [g + H * .6, H * .9, d]]
    return atoms, [(0, 1, 2 if double else 1), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)]


def cross4(left, right, up1, down1, up2, down2):
    g = H * 1.7
    atoms = [[0, 0, "C"], [g, 0, "C"], [-H * 1.5, 0, left], [g + H * 1.5, 0, right], [0, -H * 1.1, up1], [0, H * 1.1, down1],
             [g, -H * 1.1, up2], [g, H * 1.1, down2]]
    bonds = [(0, 1, 1), (0, 2, 1), (1, 3, 1), (0, 4, 1), (1, 6, 1)]
    if down1:
        bonds.append((0, 5, 1))
    if down2:
        bonds.append((1, 7, 1))
    return atoms, bonds


h_alkene = four("CH3", "CH3", "CH2OH", "CH3", double=True)
h_cation = cross4("CH3", "CH3", "CH3", "Br", "CH2OH", "")
h_cation = (h_cation[0][:7], h_cation[1])
h_prod = cross4("CH3", "CH3", "CH3", "Br", "CH2OH", "Br")
m_h = elec_add("w2h", left0(h_alkene), 0, 1, 1, left0(h_cation), left0(h_prod), X="Br", Y="Br", nuc_side="d", plus_off=(14, 24)).svg()

propene = ([[0, 0, "C"], [H * 1.2, 0, "C"], [-H * .6, -H * .9, "H3C"], [-H * .6, H * .9, "H"], [H * 1.8, -H * .9, "H"], [H * 1.8, H * .9, "H"]],
           [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)])
cat2 = ([[0, 0, "C"], [-H * 1.5, 0, "CH3"], [H * 1.5, 0, "CH3"], [0, H, "H"]], [(0, 1, 1), (0, 2, 1), (0, 3, 1)])
brp = ([[0, 0, "C"], [-H * 1.5, 0, "CH3"], [H * 1.5, 0, "CH3"], [0, H, "H"], [0, -H, "Br"]], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)])
m_hbr = elec_add("w2hbr", left0(propene), 1, 0, 0, left0(cat2), left0(brp), X="Br", Y="H").svg()


def pvc(s):
    at, bo = [], []
    for i in range(6):
        at.append([i * H * 1.15, 0, "C"])
    for i in range(6):
        k = len(at)
        at += [[i * H * 1.15, -H, "Cl" if i % 2 else "H"], [i * H * 1.15, H, "H"]]
        bo += [(i, k, 1), (i, k + 1, 1)]
    bo += [(i, i + 1, 1) for i in range(5)]
    s.mol(at, bo)
    s.line((-H * .95, 0), (-11, 0))
    s.line((5 * H * 1.15 + 11, 0), (5 * H * 1.15 + H * .95, 0))


def stereo(s):
    def one(x, br_left):
        k = -1 if br_left else 1
        s.text(x, 6, "C", 20)
        s.text(x, -42, "CH2OH", 19)
        s.line((x, -30), (x, -12))
        s.text(x - k * 82, 6, "C(CH3)2Br", 18)
        s.line((x - k * 36, 0), (x - k * 11, 0))
        for t in range(6):                       # wedge
            s.line((x + k * 9, 9), (x + k * (30 + t), 36 - t * 1.6), 1.6)
        s.text(x + k * 44, 48, "Br", 19)
        for i in range(5):                       # dashes
            cx, cy = x - k * (4 + i * 4), 13 + i * 6.5
            s.line((cx - 2 - i, cy - 1), (cx + 2 + i, cy + 1), 1.8)
        s.text(x - k * 30, 60, "CH3", 19)

    one(0, False)
    s.line((140, -55), (140, 70), 1.4)
    one(280, True)


def diacid(s):
    pts = [(i * DX, 0 if i % 2 else DY) for i in range(6)]
    at = [[x, y, ""] for x, y in pts]
    bo = [(i, i + 1, 1) for i in range(5)]
    at += [[pts[0][0] - DX, 0, "HO"], [pts[0][0], DY + H, "O"], [pts[5][0] + DX, DY, "OH"], [pts[5][0], -H, "O"], [pts[3][0], -H, ""]]
    bo += [(0, 6, 1), (0, 7, 2), (5, 8, 1), (5, 9, 2), (3, 10, 1)]
    s.mol(at, bo)


def propanone(s):
    s.mol([[0, DY, ""], [DX, 0, ""], [2 * DX, DY, ""], [DX, -H, "O"]], [(0, 1, 1), (1, 2, 1), (1, 3, 2)])


# ---------- blocks ----------
blocks = []
blocks.append(qh("Question 1", "Alkanes and alkenes with bromine; PVC", "5 / 10") + qimg(q1a, "80%") + stu(s1a, "88%", "(a) your answer — marked")
    + mk(ok("<b>(a) 1 / 2 — how ✓.</b> Alkene turns bromine water from orange to colourless; alkane shows no change (in the dark)."),
         no("<b>The “why” is missing.</b> The alkene has a C=C (high electron density) and undergoes <b>addition</b> with bromine at room temperature; the alkane has only single bonds and can react only by <b>substitution, which needs UV light</b>."),
         tip("Write “add <b>bromine water</b> to each”, not just “add liquid”.")))
blocks.append(qimg(q1c, "80%") + stu(s1c, "88%", "(c) your answers — marked")
    + mk(ok("<b>(c)(i) 2 / 2.</b> electrophilic addition ✓."),
         ok("<b>(c)(ii) 1 / 4.</b> correct carbocation intermediate with the + on the right carbon ✓."),
         no("No <b>δ+ / δ–</b> on Br–Br; no curly arrow from C=C to Br or from the Br–Br bond to Br; no <b>:Br⁻</b> with its curly arrow to C⁺. The question lists all of these."))
    + fix("MODEL ANSWER (c)(ii)", row(m_ethene)))
blocks.append(qimg(q1d, "80%") + stu(s1d, "80%", "(d) your answer — marked")
    + mk(ok("<b>1 / 2.</b> six-carbon chain with single bonds and Cl on every other carbon ✓."),
         no("A polymer chain must have <b>continuation bonds</b> sticking out of both end carbons. Without them it is a molecule with two carbons that have only three bonds."))
    + fix("MODEL ANSWER (d)", row(custom("w2pvc", pvc))))

blocks.append(qh("Question 2", "Compound H: manganate(VII) and bromine", "7 / 10") + qimg(q2h, "75%") + stu(s2i, "80%", "(a)(i) your answer — marked")
    + qimg(q2ii, "80%") + stu(s2ii, "80%", "(a)(ii) your answer — marked")
    + mk(ok("<b>(a)(i) 1 / 1.</b> diol with OH on both carbons of the old C=C; CH₂OH unchanged ✓."),
         ok("<b>(a)(ii) 2 / 2.</b> propanone CH₃COCH₃ ✓ and CH₃COCOOH ✓ (the CH₂OH is also oxidised to COOH — well spotted)."),
         tip("The name is 2-<b>oxo</b>propanoic acid (“oxo” = C=O), not “2-oxy”.")))
blocks.append(qimg(q3b, "80%") + stu(s3i, "88%", "(b)(i) your answer — marked")
    + mk(ok("<b>(b)(i) 1 / 3.</b> correct carbocation ✓ and you showed Br⁻ with a lone pair."),
         no("<b>No curly arrows at all:</b> one from C=C to Br<sup>δ+</sup> and one from the Br–Br bond to Br<sup>δ–</sup>; then one from the lone pair on Br⁻ to C⁺."))
    + fix("MODEL ANSWER (b)(i)", row(m_h)))
blocks.append(qimg(q3c, "80%") + stu(s3ii, "88%", "(b)(ii), (iii) your answers — marked") + stu(s3iv, "80%", "(b)(iv) your answer — marked")
    + mk(ok("<b>(b)(ii) 1 / 1.</b> C=C electron density repels the Br₂ electron cloud and induces a dipole ✓ — excellent."),
         ok("<b>(b)(iii) 1 / 1.</b> optical isomerism ✓."),
         ok("<b>(b)(iv) 1 / 2.</b> second structure drawn as the mirror image of the first ✓."),
         no("The chiral carbon in your drawings has <b>five bonds</b> (an extra wedge with no group). A 3D drawing has exactly four: two plain bonds, one wedge, one dashed."))
    + fix("MODEL ANSWER (b)(iv)", row(custom("w2st", stereo))))

blocks.append(qh("Question 3", "Propene + HBr · 9701/22/MJ/25 Q3(a)", "3 / 7") + qimg(q4i, "80%") + stu(s4i, "85%", "(i) your answer — marked")
    + qimg(q4ii, "80%") + stu(s4ii, "88%", "(ii) your answer — marked")
    + mk(ok("<b>(i) 1 / 1.</b> two or more molecules form a single product ✓."),
         ok("<b>(ii) 1 / 4.</b> secondary carbocation ✓."),
         no("Missing: <b>δ+H–Br<sup>δ–</sup></b>; curly arrows from C=C to H and from the H–Br bond to Br; curly arrow from the Br⁻ lone pair to C⁺."))
    + fix("MODEL ANSWER (ii)", row(m_hbr)))
blocks.append(stu(s4iii, "88%", "(iii) your answer — marked")
    + mk(ok("<b>(iii) 1 / 2.</b> goes through the secondary carbocation, which is more stable than the primary ✓."),
         no("Say <b>why</b>: it has <b>two alkyl groups</b> whose <b>positive inductive effect</b> (electron donating) spreads the positive charge.")))

blocks.append(qh("Question 4", "Stereoisomerism: but-1-ene + HCl · 9701/21/ON/17 Q3(d)", "5 / 7") + qimg(q5, "80%") + stu(s5i, "92%", "(i) your answer — marked")
    + stu(s5ii, "85%", "(ii) your answer — marked") + stu(s5iii, "80%", "(iii), (iv) your answers — marked")
    + mk(ok("<b>(i) 2 / 2.</b> same structural formula ✓, different arrangement of atoms in space ✓."),
         no("<b>(ii) 0 / 2.</b> “No geometrical / no optical isomerism” names what is missing; the question asks <b>why</b>."),
         ok("<b>(iii) 2 / 2.</b> X = 2-chlorobutane ✓, Y = 1-chlorobutane ✓."),
         ok("<b>(iv) 1 / 1.</b> optical ✓."))
    + fix("CORRECTION (ii)", "1. One carbon of the C=C has two identical atoms (two H), so there is no geometrical isomerism.<br>"
          "2. There is no chiral carbon (no carbon with four different groups), so there is no optical isomerism."))

blocks.append(qh("Question 5", "T with hot concentrated KMnO₄ · 9701/21/MJ/22 Q3(b)", "0 / 2") + qimg(q6, "70%")
    + mk(no("<b>Not attempted — 0 / 2.</b>"),
         tip("Two changes happen: the <b>C=C splits</b> (the end with two CH₃ becomes a ketone, the =CH end becomes COOH) and the <b>aldehyde</b> is oxidised to COOH."))
    + fix("MODEL ANSWER", row(custom("w2pr", propanone, caption="propanone"), custom("w2da", diacid, caption="3-methylhexanedioic acid"))
          + "CH₃COCH₃ &nbsp;and&nbsp; HOOCCH₂CH₂CH(CH₃)CH₂COOH"))

rows = [("Q1", "Alkanes and alkenes with bromine; PVC", "5 / 10"), ("Q2", "Compound H: manganate(VII) and bromine", "7 / 10"),
        ("Q3", "Propene + HBr", "3 / 7"), ("Q4", "Stereoisomerism: but-1-ene + HCl", "5 / 7"),
        ("Q5", "T with hot concentrated manganate(VII) (not attempted)", "0 / 2")]
page1 = cover("Alkenes Worksheet 2", rows, [
    "<b>Strong:</b> manganate(VII) products (including oxidising the CH₂OH), the induced dipole explanation, carbocation intermediates, definitions and naming.",
    "<b>Work on first: curly arrows.</b> None of your three mechanisms has any, which lost <b>8 marks</b>. Every mechanism needs: dipole, arrow from C=C, arrow from the bond that breaks, carbocation, lone pair and arrow from the ion to C⁺.",
    "<b>Also:</b> when asked <b>why</b>, give the cause (+I effect; two identical H; no chiral carbon); draw continuation bonds on polymers; try every question.",
])
job.finish(page1, blocks, "Alkenes Worksheet 2", "Chemistry/Organic Chemistry/Alkenes Worksheet 2 - Marked.pdf")
