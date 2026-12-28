#!/usr/bin/env python3
"""Marked submission - Carbonyl Compounds Worksheet. Run: python3 marking/carbonyl-ws1/build_marking.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
PDF = os.path.expanduser("~/Downloads/Carbonyl Compounds - Worksheet (2).pdf")
A = job.annotate
tp = tip

# ---------- student MCQ answers: one crop per answer ----------
left = {"I": 270, "II": 312, "III": 358, "IV": 405, "V": 450}
right = {"VI": 270, "VII": 315, "VIII": 360, "IX": 405, "X": 453}
M = {}
for k, y in left.items():
    M[k] = A("p1.jpg", (110, y - 30, 520, y + 30), [("tick", 290, y - 12)], "m" + k)
for k, y in right.items():
    marks = [("tick", 415, y - 12)]
    if k == "X":
        marks = [("cross", 415, y - 22), ("text", 455, y - 28, "answer D", 34)]
    M[k] = A("p1.jpg", (300, y - 32, 720, y + 32), marks, "m" + k)

s1a = A("p1.jpg", (100, 890, 1014, 1125), [
    ("tick", 305, 985), ("tick", 560, 1000), ("tick", 880, 970), ("text", 860, 1040, "4 / 4", 44)], "s1a")
s1b = A("p1.jpg", (100, 1125, 1014, 1175), [("tick", 380, 1135), ("text", 430, 1135, "1 / 1", 36)], "s1b")
s1c = A("p1.jpg", (100, 1175, 1014, 1240), [("tick", 740, 1195), ("text", 800, 1195, "1 / 1", 36)], "s1c")

s2a = A("p2.jpg", (150, 190, 560, 400), [("tick", 470, 300), ("text", 470, 230, "1 / 1", 36)], "s2a")
s2bi = A("p2.jpg", (470, 190, 1032, 235), [("tick", 860, 200), ("text", 930, 195, "1 / 1", 34)], "s2bi")
s2bii = A("p2.jpg", (470, 225, 1032, 400), [("tick", 960, 255), ("text", 860, 360, "3 / 3", 44)], "s2bii")
s2biii = A("p2.jpg", (470, 395, 1032, 500), [("cross", 870, 400), ("text", 520, 455, "must be CONCENTRATED H2SO4", 34)], "s2biii")
s3 = A("p2.jpg", (255, 470, 1032, 890), [
    ("tick", 770, 545), ("tick", 770, 648), ("tick", 770, 752), ("tick", 770, 845), ("tick", 378, 738),
    ("text", 850, 700, "5 / 5", 46)], "s3")


def Q(page, name, top, bottom, w="78%"):
    return qimg(job.crop_pdf(PDF, name, page, top, bottom), w)


blocks = ["<h3 class='sec'>Multiple choice</h3>"]
def mcq(lab, src, sc, q, key, *c):
    blocks.append(block(lab, src, sc, q, stu(M[key], "40%"), list(c)))

mcq("Q I", "Oxidation of X (C₇H₁₄O₂)", "1 / 1", Q(1, "qI", 140, 460, "70%"), "I",
    ok("<b>A ✓</b>. Y gives H₂ with Na (so a carboxylic acid) and an orange precipitate with 2,4-DNPH (so C=O). X must have a <u>primary</u> alcohol (→ COOH) and a <u>secondary</u> alcohol (→ ketone): CH₂OH and ring-OH in A."))
mcq("Q II", "Highest H : C ratio", "1 / 1", Q(1, "qII", 470, 640, "70%"), "II",
    ok("<b>A ✓</b>. Alcohols C<sub>n</sub>H<sub>2n+2</sub>O: ratio (2<i>n</i>+2)/<i>n</i>, the highest of the four."))
mcq("Q III", "Which compound is oxidised", "1 / 1", Q(1, "qIII", 685, 890, "60%"), "III",
    ok("<b>A ✓</b>. An aldehyde is oxidised to a carboxylic acid by Tollens' reagent (silver mirror). B is reduction, C dehydration, D hydrolysis."))
mcq("Q IV", "Empirical formula C₂H₄O", "1 / 1", Q(2, "qIV", 105, 390, "60%"), "IV",
    ok("<b>D ✓</b>. Butanoic acid (C₄H₈O₂) has empirical formula C₂H₄O. A carboxylic acid is reduced by LiAlH₄ but <u>not</u> by NaBH₄. Ethanal also fits C₂H₄O but NaBH₄ reduces it."))
mcq("Q V", "Both products have a chiral centre", "1 / 1", Q(2, "qV", 440, 670, "60%"), "V",
    ok("<b>A ✓</b>. Butanone + HCN gives CH₃C(OH)(CN)C₂H₅ and + NaBH₄ gives butan-2-ol: both have a chiral carbon. Propanone, ethanal and propanal each give one product that is not chiral."))
mcq("Q VI", "Reduction gives 4-methylpentane-2,3-diol", "1 / 1", Q(2, "qVI", 730, 920, "70%"), "VI",
    ok("<b>A ✓</b>. LiAlH₄ reduces both C=O groups: CH₃COCOCH(CH₃)₂ → CH₃CH(OH)CH(OH)CH(CH₃)₂."))
mcq("Q VII", "Statement about butanone", "1 / 1", Q(3, "qVII", 100, 270, "70%"), "VII",
    ok("<b>D ✓</b>. NaBH₄ reduces butanone to butan-2-ol, which has a chiral carbon. B is wrong (a ketone does not react with Tollens' reagent) and C is wrong (the mechanism is nucleophilic addition)."))
mcq("Q VIII", "Ethanal + HCN", "1 / 1", Q(3, "qVIII", 312, 556, "60%"), "VIII",
    ok("<b>C ✓</b>. Nucleophilic addition; CH₃CH(OH)CN is 2-hydroxypropanenitrile (the nitrile carbon is carbon 1)."))
mcq("Q IX", "Mechanism: intermediate and next step", "1 / 1", Q(3, "qIX", 610, 970, "75%"), "IX",
    ok("<b>D ✓</b>. The intermediate has O⁻ with lone pairs, and the next step is the O⁻ lone pair attacking the δ+ H of HCN. The nitrile group must be drawn C≡N (triple bond)."))
mcq("Q X", "Hydrolysis of the propanone–HCN product", "0 / 1", Q(4, "qX", 125, 295, "70%"), "X",
    no("You chose B. Correct answer: <b>D</b>. Propanone + HCN → (CH₃)₂C(OH)CN. Acid hydrolysis changes only the C≡N into COOH, so the OH stays: <b>(CH₃)₂C(OH)COOH</b>. B has lost the OH and has the wrong carbon skeleton (a straight chain)."))
blocks[-1] = blocks[-1] + fix("CORRECTION", "CH₃COCH₃ → (CH₃)₂C(OH)CN → (CH₃)₂C(OH)COOH: <b>D</b>")

blocks.append("<h3 class='sec'>Structured questions</h3>")
blocks.append(block("Structured 1(a)", "K + HCN: mechanism", "4 / 4", Q(4, "s1a", 375, 655, "78%"), stu(s1a, "75%"), [
    ok("Dipole on C=O, and curly arrow from the CN⁻ lone pair to the δ+ carbon."),
    ok("Curly arrow from C=O to O, giving the intermediate with O⁻ (and lone pair)."),
    ok("Curly arrow from the O⁻ lone pair to the δ+ H of H–CN, and from the H–CN bond to CN, giving the product N and CN⁻."),
    tp("Draw the curly arrow from the <i>C=O bond</i> to the O more clearly, and draw the arrowhead on every curly arrow, so an examiner cannot miss it."),
]))
blocks.append(block("Structured 1(b)", "Class of compound N", "1 / 1", Q(4, "s1b", 662, 695, "78%"), stu(s1b, "75%"), [
    ok("Hydroxynitrile (cyanohydrin)."),
]))
blocks.append(block("Structured 1(c)", "Chiral centre", "1 / 1", Q(4, "s1c", 712, 890, "78%"), stu(s1c, "75%"), [
    ok("The idea is right: a carbon bonded to four different things."),
    tp("Cambridge wording is “four different <b>atoms or groups</b>”. Here the carbon is bonded to C, C, C and O, so “atoms” alone is not enough: write <b>groups</b>."),
]))
blocks.append(block("Structured 2(a)", "Repeat unit of the polymer of W", "1 / 1", Q(5, "s2a", 100, 185, "78%"), stu(s2a, "50%"), [
    ok("Repeat unit of CH₂=CHCN: two carbons in the chain, H, H, H and CN, with the brackets and <i>n</i>."),
    tp("Let the bonds at each end <u>pass through</u> the brackets (extension bonds), to show that the chain continues."),
]))
blocks.append(block("Structured 2(b)(i)", "Name the mechanism", "1 / 1", Q(5, "s2bi", 187, 445, "78%"), stu(s2bi, "75%"), [
    ok("Nucleophilic addition."),
]))
blocks.append(block("Structured 2(b)(ii)", "Mechanism for ethanal + HCN", "3 / 3", Q(5, "s2bii", 445, 713, "78%"), stu(s2bii, "75%"), [
    ok("Dipole on C=O; curly arrow from the lone pair on the C of ⁻:C≡N to the δ+ carbon."),
    ok("Curly arrow from C=O to O; intermediate with O⁻."),
    ok("Arrow from O⁻ to the H of HCN (with the H–CN arrow to CN), giving CH₃CH(OH)CN and CN⁻."),
]))
blocks.append(block("Structured 2(b)(iii)", "Reagent and conditions for step 2", "0 / 1", Q(5, "s2biii", 735, 790, "78%"), stu(s2biii, "75%"), [
    no("Step 2 removes water from an alcohol (dehydration). That needs <b>concentrated</b> H₂SO₄ (or concentrated H₃PO₄) and heat. Dilute H₂SO₄ under reflux would hydrolyse the nitrile group instead. You wrote “H₃PO₄ dehydration” in your notes, so you know the reaction: be exact with the reagent."),
], fix("MODEL ANSWER", "<b>Concentrated H₂SO₄ (or concentrated H₃PO₄), heat</b>")))
blocks.append(block("Structured 3", "Tests on J to M", "5 / 5", Q(6, "s3", 106, 760, "70%"), stu(s3, "70%"), [
    ok("Acidified K₂Cr₂O₇: orange → <b>green</b>; positive for J (aldehyde) and L (secondary alcohol)."),
    ok("Alkaline I₂: yellow ppt for K and L (both contain CH₃C=O or CH₃CH(OH)–)."),
    ok("<b>2,4-DNPH</b>: orange ppt for J and K (C=O compounds)."),
    ok("Na(s): <b>fizzing</b> (H₂) for L and M (OH groups). Your key (J aldehyde, K ketone, L alcohol, M acid) is correct."),
]))

rows = [
    ("MCQ", "Carbonyl compounds, 10 questions", "9 / 10"),
    ("S1", "Ketone + HCN: mechanism, class, chiral centre", "6 / 6"),
    ("S2", "Polymer of W; ethanal + HCN; step 2", "5 / 6"),
    ("S3", "Test-tube reactions of J to M", "5 / 5"),
]
page1 = cover("Carbonyl Compounds Worksheet", rows, [
    "<b>Strong:</b> nucleophilic addition with HCN. Both mechanisms were drawn fully and correctly, and the test-tube reactions (K₂Cr₂O₇, alkaline I₂, 2,4-DNPH, Na) were all right.",
    "<b>To work on:</b> (1) <b>hydrolysis of nitriles</b>: only the C≡N becomes COOH, the rest of the molecule is unchanged; "
    "(2) <b>exact reagents</b>: dehydration needs <i>concentrated</i> H₂SO₄ or H₃PO₄, not just “H₂SO₄”; "
    "(3) wording: a chiral centre has four different <i>atoms or groups</i>.",
])
blocks = [b if b.startswith("<h3") else f"<div class='one'>{b}</div>" for b in blocks]
job.finish(page1, blocks, "Carbonyl Compounds Worksheet", "Chemistry/Organic Chemistry/Carbonyl Compounds Worksheet - Marked.pdf",
           ".qi{max-height:70mm}.one{break-inside:avoid}h3.sec{break-after:avoid}")
