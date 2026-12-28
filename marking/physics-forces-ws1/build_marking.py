#!/usr/bin/env python3
"""Marked submission - Forces Worksheet 1. Run: python3 marking/physics-forces-ws1/build_marking.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
PDF = os.path.expanduser("~/Downloads/Forces - Worksheet 1 (1).pdf")
A = job.annotate
tp = tip

m1 = A("p1.jpg", (0, 55, 910, 130), [("cross", 215, 75), ("text", 290, 70, "answer is D", 38)], "m1")
m2 = A("p1.jpg", (0, 125, 910, 200), [("cross", 215, 145), ("text", 290, 140, "answer is C", 38)], "m2")
m3 = A("p1.jpg", (0, 200, 910, 270), [("tick", 215, 222)], "m3")
m4 = A("p1.jpg", (0, 275, 910, 490), [("tick", 215, 445), ("text", 300, 440, "couple: F x distance between forces", 30)], "m4")
m5 = A("p1.jpg", (0, 485, 910, 550), [("tick", 215, 505)], "m5")
m6 = A("p1.jpg", (0, 555, 910, 940), [("cross", 760, 890), ("text", 520, 930, "answer is A (2.6 N m)", 34)], "m6")
m7 = A("p1.jpg", (0, 1010, 910, 1080), [("tick", 230, 1035)], "m7")
m8 = A("p1.jpg", (0, 1090, 910, 1160), [("tick", 230, 1115)], "m8")

s2a = A("p2.jpg", (0, 60, 910, 170), [("tick", 800, 130), ("text", 680, 128, "1 / 1", 36)], "s2a")
s2b = A("p2.jpg", (0, 175, 910, 420), [("tick", 420, 385), ("text", 480, 375, "3 / 3", 40)], "s2b")
s2c1 = A("p2.jpg", (0, 440, 910, 520), [("cross", 270, 470), ("text", 340, 470, "not attempted", 38)], "s2c1")
s2c2 = A("p2.jpg", (0, 520, 910, 730), [("tick", 560, 695), ("text", 680, 700, "1 / 1", 40)], "s2c2")

def Q(page, name, top, bottom, w="78%"):
    return qimg(job.crop_pdf(PDF, name, page, top, bottom), w)

blocks = ["<h3 class='sec'>Multiple choice</h3>"]
def mcq(lab, src, sc, q, a, *c):
    blocks.append(block(lab, src, sc, q, stu(a, "52%") if a else "", list(c)))

mcq("Q1", "Firework and rockets", "0 / 1", Q(1, "q1", 135, 682, "68%"), m1,
    no("You chose A. Correct answer: <b>D</b>. R and W cancel and the two rocket forces F cancel, so the resultant force is zero. But the two F forces act at distance d on opposite sides of the pivot: they form a <b>couple</b> with torque 2<i>Fd</i>. Equilibrium needs <u>both</u> zero resultant force <u>and</u> zero resultant torque."))
mcq("Q2", "Torque of a couple", "0 / 1", Q(1, "q2", 700, 975, "68%"), m2,
    no("You chose A (<i>Fd</i>/2). Correct answer: <b>C</b>. Torque of a couple = one force × the perpendicular distance between the forces = <i>F</i> × <i>d</i>. There is no factor of ½."))
mcq("Q3", "Which diagram is a couple", "1 / 1", Q(2, "q3", 105, 382, "70%"), m3,
    ok("<b>B ✓</b>. A couple is two equal, opposite, parallel forces whose lines of action do not coincide."))
mcq("Q4", "Sprinkler torque", "1 / 1", Q(2, "q4", 400, 763, "70%"), m4,
    ok("<b>C ✓</b>. Torque = 3.0 N × 0.15 m = 0.45 N m. Clear working. The two jets are equal and opposite, so this is a couple."))
mcq("Q5", "Statement about a couple", "1 / 1", Q(2, "q5", 812, 975, "70%"), m5,
    ok("<b>D ✓</b>. A couple produces rotation only: no resultant force, so no translation."))
blocks.append(block("Q6", "Moment of the sign's weight", "0 / 1", Q(3, "q6", 94, 430, "70%"), stu(m6, "52%"), [
    no("No option chosen: 14.54 is not one of A to D, which should have warned you. Three slips: (1) weight acts at the <b>centre</b> of the sign, 0.43 m from the hinge, not 0.86 m; (2) the <b>horizontal</b> distance from the hinge to the line of the weight is 0.43 sin 15°, not cos 15°; (3) cos 15° gives the vertical distance, which is useless for a weight that acts vertically."),
    ok("W = mg = 2.4 × 9.8 = 23.5 N is correct."),
], fix("CORRECTION", "Moment = weight × perpendicular distance from hinge to the line of action of the weight<br>= 23.5 × (0.43 × sin 15°) = 23.5 × 0.111 = <b>2.6 N m</b> → answer <b>A</b>.")))
mcq("Q7", "Torque of a couple (calculation)", "1 / 1", Q(3, "q7", 480, 800, "70%"), m7,
    ok("<b>B ✓</b>. Torque = perpendicular distance between the forces × magnitude of <u>one</u> of the forces."))
mcq("Q8", "Couple on a metre rule", "1 / 1", Q(4, "q8", 106, 320, "70%"), m8,
    ok("<b>B ✓</b>. The two forces are equal and opposite (zero resultant) and act along different lines, so they produce a couple. In C the forces are along the same line, so there is no turning effect."))
blocks.append(block("Q9", "Which statement about a couple", "0 / 1", Q(4, "q9", 356, 532, "70%"), "", [
    no("No answer given. Correct answer: <b>B</b> (it acts to produce rotation only).")]))

blocks.append("<h3 class='sec'>Structured questions</h3>")
blocks.append(block("Question 2(a)", "Moment of a force", "1 / 1", Q(5, "s2a", 100, 170), stu(s2a, "70%"), [
    ok("Force × perpendicular distance from the pivot."),
    tp("Be exact with wording: “perpendicular distance of the line of action of the force from the pivot”. Spelling: perpendicular."),
]))
blocks.append(block("Question 2(b)(i)", "Calculate m", "3 / 3", Q(5, "s2b", 175, 660, "70%"), stu(s2b, "70%"), [
    ok("Principle of moments: anticlockwise (3<i>m</i> + 90 × 4.5) = clockwise (150 × 4.5). Masses can be used in place of weights because <i>g</i> cancels."),
    ok("<i>m</i> = (675 − 405) / 3 = <b>90 kg</b>. Correct."),
    tp("You cancelled and rewrote the algebra untidily. Rearrange once, neatly, in one line."),
]))
blocks.append(block("Question 4(c)(ii)", "Direction of resultant moment", "1 / 1", Q(6, "s4c2", 560, 645, "70%"), stu(s2c2, "70%"), [
    ok("<b>Clockwise</b>. The ball's moment (clockwise) now beats the smaller anticlockwise moment of <i>F</i>."),
    tp("Your explanation wording was good, but cross out the crossed-out lines neatly and state the answer first: “clockwise”."),
]))

rows = [
    ("MCQ", "Torque, couples and equilibrium (9 questions)", "5 / 9"),
    ("Q2(a)", "Moment of a force", "1 / 1"),
    ("Q2(b)", "Principle of moments, beam", "3 / 3"),
    ("Q4(c)(ii)", "Trapdoor and ball (part (i) cancelled: ball's weight not given)", "1 / 1"),
]
page1 = cover("Forces Worksheet 1", rows, [
    "<b>Strong:</b> the principle of moments. The beam calculation was fully correct, the sprinkler torque was correct, and your definitions are good.",
    "<b>To work on:</b> (1) <b>couples</b>: torque = one force × <i>perpendicular distance between the forces</i> (never ½); a couple has zero resultant force but a non-zero torque, so an object with a couple is <u>not</u> in equilibrium; "
    "(2) <b>moments of weights</b>: weight acts at the centre of mass and the distance must be <i>perpendicular to the line of action</i>; "
    "(3) when you are unsure, still write down the method and formula: that alone can earn marks.",
])
blocks = [b if b.startswith("<h3") else f"<div class='one'>{b}</div>" for b in blocks]
job.finish(page1, blocks, "Forces Worksheet 1", "Physics/Forces, Density and Pressure/Forces Worksheet 1 - Marked.pdf",
           ".qi{max-height:70mm}.one{break-inside:avoid}h3.sec{break-after:avoid}")
