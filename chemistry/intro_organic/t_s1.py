from common import *
from skgen import *

TITLE = "Isomerism and Chain Isomerism"
SUB = "Structural isomers, chain (skeletal) isomerism"

P = "dx/INTRODUCTION_TO_ORGANIC_Worksheet_1/media/"
ITEMS = []

# ---------------- drawings
butane = chain("s1butane", 4).check("C4H10")
mepropane = chain("s1mepropane", 3, br={1: ["Me"]}).check("C4H10")
but1ene = chain("s1but1ene", 4, dbl={(0, 1)}).check("C4H8")
mepropene = chain("s1mepropene", 3, dbl={(0, 1)}, br={1: ["Me"]}).check("C4H8")
butan2ol = chain("s1butan2ol", 4, br={1: ["OH"]}).check("C4H10O")
meprop2ol = chain("s1meprop2ol", 3, br={1: ["OH", "Me"]}).check("C4H10O")
butan1ol = chain("s1butan1ol", 5, labels={4: "OH"}).check("C4H10O")
dmp1ol = chain("s1dmp1ol", 4, labels={0: "OH"}, br={2: ["Me", "Me"]}).check("C5H12O")
pentan1ol = chain("s1pentan1ol", 6, labels={5: "OH"}).check("C5H12O")
propan2ol = chain("s1propan2ol", 3, br={1: ["OH"]}).check("C3H8O")
pentane = chain("s1pentane", 5).check("C5H12")
mebutane = chain("s1mebutane", 4, br={1: ["Me"]}).check("C5H12")
dmpropane = chain("s1dmpropane", 3, br={1: ["Me", "Me"]}).check("C5H12")
hexane = chain("s1hexane", 6).check("C6H14")
mepent2 = chain("s1mepent2", 5, br={1: ["Me"]}).check("C6H14")
mepent3 = chain("s1mepent3", 5, br={2: ["Me"]}).check("C6H14")
dm22 = chain("s1dm22", 4, br={1: ["Me", "Me"]}).check("C6H14")
dm23 = chain("s1dm23", 4, br={1: ["Me"], 2: ["Me"]}).check("C6H14")
dm22pent = chain("s1dm22pent", 5, br={1: ["Me", "Me"]}).check("C7H16")
pent1ene = chain("s1pent1ene", 5, dbl={(0, 1)}).check("C5H10")
me3but1ene = chain("s1me3but1ene", 4, dbl={(0, 1)}, br={2: ["Me"]}).check("C5H10")
me2but1ene = chain("s1me2but1ene", 4, dbl={(0, 1)}, br={1: ["Me"]}).check("C5H10")
me3butan1ol = chain("s1me3butan1ol", 5, labels={0: "OH"}, br={3: ["Me"]}).check("C5H12O")
me2butan1ol = chain("s1me2butan1ol", 5, labels={0: "OH"}, br={2: ["Me"]}).check("C5H12O")
# same molecule drawn two ways (2-methylpentane) for the 'identify' question
A2 = path("s1A", [-30, 30, -30, 30], extra=[(1, -90, "")]).check("C6H14")
B2 = path("s1B", [30, -30, 30, -30], extra=[(3, 90, "")]).check("C6H14")
C3 = path("s1C", [-30, 30, -30, 30], extra=[(2, 90, "")]).check("C6H14")
D6 = path("s1D", [-30, 30, -30, 30, -30]).check("C6H14")

# ======================= MCQ
ITEMS.append(item("mcq", "1", im(P + "image2.png", crop=(0.0, 0.46)), ans(
    "<b>B</b> — isomers must have the <u>same molecular formula</u>."
    + tab(["option", "first alcohol", "second alcohol", "isomers?"], [
        ("A", "butan-1-ol, C₄H₁₀O", "2,2-dimethylpropan-1-ol, C₅H₁₂O", "✗"),
        ("<b>B</b>", "butan-2-ol, C₄H₁₀O", "2-methylpropan-2-ol, C₄H₁₀O", "<b>✓</b>"),
        ("C", "pentan-1-ol, C₅H₁₂O", "2-methylpropan-2-ol, C₄H₁₀O", "✗"),
        ("D", "propan-2-ol, C₃H₈O", "2-methylpropan-2-ol, C₄H₁₀O", "✗")])
    + row(butan2ol.html("butan-2-ol"), meprop2ol.html("2-methylpropan-2-ol"))
    + '<div class="hwl">Other options for comparison:</div>'
    + row(butan1ol.html("butan-1-ol"), dmp1ol.html("2,2-dimethylpropan-1-ol"), pentan1ol.html("pentan-1-ol"), propan2ol.html("propan-2-ol"))),
    "Past paper (given in worksheet)"))

ITEMS.append(item("mcq", "2", Q("Which statement correctly describes <b>structural isomers</b>?", [
    "they have the same molecular formula and the same structural formula",
    "they have the same molecular formula but different structural formulae",
    "they have different molecular formulae but the same structural formula",
    "they have the same structural formula but a different arrangement of atoms in space"]),
    ans("<b>B</b> — structural isomers have the same molecular formula but a different arrangement (order of bonding) of atoms, so different structural formulae. "
        "<i>D describes stereoisomers.</i>"), "Own question"))

ITEMS.append(item("mcq", "3", Q("Which compound is a <b>chain isomer</b> of butane, CH₃CH₂CH₂CH₃?", [
    "methylpropane, (CH₃)₂CHCH₃", "propane, CH₃CH₂CH₃", "but-1-ene, CH₂=CHCH₂CH₃", "butan-1-ol, CH₃CH₂CH₂CH₂OH"]),
    ans("<b>A</b> — methylpropane is C₄H₁₀ like butane, but its carbon skeleton is branched." + row(butane.html("butane"), mepropane.html("methylpropane"))
        + "<i>B is C₃H₈, C is C₄H₈ and D is C₄H₁₀O: none of them has the formula C₄H₁₀.</i>"), "Own question"))

ITEMS.append(item("mcq", "4", Q("How many <b>structural isomers</b> have the molecular formula C₅H₁₂?", ["2", "3", "4", "5"]),
    ans("<b>B</b> — three (all chain isomers):" + row(pentane.html("pentane"), mebutane.html("2-methylbutane"), dmpropane.html("2,2-dimethylpropane"))), "Own question"))

ITEMS.append(item("mcq", "5", Q("Which pair of compounds are <b>chain isomers</b> of each other?", [
    "propan-1-ol and propan-2-ol", "ethanol and methoxymethane", "pentane and 2-methylbutane", "but-1-ene and but-2-ene"]),
    ans("<b>C</b> — both are C₅H₁₂; the skeleton is straight in pentane but branched in 2-methylbutane."
        "<br><i>A and D are positional isomers (the same group in a different place on the same chain); B is a pair of functional group isomers (alcohol and ether).</i>"), "Own question"))

ITEMS.append(item("mcq", "6", Q("Three of the four compounds below are isomers of each other. Which one is <b>not</b> an isomer of the others?",
    fig=row(hexane.html("A"), mepent2.html("B"), mepent3.html("C"), dm22pent.html("D"))),
    ans("<b>D</b> — D has 7 carbon atoms: C₇H₁₆. A, B and C all have 6 carbon atoms: C₆H₁₄ (chain isomers of each other)."
        + row(hexane.html("A: hexane"), mepent2.html("B: 2-methylpentane"), mepent3.html("C: 3-methylpentane"), dm22pent.html("D: 2,2-dimethylpentane"))), "Own question"))

# ======================= structured
ITEMS.append(item("struct", "", im(P + "image1.png", crop=(0.0, 0.33)), ans(
    row(but1ene.html("but-1-ene"), mepropene.html("2-methylpropene"))
    + "But-1-ene, CH₂=CHCH₂CH₃, and 2-methylpropene, CH₂=C(CH₃)₂: same molecular formula (C₄H₈) but different carbon skeletons (straight vs branched chain). "
      "Neither has two different groups on each carbon of the C=C, so neither shows cis–trans (E/Z) isomerism. <i>(But-2-ene is excluded because it does show E/Z isomerism.)</i>"),
    "Past paper — part (b)"))

ITEMS.append(item("struct", "", im(P + "image1.png", crop=(0.46, 0.96)), ans(
    "<b>definition:</b> compounds with the <u>same molecular formula</u> but <u>different structural formulae</u> (a different arrangement of atoms / order of bonding).<br>"
    "<b>types of structural isomerism:</b> 1 chain (skeleton) isomerism &nbsp; 2 positional isomerism &nbsp; 3 functional group isomerism"
    + row(chain("s1br1", 5, labels={4: "Br"}).check("C4H9Br").html("1-bromobutane"), chain("s1br2", 3, br={1: ["Br", "Me"]}).check("C4H9Br").html("2-bromo-2-methylpropane"))
    + "<i>1-bromobutane and 2-bromo-2-methylpropane (both C₄H₉Br) are <b>chain</b> isomers: the carbon skeleton is straight in one and branched in the other.</i>"),
    "Past paper — part (c)(i)"))

ITEMS.append(item("struct", "", im(P + "image4.png", crop=(0.05, 0.85)), ans(
    "<b>(a)(i)</b> Both have the <u>same molecular formula</u>, C₄H₁₀, but a <u>different structural formula</u> (the carbon atoms are joined in a different arrangement: "
    "a straight chain in butane, a branched chain in methylpropane)." + row(butane.html("butane"), mepropane.html("methylpropane"))
    + "<b>(a)(ii)</b> Chain (skeletal) isomerism."), "Past paper — Q14(a)"))

ITEMS.append(item("struct", "", "<p>Alkanes with the formula C₅H₁₂ show chain isomerism. Draw, in skeletal formula, <b>all the chain isomers</b> of C₅H₁₂ and name each one.</p>",
    ans("There are <b>3</b> isomers:" + row(pentane.html("pentane"), mebutane.html("2-methylbutane"), dmpropane.html("2,2-dimethylpropane"))
        + tab(["#", "name", "structural formula", "longest chain"], [
            (1, "pentane", "CH₃CH₂CH₂CH₂CH₃", "5 C"), (2, "2-methylbutane", "(CH₃)₂CHCH₂CH₃", "4 C"),
            (3, "2,2-dimethylpropane", "(CH₃)₄C", "3 C")])), "Own question"))

ITEMS.append(item("struct", "", "<p>Draw the chain isomers of hexane (draw all in skeletal formula, then name each as well).</p>",
    ans("<b>Hexane is C₆H₁₄. There are 5 isomers with this formula (hexane itself plus 4 branched chain isomers):</b>"
        + row(hexane.html("hexane"), mepent2.html("2-methylpentane"), mepent3.html("3-methylpentane")) + row(dm22.html("2,2-dimethylbutane"), dm23.html("2,3-dimethylbutane"))
        + tab(["#", "name", "structural formula"], [
            (1, "hexane", "CH₃CH₂CH₂CH₂CH₂CH₃"), (2, "2-methylpentane", "(CH₃)₂CHCH₂CH₂CH₃"),
            (3, "3-methylpentane", "CH₃CH₂CH(CH₃)CH₂CH₃"), (4, "2,2-dimethylbutane", "(CH₃)₃CCH₂CH₃"),
            (5, "2,3-dimethylbutane", "(CH₃)₂CHCH(CH₃)₂")])
        + "<i>Each has 6 carbons and 14 hydrogens; the longest carbon chains (6, 5, 5, 4, 4) differ, so they are chain isomers.</i>"), "Worksheet question"))

ITEMS.append(item("struct", "", Q("Four skeletal formulae are shown below.", fig=row(A2.html("A"), B2.html("B"), C3.html("C"), D6.html("D"))
    ) + "<ol type='a'><li>Two of these drawings show the <b>same</b> molecule. Which two?</li><li>Name that molecule.</li>"
        "<li>Name the other two compounds and state the type of isomerism shown between all three different compounds.</li></ol>",
    ans("<b>(a)</b> A and B are the same molecule (B is simply A turned round: both have a 5-carbon chain with a methyl group on the carbon next to the end).<br>"
        "<b>(b)</b> 2-methylpentane (CH₃)₂CHCH₂CH₂CH₃.<br>"
        "<b>(c)</b> C is 3-methylpentane, D is hexane. All three are C₆H₁₄ with different carbon skeletons: <b>chain isomerism</b>."
        + row(A2.html("A = B: 2-methylpentane"), C3.html("C: 3-methylpentane"), D6.html("D: hexane"))
        + "<i>Tip: count the longest chain by following the carbon-to-carbon bonds, not by how the drawing is turned.</i>"), "Own question"))

ITEMS.append(item("struct", "", "<p>Pent-1-ene, CH₂=CHCH₂CH₂CH₃, has the formula C₅H₁₀. Draw and name <b>two chain isomers</b> of pent-1-ene that also have the C=C double bond at the end of the chain (between carbon 1 and carbon 2).</p>",
    ans(row(me3but1ene.html("3-methylbut-1-ene"), me2but1ene.html("2-methylbut-1-ene"), pent1ene.html("(pent-1-ene, for comparison)"))
        + "3-methylbut-1-ene, CH₂=CHCH(CH₃)₂ &nbsp;and&nbsp; 2-methylbut-1-ene, CH₂=C(CH₃)CH₂CH₃. Both are C₅H₁₀ with a branched carbon skeleton, so they are chain isomers of pent-1-ene."), "Own question"))
