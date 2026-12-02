from common import *
from skgen import *

TITLE = "Mixed Isomerism Practice"
SUB = "Chain, positional and functional group isomerism together"

ITEMS = []

# ---------------- drawings
butan1ol = chain("s6butan1ol", 5, labels={4: "OH"}).check("C4H10O")
butan2ol = chain("s6butan2ol", 4, br={1: ["OH"]}).check("C4H10O")
me2propan1ol = chain("s6me2propan1ol", 4, labels={0: "OH"}, br={2: ["Me"]}).check("C4H10O")
meprop2ol = chain("s6meprop2ol", 3, br={1: ["OH", "Me"]}).check("C4H10O")
ethoxyethane = chain("s6ethoxyethane", 5, labels={2: "O"}).check("C4H10O")
methoxypropane = chain("s6methoxypropane", 5, labels={1: "O"}).check("C4H10O")
pentane = chain("s6pentane", 5).check("C5H12")
mebutane = chain("s6mebutane", 4, br={1: ["Me"]}).check("C5H12")
pentan2ol = chain("s6pentan2ol", 5, br={1: ["OH"]}).check("C5H12O")
pentan3ol = chain("s6pentan3ol", 5, br={2: ["OH"]}).check("C5H12O")
butanal = chain("s6butanal", 5, labels={4: "O"}, dbl={(3, 4)}).check("C4H8O")
butanone = chain("s6butanone", 4, br={1: ["=O"]}).check("C4H8O")
ethanol = chain("s6ethanol", 3, labels={2: "OH"}).check("C2H6O")
methoxymethane = chain("s6methoxymethane", 3, labels={1: "O"}).check("C2H6O")
pentan2one = chain("s6pentan2one", 5, br={1: ["=O"]}).check("C5H10O")
pentan3one = chain("s6pentan3one", 5, br={2: ["=O"]}).check("C5H10O")
pentanal = chain("s6pentanal", 6, labels={5: "O"}, dbl={(4, 5)}).check("C5H10O")
me3butan2one = chain("s6me3butan2one", 4, br={1: ["=O"], 2: ["Me"]}).check("C5H10O")
hexane = chain("s6hexane", 6).check("C6H14")
dm22but = chain("s6dm22but", 4, br={1: ["Me", "Me"]}).check("C6H14")
propanal = chain("s6propanal", 4, labels={3: "O"}, dbl={(2, 3)}).check("C3H6O")
propanone = chain("s6propanone", 3, br={1: ["=O"]}).check("C3H6O")
pent1ene = chain("s6pent1ene", 5, dbl={(0, 1)}).check("C5H10")
pent2ene = chain("s6pent2ene", 5, dbl={(1, 2)}).check("C5H10")
me3but1ene = chain("s6me3but1ene", 4, dbl={(0, 1)}, br={2: ["Me"]}).check("C5H10")
metpropanoate = chain("s6metpropanoate", 5, labels={3: "O"}, br={2: ["=O"]}).check("C4H8O2")
butanoic = chain("s6butanoic", 5, labels={4: "OH"}, br={3: ["=O"]}).check("C4H8O2")
me2propanoic = chain("s6me2propanoic", 4, labels={3: "OH"}, br={2: ["=O"], 1: ["Me"]}).check("C4H8O2")
ethethanoate = chain("s6ethethanoate", 5, labels={2: "O"}, br={1: ["=O"]}).check("C4H8O2")
me2butan2ol = chain("s6me2butan2ol", 4, br={1: ["OH", "Me"]}).check("C5H12O")
# 2-methoxypropane: CH3-O-CH(CH3)2
iprO = free("s6iproxy", [(0, 0), (.866, .5), (1.732, 0), (2.598, .5), (1.732, -1)], [(0, 1), (1, 2), (2, 3), (2, 4)], {1: "O"}).check("C4H10O")
ethoxypropane = chain("s6ethoxypropane", 6, labels={2: "O"}).check("C5H12O")


def grp(letter, a, b):
    return f"<div style='display:inline-block;margin:1mm 5mm;vertical-align:top'><b style='font-size:13pt'>{letter}</b>" + a.html() + b.html() + "</div>"


# ======================= MCQ
ITEMS.append(item("mcq", "1", Q("Which pair of compounds are <b>positional isomers</b> of each other?", fig=
    grp("A", pentane, mebutane) + grp("B", pentan2ol, pentan3ol) + "<br>" + grp("C", butanal, butanone) + grp("D", ethanol, methoxymethane)),
    ans("<b>B</b> — pentan-2-ol and pentan-3-ol: same 5-carbon chain, same OH group, different position (carbon 2 or 3)."
        + row(pentan2ol.html("pentan-2-ol"), pentan3ol.html("pentan-3-ol"))
        + "<i>A = chain isomers, C and D = functional group isomers.</i>"), "Own question"))

ITEMS.append(item("struct", "", Q("For each pair of compounds, state the type of structural isomerism (chain, positional or functional group).",
    fig=grp("(a)", butan1ol, butan2ol) + grp("(b)", hexane, dm22but) + "<br>" + grp("(c)", propanal, propanone) + grp("(d)", pent1ene, pent2ene) + "<br>" + grp("(f)", pentane, mebutane)),
    ans(tab(["pair", "compounds", "formula", "type", "reason"], [
        ("(a)", "butan-1-ol / butan-2-ol", "C₄H₁₀O", "positional", "OH on carbon 1 or carbon 2 of the same chain"),
        ("(b)", "hexane / 2,2-dimethylbutane", "C₆H₁₄", "chain", "straight vs branched carbon skeleton"),
        ("(c)", "propanal / propanone", "C₃H₆O", "functional group", "aldehyde vs ketone"),
        ("(d)", "pent-1-ene / pent-2-ene", "C₅H₁₀", "positional", "C=C between C1–C2 or C2–C3"),
        ("(f)", "pentane / 2-methylbutane", "C₅H₁₂", "chain", "straight vs branched carbon skeleton")])), "Own question"))
