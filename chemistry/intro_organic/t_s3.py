from common import *
from skgen import *

TITLE = "Functional Group Isomerism"
SUB = "Same molecular formula, different functional group"

ITEMS = []

# ---------------- drawings
ethanol = chain("s3ethanol", 3, labels={2: "OH"}).check("C2H6O")
methoxymethane = chain("s3methoxymethane", 3, labels={1: "O"}).check("C2H6O")
propanal = chain("s3propanal", 4, labels={3: "O"}, dbl={(2, 3)}).check("C3H6O")
propanone = chain("s3propanone", 3, br={1: ["=O"]}).check("C3H6O")
propanoic = chain("s3propanoic", 4, labels={3: "OH"}, br={2: ["=O"]}).check("C3H6O2")
meethanoate = chain("s3meethanoate", 4, labels={2: "O"}, br={1: ["=O"]}).check("C3H6O2")
ethmethanoate = chain("s3ethmethanoate", 4, labels={1: "O"}, br={0: ["=O"]}).check("C3H6O2")
butanal = chain("s3butanal", 5, labels={4: "O"}, dbl={(3, 4)}).check("C4H8O")
butanone = chain("s3butanone", 4, br={1: ["=O"]}).check("C4H8O")
me2propanal = chain("s3me2propanal", 4, labels={3: "O"}, dbl={(2, 3)}, br={1: ["Me"]}).check("C4H8O")
butan1ol = chain("s3butan1ol", 5, labels={4: "OH"}).check("C4H10O")
butan2ol = chain("s3butan2ol", 4, br={1: ["OH"]}).check("C4H10O")
me2propan1ol = chain("s3me2propan1ol", 4, labels={0: "OH"}, br={2: ["Me"]}).check("C4H10O")
ethoxyethane = chain("s3ethoxyethane", 5, labels={2: "O"}).check("C4H10O")
methoxypropane = chain("s3methoxypropane", 5, labels={1: "O"}).check("C4H10O")
pentan2one = chain("s3pentan2one", 5, br={1: ["=O"]}).check("C5H10O")
pentanal = chain("s3pentanal", 6, labels={5: "O"}, dbl={(4, 5)}).check("C5H10O")
me3butanal = chain("s3me3butanal", 5, labels={4: "O"}, dbl={(3, 4)}, br={1: ["Me"]}).check("C5H10O")
ethethanoate = chain("s3ethethanoate", 5, labels={2: "O"}, br={1: ["=O"]}).check("C4H8O2")
butanoic = chain("s3butanoic", 5, labels={4: "OH"}, br={3: ["=O"]}).check("C4H8O2")
meprop = chain("s3meprop", 5, labels={3: "O"}, br={2: ["=O"]}).check("C4H8O2")

# ======================= MCQ
ITEMS.append(item("mcq", "1", Q("Which compound is a <b>functional group isomer</b> of propanone, CH₃COCH₃?", [
    "propanal, CH₃CH₂CHO", "propan-2-ol, CH₃CH(OH)CH₃", "butanone, CH₃COCH₂CH₃", "propanoic acid, CH₃CH₂COOH"]),
    ans("<b>A</b> — propanal is C₃H₆O like propanone, but it is an aldehyde (C=O at the end of the chain) not a ketone." + row(propanone.html("propanone"), propanal.html("propanal"))
        + "<i>B is C₃H₈O, C is C₄H₈O and D is C₃H₆O₂.</i>"), "Own question"))

ITEMS.append(item("mcq", "2", Q("The skeletal formula of butan-1-ol is shown. Which of the structures A–D is a <b>functional group isomer</b> of butan-1-ol?",
    fig=row(butan1ol.html("butan-1-ol")) + "<div class='hwl'>Choose from:</div>"
    + row(butan2ol.html("A"), me2propan1ol.html("B"), ethoxyethane.html("C"), butanal.html("D"))),
    ans("<b>C</b> — C is ethoxyethane, CH₃CH₂OCH₂CH₃ (an ether), C₄H₁₀O: the same formula as butan-1-ol but a different functional group."
        + row(butan2ol.html("A: butan-2-ol (positional)"), me2propan1ol.html("B: 2-methylpropan-1-ol (chain)"), ethoxyethane.html("C: ethoxyethane ✓"), butanal.html("D: butanal, C₄H₈O"))), "Own question"))

# ======================= structured
ITEMS.append(item("struct", "", "<p>Pentan-2-one is C₅H₁₀O. Draw and name <b>one</b> aldehyde that is a functional group isomer of pentan-2-one.</p>",
    ans(row(pentan2one.html("pentan-2-one"), pentanal.html("pentanal"), me3butanal.html("3-methylbutanal"))
        + "Pentanal, CH₃CH₂CH₂CH₂CHO (or 3-methylbutanal, (CH₃)₂CHCH₂CHO; 2-methylbutanal and 2,2-dimethylpropanal are also possible). "
          "All are C₅H₁₀O with the C=O group at the end of the chain (aldehyde) rather than inside it (ketone)."), "Own question"))
