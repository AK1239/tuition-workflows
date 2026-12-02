from common import *
from skgen import *

TITLE = "Positional Isomerism"
SUB = "Same carbon skeleton, same functional group, in a different position"

P = "dx/INTRODUCTION_TO_ORGANIC_Worksheet_1/media/"
ITEMS = []

# ---------------- drawings
butan1ol = chain("s2butan1ol", 5, labels={4: "OH"}).check("C4H10O")
butan2ol = chain("s2butan2ol", 4, br={1: ["OH"]}).check("C4H10O")
me2propan1ol = chain("s2me2propan1ol", 4, labels={0: "OH"}, br={2: ["Me"]}).check("C4H10O") if False else chain("s2me2propan1ol", 4, labels={0: "OH"}, br={2: ["Me"]}).check("C4H10O")
methoxypropane = chain("s2methoxypropane", 5, labels={1: "O"}).check("C4H10O")
but1ene = chain("s2but1ene", 4, dbl={(0, 1)}).check("C4H8")
but2ene = chain("s2but2ene", 4, dbl={(1, 2)}).check("C4H8")
butane = chain("s2butane", 4).check("C4H10")
mepropane = chain("s2mepropane", 3, br={1: ["Me"]}).check("C4H10")
propan1ol = chain("s2propan1ol", 4, labels={3: "OH"}).check("C3H8O")
propan2ol = chain("s2propan2ol", 3, br={1: ["OH"]}).check("C3H8O")
br1 = chain("s2br1", 4, labels={3: "Br"}).check("C3H7Br")
br2 = chain("s2br2", 3, br={1: ["Br"]}).check("C3H7Br")
cl11 = chain("s2cl11", 3, br={0: ["Cl", "Cl"]}).check("C3H6Cl2")
cl12 = chain("s2cl12", 4, labels={0: "Cl"}, br={2: ["Cl"]}).check("C3H6Cl2")
cl13 = chain("s2cl13", 5, labels={0: "Cl", 4: "Cl"}).check("C3H6Cl2")
cl22 = chain("s2cl22", 3, br={1: ["Cl", "Cl"]}).check("C3H6Cl2")
pentan2one = chain("s2pentan2one", 5, br={1: ["=O"]}).check("C5H10O")
pentan3one = chain("s2pentan3one", 5, br={2: ["=O"]}).check("C5H10O")
pentanal = chain("s2pentanal", 6, labels={5: "O"}, dbl={(4, 5)}).check("C5H10O")
me3butan2one = chain("s2me3butan2one", 4, br={1: ["=O"], 2: ["Me"]}).check("C5H10O")
pentan2ol_ = chain("s2pentan2ol_", 5, br={1: ["OH"]}).check("C5H12O")
hex1 = chain("s2hex1", 6, dbl={(0, 1)}).check("C6H12")
hex2 = chain("s2hex2", 6, dbl={(1, 2)}).check("C6H12")
hex3 = chain("s2hex3", 6, dbl={(2, 3)}).check("C6H12")
hept1 = chain("s2hept1", 7, dbl={(0, 1)}).check("C7H14")
hept2 = chain("s2hept2", 7, dbl={(1, 2)}).check("C7H14")
hept3 = chain("s2hept3", 7, dbl={(2, 3)}).check("C7H14")
pentan1ol = chain("s2pentan1ol", 6, labels={5: "OH"}).check("C5H12O")
pentan2ol = chain("s2pentan2ol", 5, br={1: ["OH"]}).check("C5H12O")
pentan3ol = chain("s2pentan3ol", 5, br={2: ["OH"]}).check("C5H12O")
hexan2one = chain("s2hexan2one", 6, br={1: ["=O"]}).check("C6H12O")
hexan3one = chain("s2hexan3one", 6, br={2: ["=O"]}).check("C6H12O")
hexanal = chain("s2hexanal", 7, labels={6: "O"}, dbl={(5, 6)}).check("C6H12O")
me2butan1ol = chain("s2me2butan1ol", 5, labels={0: "OH"}, br={2: ["Me"]}).check("C5H12O")
me2butan2ol = chain("s2me2butan2ol", 4, br={1: ["OH", "Me"]}).check("C5H12O")
me3butan2ol = chain("s2me3butan2ol", 4, br={1: ["OH"], 2: ["Me"]}).check("C5H12O")
me3butan1ol = chain("s2me3butan1ol", 5, labels={0: "OH"}, br={3: ["Me"]}).check("C5H12O")

# ======================= MCQ
ITEMS.append(item("mcq", "1", Q("Which compound is a <b>positional isomer</b> of butan-1-ol, CH₃CH₂CH₂CH₂OH?", [
    "butan-2-ol", "2-methylpropan-1-ol", "methoxypropane, CH₃OCH₂CH₂CH₃", "butanal"]),
    ans("<b>A</b> — butan-2-ol has the same carbon chain and the same functional group (OH), but the OH is on carbon 2 instead of carbon 1."
        + row(butan1ol.html("butan-1-ol"), butan2ol.html("butan-2-ol"))
        + "<i>B is a chain isomer (branched skeleton), C is a functional group isomer (an ether) and D is C₄H₈O, so it is not an isomer at all.</i>"), "Own question"))

ITEMS.append(item("mcq", "2", Q("Which pair of compounds are <b>positional isomers</b> of each other?", [
    "but-1-ene and but-2-ene", "butane and methylpropane", "propanal and propanone", "ethanol and methoxymethane"]),
    ans("<b>A</b> — both are C₄H₈ with the same chain; the C=C is between C1–C2 in one and C2–C3 in the other."
        + row(but1ene.html("but-1-ene"), but2ene.html("but-2-ene"))
        + "<i>B is chain isomerism, C and D are functional group isomerism.</i>"), "Own question"))

ITEMS.append(item("mcq", "3", Q("Which compound is a <b>positional isomer</b> of pentan-2-one, CH₃COCH₂CH₂CH₃?", [
    "pentan-3-one", "pentanal", "3-methylbutan-2-one", "pentan-2-ol"]),
    ans("<b>A</b> — pentan-3-one, CH₃CH₂COCH₂CH₃: same carbon chain, same C=O group, but on carbon 3." + row(pentan2one.html("pentan-2-one"), pentan3one.html("pentan-3-one"))
        + "<i>B is a functional group isomer (an aldehyde), C is a chain isomer (branched), and D (C₅H₁₂O) is not an isomer.</i>"), "Own question"))

ITEMS.append(item("mcq", "4", Q("How many <b>unbranched</b> alkenes have the molecular formula C₆H₁₂?", ["2", "3", "4", "5"]),
    ans("<b>B</b> — the C=C can be between C1–C2, C2–C3 or C3–C4 (C4–C5 is the same as C2–C3 numbered from the other end)."
        + row(hex1.html("hex-1-ene"), hex2.html("hex-2-ene"), hex3.html("hex-3-ene"))), "Own question"))

# ======================= structured
ITEMS.append(item("struct", "", im(P + "image3.png"), ans(
    "<b>W is hept-2-ene, C₇H₁₄</b> (7-carbon chain, C=C between carbons 2 and 3). Positional isomers: same carbon chain, same functional group (C=C) in a different position:"
    + row(hept1.html("hept-1-ene"), hept3.html("hept-3-ene"))
    + "<i>hept-1-ene</i> has no stereoisomers (two H atoms on one C of the C=C); <i>hept-3-ene</i> shows E/Z isomerism, so it is the one with stereoisomers."), "Past paper — Q5(a)"))

ITEMS.append(item("struct", "", "<p>Propanol has the molecular formula C₃H₈O.</p><ol type='a'><li>Draw the two <b>alcohols</b> with this formula in skeletal formula.</li>"
    "<li>Name them and state the type of isomerism shown.</li></ol>",
    ans("<b>(a), (b)</b>" + row(propan1ol.html("propan-1-ol"), propan2ol.html("propan-2-ol"))
        + "CH₃CH₂CH₂OH and CH₃CH(OH)CH₃. <b>Positional isomerism</b>: the same 3-carbon chain and the same functional group (OH), but on a different carbon."), "Own question"))

ITEMS.append(item("struct", "", "<p>Hex-1-ene is CH₂=CHCH₂CH₂CH₂CH₃.</p><ol type='a'><li>Draw and name the other <b>two unbranched</b> positional isomers of hex-1-ene.</li>"
    "<li>Explain why the C=C double bond cannot be placed between carbons 4 and 5 as a separate answer.</li></ol>",
    ans("<b>(a)</b>" + row(hex2.html("hex-2-ene"), hex3.html("hex-3-ene"), hex1.html("(hex-1-ene)"))
        + "CH₃CH=CHCH₂CH₂CH₃ and CH₃CH₂CH=CHCH₂CH₃.<br><b>(b)</b> A double bond between carbons 4 and 5 is the same molecule as one between carbons 2 and 3 "
          "(hex-2-ene) once the chain is numbered from the other end. The lowest possible number is always used."), "Own question"))

ITEMS.append(item("struct", "", "<p>Hexan-2-one is CH₃COCH₂CH₂CH₂CH₃.</p><ol type='a'><li>Draw and name the <b>one</b> unbranched positional isomer of hexan-2-one that is also a ketone.</li>"
    "<li>Explain why “hexan-1-one” is <b>not</b> a ketone. Draw the compound that you would get if you tried to put C=O on carbon 1, and name it.</li></ol>",
    ans("<b>(a)</b>" + row(hexan2one.html("hexan-2-one"), hexan3one.html("hexan-3-one")) + "Hexan-3-one, CH₃CH₂COCH₂CH₂CH₃.<br>"
        "<b>(b)</b> A ketone has the C=O group <u>inside</u> the chain, bonded to two carbon atoms. A C=O on carbon 1 is at the end of the chain (bonded to one carbon and one H), which is an <b>aldehyde</b>, "
        "so the compound is hexanal, CH₃CH₂CH₂CH₂CH₂CHO — this is a functional group isomer, not a positional isomer." + row(hexanal.html("hexanal"))), "Own question"))

ITEMS.append(item("struct", "", "<p>Four alcohols with the formula C₅H₁₂O can be made from the carbon skeleton of <b>2-methylbutane</b>, (CH₃)₂CHCH₂CH₃, by replacing one H atom with OH. "
    "Draw all four in skeletal formula, name each one, and say what type of isomerism they show with each other.</p>",
    ans(row(me2butan1ol.html("2-methylbutan-1-ol"), me2butan2ol.html("2-methylbutan-2-ol")) + row(me3butan2ol.html("3-methylbutan-2-ol"), me3butan1ol.html("3-methylbutan-1-ol"))
        + "CH₃CH₂CH(CH₃)CH₂OH &nbsp; CH₃CH₂C(CH₃)(OH)CH₃ &nbsp; CH₃CH(OH)CH(CH₃)₂ &nbsp; (CH₃)₂CHCH₂CH₂OH<br>"
          "<b>Positional isomerism</b> (same skeleton, same functional group, different position of OH). "
          "<i>Numbering: the chain is numbered so that the OH gets the lowest possible number; the methyl is then given its position.</i>"), "Own question"))
