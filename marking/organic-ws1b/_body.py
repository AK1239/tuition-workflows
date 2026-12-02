
# ---- drawings for corrections
butan2ol = sk("n_butan2ol", 4, subs={1: [("u", "OH", 1)]}, caption="butan-2-ol")
meprop2ol = sk("n_meprop2ol", 3, subs={1: [("u", "OH", 1), ("d", "C", 1)]}, caption="2-methylpropan-2-ol")
but1ene = sk("n_but1ene", 4, {(0, 1)}, caption="but-1-ene")
mepropene = sk("n_mepropene", 3, {(0, 1)}, subs={1: [("d", "C", 1)]}, caption="2-methylpropene")
row = lambda *a: "<div class='molrow'>" + "".join(a) + "</div>"

# ---- annotated crops (coordinates in 850x1100 page space)
a_mcq = annotate("w-2.png", (70, 105, 680, 335), [("cross", 595, 262, 22), ("text", 560, 215, "B", 30)], "mcq")
a_q1b = annotate("w-1.png", (30, 175, 760, 480), [("cross", 700, 330, 26), ("text", 545, 290, "stereoisomers, not chain", 15)], "q1b")
a_q2 = annotate("w-1.png", (90, 525, 710, 815), [
    ("cross", 640, 575, 20), ("text", 520, 600, "= stereoisomer", 15),
    ("tick", 322, 722), ("tick", 342, 749), ("tick", 330, 787)], "q2")
a_q3 = annotate("w-2.png", (80, 395, 760, 565), [
    ("tick", 303, 452), ("tick", 360, 442), ("tick", 640, 444),
    ("tick", 392, 492), ("tick", 436, 496), ("tick", 566, 494),
    ("tick", 215, 545), ("tick", 425, 540), ("tick", 555, 545)], "q3")
a_q4 = annotate("w-2.png", (30, 575, 450, 1100), [
    ("tick", 405, 640), ("tick", 345, 708), ("tick", 345, 830), ("tick", 275, 942), ("tick", 330, 1068),
    ("text", 330, 590, "skeletal: no CH3/CH2 labels", 13)], "q4")
a_q7 = annotate("w-3.png", (100, 285, 740, 565), [
    ("tick", 305, 378), ("tick", 612, 385)], "q7")

M = lambda f: "file://" + f
PB = "<div style='break-before:page'></div>"
blocks = []
blocks.append("<h3 class='sec'>Section A — Multiple choice</h3>")
blocks.append(qblock("MCQ Q1", "Organic Worksheet 1", "0 / 1", im(os.path.abspath(pdfimg('oc1', 2, 1)), cls="qi q8"),
    M(a_mcq), [
        no("You chose <b>C</b>: pentan-1-ol is C₅H₁₂O but 2-methylpropan-2-ol is C₄H₁₀O. Different molecular formulae, so they are <u>not</u> isomers."),
        ok("The correct answer is <b>B</b>: butan-2-ol and 2-methylpropan-2-ol are both C₄H₁₀O (different structures, same formula)."),
        tp("Method: write the molecular formula of <u>both</u> alcohols in every option and only then pick. Isomers must have the <b>same</b> formula."),
    ],
    "<div class='lab'>CORRECTION — the two alcohols in option B</div>" + row(butan2ol, meprop2ol), imgw="50%"))

blocks.append(PB + "<h3 class='sec'>Section B — Structured questions</h3>")
blocks.append(qblock("Question 1", "Organic Worksheet 1 — part (b)", "0 / 1", im(os.path.abspath(pdfimg('oc1', 1, 1)), cls="qi"),
    M(a_q1b), [
        no("You drew <b>cis-but-2-ene</b> and <b>trans-but-2-ene</b>. These are <u>stereoisomers</u> of each other (E/Z), and the question says the pair must <b>not</b> exhibit stereoisomerism. They are also not chain isomers."),
        ok("Correct answer: <b>but-1-ene</b>, CH₂=CHCH₂CH₃, and <b>2-methylpropene</b>, CH₂=C(CH₃)₂. Both are C₄H₈ with different carbon chains (straight vs branched), and neither has two different groups on each C of the C=C."),
        tp("Chain isomers differ in the <u>carbon skeleton</u> (straight vs branched). Cis/trans isomers have the same skeleton and differ in space."),
    ],
    "<div class='lab'>CORRECTION</div>" + row(but1ene, mepropene), imgw="92%"))

blocks.append(PB); blocks.append(qblock("Question 2", "Organic Worksheet 1 — part (c)(i)", "3 / 4", im(os.path.abspath(pdfimg('oc1', 1, 2)), cls="qi"),
    M(a_q2), [
        no("<b>Definition:</b> “same molecular formula but different arrangement of atoms in space” describes <b>stereoisomers</b>. Structural isomers have the same molecular formula but <b>different structural formulae</b> (different bonding/connectivity) — 0 marks."),
        ok("<b>chain</b> isomerism."), ok("<b>position(al)</b> isomerism."), ok("<b>functional group</b> isomerism."),
        tp("Learn the pair: structural = different <u>structural formulae</u>; stereo = different arrangement <u>in space</u>. Write “functional group isomerism” in full."),
    ], None, imgw="88%"))

blocks.append(PB); blocks.append(qblock("Question 3", "Organic Worksheet 1", "9 / 9",
    "<p>Draw these structures (in skeletal formula) and for each write the <b>molecular formula</b> and the <b>structural formula</b>:</p>"
    "<ol type='a'><li>Pent-2-ene</li><li>2-methylpropan-2-ol</li><li>Pentan-2-one</li></ol>",
    M(a_q3), [
        ok("<b>(a) Pent-2-ene</b> — C₅H₁₀ ✓, skeletal ✓ (C=C between carbons 2 and 3), structural formula <b>CH₃CH=CHCH₂CH₃</b> ✓. Displayed formula also correct."),
        ok("<b>(b) 2-methylpropan-2-ol</b> — C₄H₁₀O ✓, skeletal ✓ (central C with OH and three CH₃), structural formula CH₃C(OH)(CH₃)CH₃ ✓ (= (CH₃)₃COH)."),
        ok("<b>(c) Pentan-2-one</b> — C₅H₁₀O ✓, skeletal with C=O on carbon 2 ✓, structural formula <b>CH₃COCH₂CH₂CH₃</b> ✓."),
        tp("Well done: you wrote the structural formulae in the line form, which is what the question asks. Keep the skeletal drawing clean (the (a) skeleton is small — make the C=C clearer)."),
    ], None, imgw="100%"))

blocks.append(PB); blocks.append(qblock("Question 4", "Organic Worksheet 1", "10 / 10",
    "<p>Draw the chain isomers of hexane (draw all in skeletal formula, then name each as well).</p>",
    M(a_q4), [
        ok("<b>hexane</b> — displayed + skeletal ✓ (2 marks)."),
        ok("<b>2-methylpentane</b> — CH₃ on carbon 2 ✓ (2 marks)."),
        ok("<b>3-methylpentane</b> — CH₃ on carbon 3 ✓ (2 marks)."),
        ok("<b>2,2-dimethylbutane</b> — two CH₃ on carbon 2 ✓ (2 marks)."),
        ok("<b>2,3-dimethylbutane</b> — CH₃ on carbons 2 and 3 ✓ (2 marks)."),
        tp("All 5 isomers found and named — complete. In a skeletal formula do <u>not</u> write CH₃/CH₂/H on the corners; the zigzag alone shows the carbons (you may label a substituent such as OH or Cl)."),
    ], None, imgw="62%"))

blocks.append(PB); blocks.append(qblock("Question 5 — part (a)", "Organic Worksheet 1", "2 / 2",
    im(os.path.abspath(pdfimg('oc2', 4, 1)), cls="qi q7"),
    M(a_q7), [
        ok("<b>W = hept-2-ene, C₇H₁₄.</b>"),
        ok("<b>Hept-1-ene</b> — 7 carbons with the C=C on the end bond ✓ (not E/Z)."),
        ok("<b>Hept-3-ene</b> — C=C between carbons 3 and 4 ✓ (this is the one that shows E/Z isomerism)."),
        tp("Draw the double bond as two clear, equal parallel lines; yours is easy to miss in the box. Your displayed hept-1-ene underneath is correct, but only the skeletal was required."),
    ], None, imgw="82%"))

rows = [("MCQ Q1", "Isomeric alcohols", "0 / 1"), ("Q1(b)", "Chain isomers of C₄H₈", "0 / 1"),
        ("Q2(c)(i)", "Structural isomerism — definition and types", "3 / 4"),
        ("Q3", "Pent-2-ene, 2-methylpropan-2-ol, pentan-2-one", "9 / 9"),
        ("Q4", "Isomers of hexane", "10 / 10"), ("Q5(a)", "Positional isomers of hept-2-ene", "2 / 2")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Organic Worksheet 1 — Introduction to Organic Chemistry</div>"
           "<div class='big'>24 / 27 &nbsp; <span>(89%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> drawing and naming structures — all 5 hexane isomers found, molecular and structural formulae correct, positional isomers of hept-2-ene.</p>"
           "<p><b>To work on:</b> (1) <b>structural isomers vs stereoisomers</b> — different structural formulae vs different arrangement in space; "
           "(2) <b>chain isomers vs cis/trans</b> — chain isomers differ in the carbon skeleton, so but-2-ene cis/trans cannot be the answer; "
           "(3) MCQ isomers: write the molecular formula of every option before choosing; (4) no CH₃/CH₂ labels in skeletal formulae.</p>"
           "<p style='font-size:9.5pt;color:#555'>Marks: MCQ and one-mark parts as printed; Q2 [4]; Q5(a) [2]. Q3 is out of 9 (skeletal, molecular and structural formula for each of 3 compounds); "
           "Q4 is out of 10 (skeletal + name for each of the 5 isomers). The Q3 and Q4 totals are my own scheme — adjust if you mark differently.</p></div></div>")
