#!/usr/bin/env python3
"""Marked submission - Alkenes and Halogenoalkanes. Run: python3 marking/alkenes-halogenoalkanes-ws1/build_marking.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "toolkit"))
sys.path.append(os.path.join(HERE, "..", "..", "chemistry", "alkhal_ws"))
from marking import *                      # noqa
from t_alkenes_q import m_c_hbr, m_propene_hi, maj, mino   # noqa: model drawings of this worksheet

job = Job(__file__)
PDF = job.path("ws.pdf")
Q = lambda name, page, top, bottom: job.crop_pdf(PDF, name, page, top, bottom)
A = lambda p, box, marks, name: job.annotate(f"p{p}.jpg", box, marks, name)
T = lambda x, y, t, s=34: ("text", x, y, t, s)
tick = lambda x, y: ("tick", x, y, 40)
cross = lambda x, y: ("cross", x, y, 32)

blocks = ["<h3 class='sec'>Multiple choice</h3>"]
MCQ = [  # page crop, photo, box, marks, given, right, comment
    (("m1", 2, 278, 670), 1, (215, 60, 600, 135), [tick(430, 100)], "A", "A", "Br goes to the carbon that gives the more stable carbocation each time: tertiary on the left C=C, secondary on the right C=C."),
    (("m2", 2, 728, 915), 1, (215, 118, 940, 222), [tick(430, 152)], "C", "C", "Methylpropene gives a tertiary carbocation. Drawing (CH₃)₂C=CH₂ first was good working."),
    (("m3", 3, 100, 335), 1, (215, 180, 940, 285), [tick(430, 210)], "B", "B", "Tertiary carbocation at one C=C, secondary at the other. For the name, number from the end with the methyl group: 2,5-dibromo-2-methylhexane."),
    (("m4", 8, 276, 448), 2, (255, 1370, 640, 1435), [tick(490, 1405)], "D", "D", "Conc. H₂SO₄ dehydrates butan-1-ol to but-1-ene; HBr then adds, with Br on C2."),
    (("m5", 8, 496, 645), 2, (255, 1432, 640, 1492), [cross(490, 1445), T(545, 1440, "C")], "?", "C", "2-chloro-2-methylpropane is <b>tertiary</b>: the C bonded to Cl has three alkyl groups. Its carbocation is very stable, so it reacts mostly by <b>S<sub>N</sub>1</b>. This is the same idea as MCQ 8, which you got right."),
    (("m6", 8, 693, 875), 2, (255, 1492, 640, 1556), [tick(490, 1525)], "C", "C", "Hot <b>ethanolic</b> NaOH causes elimination: ethene, which decolourises bromine water."),
    (("m7", 9, 98, 320), 2, (255, 1552, 640, 1622), [tick(490, 1590)], "D", "D", "Hot ethanolic NaOH: elimination to propene. Aqueous NaOH would give propan-2-ol."),
    (("m8", 9, 366, 562), 2, (255, 1618, 640, 1690), [tick(490, 1658)], "D", "D", "2-chloro-2-methylpropane gives a tertiary carbocation, the most stable."),
]
for i, (crop, p, box, marks, yours, right, why) in enumerate(MCQ, 1):
    good = yours == right
    lead = f"Your answer {yours} ✓ — correct answer {right}." if good else f"Not answered (?) — correct answer {right}."
    blocks.append("<div style='break-inside:avoid'>" + qh(f"MCQ {i}", "Alkenes" if i < 4 else "Halogenoalkanes", f"{int(good)} / 1")
                  + qimg(Q(*crop), "62%") + stu(A(p, box, marks, f"mc{i}"), "50%")
                  + mk((ok if good else no)(f"<b>{lead}</b> {why}"),
                       *([] if good else [tip("Never leave an MCQ blank: cross out what you know is wrong, then choose.")])) + "</div>")

blocks.append("<h3 class='sec'>Alkenes: structured questions</h3>")

# ---------- Question 1 ----------
s1 = A(1, (205, 360, 1100, 490), [tick(905, 425), cross(430, 425), T(480, 432, "not answered")], "a1")
blocks.append(qh("Question 1", "Cyclohexene to a diol · 9701/23/MJ/24 Q5(a), (b)", "1 / 4") + qimg(Q("q1", 3, 450, 990), "78%")
    + stu(s1, "80%")
    + mk(ok("<b>(a) 1 / 1.</b> cold, dilute, acidified KMnO₄ ✓. All the conditions are there."),
         no("<b>(b)(i) 0 / 2 and (b)(ii) 0 / 1.</b> Not answered. You do know this: you named the same mechanism correctly in Question 5(ii)."))
    + fix("MODEL ANSWER (b)", "<b>(i)</b> step 1: <b>Br₂</b> (room temperature). &nbsp; step 2: <b>NaOH(aq), heat</b> under reflux.<br>"
          "<b>(ii)</b> electrophilic addition."))

# ---------- Question 2 ----------
s2a = A(1, (205, 545, 900, 1055), [tick(545, 690), tick(450, 850), cross(395, 885), T(445, 885, "start the arrow at the lone pair")], "a2a")
s2b = A(1, (195, 1070, 1400, 1185), [cross(1365, 1080), T(560, 1140, "which carbocations? why more stable?")], "a2b")
blocks.append(qh("Question 2", "C and D with HBr · 9701/21/ON/23 Q4(c)", "2 / 5") + qimg(Q("q2a", 4, 100, 395), "74%")
    + stu(s2a, "62%", "(c)(i) — marked")
    + mk(ok("<b>(i) 2 / 3.</b> Dipole on H–Br, arrow from C=C to H and arrow from the H–Br bond to Br ✓. Tertiary carbocation with + on the right carbon ✓."),
         no("Last arrow: it starts in empty space beside the “−”. It must start <b>on the lone pair of Br⁻</b> and end <b>on C⁺</b>."),
         tip("Do not draw a dot on the C⁺ carbon: a dot means an unpaired electron (a radical). Draw the product’s C–Br bond right up to Br."))
    + fix("MODEL ANSWER (i)", "<div class='scene'>" + m_c_hbr().svg() + "</div>"))
blocks.append(qimg(Q("q2b", 4, 452, 710), "74%") + stu(s2b, "88%", "(c)(iii) — marked")
    + mk(no("<b>(iii) 0 / 2.</b> The idea is right, but it is too general to score. Name the <b>type</b> of carbocation from C and from D, and say <b>why</b> one is more stable."))
    + fix("MODEL ANSWER (iii)", "C can form a <b>tertiary</b> or a secondary carbocation; D can form a <b>secondary</b> or a primary one. "
          "Alkyl groups have a <b>positive inductive effect</b>, so more alkyl groups make the carbocation more stable. "
          "The major product forms from the most stable carbocation: tertiary for C, secondary for D."))

# ---------- Question 4 ----------
s4a = A(1, (185, 1165, 1130, 1365), [cross(520, 1320), T(570, 1318, "a rule, not a reason"), T(960, 1265, "still C=C?", 30)], "a4a")
s4b = A(1, (170, 1385, 900, 2000), [tick(450, 1735), tick(400, 1840), cross(400, 1895), T(450, 1888, "iodide ION: full charge")], "a4b")
blocks.append(qh("Question 4", "HI + propene · 9701/22/ON/21 Q1(g)", "2 / 5") + qimg(Q("q4", 5, 100, 535), "72%")
    + stu(s4a, "80%", "(g)(i) — marked")
    + mk(no("<b>(i) 0 / 2.</b> 2-iodopropane is the right product, but both marks are for the explanation. “H goes to the C with most hydrogens” is Markovnikov’s <b>rule</b>; the scheme wants the reason: <b>carbocation stability</b>."),
         tip("Your drawing of the product still has a C=C and a carbon with five bonds. After addition the C=C becomes C–C: CH₃CHICH₃."))
    + fix("MODEL ANSWER (i)", "2-iodopropane. It forms from the <b>secondary</b> carbocation, which is <b>more stable</b> than the primary one "
          "because it has <b>two alkyl groups</b> with a positive inductive effect."))
blocks.append(stu(s4b, "58%", "(g)(ii) — marked")
    + mk(ok("<b>(ii) 2 / 3.</b> Arrow from C=C to H and arrow from the H–I bond to I ✓. Secondary carbocation and 2-iodopropane ✓."),
         no("You wrote I<sup>δ–</sup>. Once the H–I bond breaks, iodine has both electrons, so it is an <b>iodide ion, I⁻</b> (full charge). Start the arrow on its lone pair."))
    + fix("MODEL ANSWER (ii)", "<div class='scene'>" + m_propene_hi().svg() + "</div>"))

# ---------- Question 5 ----------
s5a = A(2, (260, 170, 760, 320), [tick(660, 205), tick(700, 255)], "a5a")
s5b = A(2, (270, 330, 1300, 635), [tick(610, 480), tick(1010, 430), T(560, 600, "propANE", 30), T(1090, 560, "propANE", 30)], "a5b")
s5c = A(2, (270, 670, 1480, 800), [tick(720, 690), cross(1435, 735), T(760, 750, "which is more stable? why?")], "a5c")
blocks.append(qh("Question 5", "IBr and propene · 9701/22/FM/25 Q3(d)", "5 / 7") + qimg(Q("q5", 6, 100, 705), "74%")
    + stu(s5a, "58%", "(d)(i), (ii) — marked")
    + mk(ok("<b>(i) 1 / 1.</b> both forces ✓. &nbsp; <b>(ii) 1 / 1.</b> electrophilic addition ✓."),
         tip("Do not use “id-id” and “pd-pd” in an exam. Write <b>instantaneous dipole–induced dipole</b> and <b>permanent dipole–permanent dipole</b>.")))
blocks.append(stu(s5b, "80%", "(d)(iii) — marked") + stu(s5c, "88%", "(d)(iv), (v) — marked")
    + mk(ok("<b>(iii) 2 / 2.</b> both isomers correct ✓✓."),
         tip("The names end in -<b>ane</b>: 2-bromo-1-iodoprop<b>ane</b> and 1-bromo-2-iodoprop<b>ane</b>. There is no C=C left."),
         ok("<b>(iv) 1 / 1.</b> positional isomerism ✓."),
         no("<b>(v) 0 / 2.</b> You name the two carbocations but do not say which is <b>more stable</b>, so the unequal amounts are not explained. The second point, about IBr being polar, is also missing."))
    + fix("MODEL ANSWER (v)", "IBr is polar, so <b>I<sup>δ+</sup> attacks first</b>. The <b>secondary carbocation is more stable</b> than the primary "
          "(two alkyl groups, positive inductive effect), so more 2-bromo-1-iodopropane forms." + row(maj, mino)))

# ---------- Question 6 ----------
s6a = A(2, (190, 850, 1500, 975), [tick(850, 945), tick(1330, 940)], "a6a")
s6b = A(2, (190, 970, 1300, 1250), [tick(985, 1020), cross(1130, 1065), T(1175, 1060, "why?"), cross(370, 1195), T(420, 1195, "(iii), (iv) not answered")], "a6b")
blocks.append(qh("Question 6", "But-1-ene + HCl · 9701/21/ON/17 Q3(d)", "3 / 7") + qimg(Q("q6", 7, 100, 612), "74%")
    + stu(s6a, "88%", "(d)(i) — marked") + stu(s6b, "80%", "(d)(ii), (iii) — marked")
    + mk(ok("<b>(i) 2 / 2.</b> same structural formula ✓, different arrangement in space ✓."),
         ok("<b>(ii) 1 / 2.</b> no chiral carbon ✓."),
         no("“No cis/trans isomerism” only repeats the question. Give the <b>reason</b>: one carbon of the C=C has two identical groups (two H atoms)."),
         no("<b>(iii) 0 / 2, (iv) 0 / 1.</b> Not answered. This is the same idea as Question 4: H adds, then Cl goes to the more stable carbocation."))
    + fix("MODEL ANSWER (iii), (iv)", "X = <b>2-chlorobutane</b> (major: from the secondary carbocation). &nbsp; Y = <b>1-chlorobutane</b>.<br>"
          "(iv) <b>Optical</b> isomerism: C2 of 2-chlorobutane is chiral (bonded to H, Cl, CH₃ and C₂H₅)."))

blocks.append("<h3 class='sec'>Halogenoalkanes: structured questions</h3>")
h1 = A(2, (235, 1755, 1290, 1985), [cross(630, 1825), T(680, 1822, "HCl(g) or PCl5"), tick(520, 1945), cross(1045, 1915), T(1090, 1912, "in ethanol")], "h1")
blocks.append(qh("Question 1", "CH₃OH → CH₃CN · 9701/24/MJ/25 Q4(d)(iii)", "1 / 3") + qimg(Q("h1", 9, 686, 925), "74%")
    + stu(h1, "78%")
    + mk(no("<b>Step 1: 0 / 1.</b> Not answered. OH is replaced by Cl."),
         ok("<b>Step 2: 1 / 2.</b> KCN ✓."),
         no("The conditions mark needs <b>ethanol</b> as well as heat. You wrote it correctly in the next question."))
    + fix("MODEL ANSWER", "step 1: <b>HCl(g)</b> (or PCl₅, or SOCl₂). &nbsp; step 2: <b>KCN in ethanol</b>, heat under reflux."))

h2 = A(3, (270, 260, 1560, 560), [tick(1500, 335), tick(800, 390), cross(610, 480), T(665, 480, "not answered", 38)], "h2")
blocks.append(qh("Question 2", "Nitrile route to a carboxylic acid · 9701/23/MJ/25 Q6(c)", "2 / 3") + qimg(Q("h2", 10, 100, 432), "74%")
    + stu(h2, "80%")
    + mk(ok("<b>(i) 1 / 1.</b> KCN in ethanol, heat under reflux ✓. Write “ethan<b>ol</b>” clearly: it could be read as ethanal."),
         ok("<b>(ii) 1 / 1.</b> hydrolysis ✓."),
         no("<b>(iii) 0 / 1.</b> Not answered. –CN becomes –COOH using water, and the N leaves as NH₄⁺."))
    + fix("MODEL ANSWER (iii)", "HOCH₂CH₂CN + <b>2H₂O + HCl → HOCH₂CH₂COOH + NH₄Cl</b>"))

rows = [("MCQ 1–8", "Only MCQ 5 missed (left blank)", "7 / 8"),
        ("Alkenes Q1", "Cyclohexene to a diol", "1 / 4"), ("Alkenes Q2", "C and D with HBr", "2 / 5"),
        ("Alkenes Q4", "HI and propene", "2 / 5"), ("Alkenes Q5", "IBr and propene", "5 / 7"),
        ("Alkenes Q6", "Stereoisomerism; but-1-ene and HCl", "3 / 7"),
        ("Halogeno Q1", "CH₃OH → CH₃Cl → CH₃CN", "1 / 3"), ("Halogeno Q2", "Nitrile route to an acid", "2 / 3")]
page1 = cover("Alkenes and Halogenoalkanes", rows, [
    "<b>Strong:</b> every MCQ you answered is right; correct carbocations and first curly arrows in both mechanisms; both IBr isomers; the definition of stereoisomers.",
    "<b>1. Explain with carbocation stability.</b> This lost 6 marks (Q2(iii), Q4(i), Q5(v)). Always write: type of carbocation → more alkyl groups → positive inductive effect → more stable → major product.",
    "<b>2. Do not leave blanks.</b> Parts marked “?” cost 9 marks, and several use ideas you got right elsewhere.",
    "<b>3. Last step of the mechanism:</b> a full negative ion (Br⁻, I⁻), with the arrow from its lone pair to C⁺."])
job.finish(page1, blocks, "Alkenes and Halogenoalkanes", "Chemistry/Organic Chemistry/Alkenes and Halogenoalkanes Worksheet - Marked.pdf",
           extra_css=".sec{margin:4mm 0 2mm}.toc td.n{width:32mm}")
