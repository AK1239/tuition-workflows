#!/usr/bin/env python3
"""Marked submission - Moments and Pressure worksheet. Run: python3 marking/moments-pressure/build_marking.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa
from ink import S, INK
from graphs import axes, dline, dpath

job = Job(__file__)
PDF = os.path.expanduser("~/Downloads/Moments and Pressure - Worksheet (1).pdf")
T = 30


def A(page, box, marks, name):
    return job.annotate(f"p{page}.jpg", box, marks, name)


def t(x, y, words, size=T):
    return ("text", x, y, words, size)


def Q(page, name, top, bottom, w="78%"):
    return qimg(job.crop_pdf(PDF, name, page, top, bottom), w)


def svg(s, w):
    return (f"<svg viewBox='{s.minx:.0f} {s.miny:.0f} {s.maxx - s.minx:.0f} {s.maxy - s.miny:.0f}' "
            f"style='width:{w};display:block;margin:1mm auto' xmlns='http://www.w3.org/2000/svg'>" + "".join(s.p) + "</svg>")


# ---------- corrected graphs ----------
def graph_x():
    s = S("xh")
    X = lambda h: 60 + (h - .10) / .30 * 330
    Y = lambda x: 190 - x / .8 * 170
    axes(s, 60, 190, 350, 185, "", "")
    for h in (.10, .15, .20, .25, .30, .35, .40):
        s.text(X(h), 208, f"{h:.2f}", 13, sub=False)
    for x in (0, .2, .4, .6, .8):
        s.text(44, Y(x) + 4, f"{x:g}", 13, sub=False)
    s.text(235, 228, "h / m", 15, sub=False)
    s.text(22, 60, "x / m", 15, sub=False)
    dpath(s, [(X(.10), Y(.40)), (X(.286), Y(0))], INK, 2.4)
    for h, x in ((.10, .40), (.20, .185), (.286, 0)):
        s.dots(X(h), Y(x), 1)
    s.text(X(.10) + 70, Y(.40) - 6, "(0.10, 0.40)", 13, sub=False)
    s.text(X(.20) + 62, Y(.185) - 4, "(0.20, 0.18)", 13, sub=False)
    s.text(X(.286) + 48, Y(0) - 8, "(0.29, 0)", 13, sub=False)
    return svg(s, "68%")


def graph_depth():
    s = S("depth")
    axes(s, 60, 180, 340, 165, "", "")
    s.text(230, 222, "distance from A / m", 15, sub=False)
    s.text(30, 60, "depth", 15, sub=False)
    s.text(48, 196, "0", 14, sub=False)
    s.text(360, 198, "6.0", 14, sub=False)
    dline(s, (360, 180), (360, 20))
    dpath(s, [(60, 130), (360, 45)], INK, 2.4)
    s.text(128, 160, "does not start at zero", 14, sub=False, color="#c0392b")
    return svg(s, "60%")


def balloon():
    s = S("fbd")
    s.dots(150, 100, 1)
    s.arrow((150, 100), (150, 20))
    s.arrow((150, 100), (150, 170))
    s.arrow((158, 100), (158, 140))
    s.text(100, 34, "U (upthrust)", 15, sub=False)
    s.text(104, 172, "W (weight)", 15, sub=False)
    s.text(206, 132, "T (tension)", 15, sub=False)
    return svg(s, "32%")


# ---------- annotated student work ----------
a3a = A(1, (0, 70, 1240, 295), [("tick", 1120, 240), t(1140, 255, "1 / 1", 34)], "a3a")
a3bi = A(1, (0, 305, 1240, 825), [
    t(560, 335, "this is part (b)(i)"), ("tick", 660, 765), t(760, 750, "2 / 2", 34),
    t(860, 560, "moments about pivot,"), t(860, 597, "U acts upwards")], "a3bi")
a3bii = A(1, (0, 840, 1240, 1320), [("tick", 710, 1260), t(810, 1245, "3 / 3", 34),
    t(830, 1020, "use g = 9.81 in CAIE")], "a3bii")
a3c = A(1, (0, 1360, 1240, 1690), [
    ("cross", 370, 1390), t(440, 1385, "at h = 0.10, x must be 0.40"),
    ("tick", 470, 1520), t(690, 1470, "straight line, falling"),
    ("cross", 610, 1650), t(690, 1630, "x = 0 at h = 0.29"), t(1100, 1560, "1 / 3", 34)], "a3c")

b2a = A(2, (0, 75, 1240, 315), [("tick", 940, 275), t(1040, 262, "2 / 2", 34)], "b2a")
b2bi = A(2, (0, 325, 1240, 650), [
    ("tick", 250, 368), ("cross", 1180, 520), t(640, 520, "1700 N acts at 3.0 m, not at x"),
    ("cross", 620, 600), t(700, 590, "x = 2.1 m"), t(1100, 590, "1 / 3", 34)], "b2bi")
b2bii = A(2, (0, 665, 1240, 1310), [
    t(760, 800, "not needed: upthrust"), t(760, 837, "comes from the forces"),
    ("cross", 560, 1190), t(660, 1180, "U = 11 × 9.81 + 1300 = 1408 N"), t(1100, 1240, "0 / 1", 34)], "b2bii")
b2biiia = A(2, (0, 1320, 1240, 1610), [("tick", 420, 1520), t(520, 1500, "correct rearrangement")], "b2biiia")
b2biiib = A(3, (0, 60, 1240, 755), [
    ("tick", 650, 345), t(760, 500, "this works out to 0.302"),
    ("tick", 510, 690), t(600, 675, "write 0.30 (2 s.f.)"), t(1100, 675, "2 / 2", 34)], "b2biiib")
b2biv = A(3, (0, 755, 1240, 1185), [
    ("cross", 260, 1060), t(330, 1045, "not from zero"), ("cross", 700, 920),
    t(720, 960, "straight line, up to 6.0 m"), t(1100, 1140, "0 / 2", 34)], "b2biv")

c2ai = A(3, (0, 1185, 1240, 1540), [("tick", 560, 1270), ("tick", 560, 1440), t(700, 1350, "all three correct"), t(1100, 1500, "2 / 2", 34)], "c2ai")
c2aiia = A(3, (0, 1530, 1240, 1680), [("cross", 1190, 1545), t(690, 1640, "W is 3.39, not 3.34")], "c2aiia")
c2aiib = A(4, (0, 60, 1240, 505), [
    ("tick", 340, 100), t(600, 385, "U = W + T is missing (tension!)"),
    ("cross", 900, 340), t(970, 340, "2840 m³"), t(1100, 450, "1 / 3", 34)], "c2aiib")
c2b = A(4, (0, 520, 1240, 715), [("tick", 870, 565), ("tick", 700, 665), t(830, 660, "about any point"), t(1100, 550, "2 / 2", 34)], "c2b")
c2aiii = A(4, (0, 920, 1240, 1600), [
    ("cross", 520, 1150), t(590, 1150, "resultant = U − W, not U"),
    ("tick", 560, 1405), t(660, 1390, "a = F / m"),
    ("cross", 1020, 1495), t(640, 1555, "a = 400 / 3456 = 0.12 m/s²"), t(1100, 1300, "1 / 3", 34)], "c2aiii")
c2c = A(5, (0, 85, 1240, 745), [("tick", 650, 130), ("tick", 330, 345), ("tick", 640, 695), t(760, 685, "46 N    3 / 3", 34)], "c2c")


def mc(name, y, right, ans_):
    ok_ = right == ans_
    marks = [("tick", 320, y)] if ok_ else [("cross", 320, y - 18), t(400, y - 18, f"answer is {ans_}")]
    return A(5, (0, y - 45, 850, y + 40), marks, name)


m13 = mc("m13", 810, "A", "A")
m11 = mc("m11", 916, "C", "A")
m15a = mc("m15a", 1012, "D", "D")
m14a = mc("m14a", 1112, "B", "C")
m15b = mc("m15b", 1212, "C", "A")
m16 = mc("m16", 1312, "C", "A")
m14b = mc("m14b", 1408, "A", "D")
m12 = mc("m12", 1500, "B", "A")

# ---------- blocks ----------
SRC = "Physics — Forces, Moments and Pressure"
blocks = ["<h3 class='sec'>Multiple choice</h3>"]
MC = [
 ("MCQ 13", "1 / 1", Q(8, "q13", 100, 397, "62%"), m13,
  [ok("<b>A ✓</b>. Floating: weight = upthrust, so ρ<sub>i</sub><i>AHg</i> = ρ<sub>w</sub><i>A</i>(<i>H − h</i>)<i>g</i>, giving <i>h</i> = (1 − ρ<sub>i</sub>/ρ<sub>w</sub>)<i>H</i>.")]),
 ("MCQ 11", "0 / 1", Q(8, "q11", 435, 548), m11,
  [no("You chose C. Correct answer: <b>A</b>. <i>p = F/A</i> = 290 / 0.036 = 8060 Pa. Then <i>h = p/ρg</i> = 8060 / (930 × 9.81) = <b>0.88 m</b>.")]),
 ("MCQ 15 (cylinder)", "1 / 1", Q(8, "q15a", 598, 975, "62%"), m15a,
  [ok("<b>D ✓</b>. The upthrust is upwards but the cylinder moves down, so work is done <u>against</u> the upthrust, not by it.")]),
 ("MCQ 14 (X and Y)", "0 / 1", Q(9, "q14a", 135, 545, "65%"), m14a,
  [no("You chose B. Correct answer: <b>C</b>. Same volume in the same liquid gives the same upthrust. B is wrong because X is taller, so Δ<i>p</i> = ρ<i>g</i>Δ<i>h</i> is greater for X.")]),
 ("MCQ 15 (sphere)", "0 / 1", Q(9, "q15b", 605, 890, "62%"), m15b,
  [no("You chose C. Correct answer: <b>A</b>. Upthrust = ρ<i>gV</i> is <u>constant</u> (uniform density, same volume). As the sphere speeds up, drag increases, so the resultant force decreases.")]),
 ("MCQ 16", "0 / 1", Q(10, "q16", 105, 365), m16,
  [no("You chose C. Correct answer: <b>A</b>. “To scale” means the side arrows near the top must match the top arrows, and those near the bottom must match the bottom arrows. In C the side arrows at the top are far too short.")]),
 ("MCQ 14 (lead block)", "0 / 1", Q(10, "q14b", 418, 518), m14b,
  [no("You chose A. Correct answer: <b>D</b>. Maximum pressure is on the smallest face, so the height is the longest side, 0.150 m. <i>p = ρgh</i> = 1.13 × 10<sup>4</sup> × 9.81 × 0.150 = <b>16.6 kPa</b>.")]),
 ("MCQ 12", "0 / 1", Q(10, "q12", 562, 930, "68%"), m12,
  [no("You chose B. Correct answer: <b>A</b>. The kite is in equilibrium, so <i>W</i>, <i>T</i> and <i>F</i> form a closed triangle with arrows head to tail. <i>T</i> pulls down along the string and the wind pushes up.")]),
]
for lab, sc, q, a, c in MC:
    blocks.append(block(lab, SRC, sc, q, stu(a, "70%"), c))

blocks.append("<h3 class='sec'>Structured questions</h3>")
blocks += [
 block("Cylinder (a)", SRC, "1 / 1", Q(1, "s3a", 100, 255), stu(a3a),
       [ok("Full statement: equilibrium, sum of clockwise = sum of anticlockwise moments, same point.")]),
 block("Cylinder (b)(i)", SRC, "2 / 2", Q(1, "s3bi", 262, 795, "70%"), stu(a3bi),
       [ok("2.6 × 0.40 = 0.40 × (4.0 − <i>U</i>), so <i>U</i> = 1.4 N.")]),
 block("Cylinder (b)(ii)", SRC, "3 / 3", Q(2, "s3bii", 115, 245), stu(a3bii),
       [ok("<i>U = ρgAh</i> used correctly: <i>A</i> = 1.4 × 10<sup>−3</sup> m².")]),
 block("Cylinder (c)", SRC, "1 / 3", Q(2, "s3c", 250, 785, "70%"), stu(a3c),
       [ok("Straight line with negative gradient."), no("Wrong start: (b) says <i>x</i> = 0.40 m when <i>h</i> = 0.10 m. You started at 0.8."),
        no("Wrong end: <i>x</i> reaches 0 when <i>U</i> = 4.0 N, at <i>h</i> = 0.29 m."), tip("Sketch on the printed grid and calculate two points first.")],
       fix("CORRECTION", "<p><i>U</i> = ρ<i>gAh</i> = 14<i>h</i>. Moments: 2.6<i>x</i> = 0.40(4.0 − 14<i>h</i>), so <i>x</i> = 0.62 − 2.15<i>h</i>.</p>" + graph_x())),
 block("Beam (a)", SRC, "2 / 2", Q(3, "s2a", 98, 217), stu(b2a), [ok("Both marking points given.")]),
 block("Beam (b)(i)", SRC, "1 / 3", Q(3, "s2bi", 225, 855, "70%"), stu(b2bi),
       [ok("Cylinder moment 1300 × 5.0 is correct."), no("The beam is <u>uniform</u>, so its 1700 N acts at its centre, 3.0 m from A. Only the person is at <i>x</i>.")],
       fix("CORRECTION", "<p>1300 × 5.0 = (1700 × 3.0) + (660 × <i>x</i>)</p><p>6500 = 5100 + 660<i>x</i></p><p><b><i>x</i> = 2.1 m</b></p>")),
 block("Beam (b)(ii)", SRC, "0 / 1", Q(4, "s2bii", 112, 558, "65%"), stu(b2bii, "90%"),
       [no("Not finished. You do not know <i>y</i> yet, so the volume cannot be used here."), tip("“Show that” with a floating object in equilibrium: up forces = down forces.")],
       fix("CORRECTION", "<p>Upthrust = weight of cylinder + force from beam</p><p><i>U</i> = (11 × 9.81) + 1300 = 1408 N ≈ <b>1400 N</b></p>")),
 block("Beam (b)(iii)", SRC, "2 / 2", Q(4, "s2biii", 595, 722), stu(b2biiia, "85%") + stu(b2biiib, "85%", "continued"),
       [ok("<i>A</i> = π(0.39)² = 0.478 m² and <i>y = U/ρgA</i> = 0.30 m.")]),
 block("Beam (b)(iv)", SRC, "0 / 2", Q(5, "s2biv", 103, 625, "65%"), stu(b2biv),
       [no("The line starts at zero. With the person at A the cylinder still carries part of the beam’s weight, so it is already submerged."),
        no("The line must be straight and continue to 6.0 m."), tip("The force on the cylinder is (5100 + 660<i>d</i>)/5.0, a linear function of <i>d</i>.")],
       fix("CORRECTION", graph_depth())),
 block("Balloon (a)(i)", SRC, "2 / 2", Q(6, "s2ai", 98, 645, "68%"), stu(c2ai, "85%"),
       [ok("<i>U</i> up, <i>W</i> and <i>T</i> down."), tip("Draw on the figure given, and make the <i>T</i> arrow much shorter than <i>W</i>.")],
       fix("MODEL ANSWER", balloon())),
 block("Balloon (a)(ii)", SRC, "1 / 3", "", stu(c2aiia, "85%") + stu(c2aiib, "85%", "continued"),
       [ok("Correct use of density."), no("The tension was left out: <i>U = W + T</i>."), no("<i>W</i> copied as 3.34 × 10<sup>4</sup> instead of 3.39 × 10<sup>4</sup>."),
        no("The mass of the balloon divided by the density of <u>air</u> does not give its volume.")],
       fix("CORRECTION", "<p><i>U</i> = <i>W + T</i> = 3.39 × 10<sup>4</sup> + 4.00 × 10<sup>2</sup> = 3.43 × 10<sup>4</sup> N</p><p><i>V = U/ρg</i> = 3.43 × 10<sup>4</sup> / (1.23 × 9.81) = <b>2840 m³</b></p>")),
 block("Balloon (a)(iii)", SRC, "1 / 3", Q(6, "s2aiii", 652, 775), stu(c2aiii, "85%"),
       [ok("Mass found from <i>W/g</i> and <i>F = ma</i> used."), no("Weight still acts after release. Resultant = <i>U − W</i> (equal to the old tension, 400 N)."),
        tip("An answer of 9.8 m s<sup>−2</sup> for a balloon rising gently is a sign to check.")],
       fix("CORRECTION", "<p><i>m = W/g</i> = 3.39 × 10<sup>4</sup> / 9.81 = 3456 kg</p><p>resultant = <i>U − W</i> = 400 N</p><p><i>a</i> = 400 / 3456 = <b>0.12 m s<sup>−2</sup></b></p>")),
 block("Shelf (b)", SRC, "2 / 2", Q(7, "s2b", 103, 222), stu(c2b),
       [ok("Zero resultant force and balanced moments."), tip("Best wording: resultant force is zero <u>and</u> resultant moment about any point is zero.")]),
 block("Shelf (c)(i)", SRC, "3 / 3", Q(7, "s2c", 228, 740, "70%"), stu(c2c, "68%"),
       [ok("Correct distances (0.325 m and 0.53 m) and vertical component <i>T</i> sin 50°. <i>T</i> = 46 N.")]),
]

rows = [
 ("MCQ", "Pressure, upthrust, forces (8 questions)", "2 / 8"),
 ("Cylinder", "Moments with upthrust, x–h sketch", "7 / 9"),
 ("Beam", "Hinged beam, floating cylinder", "5 / 10"),
 ("Balloon", "Upthrust and acceleration", "4 / 8"),
 ("Shelf", "Equilibrium conditions, wire tension", "5 / 5"),
]
page1 = cover("Forces, Moments and Pressure Worksheet", rows, [
 "<b>Strong:</b> principle of moments, <i>U = ρgAh</i>, and the shelf tension question was fully correct.",
 "<b>Work on:</b> (1) a uniform beam’s weight acts at its centre; (2) list <u>every</u> force before writing an equation; (3) sketch graphs need the correct start, end and shape; (4) pressure and upthrust multiple choice.",
])
job.finish(page1, blocks, "Moments and Pressure", "Physics/Moments and Pressure/Moments and Pressure - Worksheet - Marked.pdf")
