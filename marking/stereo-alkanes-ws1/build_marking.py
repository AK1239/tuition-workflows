#!/usr/bin/env python3
"""Marked submission - Stereoisomerism and Alkanes worksheet. Run: python3 marking/stereo-alkanes-ws1/build_marking.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
tick = lambda x, y: ("tick", x, y, 40)
cross = lambda x, y: ("cross", x, y, 32)
T = lambda x, y, t, s=34: ("text", x, y, t, s)
A = lambda page, box, marks, name: job.annotate("p%d.jpg" % page, box, marks, name)
Q = lambda name, page, top, bottom: job.crop_pdf(job.path("ws.pdf"), name, page, top, bottom)


def mcq_line(page, name, y0, y1, x, y, right, answer, x0=170):
    marks = [tick(x, y)] if right else [cross(x, y - 18), T(x + 60, y - 22, "answer: " + answer)]
    return A(page, (x0, y0, 900, y1), marks, name)


# ---------- page 1: isomerism ----------
c1 = mcq_line(1, "c1", 420, 480, 540, 445, True, "B")
c2 = mcq_line(1, "c2", 472, 528, 540, 495, True, "A")
c3 = mcq_line(1, "c3", 520, 576, 600, 545, True, "C")
cq = A(1, (150, 620, 1500, 830), [tick(930, 668), cross(1380, 735), T(890, 750, "which carbon? NOT each one", 32),
                                  cross(520, 782), T(590, 772, "not attempted", 32)], "cq")
o1 = A(1, (150, 845, 900, 975), [tick(520, 940)], "o1")
o2 = mcq_line(1, "o2", 968, 1026, 500, 1002, False, "D", 150)
o3 = mcq_line(1, "o3", 1022, 1080, 500, 1050, True, "B", 150)
o4 = mcq_line(1, "o4", 1074, 1134, 500, 1108, False, "C", 150)
oq1 = A(1, (130, 1180, 1450, 1372), [tick(1300, 1262), tick(800, 1322), T(890, 1308, "say WHICH carbon", 32)], "oq1")
oq2 = A(1, (170, 1365, 900, 1530), [tick(650, 1435), T(700, 1440, "mark it *", 34)], "oq2")

# ---------- page 2: alkanes ----------
a1 = mcq_line(2, "a1", 448, 502, 520, 473, True, "A", 180)
a2 = mcq_line(2, "a2", 494, 550, 520, 522, True, "A", 180)
aq1 = A(2, (170, 580, 1460, 860), [tick(1240, 610), tick(620, 708), cross(990, 705), T(1045, 705, "C2H5 needs a dot"),
                                   tick(1110, 790)], "aq1")
aq2 = A(2, (170, 865, 1400, 965), [tick(1300, 902)], "aq2")
aq3 = A(2, (170, 1010, 1300, 1290), [tick(560, 1085), tick(640, 1140), tick(1120, 1190), tick(940, 1255)], "aq3")
aq4 = A(2, (170, 1350, 1430, 1525), [tick(1385, 1432), tick(1140, 1500), cross(1200, 1482),
                                     T(1250, 1482, "1 more", 32)], "aq4")

aq5 = A(3, (40, 40, 1650, 300), [tick(1545, 165), tick(580, 265)], "aq5")
aq6 = A(3, (40, 405, 1650, 690), [tick(540, 555), tick(1590, 605)], "aq6")


def isomer():
    return row(sk("mk_mbut1", 4, {(0, 1)}, subs={1: [("u", "C", 1)]}, caption="2-methylbut-1-ene", scale=0.65))


def halothane():
    def f(s):
        at = [[0, 0, "C"], [62, 0, "C"], [-52, 0, "F"], [0, -50, "F"], [0, 50, "F"], [62, -50, "Cl"], [62, 50, "Br"], [114, 0, "H"]]
        s.mol(at, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1), (1, 6, 1), (1, 7, 1)])
        s.text(78, -9, "*", 30, color="#c0392b")
    return row(custom("mk_halo", f, caption="chiral centre marked *"))


CT, OP, AL = "Cis–trans isomerism", "Optical isomerism", "Alkanes"
W = "58%"
B = lambda label, src, score, q, img, comments, corr="", w=W, qw="70%": block(
    label, src, score, qimg(q, qw), stu(img, w), comments, corr)
blocks = [
    B("MCQ 1", CT, "1 / 1", Q("c1", 2, 275, 724), c1, [ok("<b>B</b>. CH₂OH and H are swapped across one C=C: <i>cis/trans</i> isomers.")]),
    B("MCQ 2", CT, "1 / 1", Q("c2", 2, 770, 954), c2, [ok("<b>A</b>. CCl₂=CClCH₃ has two identical atoms (Cl, Cl) on one carbon of C=C.")]),
    B("MCQ 3", CT, "1 / 1", Q("c3", 3, 103, 256), c3,
      [ok("<b>C</b> is correct: <i>cis,cis</i>; <i>trans,trans</i>; <i>cis,trans</i>."),
       tip("You wrote “? C?”. <i>cis,trans</i> and <i>trans,cis</i> are the same molecule here because both ends are CH₃, so 3 not 4.")]),
    B("Question 1", CT, "1 / 3", Q("cq", 3, 372, 751), cq,
      [ok("(a)(i) 3-methylbut-1-ene. Write it without the hyphen before “but”."),
       no("(a)(ii) In each molecule only <b>one</b> carbon of the C=C has two identical groups. “Same groups in each carbon” is not true."),
       no("(a)(iii) Not attempted.")],
      fix("CORRECTION", "<b>(a)(ii)</b> In both C and D, <u>one carbon of the C=C has two identical groups</u> "
          "(C: two CH₃ groups; D: two H atoms).<br><b>(a)(iii)</b> Same carbon chain, C=C moved: CH₂=C(CH₃)CH₂CH₃" + isomer()), w="100%"),

    B("MCQ 1", OP, "1 / 1", Q("o1", 4, 281, 427), o1,
      [ok("<b>C</b>. C2 in CH₃CHClCH(CH₃)₂ has four different groups. Good idea to sketch it.")]),
    B("MCQ 2", OP, "0 / 1", Q("o2", 4, 490, 639), o2, [no("The answer is <b>D</b>, not C.")],
      fix("WHY", "CH₃CH(CH₃)CH₂CH(CH₃)₂ (2,4-dimethylpentane) has <u>no chiral carbon</u>: the middle CH₂ has two H, and each CH "
          "carries two CH₃ groups.<br>In C, both compounds (3-methylhexane and 2,3-dimethylpentane) are chiral.")),
    B("MCQ 3", OP, "1 / 1", Q("o3", 4, 700, 1044), o3, [ok("<b>B</b>. Two chiral carbons: the CH with NH₂ and the CH with NH.")]),
    B("MCQ 4", OP, "0 / 1", Q("o4", 5, 103, 193), o4, [no("Left as “?”. The answer is <b>C</b> (4).")],
      fix("WHY", "CH₃CH=CHCH(OH)CH₃ has <i>cis/trans</i> isomers at C=C <b>and</b> one chiral carbon: 2 × 2 = <b>4</b>.")),
    B("Question 1", OP, "2 / 2", Q("oq1", 5, 310, 576), oq1,
      [ok("Optical isomerism."), ok("A carbon bonded to four different groups."),
       tip("Name the carbon: the CH carrying CH₃ (bonded to H, CH₃, CH₂CHO and CH₂CH₂CH=C(CH₃)₂).")], w="100%"),
    B("Question 2", OP, "1 / 1", Q("oq2", 5, 643, 846), oq2,
      [ok("Correct carbon chosen."), tip("The question says mark it with an asterisk (*). Do that, not a circle.")],
      fix("MODEL ANSWER", halothane())),

    B("MCQ 1", AL, "1 / 1", Q("a1", 6, 281, 446), a1, [ok("<b>A</b>. Alkane + Cl₂ is free-radical substitution.")]),
    B("MCQ 2", AL, "1 / 1", Q("a2", 6, 504, 639), a2,
      [ok("<b>A</b>. A propagation step uses one radical and makes another. D is termination.")]),
    B("Question 1", AL, "3 / 4", Q("aq1", 6, 759, 1103), aq1,
      [ok("(b)(i) Species with an unpaired electron."), ok("(b)(ii) UV light."),
       no("(b)(iii) Equation 1: the ethyl radical has no dot."), ok("(b)(iii) Equation 2 is correct.")],
      fix("CORRECTION", "C₂H₆ + Cl• → <b>C₂H₅•</b> + HCl"), w="100%"),
    B("Question 2", AL, "1 / 1", Q("aq2", 7, 103, 196), aq2,
      [ok("Balanced cracking equation."), tip("Combine like products: C₁₂H₂₆ → 2C₂H₄ + C₈H₁₈")], w="100%"),
    B("Question 3", AL, "4 / 4", Q("aq3", 7, 259, 653), aq3,
      [ok("(d)(i) UV light."), ok("(d)(ii) Initiation, propagation and termination all correct, with dots. Excellent.")], w="92%"),
    B("Question 4", AL, "3 / 4", Q("aq4", 7, 720, 932), aq4,
      [ok("(a)(i) 2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O."), ok("(a)(ii) CO is formed instead of CO₂."),
       no("(a)(ii) Worth 2 marks: a second point is needed.")],
      fix("MODEL ANSWER", "<b>(a)(ii)</b> Carbon monoxide <u>and/or carbon (soot)</u> is formed instead of some or all of the CO₂; "
          "water is still formed."), w="100%"),
    B("Question 5", AL, "2 / 2", Q("aq5", 8, 103, 279), aq5,
      [ok("(a)(i) Contains carbon and hydrogen <u>only</u>. “Only” is the key word, well done."), ok("(a)(ii) Crude oil."),
       tip("Start a definition with “a compound containing …”.")], w="100%"),
    B("Question 6", AL, "2 / 2", Q("aq6", 8, 344, 567), aq6,
      [ok("(a)(i) Cracking."), ok("(a)(ii) Low boiling point, volatile."),
       tip("Link it to the use: so they ignite and burn easily.")], w="100%"),
]

rows = [("Cis–trans", "MCQ 1–3", "3 / 3"), ("Cis–trans", "Question 1", "1 / 3"),
        ("Optical", "MCQ 1–4", "2 / 4"), ("Optical", "Questions 1–2", "3 / 3"),
        ("Alkanes", "MCQ 1–2", "2 / 2"), ("Alkanes", "Question 1: free radicals", "3 / 4"),
        ("Alkanes", "Question 2: cracking", "1 / 1"), ("Alkanes", "Question 3: mechanism", "4 / 4"),
        ("Alkanes", "Question 4: combustion", "3 / 4"), ("Alkanes", "Question 5: naphtha", "2 / 2"),
        ("Alkanes", "Question 6: crude oil", "2 / 2")]
page1 = cover("Stereoisomerism and Alkanes Worksheet", rows, [
    "<b>Strong:</b> free-radical mechanisms, definitions, chirality, balancing equations and crude oil.",
    "<b>Work on:</b> the radical dot on every radical; say <u>which</u> carbon in your explanations; "
    "give as many points as there are marks; never leave a blank."])
job.finish(page1, ["<div class='blk'>%s</div>" % b for b in blocks], "Stereoisomerism and Alkanes", "Chemistry/Stereoisomerism and Alkanes/Stereoisomerism and Alkanes Worksheet - Marked.pdf",
           extra_css=".blk{break-inside:avoid}")
