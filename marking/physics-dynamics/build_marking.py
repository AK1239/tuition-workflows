#!/usr/bin/env python3
"""Marked submission - Dynamics Worksheet. Run: python3 marking/physics-dynamics/build_marking.py"""
import os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
PDF = os.path.expanduser("~/Downloads/Dynamics - Worksheet (1).pdf")
A = job.annotate
tp = tip

# ---------- annotated student work ----------
m1 = A("p1.jpg", (0, 90, 720, 185), [("tick", 250, 140)], "m1")
m2 = A("p1.jpg", (0, 215, 720, 310), [("tick", 250, 265)], "m2")
m3 = A("p1.jpg", (0, 320, 720, 435), [("tick", 250, 380)], "m3")
m4 = A("p1.jpg", (0, 450, 720, 550), [("tick", 250, 510)], "m4")
m5 = A("p1.jpg", (0, 590, 720, 685), [("cross", 230, 615), ("text", 310, 620, "answer is C")], "m5")

s2a = A("p1.jpg", (0, 715, 1400, 935), [("tick", 815, 890), ("text", 890, 885, "say TOTAL momentum", 32)], "s2a")
s2bi = A("p1.jpg", (0, 950, 1400, 1455), [("tick", 720, 1410), ("text", 900, 1390, "1 / 1")], "s2bi")
s2bii = A("p1.jpg", (0, 1470, 1400, 2040), [
    ("tick", 1080, 1970), ("text", 1150, 1940, "3 / 3"),
    ("text", 840, 1750, "these are not equal!"),
    ("text", 90, 1945, "use kg: 0.240", 32)], "s2bii")
s2ci = A("p2.jpg", (0, 80, 1400, 955), [
    ("tick", 930, 495), ("tick", 920, 930),
    ("text", 970, 540, "0.480 × 0 belongs to ball Y:", 30), ("text", 970, 580, "for X use 0.240 × 0", 30),
    ("cross", 1000, 870), ("text", 1050, 875, "direction?", 36),
    ("text", 1255, 885, "2 / 3")], "s2ci")
s2cii = A("p2.jpg", (0, 960, 1400, 1115), [
    ("tick", 800, 975), ("text", 720, 1060, "say OPPOSITE, not different"), ("cross", 1300, 1050)], "s2cii")
s4a = A("p2.jpg", (0, 1130, 1400, 1300), [("tick", 1335, 1282, 20)], "s4a")
s4b = A("p2.jpg", (0, 1310, 1400, 2011), [("tick", 720, 1960), ("text", 900, 1945, "2 / 2")], "s4b")

s5a = A("p3.jpg", (0, 80, 1400, 450), [("cross", 1280, 215), ("text", 620, 110, "define it using rate of change of momentum")], "s5a")
s5b = A("p3.jpg", (0, 520, 1400, 1095), [
    ("tick", 850, 760), ("text", 940, 750, "1 / 1"), ("tick", 680, 1050), ("text", 770, 1040, "1 / 1")], "s5b")
s5c = A("p3.jpg", (0, 1100, 1000, 1710), [
    ("tick", 680, 1185), ("tick", 840, 1360), ("text", 820, 1520, "3 / 3"),
    ("text", 340, 1440, "label the axes: X / N and t / s", 30)], "s5c")

sk_a = A("p4.jpg", (0, 80, 1400, 200), [("tick", 450, 140)], "sk_a")
sk_c = A("p4.jpg", (0, 220, 1400, 340), [("cross", 990, 260), ("text", 1060, 265, "not attempted")], "sk_c")
bal = A("p4.jpg", (0, 390, 1400, 490), [("cross", 440, 420), ("text", 520, 425, "not attempted")], "bal")
y1 = A("p4.jpg", (0, 530, 1400, 1100), [
    ("tick", 1210, 1040), ("text", 1280, 1030, "2 / 2"),
    ("text", 700, 735, "should be sin 27 = x / 3.7")], "y1")
y2 = A("p4.jpg", (0, 1130, 1400, 1260), [("cross", 270, 1180), ("text", 350, 1180, "not attempted")], "y2")
yb = A("p4.jpg", (0, 1440, 1400, 1830), [("tick", 660, 1785), ("text", 780, 1770, "1 / 1")], "yb")


# ---------- question crops (top/bottom at 100 dpi) ----------
def Q(page, name, top, bottom, w="78%"):
    return qimg(job.crop_pdf(PDF, name, page, top, bottom), w)


def boxed(name, top, bottom, w="78%"):
    """page 2 has a ruled frame round it: crop inside the frame."""
    base = job.path("q", "page2b")
    subprocess.run(["pdftoppm", "-r", "200", "-f", "2", "-l", "2", "-singlefile", "-png", PDF, base], check=True)
    im = Image.open(base + ".png").convert("RGB").crop((230, top * 2, 1470, bottom * 2))
    out = job.path("q", name + ".png")
    squeeze(im).save(out)
    return qimg(out, w)


blocks = ["<h3 class='sec'>Multiple choice</h3>"]
MC = [
 ("Q1", "9702/11/MJ/25 Q9", "1 / 1", Q(1, "q1", 180, 410, "55%"), m1,
  ok("<b>B ✓</b>. In an elastic collision total kinetic energy is conserved; velocity is a vector and its total is not (momentum is).")),
 ("Q2", "Q13", "1 / 1", boxed("q2", 468, 845), m2,
  ok("<b>C ✓</b>. No horizontal force, so horizontal momentum is unchanged. The mass is larger, so <i>v</i> is smaller and <i>E</i><sub>K</sub> = <i>p</i>²/2<i>m</i> is smaller.")),
 ("Q3", "Q9", "1 / 1", Q(3, "q3", 108, 300), m3,
  ok("<b>B ✓</b>. Force is <u>defined</u> as the rate of change of momentum. Writing F = Δp/Δt next to it was a good habit.")),
 ("Q4", "Q10", "1 / 1", Q(3, "q4", 345, 478), m4,
  ok("<b>C ✓</b>. In an elastic collision kinetic energy is not reduced.")),
 ("Q5", "Q11", "0 / 1", Q(3, "q5", 565, 885, "70%"), m5,
  no("You chose D. Correct answer: <b>C</b>. There is no momentum at right angles to the original path before the collision, so there is none after: one nucleus must go above the line and the other below. In C <u>both</u> go below, which is impossible. In D one goes up and one goes down, so D is possible.")),
]
for lab, src, sc, q, a, c in MC:
    blocks.append(block(lab, src, sc, q, stu(a, "52%"), [c]))

blocks.append("<h3 class='sec'>Structured questions</h3>")
blocks.append(block("Question 2(a)", "9702/23/ON/24", "1 / 2", Q(4, "s2a", 105, 235), stu(s2a, "70%"), [
    ok("Momentum before = momentum after, with the condition (closed system)."),
    no("You must say <b>total</b> (or <b>sum of</b>) momentum: the momentum of one object does change."),
], fix("MODEL ANSWER", "The <b>total momentum</b> of a system of bodies is constant (total momentum before = total momentum after) provided <b>no resultant external force</b> acts.")))
blocks.append(block("Question 2(b)(i)", "Show that v = 8.0 m/s", "1 / 1", Q(4, "s2b", 245, 590), stu(s2bi, "64%"), [
    ok("Correct substitution into conservation of momentum, giving 8.0 m s⁻¹. Grams are acceptable here because they cancel."),
]))
blocks.append(block("Question 2(b)(ii)", "Change in kinetic energy", "3 / 3", Q(4, "s2bii", 602, 645), stu(s2bii, "59%"), [
    ok("Both kinetic energies, the difference, and the conversion from grams: 15 J (15.36 J)."),
    tp("Convert to kg at the start: ½ × 0.240 × 16² = 30.72 J and ½ × 0.480 × 8.0² = 15.36 J."),
    tp("Do not write 30720 = 15360 with an equals sign. Change = after − before = −15 J (a loss)."),
]))
blocks.append(block("Question 2(c)(i)", "Force on X by Y", "2 / 3", Q(5, "s2ci", 135, 240) , stu(s2ci, "61%"), [
    ok("F = Δp / Δt with Δp = 3.84 kg m s⁻¹ and Δt = 2.0 × 10⁻³ s: magnitude 1920 N (1900 N)."),
    no("<b>Direction missing.</b> It is to the <b>left</b>, opposite to the initial velocity of X. Your minus sign shows this, but the question asks you to state it."),
]))
blocks.append(block("Question 2(c)(ii)", "Force on Y by X", "1 / 2", Q(5, "s2cii", 443, 480), stu(s2cii, "70%"), [
    ok("Equal magnitude."),
    no("“Different directions” could mean any angle. Write <b>opposite</b> direction (Newton's third law)."),
]))
blocks.append(block("Question 4(a)", "Define momentum", "1 / 1", Q(6, "s4a", 120, 205), stu(s4a, "70%"), [
    ok("Product of mass and velocity."),
]))
blocks.append(block("Question 4(b)", "Child on a scooter", "2 / 2", Q(6, "s4b", 225, 345), stu(s4b, "50%"), [
    ok("Acceleration 0.545 m s⁻², then F = 16 × 0.545 = 8.7 N. Clear working."),
]))
blocks.append(block("Question 5(a)", "Newton's second law", "0 / 1", Q(7, "s5stem", 122, 640, "68%") + Q(7, "s5a", 662, 735), stu(s5a, "61%"), [
    no("a ∝ F and a ∝ 1/m only holds for constant mass. In the 9702 syllabus the law is stated in terms of momentum."),
], fix("MODEL ANSWER", "The resultant force on a body is proportional (equal) to the <b>rate of change of momentum</b>, and acts in the direction of that change.")))
blocks.append(block("Question 5(b)", "Resultant force and force X", "2 / 2", Q(7, "s5bi", 760, 835, "60%") + Q(8, "s5bii", 135, 160, "18%"), stu(s5b, "56%"), [
    ok("<b>(i) 1 / 1.</b> Gradient of the p–t graph = 1.5 N."),
    ok("<b>(ii) 1 / 1.</b> X = 1.5 + 2.0 = 3.5 N."),
]))
blocks.append(block("Question 5(c)", "Sketch of X against t", "3 / 3", Q(8, "s5c", 268, 630, "46%"), stu(s5c, "45%"), [
    ok("3.5 N from 0 to 4 s, then 2.0 N from 4 s to 6 s, both horizontal."),
    tp("Use the printed grid with an even scale (your “1” is squashed against 0) and label both axes."),
]))
blocks.append(block("Skydiver (a)(i)", "Terminal velocity", "1 / 1", Q(9, "sk", 108, 610, "68%"), stu(sk_a, "56%"), [
    ok("39 m s⁻¹, read correctly from the graph."),
]))
blocks.append(block("Skydiver (c)(i)", "Parachute open, t₂ to t₃", "0 / 2", Q(9, "skc", 625, 724), stu(sk_c, "56%"), [
    no("Not answered."),
], fix("MODEL ANSWER", "• The magnitude of the acceleration <b>decreases</b> (to zero at t₃).<br>• As she slows down, <b>air resistance decreases</b>, so the resultant (upward) force decreases until air resistance equals her weight.")))
blocks.append(block("Balloon (b)(ii)", "Falling sphere", "0 / 3", Q(10, "bal", 122, 485, "72%"), stu(bal, "56%"), [
    no("Not answered. These are three of the most predictable marks in dynamics."),
], fix("MODEL ANSWER", "• The acceleration <b>decreases</b>.<br>• <b>Air resistance increases</b> as the speed increases.<br>• The weight is constant, so the <b>resultant force decreases</b> (a = F / m).")))
blocks.append(block("Balls (a)(i)", "Balls Y and Z", "2 / 2", Q(11, "y", 110, 515, "70%"), stu(y1, "56%"), [
    ok("0.25 × 3.7 × sin 27° = 0.42 N s."),
    tp("Your first line is upside down (sin 27° = x / 3.7), although the next line is right. N s and kg m s⁻¹ are the same unit."),
]))
blocks.append(block("Balls (a)(ii)", "Mass of Z", "0 / 1", Q(11, "yii", 690, 722), stu(y2, "56%"), [
    no("Not answered."),
], fix("CORRECTION", "Perpendicular momenta are equal and opposite:<br><i>m</i><sub>Z</sub> × 5.5 × sin 44° = 0.42<br><i>m</i><sub>Z</sub> = <b>0.11 kg</b>")))
blocks.append(block("Blocks (b)", "Elastic collision of A and B", "1 / 1", Q(12, "yb", 115, 330, "70%"), stu(yb, "56%"), [
    ok("Speed of approach = speed of separation: 4 + 6 = 2 − v<sub>A</sub>, so A moves back at 8 m s⁻¹. Very neat method."),
]))

page1 = cover("Dynamics Worksheet", [
    ("MCQ", "Collisions, force and momentum", "4 / 5"),
    ("Q2", "Conservation of momentum (balls X and Y)", "8 / 11"),
    ("Q4", "Momentum; child on a scooter", "3 / 3"),
    ("Q5", "Block pulled along a rough surface", "5 / 6"),
    ("Q2", "Skydiver", "1 / 3"),
    ("Q4", "Balloon and sphere", "0 / 3"),
    ("Q5", "Two-dimensional and elastic collisions", "3 / 4"),
], [
    "<b>Strong:</b> calculations. Momentum, kinetic energy, F = Δp / Δt, gradients, components and the elastic collision were all correct.",
    "<b>To work on:</b> (1) <b>definitions and laws:</b> say <i>total</i> momentum, and state Newton's second law using rate of change of momentum; "
    "(2) <b>direction:</b> give it in words, and say <i>opposite</i>, not <i>different</i>; "
    "(3) <b>explanation questions</b> on air resistance and terminal velocity were left blank: learn the chain speed → air resistance → resultant force → acceleration.",
])
blocks = [b if b.startswith("<h3") else f"<div class='one'>{b}</div>" for b in blocks]
job.finish(page1, blocks, "Dynamics Worksheet", "Physics/Dynamics/Dynamics Worksheet - Marked.pdf",
           ".qi{max-height:70mm}.one{break-inside:avoid}h3.sec{break-after:avoid}")
