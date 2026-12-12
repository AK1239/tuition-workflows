"""Past-paper questions per section, with mark-scheme answers.

Every answer is from the official Cambridge 9702 mark scheme, except 9702/21/M/J/23 Q4
(no mark scheme on file: own answer, flagged OWN).
MCQ reasons are own working; the build checks the letters against the official keys.
"""
from ink import scene
from graphs import dline, RED
from topicnotes import A, OWN, label

MCQ = {
    "a": [
        ("w23_11:11", "C", "Torque = F × diameter: 20 = F × 0.080, so F = 250 N."),
        ("w23_11:13", "D", "The two forces F form a couple: resultant force zero, but resultant torque 2Fd is not zero."),
        ("w23_12:11", "A", "Only the component perpendicular to the handle turns it: (F cos 45°)d = Fd/√2."),
        ("w23_12:12", "C", "Torque = one force × perpendicular separation = Fd."),
        ("s24_12:11", "B", "Equal, opposite, parallel forces on different lines."),
        ("s24_13:10", "C", "Torque = 3.0 × 0.15 = 0.45 N m."),
        ("w24_13:13", "D", "A couple produces rotation only."),
        ("s25_11:13", "B", "The forces are opposite in direction and equal in magnitude."),
        ("s25_12:15", "A", "Weight acts at the centre, 0.43 m down the sign: 2.4 × 9.81 × 0.43 sin 15° = 2.6 N m."),
        ("s25_12:17", "B", "Torque = perpendicular distance between the forces × one force."),
        ("w24_11:17", "B", "Equal and opposite forces on different lines: a couple with zero resultant."),
        ("s25_14:10", "B", "A couple produces rotation only."),
    ],
    "b": [
        ("s25_11:15", "B", "Moments about 15 cm: 50 × 8 = 20 × 4 + m × 8, so m = 40 g."),
        ("s24_11:14", "A", "The forces are equal, opposite and on the same line: no resultant force and no torque."),
        ("s24_11:15", "A", "Distance PS = 2.2 m. Vertical component F cos 60° = 0.5F, so moment = 0.5F × 2.2 = 1.1F."),
        ("s24_12:12", "C", "About the hinge: (F sin 30°)L = 3.0 × (L/2) sin 60°, so F = 2.6 N."),
        ("s24_13:11", "B", "The two forces add to 13.9 N left and 33 N up, so the third is 36 N, down and to the right (157° from the upward vertical)."),
        ("s25_13:12", "D", "About P: 360 × 0.50 = 400 × 0.25 + 200d, so d = 0.40 m."),
        ("s25_13:14", "C", "Weight down, normal force perpendicular to the slope (up and left), friction up the slope; arrows head to tail."),
        ("w23_11:12", "A", "About the centre: R<sub>X</sub> × L/3 = R<sub>Y</sub> × L/2, so R<sub>X</sub> / R<sub>Y</sub> = 3/2."),
        ("w23_13:11", "C", "Perpendicular distance = 1.6 cos 20°; moment = 24 × 9.81 × 1.6 cos 20° = 350 N m."),
        ("w24_11:16", "C", "About the hinge: (T sin 35°) × 3.5 = 200 × 2.0, so T = 200 N."),
        ("w24_12:11", "D", "Equilibrium needs zero resultant force; the object need not be stationary."),
        ("w24_12:12", "A", "W, T and F must form a closed triangle with all arrows head to tail, each in its true direction."),
        ("s25_14:11", "D", "Weight acts down; the two tensions act up and inwards; only D closes head to tail with those directions."),
    ],
    "c": [
        ("s25_13:13", "D", "Density is mass per unit volume."),
        ("w23_13:14", "A", "Pressure is force per unit area."),
        ("s25_11:16", "C", "p ∝ h, so at twice the depth the pressure is 2p; the difference is p."),
        ("s25_13:15", "D", "The 60 cm³ mark is 20 cm³ of liquid below the surface; the base is 80 cm³ below: 4 × 1200 = 4800 Pa."),
        ("w23_13:13", "B", "Fat: 4.0 × 10⁻⁵ m³. Fat-free milk: 9.6 × 10⁻⁴ × 1040 = 0.998 kg. Fat mass 0.0366 kg, so ρ = 915 kg m⁻³."),
        ("s24_12:13", "D", "(40 × 1.3 + V × 1.0) / (40 + V) = 1.1, so V = 80 cm³."),
        ("s24_13:14", "B", "Greatest depth below the liquid surface: B is 20 cm down (D is only 10 cm)."),
        ("w24_12:14", "D", "Greatest height 15.0 cm: p = ρgh = 1.13 × 10⁴ × 9.81 × 0.150 = 16.6 kPa."),
        ("s25_14:12", "D", "Greatest height 4.0 m: p = ρgh = 2700 × 9.81 × 4.0 = 110 kPa."),
    ],
    "d": [
        ("s25_12:16", "A", "Force grows with depth: bottom arrows longer than top, side arrows lengthen downwards to match."),
        ("s25_11:14", "A", "U = 25.0 − 10.0 = 15.0 N; in the new liquid U = 16.5 N, so reading = 8.5 N."),
        ("s25_12:14", "D", "Upthrust (up) = weight + tension (down), so T = ρgV − mg."),
        ("w24_11:15", "A", "Upthrust is constant; drag grows as it speeds up, so the resultant force decreases."),
        ("w23_11:14", "D", "Upthrust in water = W − P, in oil = W − Q; upthrust ∝ density."),
        ("w23_12:14", "C", "Same volume in the same liquid, so same upthrust."),
        ("w23_13:15", "D", "The upthrust acts upwards while the cylinder moves down, so it does no positive work on the cylinder."),
        ("s24_11:11", "A", "p = 290 / 0.036 = 8060 Pa; h = p / ρg = 8060 / (930 × 9.81) = 0.88 m."),
        ("s25_14:13", "A", "ρ<sub>i</sub> H = ρ<sub>w</sub> (H − h), so h = (1 − ρ<sub>i</sub>/ρ<sub>w</sub>)H."),
    ],
}


# ---------------------------------------------------------------- drawings for answers
def tree_triangle():
    def f(s):
        k = 0.115                                   # px per N
        import math
        top = (200, 20)
        bot = (200, 20 + 2649 * k)
        tip = (bot[0] - 1800 * math.sin(math.radians(25)) * k, bot[1] - 1800 * math.cos(math.radians(25)) * k)
        s.arrow(top, bot)
        s.arrow(bot, tip)
        s.arrow(tip, top)
        dline(s, (bot[0], bot[1] - 90), bot)
        dline(s, (top[0], top[1]), (top[0], top[1] + 90))
        label(s, 214, 180, "weight = 2650 N")
        label(s, tip[0] - 10, 260, "F = 1800 N", anchor="end")
        label(s, tip[0] - 2, 90, "R = 1270 N", anchor="end")
        s.text(bot[0] - 24, bot[1] - 52, "25°", 16)
        s.text(top[0] - 18, top[1] + 74, "37°", 16)
    return scene("tree_triangle", f)


def balloon_forces():
    def f(s):
        s.ell(150, 90, 62, 70)
        s.line((110, 143), (135, 185)); s.line((190, 143), (165, 185))
        s.line((135, 185), (165, 185)); s.line((135, 185), (135, 205)); s.line((165, 185), (165, 205)); s.line((135, 205), (165, 205))
        s.line((150, 205), (150, 250), 1.6)
        s.line((80, 250), (220, 250))
        s.arrow((150, 80), (150, -20))
        label(s, 162, -2, "upthrust U", 18, color=RED)
        s.arrow((138, 110), (138, 180))
        label(s, 96, 196, "weight W", 18, anchor="end", color=RED)
        s.arrow((160, 205), (160, 245))
        label(s, 172, 232, "tension T", 18, color=RED)
    return scene("balloon_forces", f)


def xh_graph():
    def f(s):
        x = lambda h: 80 + (h - 0.10) * 1300
        y = lambda v: 260 - v * 280
        s.arrow((80, 260), (500, 260)); s.arrow((80, 260), (80, 20))
        for h in (0.15, 0.20, 0.25, 0.30, 0.35):
            s.line((x(h), 256), (x(h), 264), 1.4); s.text(x(h), 282, f"{h:.2f}", 14, sub=False)
        s.text(80, 282, "0.10", 14, sub=False)
        for v in (0.2, 0.4, 0.6, 0.8):
            s.line((76, y(v)), (84, y(v)), 1.4); s.text(62, y(v) + 5, f"{v:.1f}", 14, sub=False)
        s.line((x(0.10), y(0.40)), (x(4 / 14), y(0)), 2.6)
        dline(s, (80, y(0.4)), (x(0.10), y(0.4)))
        s.text(x(0.10) + 70, y(0.40) - 6, "(0.10, 0.40)", 16, color=RED, sub=False)
        s.text(x(0.29) + 34, y(0) - 14, "(0.29, 0)", 16, color=RED, sub=False)
        s.text(60, 14, "x / m", 17, sub=False); s.text(520, 264, "h / m", 17, anchor="start", sub=False)
    return scene("xh_graph", f)


def depth_graph():
    def f(s):
        s.arrow((60, 180), (400, 180)); s.arrow((60, 180), (60, 20))
        s.line((60, 130), (340, 55), 2.6)
        dline(s, (340, 180), (340, 55))
        s.text(46, 186, "0", 16); s.text(340, 202, "6.0", 16, sub=False)
        s.text(60, 12, "depth / m", 16); s.text(250, 224, "distance from A / m", 16)
    return scene("depth_graph", f)


# (image name, source label, [(paper, page or phrase on it, start-at phrase, stop-before phrase)], answer)
ST = {
    "a": [
        ("a1", "9702/23/M/J/25 Q2(a), (b)(i)",
         [("s25_23", 6, None, None)],
         A(
            "<b>(a)</b> Force × perpendicular distance (of the line of action of the force from the pivot). <b>(B1)</b>",
            "<b>(b)(i)</b> Moments about the pivot: (150 × 9.81 × 4.5) = (90 × 9.81 × 4.5) + (m × 9.81 × 3.0) <b>(C1, C1)</b>",
            "<b>m = 90 kg</b> <b>(A1)</b>")),
        ("a2", "9702/22/M/J/24 Q4(c)",
         [("s24_22", "trapdoor", "comes to rest", "[Total")],
         A(
            "<b>(c)(i)</b> 1.7 × 2.0 × 10⁻² = 4.5 × 10⁻² × 9.81 × d <b>(C1)</b> (ball mass 45 g, given earlier in the question)",
            "<b>d = 7.7 × 10⁻² m</b> <b>(A1)</b>",
            "<b>(ii)</b> Clockwise. <b>(B1)</b>")),
    ],
    "b": [
        ("b1", "9702/21/M/J/25 Q2(a), (b)",
         [("s25_21", 6, None, None)],
         A(
            "<b>(a)</b> For a system in (rotational) equilibrium, <b>(B1)</b> sum of clockwise moments about a point = sum of anticlockwise moments about the same point. <b>(B1)</b>",
            "<b>(b)</b> 80 × 9.81 × 3.0 = (60 × 9.81 × 3.0) + (45 × 9.81 × x) <b>(C1, C1)</b>",
            "<b>x = 1.3 m</b> <b>(A1)</b>")),
        ("b2", "9702/22/O/N/24 Q3(b), (c)(i)",
         [("w24_22", 8, None, None)],
         A(
            "<b>(b)</b> Resultant force (in any direction) is zero. <b>(B1)</b> Resultant moment / torque (about any point) is zero. <b>(B1)</b>",
            "<b>(c)(i)</b> Sum of clockwise moments = sum of anticlockwise moments about A <b>(C1)</b>",
            "33 × (0.65 / 2) + 1.5 × (0.65 − 0.12) = T sin 50° × (0.65 / 2) <b>(C1)</b>",
            "<b>T = 46 N</b> <b>(A1)</b>")),
        ("b3", "9702/22/M/J/25 Q2",
         [("s25_22", 6, None, None), ("s25_22", 7, None, None)],
         A(
            "<b>(a)</b> Force × perpendicular distance (of the line of action of the force from the point). <b>(B1)</b>",
            "<b>(b)(i)</b> Moment of weight about Q = 270 × 9.81 × 1.2 <b>(B1)</b>",
            "Moment of F about Q = 1800 × (1.6 / cos θ) <b>(B1)</b>",
            "270 × 9.81 × 1.2 = 1800 × 1.6 / cos θ, so <b>θ = 25°</b> <b>(B1)</b>",
            "<b>(ii)</b> Closed, tip-to-tail triangle <b>(M1)</b>; F at 25° (±3°) anticlockwise from vertical and R at 37° (±3°) clockwise from vertical <b>(A1)</b>"
            + tree_triangle(),
            "<b>(iii)</b> A = F / p <b>(C1)</b> = 1800 / (150 × 10³) = <b>0.012 m²</b> <b>(A1)</b>")),
    ],
    "c": [
        ("c1", "9702/21/O/N/24 Q1(a), (b)(i)",
         [("w24_21", 4, None, None), ("w24_21", 5, None, "Calculate the percentage")],
         A(
            "<b>(a)</b> Mass per unit volume. <b>(B1)</b>",
            "<b>(b)(i)</b> ρ = 0.243 / (0.0541 × 0.1109 × 0.0162) <b>(C1)</b> = <b>2500 kg m⁻³</b> <b>(A1)</b>")),
    ],
    "d": [
        ("d1", "9702/21/O/N/23 Q2(a)",
         [("w23_21", 4, None, None)],
         A(
            "<b>(a)(i)</b> Upthrust upwards; weight downwards; tension downwards, all labelled. <b>(B2)</b>" + balloon_forces(),
            "<b>(ii)</b> U = T + W and U = ρVg <b>(C1, C1)</b>",
            "V = (4.00 × 10² + 3.39 × 10⁴) / (1.23 × 9.81) = <b>2.84 × 10³ m³</b> <b>(A1)</b>",
            "<b>(iii)</b> m = W / g = 3.39 × 10⁴ / 9.81 and a = F / m <b>(C1)</b>; resultant force = 4.00 × 10² N <b>(C1)</b>",
            "<b>a = 0.12 m s⁻²</b> <b>(A1)</b>")),
        ("d2", "9702/23/O/N/23 Q3(a), (b)",
         [("w23_23", 8, None, None)],
         A(
            "<b>(a)</b> Resultant force (in any direction) is zero. <b>(B1)</b> Resultant moment / torque (about any point) is zero. <b>(B1)</b>",
            "<b>(b)(i)</b> V = F / ρg = 93 000 / (1.2 × 9.81) = <b>7900 m³</b> <b>(A1)</b>",
            "<b>(ii)</b> weight = 93 000 + 3.0 × 10³ <b>(C1)</b>; m = 96 000 / 9.81 = <b>9800 kg</b> <b>(A1)</b>")),
        ("d3", "9702/21/M/J/23 Q4",
         [("s23_21", 11, None, None), ("s23_21", 12, None, None), ("s23_21", 13, None, None)],
         A(
            "<b>(a)</b> p = F / A and ρ = m / V",
            "force on base = weight of liquid = mg = ρVg, with V = Ah",
            "p = ρAhg / A = <b>ρgh</b>",
            "<b>(b)</b> Air (atmospheric) pressure also acts on the surface of the liquid and so adds to the pressure on the base.",
            "<b>(c)</b> gradient = ρg = (9.66 − 9.60) × 10⁴ / 0.080 = 7500 Pa m⁻¹",
            "ρ = 7500 / 9.81 = <b>760 kg m⁻³</b>",
            "<b>(d)</b> Out of the liquid: weight = tension = 0.53 N",
            "upthrust = ρgV = 760 × 9.81 × (3.7 × 10⁻⁴ × 4.0 × 10⁻²) = 0.11 N",
            "tension = 0.53 − 0.11 = <b>0.42 N</b>") + OWN),
        ("d4", "9702/23/O/N/24 Q3",
         [("w24_23", 8, None, None), ("w24_23", 9, None, None)],
         A(
            "<b>(a)</b> For a system in equilibrium, sum of clockwise moments about a point = sum of anticlockwise moments about the same point. <b>(B1)</b>",
            "<b>(b)(i)</b> 2.6 × 0.40 = (4.0 − U) × 0.40 <b>(C1)</b>, so U = 4.0 − 2.6 = <b>1.4 N</b> <b>(A1)</b>",
            "<b>(ii)</b> U = ρgV with V = Ah <b>(C1)</b>",
            "A = 1.4 / (0.10 × 1.0 × 10³ × 9.81) <b>(C1)</b> = <b>1.4 × 10⁻³ m²</b> <b>(A1)</b>",
            "<b>(c)</b> Straight line <b>(B1)</b> with negative gradient, starting at (0.10, 0.40) <b>(B1)</b> and ending at (0.29, 0) <b>(B1)</b>"
            + xh_graph())),
        ("d5", "9702/22/F/M/25 Q2",
         [("m25_22", 4, None, None), ("m25_22", 5, None, None), ("m25_22", 6, None, "[Total")],
         A(
            "<b>(a)</b> For a system in (rotational) equilibrium, <b>(B1)</b> sum of clockwise moments about a point = sum of anticlockwise moments about the same point. <b>(B1)</b>",
            "<b>(b)(i)</b> (1700 × 3.0) + (660 × x) = (1300 × 5.0) <b>(C1, C1)</b>, so <b>x = 2.1 m</b> <b>(A1)</b>",
            "<b>(ii)</b> upthrust = (11 × 9.81) + 1300 = <b>1400 N</b> <b>(A1)</b>",
            "<b>(iii)</b> y = upthrust / ρgA <b>(C1)</b> = 1400 / (990 × 9.81 × π × (0.78 / 2)²) = <b>0.30 m</b> <b>(A1)</b>",
            "<b>(iv)</b> Line starting at a non-zero depth <b>(B1)</b> with a gradient that is always positive, from 0 to 6.0 m <b>(B1)</b>"
            + depth_graph())),
    ],
}
