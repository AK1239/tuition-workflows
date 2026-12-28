#!/usr/bin/env python3
"""Marked submission - Alcohols, Acids and Esters Worksheet. Run: python3 marking/alcohols-acids-esters-ws1/build_marking.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from marking import *                      # noqa

job = Job(__file__)
PDF = job.path("worksheet.pdf")
Q = lambda name, page, top, bottom: job.crop_pdf(PDF, name, page, top, bottom)
qs = {
 "m1": Q("m1", 1, 125, 375), "m2": Q("m2", 1, 430, 732), "m3": Q("m3", 1, 786, 985),
 "m4": Q("m4", 2, 98, 536), "m5": Q("m5", 2, 563, 715), "m6": Q("m6", 2, 741, 920),
 "iv": Q("iv", 3, 103, 232), "m7": Q("m7", 3, 250, 455), "m8": Q("m8", 3, 500, 884),
 "m9": Q("m9", 4, 98, 527), "m10": Q("m10", 4, 567, 750),
 "p4": Q("p4", 5, 98, 572), "E": Q("E", 6, 98, 652), "alc": Q("alc", 6, 665, 982),
 "q5a": Q("q5a", 7, 134, 732), "q5d": Q("q5d", 8, 98, 411), "q5e": Q("q5e", 8, 415, 786),
 "q11": Q("q11", 9, 98, 680)}

ann = lambda photo, box, marks, name, scale=1.0: job.annotate(photo, box, marks, name, scale)
tp = tip
KA = lambda h: "<div style='break-inside:avoid'>" + h + "</div>"

# ---------- MCQ answer strips (p1) ----------
mcq_pos = {1: (415, 352, 440), 2: (415, 394, 440), 3: (415, 428, 440), 4: (415, 467, 440),
           5: (535, 342, 560), 6: (535, 380, 560), 7: (535, 423, 560), 8: (535, 462, 560),
           9: (630, 345, 655), 10: (630, 384, 655)}
mc = {}
for n, (x0, y, xl) in mcq_pos.items():
    mc[n] = ann("p1.jpg", (x0, y - 28, x0 + (120 if x0 > 600 else 105), y + 22), [("tick", xl + 55, y - 14, 26)], "mc%d" % n, 2.2)

a_iv = ann("p1.jpg", (455, 515, 900, 665), [("tick", 878, 545, 28),
        ("text", 460, 632, "1 mark missing: say WHY (alkoxide less stable)", 17)], "iv", 1.4)
a_p4 = ann("p2.jpg", (225, 330, 920, 540), [("tick", 372, 335, 26), ("tick", 355, 381, 26),
        ("tick", 732, 424, 26), ("tick", 592, 470, 26), ("tick", 560, 508, 26)], "p4", 1.2)
a_E = ann("p2.jpg", (200, 565, 960, 800), [("tick", 600, 587, 26), ("tick", 725, 628, 26),
        ("tick", 735, 669, 26), ("tick", 915, 715, 26), ("tick", 610, 752, 26)], "E", 1.2)
a_alc = ann("p2.jpg", (230, 785, 700, 905), [("tick", 400, 826, 26), ("tick", 590, 836, 26)], "alc", 1.4)
a_y = ann("p2.jpg", (220, 915, 960, 1105), [("tick", 395, 922, 26), ("tick", 750, 962, 26), ("tick", 398, 1002, 26),
        ("tick", 508, 1062, 22), ("text", 330, 1078, "label should be sp3, not sp4 (numbers are right)", 17)], "y", 1.25)
a_d = ann("p3.jpg", (235, 330, 720, 450), [("tick", 625, 335, 26), ("tick", 625, 378, 26), ("tick", 490, 421, 26)], "d", 1.7)
a_e = ann("p3.jpg", (235, 490, 900, 645), [("tick", 400, 497, 26), ("cross", 822, 536, 22),
        ("text", 560, 616, "needs 8[H] and + 2H2O", 19), ("tick", 548, 580, 26)], "e", 1.4)
a_11 = ann("p3.jpg", (225, 655, 800, 790), [("tick", 420, 662, 26), ("tick", 462, 704, 26), ("tick", 700, 748, 26)], "q11", 1.6)

blocks = []
blocks.append("<h3 class='sec'>Multiple choice</h3>")
MC = [
 ("m1", "A", "A", "LiAlH₄ is a strong reducing agent and reduces RCOOH to RCH₂OH; NaBH₄ is too weak to reduce a carboxylic acid. “Hydrolyse” (C, D) is the wrong type of reaction.", "(Q36)"),
 ("m2", "A", "A", "Step 1 removes water from cyclohexanol to give cyclohexene (dehydration, intermediate Q); step 2 adds two OH across the C=C using cold, dilute, acidified KMnO₄ (oxidation).", "(Q33)"),
 ("m3", "C", "C", "C₅H₁₂O: primary alcohols 4 (pentan-1-ol, 2-methylbutan-1-ol, 3-methylbutan-1-ol, 2,2-dimethylpropan-1-ol); secondary 3 (pentan-2-ol, pentan-3-ol, 3-methylbutan-2-ol); tertiary 1 (2-methylbutan-2-ol). Your drawn isomers are exactly these 8.", "(Q31)"),
 ("m4", "C", "C", "Per mole: Z has 3 acidic H (OH + 2 COOH) so 1.5 mol H₂; W has 2 COOH so 1 mol H₂; X reacts only through COOH with Na₂CO₃ giving 0.5 mol CO₂; Y with NaOH gives no gas. Order Z > W > X > Y.", "(Q37)"),
 ("m5", "A", "A", "(CH₃)₃COH is a tertiary alcohol: not oxidised by K₂Cr₂O₇, but the OH reacts with Na. B has no OH (a ketone); C and D are oxidisable.", "(Q30)"),
 ("m6", "D", "D", "C₃H₈O + 4.5 O₂ → 3CO₂ + 4H₂O. Your check of each option (propane needs 5 O₂, propanoic acid 3.5, propanone 4) is a good method.", "(Q26)"),
 ("m7", "C", "C", "CH₃CH₂COOCH₂CH₃ = ethyl propanoate: the acid part (CH₃CH₂CO–) is propanoic acid and the alkyl part (–CH₂CH₃) is from ethanol.", "(Q36, esters)"),
 ("m8", "B", "B", "LiAlH₄ reduces propanoic acid to propan-1-ol (P); methanoic acid + propan-1-ol gives the ester propyl methanoate, HCOOCH₂CH₂CH₃ (Q).", "(Q34)"),
 ("m9", "C", "C", "X (primary) and Y (secondary) are oxidised by a mild oxidising agent; Z (tertiary) is not. Dehydration of Y (pentan-3-ol) gives pent-2-ene, which has cis/trans isomers; X gives pent-1-ene and Z no cis/trans pair.", "(Q33, X, Y, Z)"),
 ("m10", "C", "C", "Propan-1-ol → propanal (distilled off immediately); HCN/KCN adds to the C=O to give the hydroxynitrile CH₃CH₂CH(OH)CN.", "(Q34)"),
]
for i, (k, got, right, why, ref) in enumerate(MC, 1):
    blocks.append("<div style='break-inside:avoid'>" + qh("MCQ %d" % i, "Worksheet " + ref, "1 / 1") + qimg(qs[k], "62%")
                  + stu(mc[i], "28%", "YOUR ANSWER — marked") + mk(ok("<b>Your answer %s ✓ — correct answer %s.</b> %s" % (got, right, why))) + "</div>")

blocks.append("<h3 class='sec'>Structured questions</h3>")
blocks.append(KA(block("Question 1", "Acidity of alcohols", "1 / 2", qimg(qs["iv"], "82%"), stu(a_iv, "85%", "your answer — marked"),
    [ok("<b>1 / 2.</b> “The alkyl group releases electrons (electron-donating), water has no R group” ✓ — this is the first mark."),
     no("The second mark is the <b>effect</b>: the electron density pushed on to O makes the alkoxide ion RO⁻ less stable (the negative charge is intensified), so the O–H bond is harder to break and the alcohol loses H⁺ less readily than water."),
     tp("In every “explain” question write the chain: cause → effect on the ion/bond → result.")],
    fix("MODEL ANSWER", "The alkyl group is electron-donating (+I), so it increases the electron density on oxygen. The alkoxide ion RO⁻ is therefore <b>less stable</b> than OH⁻ (H₂O has no alkyl group), so the alcohol is a weaker acid / loses H⁺ less easily."))))
blocks.append(KA(block("Question 2", "Synthesis of propene (Fig. 4.1)", "5 / 5", qimg(qs["p4"], "82%"), stu(a_p4, "88%", "your answers — marked"),
    [ok("<b>(a)(i) 1 / 1.</b> reduction ✓ (RCOOH → RCH₂OH)."),
     ok("<b>(ii) 1 / 1.</b> PCl₅ ✓ (SOCl₂ also accepted)."),
     ok("<b>(iii) 2 / 2.</b> C₃H₇Cl + NaOH → C₃H₆ + NaCl + H₂O ✓; conditions: alcoholic NaOH, heat under reflux ✓."),
     ok("<b>(iv) 1 / 1.</b> concentrated H₂SO₄ (or H₃PO₄), heat ✓ — dehydration of the alcohol."),
     tp("Name the solvent as <b>ethanol</b> (“ethanolic NaOH”) — “alcoholic” is accepted here but a strict examiner may want ethanol. Marked leniently: <i>my own judgement, no mark scheme found</i>.")])))
blocks.append(KA(block("Question 3", "Ester E (Fig. 4.1)", "5 / 5", qimg(qs["E"], "78%"), stu(a_E, "90%", "your answers — marked"),
    [ok("<b>(a) 1 / 1.</b> C₅H₁₀O₂ ✓."), ok("<b>(b) 1 / 1.</b> propyl ethanoate ✓."),
     ok("<b>(c)(i) 1 / 1.</b> condensation (esterification) ✓."),
     ok("<b>(ii) 1 / 1.</b> CH₃COOH + CH₃CH₂CH₂OH ⇌ CH₃COOCH₂CH₂CH₃ + H₂O ✓ — condensed structural formulae and the water."),
     ok("<b>(iii) 1 / 1.</b> propan-1-ol ✓."),
     tp("Add the catalyst (conc. H₂SO₄) over the arrow in the equation.")])))
blocks.append(KA(block("Question 4", "Hydration of propene: the two alcohols", "2 / 2", qimg(qs["alc"], "82%"), stu(a_alc, "60%", "your answers — marked"),
    [ok("<b>2 / 2.</b> propan-1-ol (OH on the end carbon) ✓ and propan-2-ol (OH on the middle carbon) ✓, both with 3 carbons, C₃H₈O."),
     tp("Draw the skeletal bonds at the usual 120° with equal lengths so the carbon count is clear.")])))
blocks.append(KA(block("Question 5 (a)–(c)", "Y formed from X (Fig. 5.1)", "5 / 5", qimg(qs["q5a"], "82%"), stu(a_y, "90%", "your answers — marked"),
    [ok("<b>(a) 1 / 1.</b> Y = C₆H₁₄O₂, empirical formula C₃H₇O ✓."),
     ok("<b>(b)(i) 1 / 1.</b> C₆H₁₀O₃ + 6[H] → C₆H₁₄O₂ + H₂O ✓ (balanced: H 16 = 16, O 3 = 3)."),
     ok("<b>(ii) 1 / 1.</b> LiAlH₄ ✓ (it is the reagent that reduces COOH; NaBH₄ cannot)."),
     ok("<b>(c) 2 / 2.</b> sp² = 2 (C=O of the ketone and of COOH), sp³ = 4 ✓."),
     tp("You wrote “sp4” by mistake in the label: it must be sp³. Marks given because the numbers are right.")])))
blocks.append(KA(block("Question 5 (d)", "Two-step synthesis of B (Fig. 5.2)", "3 / 3", qimg(qs["q5d"], "82%"), stu(a_d, "75%", "your answers — marked"),
    [ok("<b>(i) 2 / 2.</b> step 1: NaOH(aq), heat under reflux ✓; step 2: K₂Cr₂O₇ / H⁺ (acidified), heat under reflux ✓."),
     ok("<b>(ii) 1 / 1.</b> oxidation ✓ (both CH₂OH groups → COOH).")])))
blocks.append(KA(block("Question 5 (e)", "B reduced to D, then PCl₅", "3 / 4", qimg(qs["q5e"], "82%"), stu(a_e, "90%", "your answers — marked"),
    [ok("<b>(i) 1 / 1.</b> LiAlH₄ ✓."),
     no("<b>(ii) 1 / 2.</b> D = HOCH₂CH₂CH₂OH is correct ✓, but the equation is not balanced. <b>Both</b> COOH groups are reduced, each needs 4[H]: <b>8[H]</b> in total, and each makes one water: <b>2H₂O</b>."),
     ok("<b>(iii) 1 / 1.</b> E = 1,3-dichloropropane ✓ (PCl₅ swaps each OH for Cl, giving POCl₃ and misty HCl fumes)."),
     tp("You copied the 4[H] from the one-COOH equation in MCQ 1. Count the COOH groups first.")],
    fix("CORRECT EQUATION", "HOOCCH<sub>2</sub>COOH + <b>8</b>[H] → HOCH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>OH + <b>2</b>H<sub>2</sub>O &nbsp; (C₃H₄O₄ + 8[H] → C₃H₈O₂ + 2H₂O)"))))
blocks.append(KA(block("Question 6", "Ethanol → ethanoic acid (Reaction 1)", "3 / 3", qimg(qs["q11"], "78%"), stu(a_11, "75%", "your answers — marked"),
    [ok("<b>(a)(i) 2 / 2.</b> reagent K₂Cr₂O₇ / H⁺ ✓; conditions heat under reflux ✓ (reflux so the aldehyde is fully oxidised to the acid)."),
     ok("<b>(ii) 1 / 1.</b> C₂H₅OH + 2[O] → CH₃COOH + H₂O ✓ balanced.")])))

rows = [("MCQ 1–10", "Alcohols, acids and esters: all ten correct", "10 / 10"),
        ("Q1", "Why alcohols are less acidic than water", "1 / 2"),
        ("Q2", "Synthesis of propene", "5 / 5"),
        ("Q3", "Ester E: formula, name, esterification", "5 / 5"),
        ("Q4", "Two alcohols from propene + steam", "2 / 2"),
        ("Q5 (a)–(c)", "Y from X: empirical formula, reduction, hybridisation", "5 / 5"),
        ("Q5 (d)", "Steps 1 and 2 to make B", "3 / 3"),
        ("Q5 (e)", "B reduced, then PCl₅", "3 / 4"),
        ("Q6", "Ethanol → ethanoic acid", "3 / 3")]
page1 = cover("Alcohols, Acids and Esters Worksheet", rows, [
    "<b>Strong:</b> all 10 MCQs correct, with sensible working (isomer drawings, combustion checks, which groups react with Na, Na₂CO₃ and NaOH). Reagents and conditions (reflux, K₂Cr₂O₇/H⁺, LiAlH₄, PCl₅) are all accurate.",
    "<b>To work on:</b> (1) <b>explain</b> questions need the effect as well as the cause: alkyl groups donate electrons, <u>so</u> the alkoxide is less stable, <u>so</u> the alcohol is the weaker acid (Q1); (2) <b>balance</b> equations: count how many COOH groups are reduced (8[H] and 2H₂O, Q5(e)(ii)); (3) write <b>sp³</b> not sp⁴; name the solvent as <b>ethanol</b>.",
    "<span style='font-size:9.5pt;color:#555'><b>For Akil to review — own answers:</b> no mark scheme was supplied or searched for this worksheet, so every answer was worked out from my own knowledge. Judgement calls: Q2(iii) “alcoholic NaOH” accepted; Q5(c) accepted despite the “sp4” label; Q5(e)(ii) given 1 / 2 (correct organic product, wrong [H] and water).</span>",
])
job.finish(page1, blocks, "Alcohols, Acids and Esters Worksheet",
           "Chemistry/Organic Chemistry/Alcohols, Acids and Esters Worksheet - Marked.pdf",
           extra_css=".sumtxt{font-size:9.5pt;margin-top:2mm}.sumtxt p{margin:2mm 0}.toc td{padding-top:.8mm;padding-bottom:.8mm}"
                     ".cover h1{margin-top:0}.cover .big{margin:2mm 0}.sec{margin:4mm 0 2mm}")
