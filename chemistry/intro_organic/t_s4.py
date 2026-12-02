from common import *
from skgen import *

TITLE = "Naming Organic Compounds"
SUB = "Alkanes with branches, alkenes, alcohols, aldehydes, ketones, carboxylic acids and esters"

ITEMS = []

# ---------------- drawings
# alkanes
dm23pent = chain("s4dm23pent", 5, br={1: ["Me"], 2: ["Me"]}).check("C7H16")
et3pent = chain("s4et3pent", 5, br={2: ["Et"]}).check("C7H16")
tm224 = chain("s4tm224", 5, br={1: ["Me", "Me"], 3: ["Me"]}).check("C8H18")
et3me2pent = chain("s4et3me2pent", 5, br={1: ["Me"], 2: ["Et"]}).check("C8H18")
me3hex = chain("s4me3hex", 6, br={2: ["Me"]}).check("C7H16")
dm22but = chain("s4dm22but", 4, br={1: ["Me", "Me"]}).check("C6H14")
mebut = chain("s4mebut", 4, br={1: ["Me"]}).check("C5H12")
mepent3 = chain("s4mepent3", 5, br={2: ["Me"]}).check("C6H14")
butane = chain("s4butane", 4).check("C4H10")
# alkenes
hex2 = chain("s4hex2", 6, dbl={(1, 2)}).check("C6H12")
me2but2 = chain("s4me2but2", 4, dbl={(1, 2)}, br={1: ["Me"]}).check("C5H10")
me4pent2 = chain("s4me4pent2", 5, dbl={(1, 2)}, br={3: ["Me"]}).check("C6H12")
me2pent2 = chain("s4me2pent2", 5, dbl={(1, 2)}, br={1: ["Me"]}).check("C6H12")
me3but1 = chain("s4me3but1", 4, dbl={(0, 1)}, br={2: ["Me"]}).check("C5H10")
me2pent1 = chain("s4me2pent1", 5, dbl={(0, 1)}, br={1: ["Me"]}).check("C6H12")
pent1 = chain("s4pent1", 5, dbl={(0, 1)}).check("C5H10")
# functional groups
me4pentan2ol = chain("s4me4pentan2ol", 5, br={1: ["OH"], 3: ["Me"]}).check("C6H14O")
me2butan2ol = chain("s4me2butan2ol", 4, br={1: ["OH", "Me"]}).check("C5H12O")
me3butan1ol = chain("s4me3butan1ol", 5, labels={0: "OH"}, br={3: ["Me"]}).check("C5H12O")
pentan3one = chain("s4pentan3one", 5, br={2: ["=O"]}).check("C5H10O")
me2butanal = chain("s4me2butanal", 5, labels={4: "O"}, dbl={(3, 4)}, br={2: ["Me"]}).check("C5H10O")
me3butanoic = chain("s4me3butanoic", 5, labels={4: "OH"}, br={3: ["=O"], 1: ["Me"]}).check("C5H10O2")
ethpropanoate = chain("s4ethpropanoate", 6, labels={3: "O"}, br={2: ["=O"]}).check("C5H10O2")
me3butan2one = chain("s4me3butan2one", 4, br={1: ["=O"], 2: ["Me"]}).check("C5H10O")
pentan2ol = chain("s4pentan2ol", 5, br={1: ["OH"]}).check("C5H12O")
dmp1ol = chain("s4dmp1ol", 4, labels={0: "OH"}, br={2: ["Me", "Me"]}).check("C5H12O")
butanoic = chain("s4butanoic", 5, labels={4: "OH"}, br={3: ["=O"]}).check("C4H8O2")
propethanoate = chain("s4propethanoate", 6, labels={2: "O"}, br={1: ["=O"]}).check("C5H10O2")
me3butan2ol = chain("s4me3butan2ol", 4, br={1: ["OH"], 2: ["Me"]}).check("C5H12O")
pentan3ol = chain("s4pentan3ol", 5, br={2: ["OH"]}).check("C5H12O")
me2propanoic = chain("s4me2propanoic", 4, labels={3: "OH"}, br={2: ["=O"], 1: ["Me"]}).check("C4H8O2")
metpropanoate = chain("s4metpropanoate", 5, labels={3: "O"}, br={2: ["=O"]}).check("C4H8O2")
ethethanoate = chain("s4ethethanoate", 5, labels={2: "O"}, br={1: ["=O"]}).check("C4H8O2")
butanal = chain("s4butanal", 5, labels={4: "O"}, dbl={(3, 4)}).check("C4H8O")
hexan2one = chain("s4hexan2one", 6, br={1: ["=O"]}).check("C6H12O")


def mcq_opts(*mols):
    return row(*[m.html(l) for m, l in zip(mols, "ABCD")])


# ======================= MCQ
ITEMS.append(item("mcq", "1", Q("What is the name of the compound shown?", [
    "2,3-dimethylpentane", "3,4-dimethylpentane", "2,3-dimethylhexane", "2-ethyl-3-methylbutane"], fig=row(dm23pent.html())),
    ans("<b>A</b> — longest chain = 5 carbons (pentane); two methyl branches. Number from the end that gives the lowest numbers: 2 and 3 (not 3 and 4)." + row(dm23pent.html("2,3-dimethylpentane"))), "Own question"))

ITEMS.append(item("mcq", "2", Q("What is the name of the compound shown?", [
    "2-methylbut-3-ene", "3-methylbut-1-ene", "2-methylbut-1-ene", "3-methylbut-2-ene"], fig=row(me3but1.html())),
    ans("<b>B</b> — 4-carbon chain (butene). Number from the end nearer the C=C so it gets the lowest number (1), which puts the methyl on carbon 3." + row(me3but1.html("3-methylbut-1-ene"))
        + "<i>A and D break the rule that the double bond gets the lowest number.</i>"), "Own question"))

ITEMS.append(item("mcq", "3", Q("What is the name of CH₃CH(CH₃)CH₂CH(OH)CH₃ ?", [
    "2-methylpentan-4-ol", "4-methylpentan-2-ol", "1,3-dimethylbutan-1-ol", "2-methylpentan-2-ol"]),
    ans("<b>B</b> — 5-carbon chain with an OH group: pentanol. The OH must get the lowest number, so number from the end nearest the OH: OH on C2, methyl on C4." + row(me4pentan2ol.html("4-methylpentan-2-ol"))
        + "<i>The functional group (OH) takes priority over the branch when choosing the direction of numbering.</i>"), "Own question"))

ITEMS.append(item("mcq", "4", Q("What is the name of the compound shown?", [
    "pentan-2-one", "pentan-3-one", "pentan-4-one", "pentanal"], fig=row(pentan3one.html())),
    ans("<b>B</b> — a 5-carbon chain with C=O in the middle (carbon 3): a ketone, pentan-3-one." + row(pentan3one.html("pentan-3-one"))
        + "<i>“pentan-4-one” is never used: numbering from the other end would give pentan-2-one, so the lowest number is always chosen. D is an aldehyde (C=O at the end).</i>"), "Own question"))

ITEMS.append(item("mcq", "5", Q("What is the correct name of CH₃CH₂CH(CH₃)CH₂CH₃ ?", ["2-ethylbutane", "3-methylpentane", "2-methylpentane", "3-ethylbutane"]),
    ans("<b>B</b> — the longest chain is 5 carbons (pentane), not 4 (so “ethylbutane” is wrong), with one methyl group on carbon 3." + row(mepent3.html("3-methylpentane"))), "Own question"))

# ======================= structured
ITEMS.append(item("struct", "", Q("Name each of these hydrocarbons.", fig=row(
    et3pent.html("(a)"), tm224.html("(b)"), et3me2pent.html("(c)")) + row(hex2.html("(d)"), me2but2.html("(e)"), me4pent2.html("(f)"))),
    ans(row(et3pent.html("(a) 3-ethylpentane"), tm224.html("(b) 2,2,4-trimethylpentane"), et3me2pent.html("(c) 3-ethyl-2-methylpentane"))
        + row(hex2.html("(d) hex-2-ene"), me2but2.html("(e) 2-methylbut-2-ene"), me4pent2.html("(f) 4-methylpent-2-ene"))
        + tab(["", "longest chain", "branches", "name"], [
            ("(a)", "5 C (pentane)", "ethyl on C3", "3-ethylpentane"), ("(b)", "5 C (pentane)", "methyl on C2, C2, C4", "2,2,4-trimethylpentane"),
            ("(c)", "5 C (pentane)", "methyl on C2, ethyl on C3 (alphabetical: ethyl before methyl)", "3-ethyl-2-methylpentane"),
            ("(d)", "6 C, C=C between C2 and C3", "none", "hex-2-ene"), ("(e)", "4 C, C=C between C2 and C3", "methyl on C2", "2-methylbut-2-ene"),
            ("(f)", "5 C, C=C between C2 and C3 (numbered from the left)", "methyl on C4", "4-methylpent-2-ene")])), "Own question"))

ITEMS.append(item("struct", "", Q("Name each of these compounds.", fig=row(
    me4pentan2ol.html("(a)"), me2butan2ol.html("(b)"), me3butan1ol.html("(c)"), pentan3one.html("(d)")) + row(
    me2butanal.html("(e)"), me3butanoic.html("(f)"), ethpropanoate.html("(g)"), me3butan2one.html("(h)"))),
    ans(row(me4pentan2ol.html("(a) 4-methylpentan-2-ol"), me2butan2ol.html("(b) 2-methylbutan-2-ol"), me3butan1ol.html("(c) 3-methylbutan-1-ol"), pentan3one.html("(d) pentan-3-one"))
        + row(me2butanal.html("(e) 2-methylbutanal"), me3butanoic.html("(f) 3-methylbutanoic acid"), ethpropanoate.html("(g) ethyl propanoate"), me3butan2one.html("(h) 3-methylbutan-2-one"))
        + "<i>For (a)–(c) the OH gets the lowest number. For (e) and (f) the carbon of –CHO / –COOH is always carbon 1. For (g) name the alkyl group on the O first, then the acid part.</i>"), "Own question"))

ITEMS.append(item("struct", "", "<p>Name each of these compounds.</p><ol type='a'><li>(CH₃)₃CCH₂CH₃</li><li>CH₃CH₂CH₂CH(CH₃)CH₂CH₃</li><li>CH₃CH₂CH(CH₃)CH(CH₃)CH₃</li>"
    "<li>CH₃CH=CHCH₂CH₃</li><li>CH₂=C(CH₃)CH₂CH₃</li><li>CH₃CH₂CH(OH)CH₂CH₃</li><li>CH₃CH₂CH₂CHO</li><li>CH₃COCH₂CH₂CH₃</li>"
    "<li>(CH₃)₂CHCOOH</li><li>CH₃CH₂COOCH₃</li></ol>",
    ans(tab(["", "structure", "name"], [
        ("a", "(CH₃)₃CCH₂CH₃", "2,2-dimethylbutane"), ("b", "CH₃CH₂CH₂CH(CH₃)CH₂CH₃", "3-methylhexane"), ("c", "CH₃CH₂CH(CH₃)CH(CH₃)CH₃", "2,3-dimethylpentane"),
        ("d", "CH₃CH=CHCH₂CH₃", "pent-2-ene"), ("e", "CH₂=C(CH₃)CH₂CH₃", "2-methylbut-1-ene"), ("f", "CH₃CH₂CH(OH)CH₂CH₃", "pentan-3-ol"),
        ("g", "CH₃CH₂CH₂CHO", "butanal"), ("h", "CH₃COCH₂CH₂CH₃", "pentan-2-one"), ("i", "(CH₃)₂CHCOOH", "2-methylpropanoic acid"), ("j", "CH₃CH₂COOCH₃", "methyl propanoate")])
        + "<i>Remember to find the longest chain through the whole structure; the way the formula is written does not matter.</i>"), "Own question"))

ITEMS.append(item("struct", "", "<p>Draw the skeletal formula of each of these compounds.</p><ol type='a'><li>3-methylhexane</li><li>2,2-dimethylbutane</li><li>2-methylbut-2-ene</li>"
    "<li>2-methylpent-1-ene</li><li>pentan-2-ol</li><li>2,2-dimethylpropan-1-ol</li><li>butanoic acid</li></ol>",
    ans(row(me3hex.html("(a) 3-methylhexane"), dm22but.html("(b) 2,2-dimethylbutane"), me2but2.html("(c) 2-methylbut-2-ene"), me2pent1.html("(d) 2-methylpent-1-ene"))
        + row(pentan2ol.html("(e) pentan-2-ol"), dmp1ol.html("(f) 2,2-dimethylpropan-1-ol"), butanoic.html("(g) butanoic acid"))
        + "<i>(g) CH₃CH₂CH₂COOH</i>"), "Own question"))
