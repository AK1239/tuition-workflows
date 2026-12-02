from common import *
from skgen import *

TITLE = "Interpreting Skeletal Formulae"
SUB = "Reading skeletal formulae and giving molecular and structural formulae"

P = "dx/INTRODUCTION_TO_ORGANIC_Worksheet_1/media/"
ITEMS = []

# ---------------- drawings
tm224 = chain("s5tm224", 5, br={1: ["Me", "Me"], 3: ["Me"]}).check("C8H18")
pentan2one = chain("s5pentan2one", 5, br={1: ["=O"]}).check("C5H10O")
ethethanoate = chain("s5ethethanoate", 5, labels={2: "O"}, br={1: ["=O"]}).check("C4H8O2")
mepent3 = chain("s5mepent3", 5, br={2: ["Me"]}).check("C6H14")
hept1 = chain("s5hept1", 7, dbl={(0, 1)}).check("C7H14")
me2butan2ol = chain("s5me2butan2ol", 4, br={1: ["OH", "Me"]}).check("C5H12O")
dm22but = chain("s5dm22but", 4, br={1: ["Me", "Me"]}).check("C6H14")
hex2 = chain("s5hex2", 6, dbl={(1, 2)}).check("C6H12")
me3butan1ol = chain("s5me3butan1ol", 5, labels={0: "OH"}, br={3: ["Me"]}).check("C5H12O")
me3butan2one = chain("s5me3butan2one", 4, br={1: ["=O"], 2: ["Me"]}).check("C5H10O")
me2propanoic = chain("s5me2propanoic", 4, labels={3: "OH"}, br={2: ["=O"], 1: ["Me"]}).check("C4H8O2")
metpropanoate = chain("s5metpropanoate", 5, labels={3: "O"}, br={2: ["=O"]}).check("C4H8O2")
me2but1ene = chain("s5me2but1ene", 4, dbl={(0, 1)}, br={1: ["Me"]}).check("C5H10")
pent2ene = chain("s5pent2ene", 5, dbl={(1, 2)}).check("C5H10")
meprop2ol = chain("s5meprop2ol", 3, br={1: ["OH", "Me"]}).check("C4H10O")
butan2ol = chain("s5butan2ol", 4, br={1: ["OH"]}).check("C4H10O")
dm2pent2ene = chain("s5dm2pent2ene", 5, dbl={(1, 2)}, br={1: ["Me"]}).check("C6H12")
pentan3one = chain("s5pentan3one", 5, br={2: ["=O"]}).check("C5H10O")
butanal = chain("s5butanal", 5, labels={4: "O"}, dbl={(3, 4)}).check("C4H8O")
etethanoate = ethethanoate

# ======================= MCQ
ITEMS.append(item("mcq", "1", Q("What is the molecular formula of the compound shown?", ["C₈H₁₆", "C₈H₁₈", "C₉H₂₀", "C₇H₁₆"], fig=row(tm224.html())),
    ans("<b>B</b> — count 8 carbon atoms (including the 3 methyl groups). It has only single bonds, so it is an alkane: CₙH₂ₙ₊₂ = C₈H₁₈." + row(annotate(tm224))
        + "<i>Each carbon makes 4 bonds; the hydrogens are not drawn but fill up the remaining bonds. Adding up the red groups: 5 × CH₃ + 1 × CH₂ + 1 × CH + 1 × C = 15 + 2 + 1 + 0 = 18 H.</i>"), "Own question"))

ITEMS.append(item("mcq", "2", Q("What is the molecular formula of the compound shown?", ["C₅H₈O", "C₅H₁₀O", "C₅H₁₂O", "C₅H₁₀O₂"], fig=row(pentan2one.html())),
    ans("<b>B</b> — 5 carbons and 1 oxygen. The carbonyl carbon (C=O) has no H; the other four carbons are CH₃, CH₂, CH₂, CH₃: 3 + 2 + 2 + 3 = 10 H." + row(annotate(pentan2one))), "Own question"))

ITEMS.append(item("struct", "", im(P + "image2.png", crop=(0.54, 0.82)), ans(
    "<div class='sub3'><b>a) Pent-2-ene</b>" + row(pent2ene.html())
    + "Molecular formula: C₅H₁₀ &nbsp;|&nbsp; Structural formula: CH₃CH=CHCH₂CH₃<br><i>It shows cis–trans (E/Z) isomerism: each carbon of the C=C has two different groups.</i></div>"
    "<div class='sub3'><b>b) 2-methylpropan-2-ol</b>" + row(meprop2ol.html())
    + "Molecular formula: C₄H₁₀O &nbsp;|&nbsp; Structural formula: (CH₃)₃COH<br><i>A tertiary alcohol: the carbon bonded to OH is bonded to three other carbons.</i></div>"
    "<div class='sub3'><b>c) Pentan-2-one</b>" + row(pentan2one.html())
    + "Molecular formula: C₅H₁₀O &nbsp;|&nbsp; Structural formula: CH₃COCH₂CH₂CH₃<br><i>A ketone: the C=O is on carbon 2, inside the chain.</i></div>"), "Worksheet question"))

ITEMS.append(item("struct", "", "<p>Draw each of these structural formulae as a skeletal formula.</p><ol type='a'><li>CH₃CH₂CH(OH)CH₃</li><li>(CH₃)₂C=CHCH₃</li><li>CH₃CH₂COCH₂CH₃</li>"
    "<li>CH₃CH₂CH₂CHO</li><li>CH₃COOCH₂CH₃</li></ol>",
    ans(row(butan2ol.html("(a) butan-2-ol"), chain("s5me2but2", 4, dbl={(1, 2)}, br={1: ["Me"]}).check("C5H10").html("(b) 2-methylbut-2-ene"), pentan3one.html("(c) pentan-3-one"))
        + row(butanal.html("(d) butanal"), ethethanoate.html("(e) ethyl ethanoate"))
        + "<i>Every bend or end of a line is a carbon atom; a carbonyl or OH group is written out; the hydrogens on carbon atoms are left out.</i>"), "Own question"))
