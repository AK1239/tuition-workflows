from common import *

TITLE = "Introduction to Organic Chemistry"
SUB = "Isomerism, nomenclature and formulae"

but1ene = sk("but1ene", 4, {(0, 1)}, caption="but-1-ene")
mepropene = sk("mepropene", 3, {(0, 1)}, subs={1: [("d", "C", 1)]}, caption="2-methylpropene")
brbutane = sk("brbutane", 5, labels={4: "Br"}, caption="1-bromobutane")
brmeprop = sk("brmeprop", 3, subs={1: [("u", "Br", 1), ("d", "C", 1)]}, caption="2-bromo-2-methylpropane")
butan2ol = sk("butan2ol", 4, subs={1: [("u", "OH", 1)]}, caption="butan-2-ol")
meprop2ol = sk("meprop2ol", 3, subs={1: [("u", "OH", 1), ("d", "C", 1)]}, caption="2-methylpropan-2-ol")
butan1ol = sk("butan1ol", 5, labels={4: "OH"}, caption="butan-1-ol")
dmp1ol = sk("dmp1ol", 4, labels={0: "OH"}, subs={2: [("u", "C", 1), ("d", "C", 1)]}, caption="2,2-dimethylpropan-1-ol")
pentan1ol = sk("pentan1ol", 6, labels={5: "OH"}, caption="pentan-1-ol")
propan2ol = sk("propan2ol", 3, subs={1: [("u", "OH", 1)]}, caption="propan-2-ol")
pent2ene = sk("pent2ene", 5, {(1, 2)}, caption="pent-2-ene")
pentan2one = sk("pentan2one", 5, subs={1: [("u", "O", 2)]}, caption="pentan-2-one")
hexane = sk("hexane", 6, caption="hexane")
mepent2 = sk("mepent2", 5, subs={1: [("u", "C", 1)]}, caption="2-methylpentane")
mepent3 = sk("mepent3", 5, subs={2: [("d", "C", 1)]}, caption="3-methylpentane")
dm22 = sk("dm22", 4, subs={1: [("u", "C", 1), ("d", "C", 1)]}, caption="2,2-dimethylbutane")
dm23 = sk("dm23", 4, subs={1: [("u", "C", 1)], 2: [("d", "C", 1)]}, caption="2,3-dimethylbutane")
bromo1 = sk("br1", 5, labels={4: "Br"}, caption="1-bromobutane")
bromo2 = sk("br2", 4, subs={1: [("u", "Br", 1)]}, caption="2-bromobutane")
hept1 = sk("hept1", 7, {(0, 1)}, caption="hept-1-ene")
hept3 = sk("hept3", 7, {(2, 3)}, caption="hept-3-ene")

ITEMS = []

# ---------------- MCQ
ITEMS.append(item("mcq", "Q1", im(pdfimg('oc1', 2, 1)), ans(
    "<b>B</b> — isomers must have the <u>same molecular formula</u>."
    + tab(["option", "first alcohol", "second alcohol", "isomers?"], [
        ("A", "butan-1-ol, C₄H₁₀O", "2,2-dimethylpropan-1-ol, C₅H₁₂O", "✗"),
        ("<b>B</b>", "butan-2-ol, C₄H₁₀O", "2-methylpropan-2-ol, C₄H₁₀O", "<b>✓</b>"),
        ("C", "pentan-1-ol, C₅H₁₂O", "2-methylpropan-2-ol, C₄H₁₀O", "✗"),
        ("D", "propan-2-ol, C₃H₈O", "2-methylpropan-2-ol, C₄H₁₀O", "✗")])
    + row(butan2ol, meprop2ol)
    + '<div class="hwl">Other options for comparison:</div>' + row(butan1ol, dmp1ol, pentan1ol, propan2ol)), "Organic Worksheet 1"))

# ---------------- structured
ITEMS.append(item("struct", "Q1", im(pdfimg('oc1', 1, 1)), ans(
    row(but1ene, mepropene)
    + "But-1-ene, CH₂=CHCH₂CH₃, and 2-methylpropene, CH₂=C(CH₃)₂: same molecular formula (C₄H₈) but different carbon skeletons (straight vs branched chain). "
      "Neither has two different groups on each carbon of the C=C, so neither shows cis–trans (E/Z) isomerism. <i>(But-2-ene is excluded because it does show E/Z isomerism.)</i>"),
    "Organic Worksheet 1 — part (b)"))

ITEMS.append(item("struct", "Q2", im(pdfimg('oc1', 1, 2)), ans(
    "<b>definition:</b> compounds with the <u>same molecular formula</u> but <u>different structural formulae</u> (a different arrangement of atoms / order of bonding).<br>"
    "<b>types of structural isomerism:</b> 1 chain (skeleton) isomerism &nbsp; 2 positional isomerism &nbsp; 3 functional group isomerism"
    + row(brbutane, brmeprop)
    + "<i>1-bromobutane and 2-bromo-2-methylpropane (both C₄H₉Br) are <b>chain</b> isomers: the carbon skeleton is straight in one and branched in the other.</i>"),
    "Organic Worksheet 1 — part (c)(i)"))

ITEMS.append(item("struct", "Q3",
    "<p>Draw these structures (in skeletal formula) and for each write the <b>molecular formula</b> and the <b>structural formula</b>:</p>"
    "<ol type='a'><li>Pent-2-ene</li><li>2-methylpropan-2-ol</li><li>Pentan-2-one</li></ol>",
    ans("<div class='sub3'><b>a) Pent-2-ene</b>" + row(pent2ene)
        + "Molecular formula: C₅H₁₀ &nbsp;|&nbsp; Structural formula: CH₃CH=CHCH₂CH₃<br><i>It shows cis–trans (E/Z) isomerism: each carbon of the C=C has two different groups.</i></div>"
        "<div class='sub3'><b>b) 2-methylpropan-2-ol</b>" + row(meprop2ol)
        + "Molecular formula: C₄H₁₀O &nbsp;|&nbsp; Structural formula: (CH₃)₃COH<br><i>A tertiary alcohol: the carbon bonded to OH is bonded to three other carbons.</i></div>"
        "<div class='sub3'><b>c) Pentan-2-one</b>" + row(pentan2one)
        + "Molecular formula: C₅H₁₀O &nbsp;|&nbsp; Structural formula: CH₃COCH₂CH₂CH₃<br><i>A ketone: the C=O is on carbon 2, inside the chain.</i></div>"),
    "Organic Worksheet 1"))

ITEMS.append(item("struct", "Q4",
    "<p>Draw the chain isomers of hexane (draw all in skeletal formula, then name each as well).</p>",
    ans("<b>Hexane is C₆H₁₄. There are 5 isomers with this formula (hexane itself plus 4 branched chain isomers):</b>"
        + row(hexane, mepent2, mepent3) + row(dm22, dm23)
        + tab(["#", "name", "structural formula"], [
            (1, "hexane", "CH₃CH₂CH₂CH₂CH₂CH₃"), (2, "2-methylpentane", "(CH₃)₂CHCH₂CH₂CH₃"),
            (3, "3-methylpentane", "CH₃CH₂CH(CH₃)CH₂CH₃"), (4, "2,2-dimethylbutane", "(CH₃)₃CCH₂CH₃"),
            (5, "2,3-dimethylbutane", "(CH₃)₂CHCH(CH₃)₂")])
        + "<i>Each has 6 carbons and 14 hydrogens; the longest carbon chains (6, 5, 5, 4, 4) differ, so they are chain isomers.</i>"),
    "Organic Worksheet 1"))

ITEMS.append(item("struct", "Q5", im(pdfimg('oc2', 1, 1)), ans(
    "<b>(a)(i)</b> The two structural isomers of C₄H₉Br:" + row(bromo1, bromo2)
    + "<b>structural isomer 1:</b> 1-bromobutane, CH₃CH₂CH₂CH₂Br &nbsp;&nbsp; <b>structural isomer 2:</b> 2-bromobutane, CH₃CH₂CHBrCH₃<br>"
      "<b>(a)(ii)</b> Positional isomerism (the Br atom is on a different carbon of the same carbon chain)."),
    "Organic Worksheet 2"))

ITEMS.append(item("struct", "Q6", im(pdfimg('oc2', 2, 1)), ans(
    "<b>(a)(i)</b> Structural isomers are compounds with the <u>same molecular formula</u> but <u>different structural formulae</u> "
    "(atoms bonded together in a different order / different arrangement of atoms).<br>"
    "<b>(a)(ii)</b> Stereoisomers are compounds with the <u>same structural formula</u> but a <u>different arrangement of atoms in space</u>.<br>"
    "<b>(b)(i)</b> Two reasons why pent-1-ene shows no stereoisomerism:<br>"
    "&nbsp;&nbsp;<b>reason 1:</b> one carbon of the C=C (C1, =CH₂) has two identical atoms (two H atoms) attached, so there is no E/Z (cis–trans) isomerism.<br>"
    "&nbsp;&nbsp;<b>reason 2:</b> it has no chiral carbon (no carbon bonded to four different groups), so it has no optical isomers (its mirror image is superimposable)."),
    "Organic Worksheet 2"))

ITEMS.append(item("struct", "Q7", im(pdfimg('oc2', 4, 1)), ans(
    "<b>W is hept-2-ene, C₇H₁₄</b> (7-carbon chain, C=C between carbons 2 and 3).<br>"
    "<b>(a)</b> Positional isomers: same carbon chain, same functional group (C=C) in a different position:" + row(hept1, hept3)
    + "<i>hept-1-ene</i> has no stereoisomers; <i>hept-3-ene</i> shows E/Z isomerism.<br>"
      "<b>(b)(i)</b> The origin of the stereoisomerism in W is the <u>restricted rotation about the C=C bond</u> (the π bond prevents rotation).<br>"
      "<b>(b)(ii)</b> W has <u>two different groups bonded to each carbon</u> of the C=C (H and CH₃ on one; H and C₄H₉ chain on the other), "
      "but hept-1-ene has an =CH₂ end with two identical H atoms.<br>"
      "<b>(c)</b> The stereoisomer of W (W as drawn is the trans/E form, so this is the cis/Z form):" + cis_hept2ene("z2")),
    "Organic Worksheet 2 — “Re-attempt this”"))
