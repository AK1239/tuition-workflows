"""The text of the AS organic notes (9701, topics 13 to 22). Alcohols and carbonyl chapters reuse chemistry/alcohols_notes and carbonyl_notes."""
import importlib.util, os, re, sys
import draw
import figs1 as F
import figs2 as G
from draw import isk
from topicnotes import h, d, eq, ex, table, frac

HERE = os.path.dirname(os.path.abspath(__file__))


def c(s):
    """formula text: CH3CH2OH -> subscripts; ^{2+} -> superscript; _{x} -> subscript."""
    out = []
    for p in re.split(r"([\^_]\{[^}]*\})", s):
        out.append(f"<sup>{p[2:-1]}</sup>" if p.startswith("^{") else f"<sub>{p[2:-1]}</sub>" if p.startswith("_{")
                   else re.sub(r"(?<=[A-Za-z\)\]])(\d+)", r"<sub>\1</sub>", p))
    return "".join(out)


def q(*eqs):
    """a stack of equations in one box: (formula, note) pairs."""
    return '<div class="eq">' + "".join(f'<div class="f">{c(f)}</div>' + (f'<div class="where">{c(w)}</div>' if w else "") for f, w in eqs) + "</div>"


def tb(head, rows):
    return table([c(x) for x in head], [[x if x.startswith("<svg") else c(x) for x in r] for r in rows])


def ul(*items):
    return "<ul>" + "".join(f"<li>{c(i)}</li>" for i in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{c(i)}</li>" for i in items) + "</ol>"


def p(t):
    return f"<p>{c(t)}</p>"


def D(t, m):
    return d(t, c(m))


def E(title, question, steps):
    return ex(c(title), c(question), [c(s) for s in steps])


def kp(*x):
    return '<div class="kp">' + ''.join(x) + '</div>'


def small(fig, pct=85):
    return f'<div class="sm" style="--w:{pct}%">{fig}</div>'


def nitrile_svg():
    return ('<svg xmlns="http://www.w3.org/2000/svg" class="isk" viewBox="0 0 112 46" width="112" height="46" font-family="Gill Sans">'
            + draw.mol({0: (8, 34, ""), 1: (32, 20, ""), 2: (56, 34, ""), 3: (92, 13, "N")}, [(0, 1), (1, 2), (2, 3, 3)], 15, 1.7) + "</svg>")


# =========================================================================== 1
C1 = "".join([
    h("Hydrocarbons and functional groups"),
    D("Hydrocarbon", "a compound made up of carbon and hydrogen atoms <b>only</b>."),
    D("Functional group", "the atom or group of atoms that dictates the physical and chemical properties of a molecule. Alkanes have none, so they are unreactive."),
    D("Homologous series", "a family of compounds with the same functional group and the same general formula; each member differs from the next by CH2."),
    h("The functional groups you must know"),
    tb(["series", "functional group", "general formula", "example (skeletal)", "name"],
       [["alkene", "<b>C=C</b>", "C_{n}H_{2n}", isk(dict(n=3, dbl=[(0, 1)]), h=42), "propene"],
        ["halogenoalkane", "<b>–X</b> (halogen)", "C_{n}H_{2n+1}X", isk(dict(n=4, lab={3: "Cl"}), h=42), "1-chloropropane"],
        ["alcohol", "<b>–OH</b> hydroxyl", "C_{n}H_{2n+1}OH", isk(dict(n=4, lab={3: "OH"}), h=42), "propan-1-ol"],
        ["aldehyde", "<b>–CHO</b> carbonyl", "C_{n}H_{2n}O", isk(dict(n=4, lab={3: "O"}, dbl=[(2, 3)]), h=42), "propanal"],
        ["ketone", "<b>–CO–</b> carbonyl", "C_{n}H_{2n}O", isk(dict(n=3, br={1: ["=O"]}), y=34, h=56), "propanone"],
        ["carboxylic acid", "<b>–COOH</b> carboxyl", "C_{n}H_{2n}O2", isk(dict(n=4, lab={3: "OH"}, br={2: ["=O"]}), y=34, h=56, up=True), "propanoic acid"],
        ["ester", "<b>–COO–</b> ester", "C_{n}H_{2n}O2", isk(dict(n=5, lab={3: "O"}, br={2: ["=O"]}), y=34, h=56, up=True), "methyl propanoate"],
        ["amine (primary)", "<b>–NH2</b> amine", "C_{n}H_{2n+1}NH2", isk(dict(n=4, lab={3: "NH2"}), h=42), "propylamine"],
        ["nitrile", "<b>–C≡N</b> nitrile", "C_{n}H_{2n+1}CN", nitrile_svg(), "propanenitrile"]]),
    h("Ways of writing a formula"),
    F.formula_types(),
    tb(["formula", "what it shows"],
       [["<b>empirical</b>", "the simplest whole-number ratio of atoms. Hexane C6H14 → C3H7"],
        ["<b>molecular</b>", "the actual number of each type of atom in one molecule"],
        ["<b>structural</b>", "how the groups are joined, on one line, with no doubt about the structure: CH3CH2CH2OH, not C3H7OH"],
        ["<b>displayed</b>", "every atom and <b>every</b> bond. Do not leave O–H bundled together: draw O–H"],
        ["<b>skeletal</b>", "the carbon skeleton as a zigzag plus the functional groups"],
        ["<b>general</b>", "the formula of a whole series, using n"]]),
    E("read a skeletal formula", "Give the molecular formula of the alcohol whose skeleton is a 5-carbon zigzag with OH on carbon 2 and a CH3 branch on carbon 4.",
      ["Count corners and ends: 5 in the chain + 1 branch = <b>6 C</b>.", "Every C makes 4 bonds, so fill in H: 3, 1, 2, 1, 3 along the chain and 3 on the branch = 13, plus the H of OH = <b>14 H</b>.", "<b>C6H14O</b>, 4-methylpentan-2-ol."]),
    h("Naming a molecule"),
    F.naming(),
    ol("Find the <b>longest carbon chain</b> that contains the functional group. This gives the stem.",
       "Number it from the end that gives the <b>functional group</b> the lowest number. If there is none, give the <b>branches</b> the lowest numbers.",
       "Name each branch (methyl CH3–, ethyl C2H5–, propyl C3H7–) or halogen (chloro, bromo, iodo) with its number. Two the same: <b>di</b>; three: <b>tri</b>.",
       "Put prefixes in alphabetical order (ignore di and tri). Commas between numbers, hyphens between numbers and letters."),
    tb(["carbons", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], [["stem", "meth", "eth", "prop", "but", "pent", "hex", "hept", "oct", "non", "dec"]]),
    tb(["series", "ending", "example"],
       [["alkane / alkene", "–ane / –ene", "2,2-dimethylpentane; but-2-ene"], ["halogenoalkane", "prefix fluoro, chloro, bromo, iodo", "2-bromo-2-methylpropane"], ["alcohol", "–ol", "propan-2-ol, ethane-1,2-diol"],
        ["aldehyde / ketone", "–al / –one", "butanal; pentan-3-one"], ["carboxylic acid", "–oic acid (COOH is carbon 1)", "2-methylpropanoic acid"], ["ester", "alkyl …oate", "ethyl propanoate"], ["amine / nitrile", "–amine / –nitrile (CN is carbon 1)", "propylamine; butanenitrile"]]),
    E("name it correctly", "Why is “2-ethylbutane” wrong, and what is the correct name?",
      ["CH3CH(C2H5)CH2CH3: go through the ethyl branch and the longest chain is <b>five</b> carbons, not four.", "The leftover branch is CH3 on carbon 3: <b>3-methylpentane</b>."]),
])

# =========================================================================== 2
C2 = "".join([
    h("Breaking bonds: homolytic and heterolytic fission"),
    F.fission(),
    D("Free radical", "a species with an unpaired electron, shown by a dot (Cl•). Very reactive."),
    h("Who attacks whom"),
    tb(["species", "meaning", "attracted to", "examples"],
       [["<b>nucleophile</b>", "electron-pair <b>donor</b>", "δ+ or positive carbon", "OH^{–}, CN^{–}, NH3, H2O (all have a lone pair)"],
        ["<b>electrophile</b>", "electron-pair <b>acceptor</b>", "electron-rich places, such as C=C", "H^{δ+} of HBr, Br^{δ+} of Br2, carbocations"],
        ["<b>free radical</b>", "has an unpaired electron", "almost anything", "Cl•, Br•, •CH3"]]),
    h("Types of reaction"),
    tb(["reaction", "what happens", "example"],
       [["<b>addition</b>", "two molecules join to make <b>one</b>; a double bond opens", "C2H4 + Br2 → C2H4Br2"],
        ["<b>substitution</b>", "one atom or group is replaced by another", "C2H5Br + OH^{–} → C2H5OH + Br^{–}"],
        ["<b>elimination</b>", "a small molecule is removed; a double bond forms", "C2H5OH → C2H4 + H2O"],
        ["<b>hydrolysis</b>", "a molecule is broken down by water (often with acid or alkali)", "CH3COOCH3 + H2O ⇌ CH3COOH + CH3OH"],
        ["<b>condensation</b>", "two molecules join and a small molecule is lost", "CH3COOH + CH3OH ⇌ CH3COOCH3 + H2O"],
        ["<b>oxidation</b>", "gain of oxygen or loss of hydrogen, shown with <b>[O]</b>", "CH3CHO + [O] → CH3COOH"],
        ["<b>reduction</b>", "gain of hydrogen or loss of oxygen, shown with <b>[H]</b>", "CH3CHO + 2[H] → CH3CH2OH"]]),
    h("The four AS mechanisms"),
    tb(["mechanism", "which compounds", "attacking species", "chapter"],
       [["free-radical substitution", "alkanes + Cl2 or Br2, UV light", "Cl•, Br•", "4"], ["electrophilic addition", "alkenes + HX or X2", "H^{δ+}, Br^{δ+}", "5"],
        ["nucleophilic substitution (S_{N}1, S_{N}2)", "halogenoalkanes", "OH^{–}, CN^{–}, NH3", "6"], ["nucleophilic addition", "aldehydes and ketones + HCN", "CN^{–}", "8"]]),
    h("Curly arrow rules"),
    ul("An arrow starts at a <b>bond</b> or a <b>lone pair</b> and points to where the electrons go. Never start one at a H^{+} or a δ+ atom.",
       "Show the <b>dipoles</b> (δ+ and δ–), the <b>lone pairs</b> that move and all <b>charges</b>.", "The total charge must be the same on both sides of each step."),
    h("Shapes of molecules"),
    F.chain_shapes(), F.hybrid(),
    tb(["hybridisation", "bonds on that carbon", "shape", "angle"],
       [["sp^{3}", "4 single bonds (4 σ)", "tetrahedral", "109.5°"], ["sp^{2}", "one double bond (3 σ, 1 π)", "trigonal <b>planar</b>", "120°"], ["sp", "one triple bond, or two double bonds (2 σ, 2 π)", "linear", "180°"]]),
    h("σ and π bonds"),
    F.sigma_pi(),
    ul("A <b>σ bond</b> is the direct, end-on overlap of orbitals. Every single bond is a σ bond.",
       "A <b>π bond</b> is the sideways overlap of two p orbitals, above and below the σ bond. It is <b>weaker</b> than a σ bond, so it breaks first: this is why alkenes are reactive.",
       "Double bond = 1 σ + 1 π. Triple bond = 1 σ + 2 π.",
       "<b>Planar</b> means all the atoms lie in one flat plane, as in ethene."),
    E("count the bonds", "How many σ and π bonds are there in propenenitrile, CH2=CH–C≡N?",
      ["σ: three C–H, one in C=C, one C–C, one in C≡N = <b>6 σ</b>.", "π: one in C=C, two in C≡N = <b>3 π</b>.", "The first two carbons are sp^{2} (120°); the nitrile carbon is sp (180°)."]),
])

# =========================================================================== 3
C3 = "".join([
    h("The family tree of isomers"),
    F.iso_tree(),
    D("Structural isomers", "molecules with the same molecular formula but different structural formulas."),
    D("Stereoisomers", "molecules with the same structural formula but a different arrangement of atoms in space."),
    h("Structural isomerism"),
    F.struct_iso(),
    tb(["pairs that are often functional group isomers", "shared general formula"], [["alkene and cycloalkane", "C_{n}H_{2n}"], ["aldehyde and ketone", "C_{n}H_{2n}O"], ["carboxylic acid and ester", "C_{n}H_{2n}O2"]]),
    h("Geometrical (cis/trans) isomerism"),
    F.cis_trans(),
    ul("<b>Why it happens:</b> the <b>π bond</b> stops rotation about C=C, so the groups are locked in place.",
       "<b>Two conditions:</b> restricted rotation (C=C or a ring), <b>and</b> each of the two carbons must carry <b>two different groups</b>.",
       "Propene and but-1-ene have no cis/trans isomers: one C=C carbon carries two H atoms."),
    h("Optical isomerism"),
    F.enantiomers(),
    D("Chiral centre", "a carbon atom bonded to <b>four different</b> atoms or groups. One chiral centre gives two optical isomers (enantiomers)."),
    D("Enantiomers", "a pair of molecules that are <b>non-superimposable mirror images</b> of each other."),
    ul("When you draw the pair, show the 3D shape: two plain bonds, one wedge and one dashed bond, with a mirror line between the two.", "A molecule with n chiral centres has up to 2^{n} optical isomers.",
       "A C=C or C=O carbon, a CH2 or a CH3 can <b>never</b> be chiral."),
    h("Rings can show both"),
    F.cyclic_iso(),
    h("Finding every isomer of a formula"),
    F.c4h8(),
    ol("Work out which families fit the general formula.", "Draw the longest straight chain and move the functional group along it.", "Shorten the chain by one carbon, add a branch, and repeat.", "Check each structure for cis/trans and for a chiral centre.", "Name them all: two drawings with the same name are the same molecule."),
    E("isomers of C4H10O that are alcohols", "Find all of them, including stereoisomers.",
      ["Straight chain: <b>butan-1-ol</b> and <b>butan-2-ol</b>.", "Branched chain: <b>2-methylpropan-1-ol</b> and <b>2-methylpropan-2-ol</b>. So there are <b>4 structural isomers</b>.",
       "Butan-2-ol has a carbon bonded to H, OH, CH3 and C2H5: it is chiral, so it exists as 2 enantiomers. Total <b>5</b>."]),
])

# =========================================================================== 4
C4 = "".join([
    h("What alkanes are like"),
    ul("<b>Saturated</b> hydrocarbons, C_{n}H_{2n+2}: single bonds only, every carbon sp^{3} and tetrahedral.",
       "<b>Boiling point</b> rises with chain length (more electrons, stronger London forces) and falls with branching (less contact between molecules).",
       "<b>Unreactive</b> for two reasons: the C–C and C–H bonds are <b>strong</b>, and they are almost <b>non-polar</b>, so there is no δ+ carbon or electron-rich area for polar reagents to attack."),
    h("Making alkanes"),
    tb(["method", "reagents and conditions", "equation"], [["hydrogenation of an alkene", "H2(g), Pt or Ni catalyst, heat", "C2H4 + H2 → C2H6"], ["cracking of a longer alkane", "heat, Al2O3", "C10H22 → C8H18 + C2H4"]]),
    h("Cracking"),
    F.cracking(),
    p("Heavy fractions of crude oil contain long chains that few people want. Cracking turns them into <b>shorter alkanes</b> (petrol) and <b>alkenes</b> (for polymers and other chemicals). The atoms must balance, and at least one product is an alkene."),
    E("balance a cracking equation", "One molecule of C12H26 is cracked to give octane and one other alkene product. Identify it.",
      ["C: 12 – 8 = 4. H: 26 – 18 = 8.", "<b>C4H8</b>, a butene: C12H26 → C8H18 + C4H8."]),
    h("Combustion"),
    q(("C8H18 + 12½O2 → 8CO2 + 9H2O", "complete: plenty of oxygen"), ("C8H18 + 8½O2 → 8CO + 9H2O", "incomplete: limited oxygen gives carbon monoxide (or carbon, soot)")),
    h("Pollution from car engines"),
    small(F.converter()),
    tb(["pollutant", "how it forms", "problem", "removed by the converter"],
       [["CO", "incomplete combustion", "toxic: stops blood carrying oxygen", "2CO + 2NO → 2CO2 + N2"], ["NO, NO2", "N2 + O2 → 2NO at the high engine temperature", "acid rain; photochemical smog", "reduced to N2"], ["unburnt hydrocarbons", "fuel that did not burn", "photochemical smog; some cause cancer", "C8H18 + 25NO → 8CO2 + 12½N2 + 9H2O"]]),
    h("Free-radical substitution"),
    q(("CH3CH3 + Cl2 → CH3CH2Cl + HCl", "ultraviolet light, room temperature (Br2 reacts in the same way)")),
    small(F.radical()),
    ul("<b>Propagation is a chain:</b> the Cl• used in the first step is made again in the second, so one Cl• can change thousands of molecules.",
       "<b>A mixture forms.</b> CH3CH2Cl can react again to give C2H4Cl2 and so on. Use <b>excess alkane</b> to get mostly the mono-substituted product.",
       "A trace of <b>butane</b> is evidence for the mechanism: it can only come from two ethyl radicals joining."),
    E("write the propagation steps", "Give the two propagation steps for propane and bromine that lead to 2-bromopropane.",
      ["Br• removes the H from the middle carbon: CH3CH2CH3 + Br• → (CH3)2CH• + HBr", "The new radical takes a Br: (CH3)2CH• + Br2 → CH3CHBrCH3 + Br•"]),
])

# =========================================================================== 5
C5 = "".join([
    h("What alkenes are like"),
    ul("<b>Unsaturated</b> hydrocarbons, C_{n}H_{2n}, with a C=C bond (1 σ + 1 π). The C=C carbons are sp^{2}: flat, 120°.", "The π bond is an area of <b>high electron density</b>, and it is weaker than a σ bond. It attracts <b>electrophiles</b> and opens: alkenes react by <b>electrophilic addition</b>."),
    h("Making alkenes"),
    tb(["from", "reagents and conditions", "type", "equation"],
       [["halogenoalkane", "NaOH in <b>ethanol</b>, heat", "elimination of HX", "C2H5Br + NaOH → C2H4 + NaBr + H2O"], ["alcohol", "heated Al2O3, or concentrated H2SO4 or H3PO4", "elimination (dehydration)", "C2H5OH → C2H4 + H2O"], ["long alkane", "heat, Al2O3", "cracking", "C10H22 → C8H18 + C2H4"]]),
    h("Reactions of alkenes at a glance"),
    F.alkene_map(),
    tb(["reaction of ethene", "reagents and conditions", "equation"],
       [["hydrogenation", "H2(g), Pt or Ni, heat", "C2H4 + H2 → C2H6"], ["hydration", "steam H2O(g), H3PO4 catalyst (about 300 °C, 60 atm)", "C2H4 + H2O → C2H5OH"], ["hydrogen halide", "HX(g), room temperature", "C2H4 + HBr → C2H5Br"], ["halogen", "X2, room temperature", "C2H4 + Br2 → CH2BrCH2Br"],
        ["mild oxidation", "cold, dilute, acidified KMnO4", "C2H4 + [O] + H2O → HOCH2CH2OH"], ["addition polymerisation", "high pressure, catalyst (chapter 11)", "nC2H4 → –[CH2CH2]_{n}–"]]),
    h("Testing for C=C"),
    F.br_water(),
    p("Shake with <b>aqueous bromine</b>: orange to <b>colourless</b> shows a C=C bond. Cold dilute acidified KMnO4 also changes, from purple to colourless."),
    h(c("Mechanism: electrophilic addition of Br2 to ethene")),
    F.br2_mech(),
    p("Br2 has no permanent dipole. As it comes close to the C=C, the π electrons repel the electrons in Br–Br and <b>induce</b> a dipole. The Br–Br bond breaks heterolytically."),
    h("Mechanism: HBr and propene"),
    F.hbr_mech(),
    h("Why one product is favoured: carbocation stability"),
    F.carbocations(),
    '<div class="def"><b>The explanation to write:</b> alkyl groups are <b>electron-donating</b> (positive inductive effect). They reduce the positive charge on the carbon. A secondary carbocation has more alkyl groups than a primary one, so it is <b>more stable</b> and forms faster. The major product comes from the more stable carbocation.</div>',
    D("Markovnikov’s rule", "when HX adds to an unsymmetrical alkene, the H joins the C=C carbon that <b>already has more H atoms</b>."),
    E("major and minor product", "But-1-ene reacts with HBr. Name the two products and say which is the major one.",
      ["CH2=CHCH2CH3: H goes on carbon 1 to give the secondary carbocation CH3–CH^{+}–C2H5.", "Br^{–} joins carbon 2: <b>2-bromobutane</b> is the major product; <b>1-bromobutane</b> is the minor product.", "2-bromobutane is chiral, so it forms as a mixture of two enantiomers."]),
    h(c("Hot, concentrated, acidified KMnO4: cutting the C=C")),
    F.hot_kmno4(),
    q(("CH3CH=CH2 + 5[O] → CH3COOH + CO2 + H2O", "propene"), ("(CH3)2C=CHCH3 + 3[O] → CH3COCH3 + CH3COOH", "2-methylbut-2-ene")),
    E("find the double bond", "Alkene Y, C6H12, reacts with hot concentrated acidified KMnO4 to give butanone and ethanoic acid only. Identify Y.",
      ["Undo the cut: butanone came from CH3CH2C(CH3)= and ethanoic acid came from =CHCH3.", "Join them: CH3CH2C(CH3)=CHCH3, <b>3-methylpent-2-ene</b>. Check: 4 + 2 = 6 carbons.", "No CO2 forms, so there is no =CH2 at the end of the chain."]),
])

# =========================================================================== 6
C6 = "".join([
    h("Classifying halogenoalkanes"),
    G.halo_classes(),
    p("Count the carbon atoms joined to the <b>C–X carbon</b>. The C–X bond is polar, C^{δ+}–X^{δ–}, so the carbon is attacked by <b>nucleophiles</b>."),
    h("Making halogenoalkanes"),
    tb(["from", "reagents and conditions", "type of reaction"],
       [["alkane", "Cl2 or Br2, ultraviolet light", "free-radical substitution (gives a mixture)"], ["alkene", "HX(g) or X2, room temperature", "electrophilic addition"], ["alcohol", "HX(g); or KCl + concentrated H2SO4 or H3PO4; or PCl3 and heat; or PCl5; or SOCl2", "substitution (equations in chapter 7)"]]),
    h("Reactions at a glance"),
    G.halo_map(),
    tb(["reagent", "conditions", "product", "equation"],
       [["NaOH(aq)", "heat under reflux", "alcohol", "C2H5Br + NaOH → C2H5OH + NaBr"], ["KCN", "in ethanol, heat", "nitrile (one more carbon)", "C2H5Br + KCN → C2H5CN + KBr"], ["NH3 (excess)", "in ethanol, heat under pressure", "amine", "C2H5Br + 2NH3 → C2H5NH2 + NH4Br"], ["NaOH", "in <b>ethanol</b>, heat", "alkene", "C2H5Br + NaOH → C2H4 + NaBr + H2O"]]),
    h("Same NaOH, different solvent"),
    tb(["", "NaOH(aq)", "NaOH in ethanol"], [["OH^{–} acts as a", "<b>nucleophile</b> (attacks the δ+ carbon)", "<b>base</b> (removes an H^{+} from the next carbon)"], ["type of reaction", "substitution", "elimination"], ["product from 2-bromobutane", "butan-2-ol", "a mixture: but-1-ene, cis- and trans-but-2-ene"]]),
    h("Mechanism 1: S_{N}2".replace("_{N}", "<sub>N</sub>")),
    small(G.sn2(), 92),
    h("Mechanism 2: S_{N}1".replace("_{N}", "<sub>N</sub>")),
    small(G.sn1(), 92),
    h("Which one happens, and why?"),
    small(G.profiles(), 80),
    tb(["", "S_{N}1", "S_{N}2"],
       [["halogenoalkane", "<b>tertiary</b>", "<b>primary</b>"], ["steps", "two; a carbocation intermediate", "one; a transition state"], ["the slow step contains", "only the halogenoalkane", "the halogenoalkane <b>and</b> the nucleophile"],
        ["reason", "three electron-donating alkyl groups make the tertiary carbocation stable", "a primary carbocation is too unstable; there is little crowding, so OH^{–} can reach the carbon"]]),
    p("<b>Secondary</b> halogenoalkanes react by a mixture of the two, depending on the structure."),
    h("Rate and the halogen: the silver nitrate test"),
    small(G.agno3(), 88),
    ul("Water is the nucleophile: R–X + H2O → R–OH + H^{+} + X^{–}. The halide ion then gives a precipitate: Ag^{+}(aq) + X^{–}(aq) → AgX(s).",
       "The rate depends on the <b>strength of the C–X bond</b>, not its polarity. C–I is the weakest (240 kJ mol^{–1}), so iodoalkanes react <b>fastest</b>. C–Cl is the strongest of the three (340), so chloroalkanes are slowest."),
    p("Cream and yellow can look alike. AgBr dissolves in concentrated NH3(aq); AgI does not."),
    E("explain the difference", "1-iodobutane gives a precipitate with warm ethanolic AgNO3(aq) within seconds; 1-chlorobutane takes many minutes. Explain.",
      ["The slow step breaks the C–X bond.", "The C–I bond is weaker (longer) than C–Cl, so it needs less energy to break.", "I^{–} is released faster, so yellow AgI appears first."]),
])


# =========================================================================== 7 and 8: reuse the finished topic notes
def load(folder):
    """import notes.py (and its own diagrams.py) from a finished topic folder."""
    base = os.path.join(HERE, "..", folder)
    saved = {k: sys.modules.pop(k, None) for k in ("diagrams", "notes")}
    sys.path.insert(0, base)
    try:
        spec = importlib.util.spec_from_file_location("src_" + folder, os.path.join(base, "notes.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    finally:
        sys.path.remove(base)
        sys.modules.pop("diagrams", None)
        sys.modules.update({k: v for k, v in saved.items() if v})


def blocks(html):
    return re.split(r'(?=<div class="keep">)', html)


def drop(html, *phrases):
    """remove whole keep-blocks that contain one of the phrases; every phrase must be found."""
    out = blocks(html)
    for ph in phrases:
        n = len(out)
        out = [b for b in out if ph not in b]
        assert len(out) == n - 1, (ph, n - len(out))
    return "".join(out)


def swap(html, a, b):
    assert html.count(a) == 1, (html.count(a), a)
    return html.replace(a, b)


AL, CA = load("alcohols_notes"), load("carbonyl_notes")
C7 = AL.NA + AL.NB + AL.NC + AL.ND + swap(AL.NE, ">What the test finds<", ">The tri-iodomethane (iodoform) test<").replace(">What happens<", ">What happens in the test<")

_a = drop(CA.NA, "Learning outcomes.", "Why distil an aldehyde")
_a = swap(_a, CA.c("CnH2nO"), c("C_{n}H_{2n}O"))
_c = swap(CA.NC, "<b>reduction</b> of the nitrile to an amine", "<b>reduction</b> of the nitrile to an amine (A Level)")
C8 = _a + CA.NB + _c + CA.ND + CA.NE + CA.NF
C8 = C8.replace("(covered in the alcohols notes)", "(chapter 7)")
for _t in ("ALDEHYDE has a C–H", "KETONE has no C–H"):           # lift the two titles clear of the O atom
    C8, _n = re.subn(r'y="30"([^>]*>' + _t + ")", r'y="23"\1', C8)
    assert _n == 1, _t

# =========================================================================== 9
C9 = "".join([
    h("Three related groups"),
    G.acid_groups(),
    ul("<b>Carboxylic acids</b>, C_{n}H_{2n}O2, boil higher than alcohols of similar size: two molecules can pair up with <b>two hydrogen bonds</b>. Small ones mix with water.",
       "<b>Esters</b> have no O–H, so they cannot hydrogen bond to each other: lower boiling points, sweet smells. Used as solvents, flavourings and perfumes."),
    h("Carboxylic acids at a glance"),
    G.acid_map(),
    h("Making carboxylic acids"),
    tb(["from", "reagents and conditions", "equation"],
       [["primary alcohol", "acidified K2Cr2O7 or KMnO4, <b>reflux</b>, excess oxidant", "CH3CH2OH + 2[O] → CH3COOH + H2O"], ["aldehyde", "the same", "CH3CHO + [O] → CH3COOH"],
        ["nitrile (acid)", "dilute HCl or H2SO4, heat under reflux", "CH3CN + 2H2O + HCl → CH3COOH + NH4Cl"], ["nitrile (alkali)", "dilute NaOH(aq), heat; <b>then acidify</b>", "CH3CN + NaOH + H2O → CH3COONa + NH3"], ["ester", "dilute acid, heat; or dilute alkali, heat, then acidify", "CH3COOC2H5 + H2O ⇌ CH3COOH + C2H5OH"]]),
    h("Reactions as an acid"),
    D("Weak acid", "an acid that is only <b>partly</b> dissociated in water: CH3COOH ⇌ CH3COO^{–} + H^{+}"),
    tb(["with", "products", "equation", "you see"],
       [["reactive metal", "salt + H2", "2CH3COOH + Mg → (CH3COO)2Mg + H2", "fizzing, metal dissolves"], ["alkali", "salt + H2O", "CH3COOH + NaOH → CH3COONa + H2O", "no visible change"], ["carbonate", "salt + H2O + CO2", "2CH3COOH + Na2CO3 → 2CH3COONa + H2O + CO2", "<b>fizzing</b>; gas turns limewater milky"]]),
    p("<b>The test for –COOH:</b> add Na2CO3(aq) or NaHCO3(aq). Only the acid fizzes; alcohols, aldehydes, ketones and esters do not."),
    h("Reduction"),
    q(("CH3COOH + 4[H] → CH3CH2OH + H2O", "LiAlH4 in dry ether. NaBH4 is <b>not</b> strong enough.")),
    h("Making esters: esterification"),
    q(("CH3COOH + C2H5OH ⇌ CH3COOC2H5 + H2O", "concentrated H2SO4 catalyst, heat under reflux. A condensation reaction.")),
    AL.ester(),
    p("The C–OH bond of the <b>acid</b> breaks and the O–H bond of the <b>alcohol</b> breaks. The reaction is reversible, so the ester is distilled off, or one reactant is used in excess, to raise the yield."),
    h("Naming esters"),
    G.ester_name(),
    tb(["alcohol", "acid", "ester", "structural formula"],
       [["methanol", "propanoic acid", "methyl propanoate", "CH3CH2COOCH3"], ["ethanol", "ethanoic acid", "ethyl ethanoate", "CH3COOCH2CH3"], ["propan-1-ol", "ethanoic acid", "propyl ethanoate", "CH3COOCH2CH2CH3"], ["ethanol", "propanoic acid", "ethyl propanoate", "CH3CH2COOCH2CH3"]]),
    h("Hydrolysis of esters"),
    G.hydrolysis(),
    E("work back to the ester", "An ester C5H10O2 is refluxed with NaOH(aq). The products are methanol and sodium butanoate. Identify the ester.",
      ["Alcohol part: methanol → <b>methyl</b>. Acid part: butanoate, 4 carbons including the C=O.", "<b>Methyl butanoate</b>, CH3CH2CH2COOCH3. Check: 1 + 4 = 5 carbons."]),
    E("tell them apart", "Ethanoic acid, methyl methanoate and hydroxyethanal, HOCH2CHO, are all C2H4O2. Which tests separate them?",
      ["Add Na2CO3(aq): only <b>ethanoic acid</b> fizzes.", "Add 2,4-DNPH to the other two: only <b>hydroxyethanal</b>, which is an aldehyde, gives an orange precipitate.", "The one left, <b>methyl methanoate</b>, is the ester."]),
])

# =========================================================================== 10
C10 = "".join([
    G.n_groups(),
    h("Primary amines"),
    q(("CH3CH2Br + 2NH3 → CH3CH2NH2 + NH4Br", "NH3 in ethanol, heated under pressure. Nucleophilic substitution.")),
    ul("The lone pair on N makes NH3 a <b>nucleophile</b>: it attacks the δ+ carbon of C–X.", "<b>Why under pressure?</b> Ammonia is a gas, so a sealed container stops it escaping.", "<b>Why excess ammonia?</b> The amine product also has a lone pair and can attack more halogenoalkane. Excess NH3 makes this less likely."),
    h("Nitriles: adding one carbon"),
    G.chain_growth(),
    q(("CH3CH2Br + KCN → CH3CH2CN + KBr", "KCN in ethanol, heat. Nucleophilic substitution by CN^{–}.")),
    p("This is one of the few AS reactions that makes a new <b>C–C bond</b>. If the product of a synthesis has one more carbon than the starting compound, think of CN^{–}."),
    h("Hydroxynitriles"),
    q(("CH3CHO + HCN → CH3CH(OH)CN", "HCN with KCN catalyst, heat. Nucleophilic addition (mechanism in chapter 8).")),
    h("Hydrolysis of nitriles"),
    tb(["conditions", "equation", "organic product"], [["dilute acid, heat", "CH3CH2CN + 2H2O + H^{+} → CH3CH2COOH + NH4^{+}", "the carboxylic acid"], ["dilute alkali, heat", "CH3CH2CN + H2O + OH^{–} → CH3CH2COO^{–} + NH3", "the carboxylate ion; <b>acidify</b> to get the acid"]]),
    p("Hydroxynitriles hydrolyse in the same way, giving a <b>2-hydroxycarboxylic acid</b>: CH3CH(OH)CN → CH3CH(OH)COOH."),
    E("name the nitrile", "1-bromopropane is heated with KCN in ethanol, and the product is refluxed with dilute H2SO4. Name both organic products.",
      ["CH3CH2CH2Br → CH3CH2CH2CN. The chain has 4 carbons, counting the CN carbon: <b>butanenitrile</b>.", "CH3CH2CH2CN → CH3CH2CH2COOH: <b>butanoic acid</b>."]),
])

# =========================================================================== 11
C11 = "".join([
    D("Addition polymerisation", "many small unsaturated molecules (<b>monomers</b>) join to form one very long molecule, with <b>no other product</b>."),
    h("From monomer to polymer"),
    G.polymers(),
    ol("Draw the monomer with C=C in the middle and the four groups at the corners.", "Change C=C to <b>C–C</b> and draw a bond going <b>out</b> from each carbon.", "Put brackets through those end bonds, and an <b>n</b> outside."),
    p("The polymer is <b>saturated</b>: it has no C=C, so it does not decolourise bromine water."),
    h("From polymer back to monomer"),
    G.find_monomer(),
    E("how many monomers?", "Part of a polymer chain is –CH2–CH(CH3)–CH2–CHCl–. Identify the monomers.",
      ["Cut the main chain into pairs of carbons: –CH2–CH(CH3)– and –CH2–CHCl–.", "The pairs are different, so two monomers were used.", "Put C=C back: <b>propene</b>, CH2=CHCH3, and <b>chloroethene</b>, CH2=CHCl."]),
    h("Getting rid of poly(alkene)s"),
    tb(["method", "problem"], [["landfill", "<b>non-biodegradable</b>: strong, non-polar C–C and C–H bonds are not attacked by water or microbes, so the waste stays for hundreds of years"], ["burning", "gives CO2, and toxic CO if oxygen is limited; <b>PVC also gives HCl</b>, an acidic, toxic gas"], ["recycling", "plastics must first be sorted by type, which costs money"]]),
])

# =========================================================================== 12
MAP_KEY = [("1", "H2(g), Pt or Ni, heat", "hydrogenation"), ("2", "heat, Al2O3", "cracking"), ("3", "cold dilute acidified KMnO4", "oxidation"), ("4", "high pressure, catalyst", "addition polymerisation"),
           ("5", "Cl2 or Br2, UV light", "free-radical substitution"), ("6", "HX(g) or X2, room temperature", "electrophilic addition"), ("7", "NaOH in ethanol, heat", "elimination"), ("8", "H2O(g), H3PO4 catalyst", "electrophilic addition"),
           ("9", "heated Al2O3, or conc. H2SO4", "elimination"), ("10", "NaOH(aq), heat", "nucleophilic substitution"), ("11", "HX(g); KCl + conc. H2SO4; PCl3, heat; PCl5; SOCl2", "substitution"), ("12", "NH3 in ethanol, heat, pressure", "nucleophilic substitution"),
           ("13", "KCN in ethanol, heat", "nucleophilic substitution"), ("14", "1° alcohol: acidified K2Cr2O7, distil", "oxidation"), ("15", "NaBH4 or LiAlH4", "reduction"), ("16", "2° alcohol: acidified K2Cr2O7, heat", "oxidation"),
           ("17", "NaBH4 or LiAlH4", "reduction"), ("18", "dilute acid, heat; or alkali, then acid", "hydrolysis"), ("19", "acidified K2Cr2O7, reflux", "oxidation"), ("20", "LiAlH4 in dry ether", "reduction"),
           ("21", "HCN, KCN catalyst, heat", "nucleophilic addition"), ("22", "HCN, KCN catalyst, heat", "nucleophilic addition"), ("23", "metal, alkali or carbonate", "acid reaction"), ("24", "alcohol, conc. H2SO4, heat", "condensation"), ("25", "dilute acid, heat; or alkali, then acid", "hydrolysis")]


def map_key():
    cell = lambda r: f'<td class="kn">{r[0]}</td><td>{c(r[1])}<br><i>{r[2]}</i></td>' if r else "<td></td><td></td>"
    rows = [MAP_KEY[i:i + 3] for i in range(0, 25, 3)]
    return '<table class="t key"><colgroup>' + '<col style="width:4%"><col style="width:29.3%">' * 3 + "</colgroup>" + "".join("<tr>" + "".join(cell(r) for r in (row + [None] * 3)[:3]) + "</tr>" for row in rows) + "</table>"


C12 = "".join([
    h("The AS organic map"),
    p("Every AS organic reaction in one picture. The number on each arrow gives its reagents and conditions in the key on the next page."),
    G.big_map(), h("Key to the map"), map_key(),
    h("Identifying functional groups"),
    small(G.id_flow(), 80),
    p("Then use the <b>tri-iodomethane test</b> (alkaline I2(aq), yellow precipitate) to look for CH3CO– or CH3CH(OH)–. A molecule with several functional groups can give several positive tests, so do them all."),
    h("How to plan a route"),
    ol("Write down the start and the target, and circle the functional group in each.", "<b>Count the carbons.</b> One more carbon means a CN^{–} step. The same number means only the group changes.", "Work <b>backwards</b> from the target: what can be turned into it in one step?", "Give the reagents, the conditions and the structure of every intermediate. Marks are given for each."),
    h("Worked routes"),
    kp(p("<b>Propene → propanone.</b> Same number of carbons."), G.route([("CH3CH=CH2", "propene"), ["H2O(g),", "H3PO4", "addition"], ("CH3CH(OH)CH3", "propan-2-ol"), ["K2Cr2O7, H^{+},", "heat", "oxidation"], ("CH3COCH3", "propanone")])),
    kp(p("<b>Bromoethane → ethyl propanoate.</b> The acid part has one more carbon, so go through the nitrile."), G.route([("C2H5Br", "bromoethane"), ["KCN,", "ethanol, heat", "+1 carbon"], ("C2H5CN", "propanenitrile"), ["dil. H2SO4,", "heat", "hydrolysis"], ("C2H5COOH", "propanoic acid"), ["C2H5OH,", "conc. H2SO4", "condensation"], ("C2H5COOC2H5", "ethyl propanoate")])),
    kp(p("<b>Ethanol → 2-hydroxypropanoic acid.</b> One more carbon <b>and</b> an OH next to it: a hydroxynitrile."), G.route([("CH3CH2OH", "ethanol"), ["K2Cr2O7, H^{+},", "distil", "oxidation"], ("CH3CHO", "ethanal"), ["HCN, KCN,", "heat", "addition"], ("CH3CH(OH)CN", "hydroxynitrile"), ["dil. H2SO4,", "heat", "hydrolysis"], ("CH3CH(OH)COOH", "lactic acid")])),
    h("By-products to mention"),
    tb(["step", "possible by-product", "why"],
       [["alkane + Cl2, UV", "di- and tri-chloro compounds, other isomers, longer alkanes", "the radicals keep reacting"], ["HX or steam + unsymmetrical alkene", "the minor isomer", "a less stable carbocation also forms"], ["halogenoalkane + NaOH", "alkene as well as alcohol", "elimination competes with substitution"],
        ["dehydration of a secondary alcohol", "a mixture of alkenes, including cis and trans", "H can be lost from either side"], ["1° alcohol → aldehyde", "carboxylic acid", "the aldehyde is oxidised further if it is not distilled off"], ["making a chiral product", "the other enantiomer", "attack from either side is equally likely"]]),
    E("one reagent, two groups", "What does each reagent do to HOCH2CH2CH=CH2? (a) Br2(aq) (b) hot acidified K2Cr2O7, reflux (c) H2/Ni, heat",
      ["(a) Adds across C=C only: HOCH2CH2CHBrCH2Br is formed, and the orange colour goes.", "(b) Oxidises the primary alcohol to –COOH: orange to green.", "(c) Adds H2 to the C=C: butan-1-ol."]),
])

# =========================================================================== 13
C13 = "".join([
    h("Infrared spectroscopy: what it does"),
    p("Bonds vibrate (stretch and bend). Each type of bond absorbs infrared radiation of its own frequency, so a dip in the spectrum shows that a bond, and so a <b>functional group</b>, is present."),
    tb(["bond", "functional group", "range / cm^{–1}", "what it looks like"],
       [["C–O", "hydroxy, ester", "1040–1300", "strong, but in the fingerprint region"], ["C=C", "alkene, aromatic", "1500–1680", "weak to medium"], ["<b>C=O</b>", "amide", "1640–1690", "strong, sharp"], ["", "carbonyl, carboxyl", "<b>1670–1740</b>", "strong, sharp"], ["", "ester", "1710–1750", "strong, sharp"],
        ["C≡N", "nitrile", "2200–2250", "medium, sharp"], ["C–H", "alkane", "2850–2950", "in almost every spectrum: not useful"], ["N–H", "amine, amide", "3300–3500", "medium"], ["<b>O–H</b>", "carboxyl", "<b>2500–3000</b>", "<b>very broad</b>, overlaps C–H"], ["", "hydroxy (alcohol)", "<b>3200–3600</b>", "strong, broad"]]),
    p("These ranges are printed in the exam Data section. You need to know how to use them."),
    h("Three spectra to compare"),
    G.ir_ethanol(), G.ir_acid(), G.ir_propanone(),
    '<div class="cap2" style="text-align:center">Simplified spectra, drawn to show the key absorptions</div>',
    ol("Look at 1670–1750 first: is there a strong, sharp <b>C=O</b>?", "Then look above 2500 for <b>O–H</b>. Broad at 3200–3600 = alcohol. Very broad at 2500–3000 <b>with</b> C=O = carboxylic acid.", "C=O but no O–H: aldehyde, ketone or ester. A strong C–O at 1040–1300 as well suggests an ester.", "Use the whole answer: quote the <b>bond</b>, the <b>range</b> and the <b>group</b>."),
    E("follow a reaction by IR", "Propan-1-ol is refluxed with excess acidified K2Cr2O7. How does the IR spectrum change?",
      ["The alcohol O–H absorption at 3200–3600 cm^{–1} goes.", "A C=O absorption appears at 1670–1740 cm^{–1} and a very broad O–H at 2500–3000 cm^{–1}.", "Both together show a <b>carboxylic acid</b>, propanoic acid."]),
    h("Mass spectrometry: isotopes and A<sub>r</sub>"),
    p("The sample is turned into positive ions. The spectrum shows the <b>relative abundance</b> of each ion against its <b>mass/charge ratio, m/e</b>."),
    f'<div class="eq"><div class="f">A<sub>r</sub> = {frac("sum of (isotopic mass × abundance)", "total abundance")}</div></div>',
    G.ms_boron(),
    E("relative atomic mass of boron", "Use the spectrum above.", ["A_{r} = (10 × 23 + 11 × 100) ÷ (23 + 100)", "= 1330 ÷ 123 = <b>10.8</b>"]),
    h("Mass spectrum of a molecule"),
    G.ms_butanone(),
    D("Molecular ion, M^{+}".replace("^{+}", "<sup>+</sup>"), "the whole molecule with one electron removed. Its m/e is the <b>relative molecular mass</b>. It is the last main peak on the right (a tiny M+1 peak follows it)."),
    D("Fragmentation", "M^{+} breaks into a positive ion and a neutral radical. Only the <b>ion</b> is detected."),
    G.ms_frag(),
    tb(["m/e", "ion", "m/e", "ion", "mass lost from M", "group lost"],
       [["15", "CH3^{+}", "43", "C3H7^{+} or CH3CO^{+}", "15", "CH3"], ["17", "OH^{+}", "45", "COOH^{+} or C2H5O^{+}", "17", "OH"], ["29", "C2H5^{+} or CHO^{+}", "57", "C4H9^{+} or C2H5CO^{+}", "29", "C2H5 or CHO"], ["31", "CH2OH^{+}", "77", "C6H5^{+}", "31", "CH2OH or OCH3"]]),
    p("Always write the <b>+ charge</b> on a fragment ion: without it there is no mark."),
    h("The [M+1] peak: how many carbons?"),
    f'<div class="eq"><div class="f">n = {frac("100 × abundance of [M+1]<sup>+</sup>", "1.1 × abundance of M<sup>+</sup>")}</div><div class="where">about 1.1% of carbon atoms are carbon-13, which adds 1 to the mass</div></div>',
    E("count the carbon atoms", "The M^{+} peak has a relative abundance of 48.0 and the [M+1]^{+} peak 2.64. Find the number of carbon atoms.", ["n = (100 × 2.64) ÷ (1.1 × 48.0) = 264 ÷ 52.8", "n = <b>5</b>"]),
    h("The [M+2] peak: chlorine or bromine?"),
    G.ms_halogen(),
    ul("Chlorine: ^{35}Cl : ^{37}Cl = 3 : 1. Bromine: ^{79}Br : ^{81}Br = 1 : 1 (nearly).", "Two Cl atoms give M, M+2 and M+4 in the ratio 9 : 6 : 1. Two Br atoms give 1 : 2 : 1."),
    E("put it all together", "Compound Z contains C, H and O. M^{+} is at m/e 74 and there is a peak at m/e 45. The IR spectrum has a very broad absorption at 2500–3000 cm^{–1} and a sharp one at 1715 cm^{–1}. Identify Z.",
      ["IR: C=O with a very broad O–H means a <b>carboxylic acid</b>.", "COOH has mass 45, which matches the peak at 45 (COOH^{+}). The rest is 74 – 45 = 29, C2H5.", "Z is <b>propanoic acid</b>, CH3CH2COOH."]),
])

# =========================================================================== revision
REV = "".join([
    h("Tests and observations"),
    tb(["testing for", "reagent and conditions", "positive result"],
       [["C=C (alkene)", "Br2(aq), shake", "orange → colourless"], ["C=C (alkene)", "cold dilute acidified KMnO4", "purple → colourless"], ["halogenoalkane", "AgNO3(aq) in ethanol, warm", "Cl white, Br cream, I yellow precipitate"], ["–OH (dry alcohol or acid)", "PCl5(s)", "steamy fumes of HCl"], ["–OH (alcohol or acid)", "Na(s)", "fizzing, H2"],
        ["1° or 2° alcohol, aldehyde", "acidified K2Cr2O7, warm", "orange → green"], ["–COOH", "Na2CO3(aq)", "fizzing, CO2"], ["C=O in aldehydes and ketones", "2,4-DNPH", "orange precipitate"], ["aldehyde only", "Tollens’ reagent, warm", "silver mirror"], ["aldehyde only", "Fehling’s solution, warm", "blue → brick-red precipitate"], ["CH3CO– or CH3CH(OH)–", "alkaline I2(aq), warm", "yellow precipitate, CHI3"]]),
    h("NaOH, KMnO<sub>4</sub>, K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>: conditions change the product"),
    tb(["reagent", "conditions A", "conditions B"],
       [["NaOH + halogenoalkane", "aqueous, heat → <b>alcohol</b>", "in ethanol, heat → <b>alkene</b>"], ["KMnO4 + alkene", "cold, dilute, acidified → <b>diol</b>", "hot, concentrated, acidified → <b>C=C is cut</b>"], ["K2Cr2O7/H^{+} + 1° alcohol", "distil → <b>aldehyde</b>", "reflux, excess → <b>carboxylic acid</b>"], ["ester + water", "dilute acid → acid + alcohol, reversible", "dilute alkali → salt + alcohol, complete"], ["reducing agent", "NaBH4 → aldehydes and ketones only", "LiAlH4 → these <b>and</b> carboxylic acids"]]),
    h("The mechanisms in one table"),
    tb(["mechanism", "key steps", "do not forget"],
       [["free-radical substitution", "initiation, propagation (× 2), termination", "UV light; dots on radicals; a radical on each side in propagation"], ["electrophilic addition", "π bond attacks E^{δ+} → carbocation → anion attacks", "the arrow starts <b>from the C=C</b>; dipole on Br–Br or H–Br"], ["S_{N}2", "OH^{–} attacks as X leaves", "both arrows in one step; the transition state has a negative charge"], ["S_{N}1", "C–X breaks (slow) → carbocation → OH^{–} attacks (fast)", "the + is on carbon; a lone pair on OH^{–}"], ["nucleophilic addition", "CN^{–} attacks C^{δ+} → O^{–} takes H^{+}", "arrow from the lone pair on <b>C</b> of CN^{–}; arrow from C=O to O"]]),
    h("Definitions to learn word for word"),
    tb(["term", "definition"],
       [["hydrocarbon", "a compound made up of C and H atoms only"], ["homologous series", "same functional group and general formula; members differ by CH2"], ["structural isomers", "same molecular formula, different structural formula"], ["stereoisomers", "same structural formula, different arrangement of atoms in space"], ["chiral centre", "a carbon atom bonded to four different atoms or groups"],
        ["nucleophile", "an electron-pair donor"], ["electrophile", "an electron-pair acceptor"], ["free radical", "a species with an unpaired electron"], ["homolytic fission", "a covalent bond breaks and each atom takes one electron"], ["heterolytic fission", "a covalent bond breaks and one atom takes both electrons"],
        ["addition", "two molecules join to form a single product"], ["elimination", "a small molecule is removed from a larger one"], ["hydrolysis", "breaking down a molecule using water"], ["condensation", "two molecules join and a small molecule is removed"], ["positive inductive effect", "alkyl groups push electron density towards the atom they are joined to"], ["repeat unit", "the smallest section that, repeated, makes the whole polymer chain"]]),
])

CHAPTERS = [
    ("13.1", "Formulas and naming", C1), ("13.2–13.3", "Reactions, mechanisms and shapes", C2), ("13.4", "Isomerism", C3), ("14.1", "Alkanes", C4), ("14.2", "Alkenes", C5),
    ("15.1", "Halogenoalkanes", C6), ("16.1", "Alcohols", C7), ("17.1", "Aldehydes and ketones", C8), ("18", "Carboxylic acids and esters", C9), ("19", "Amines, nitriles and hydroxynitriles", C10),
    ("20.1", "Addition polymerisation", C11), ("21.1", "Organic synthesis", C12), ("22", "Infrared and mass spectrometry", C13)]
