#!/usr/bin/env python3
"""Marked submission - Halogenoalkanes Worksheet 1. Run: python3 marking/halogenoalkanes-ws1/build_marking.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
PDF = job.path("ws.pdf")
Q = lambda name, page, top, bottom: job.crop_pdf(PDF, name, page, top, bottom)

blocks = ["<h3 class='sec'>Multiple choice</h3>"]

# (question crop, line y on p1, mark, your letter, correct letter, comment)
MCQ = [
    (("m1", 1, 200, 378), 218, "tick", "D", "D", "Conc. H₂SO₄ dehydrates butan-1-ol to but-1-ene; HBr then adds, Br going to C2 (secondary carbocation)."),
    (("m2", 1, 430, 580), 262, "tick", "C", "C", "Tertiary halogenoalkane: mostly S<sub>N</sub>1."),
    (("m3", 1, 630, 820), 306, "tick", "C", "C", "Hot ethanolic NaOH gives elimination: ethene, which decolourises bromine water."),
    (("m4", 2, 110, 295), 356, "tick", "D", "D", "Ethanolic NaOH, hot: elimination to propene."),
    (("m5", 2, 352, 558), 399, "tick", "D", "D", "2-chloro-2-methylpropane gives a tertiary cation, stabilised by three alkyl groups."),
    (("m6", 3, 112, 488), 448, "tick", "A", "A", "S<sub>N</sub>1: intermediate (CH₃)₃C⁺, then CH₃O⁻ attacks to give (CH₃)₃COCH₃."),
    (("m7", 3, 530, 738), 493, "tick", "D", "D", "Nucleophilic substitution; AgI is a yellow precipitate."),
    (("m8", 4, 112, 632), 545, "cross", "A", "C", "X is the top of the first hump, a <b>transition state</b>. Y is the dip between the two humps, so it is the <b>intermediate</b>: the carbocation. Tertiary means S<sub>N</sub>1, two steps."),
]
for i, (crop, y, mark, yours, right, why) in enumerate(MCQ, 1):
    good = mark == "tick"
    img = job.annotate("p1.jpg", (135, y - 30, 525, y + 24), [(mark, 472, y + 2, 24 if good else 22)], f"mc{i}")
    text = f"<b>Your answer {yours} {'✓' if good else '✗'} — correct answer {right}.</b> {why}"
    blocks.append("<div style='break-inside:avoid'>" + qh(f"MCQ {i}", "Halogenoalkanes", f"{int(good)} / 1")
                  + qimg(Q(*crop), "62%") + stu(img, "62%") + mk((ok if good else no)(text)) + "</div>")

blocks.append("<h3 class='sec'>Structured questions</h3>")

# ---------- Question 1 ----------
a1 = job.annotate("p1.jpg", (525, 232, 961, 378), [("tick", 695, 263, 24), ("tick", 908, 298, 22), ("tick", 868, 350, 24)], "q1")
blocks.append(qh("Question 1 (i)", "CH₃OH → CH₃CN · 9701/24/MJ/25 Q4(d)(iii)", "3 / 3") + qimg(Q("q1", 5, 170, 412), "80%")
    + stu(a1, "72%")
    + mk(ok("<b>Step 1 HCl ✓ (1).</b> The mark scheme accepts HCl(g)."),
         ok("<b>Step 2 KCN ✓ (1), dissolved in alcohol and heated under reflux ✓ (1).</b>"),
         tip("Write <b>HCl(g)</b> (or PCl₅, SOCl₂, or PCl₃ and heat) and <b>ethanol</b> rather than “alcohol”.")))

# ---------- Question 2 ----------
a2 = job.annotate("p1.jpg", (525, 376, 961, 612), [
    ("tick", 862, 448, 24), ("tick", 705, 493, 24), ("cross", 755, 562, 22),
    ("text", 600, 582, "+ 2H2O missing", 22)], "q2")
blocks.append(qh("Question 2 (ii)", "Nitrile route to a carboxylic acid · 9701/23/MJ/25 Q6(c)", "2 / 3") + qimg(Q("q2", 6, 156, 506), "80%")
    + stu(a2, "72%")
    + mk(
         ok("<b>(i) 1 / 1.</b> KCN in alcohol, heated under reflux ✓ (scheme: KCN in ethanol AND heat)."),
         ok("<b>(ii) 1 / 1.</b> hydrolysis ✓."),
         no("<b>(iii) 0 / 1.</b> The equation is not balanced: <b>water</b> is a reactant and it is missing.")))
blocks.append(fix("CORRECTION (iii)", "HOCH₂CH₂CN + <b>2H₂O</b> + HCl → HOCH₂CH₂COOH + NH₄Cl"))

# ---------- Question 3 ----------
a3a = job.annotate("p1.jpg", (525, 618, 961, 768), [("tick", 868, 688, 24), ("tick", 852, 746, 24)], "q3a")
a3b = job.annotate("p1.jpg", (525, 778, 961, 925), [
    ("ring", 582, 851, 13), ("ring", 829, 851, 13)], "q3b")
a3c = job.annotate("p1.jpg", (525, 922, 961, 1228), [
    ("tick", 830, 946, 24), ("tick", 888, 1035, 24),
    ("text", 540, 1190, "also: I(δ+) attacks first / IBr is polar", 21)], "q3c")
blocks.append(qh("Question 3 (iii)", "IBr and propene · 9701/22/FM/25 Q3(d)", "5 / 7") + qimg(Q("q3", 7, 122, 808), "80%")
    + stu(a3a, "68%", "(d)(i), (ii) — marked")
    + mk(ok("<b>(i) 1 / 1.</b> induced dipole–induced dipole AND permanent dipole ✓."),
         ok("<b>(ii) 1 / 1.</b> electrophilic addition ✓."),
         tip("Write the full name: <b>permanent dipole–permanent dipole</b>.")))
blocks.append(stu(a3b, "68%", "(d)(iii) — marked")
    + mk(ok("<b>(iii) 1 / 2.</b> Both arrangements of atoms are right: 1-bromo-2-iodopropane and 2-bromo-1-iodopropane."),
         no("You drew a <b>+ charge</b> on each one, which makes them carbocations. These are the final, neutral products: no charge (one mark lost).")))
blocks.append(fix("CORRECTION (iii)", "CH₃CHICH₂Br &nbsp; (1-bromo-2-iodopropane) &nbsp;&nbsp; and &nbsp;&nbsp; CH₃CHBrCH₂I &nbsp; (2-bromo-1-iodopropane, major)"))
blocks.append(stu(a3c, "68%", "(d)(iv), (v) — marked")
    + mk(ok("<b>(iv) 1 / 1.</b> position isomerism ✓."),
         ok("<b>(v) 1 / 2.</b> the secondary carbocation is more stable than the primary, so that route is favoured ✓."),
         no("The second point is missing. The scheme also wants: <b>I is δ+ and attacks first</b>, or <b>IBr is polar</b> because I and Br have different electronegativities.")))
blocks.append(fix("MODEL ANSWER (v)", "Br is more electronegative than I, so IBr is polar and <b>I<sup>δ+</sup> attacks first</b>. This can give a secondary or a primary carbocation. "
    "The <b>secondary carbocation is more stable</b> (two alkyl groups, greater positive inductive effect), so more 2-bromo-1-iodopropane forms."))

# ---------- Question 4 ----------
a4a = job.annotate("p2.jpg", (232, 225, 800, 288), [("tick", 585, 256, 26)], "q4a")
a4b = job.annotate("p2.jpg", (232, 295, 800, 425), [
    ("tick", 772, 326, 26), ("cross", 600, 382, 22), ("text", 640, 376, "+ heat", 26)], "q4b")
a4c = job.annotate("p2.jpg", (232, 428, 800, 492), [("tick", 695, 458, 26)], "q4c")
blocks.append(qh("Question 4 (iv)", "Cyclohexene to a diol · 9701/23/MJ/24 Q5(a), (b)", "3 / 4") + qimg(Q("q4", 8, 110, 658), "80%")
    + stu(a4a, "72%", "(a) — marked")
    + mk(ok("<b>(a) 1 / 1.</b> cold dilute acidified KMnO₄ ✓."))
    + stu(a4b, "72%", "(b)(i) — marked") + stu(a4c, "72%", "(b)(ii) — marked")
    + mk(ok("<b>(b)(i) 1 / 2.</b> step 1 Br₂ ✓."),
         no("Step 2 needs NaOH(aq) <b>and heat</b>. The question asks for reagents <b>and conditions</b>."),
         ok("<b>(b)(ii) 1 / 1.</b> electrophilic addition ✓.")))

rows = [("MCQ 1–8", "Only MCQ 8 wrong (transition state vs intermediate)", "7 / 8"),
        ("Q1 (i)", "CH₃OH → CH₃Cl → CH₃CN", "3 / 3"),
        ("Q2 (ii)", "HOCH₂CH₂Cl → nitrile → acid", "2 / 3"),
        ("Q3 (iii)", "IBr and propene", "5 / 7"),
        ("Q4 (iv)", "Cyclohexene → diol", "3 / 4")]
page1 = cover("Halogenoalkanes – Worksheet 1", rows, [
    "<b>Strong:</b> very good MCQs; you know the reagents for substitution, elimination and the nitrile route, and the names of the mechanisms.",
    "<b>To work on:</b> (1) give the <b>conditions</b> every time (heat); (2) <b>balance</b> hydrolysis equations: a nitrile needs <b>2H₂O</b>; "
    "(3) products are neutral, so <b>no + charge</b>; (4) for a 2-mark “explain”, give <b>two</b> separate points; "
    "(5) on an energy profile, a <b>peak</b> is a transition state and a <b>dip</b> is an intermediate."])
job.finish(page1, blocks, "Halogenoalkanes – Worksheet 1", "Chemistry/Organic Chemistry/Halogenoalkanes Worksheet 1 - Marked.pdf",
           extra_css=".sec{margin:4mm 0 2mm}")
