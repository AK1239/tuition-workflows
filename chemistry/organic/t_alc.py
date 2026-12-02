from common import *

TITLE = "Alcohols, Carboxylic Acids and Esters"
SUB = "Classification, reactions, oxidation, esterification and hydrolysis"

ITEMS = []

# ======================= MCQ
ITEMS.append(item("mcq", "Set A", dxim('alx', 1) + dxim('alx', 2) + dxim('alx', 3) + dxim('alx', 4),
    ans(mcq_key([
        ("26", "D", "reflux with excess acidified dichromate: a secondary alcohol gives a ketone (lower boiling point than the alcohol); primary → acid (higher bp); tertiary → no reaction. Pentan-2-ol is secondary."),
        ("40", "1, 2 and 3 (all)", "propan-1-ol over hot Al₂O₃ → propene + H₂O; with ethanoic acid/H₂SO₄ → ester + H₂O; with HBr → 1-bromopropane + H₂O."),
        ("38", "2 and 3 only", "water as solvent gives substitution (ethanol), so row 3 is correct; row 1 is wrong (ethan-1,2-diol is not formed from bromoethane); ethanolic NaOH gives elimination (ethene), so row 2 is correct."),
        ("37", "1, 2 and 3 (all)", "cortisone has a primary alcohol (–CH₂OH), a secondary alcohol (ring HO–CH) and a tertiary alcohol (ring C–OH)."),
        ("26", "A", "hexan-2-ol dehydrates to hex-1-ene and hex-2-ene, which are positional (structural) isomers; pentan-3-ol gives only pent-2-ene (E/Z = stereoisomers)."),
    ])), "Past-paper MCQs (paper codes not given)"))

ITEMS.append(item("mcq", "Set B", dxim('alx', 5) + dxim('alx', 6) + dxim('alx', 7) + dxim('alx', 8),
    ans(mcq_key([
        ("29", "B", "propanoic acid + methanol → methyl propanoate, CH₃CH₂CO₂CH₃ (acid part CH₃CH₂CO–, alcohol part –OCH₃)."),
        ("31", "C", "C₅H₁₂O alcohols: 4 primary (pentan-1-ol, 2-methylbutan-1-ol, 3-methylbutan-1-ol, 2,2-dimethylpropan-1-ol), 3 secondary (pentan-2-ol, pentan-3-ol, 3-methylbutan-2-ol), 1 tertiary (2-methylbutan-2-ol)."),
        ("37", "C", "ethane + Br₂ (free radical): propagation gives C₂H₅Br + HBr; termination gives butane (2 •C₂H₅). H₂ is not a product. So 1 (butane) and 3 (HBr) only."),
        ("39", "A", "CH₂=CH–CH₂–CH=C=CH–CH₃: sp² carbons are C1, C2, C4 and C6 = 4 (the central allene carbon C5 is sp)."),
    ])), "9701/11/MJ/25"))

ITEMS.append(item("mcq", "Set C", dxim('alx', 9) + dxim('alx', 10) + dxim('alx', 11) + dxim('alx', 12) + dxim('alx', 13) + dxim('alx', 14),
    ans(mcq_key([
        ("25", "C", "in S<sub>N</sub>1 the carbocation intermediate is stabilised by the positive inductive effect of adjacent alkyl groups."),
        ("30", "A", "(CH₃)₃COH is a tertiary alcohol: it cannot be oxidised by dichromate but reacts with Na (O–H)."),
        ("32", "D", "liquid SOCl₂ → SO₂ + HCl and solid PCl₅ → POCl₃ + HCl: HCl gas turns blue litmus red. Aqueous KCl and dilute HCl do not react rapidly."),
        ("35", "C", "termination: •CH₂Cl + •CH₂Cl → CH₂ClCH₂Cl (HCl is formed in a propagation step; H₂ and CH₂=CH₂ are not formed)."),
        ("36", "D", "propan-1-ol → propene (Al₂O₃); propene + Br₂ → 1,2-dibromopropane (structure D)."),
        ("38", "B", "C₂H₂Br₂: 1,1-dibromoethene, (E)-1,2-dibromoethene and (Z)-1,2-dibromoethene = 3 isomers."),
        ("39", "C", "1,2-dichloropropane has a chiral carbon (H, Cl, CH₃, CH₂Cl) so shows optical isomerism; A, B and D do not."),
    ])), "9701/12/MJ/25"))

# ======================= structured
propanoic = sk("prop_acid", 4, labels={3: "OH"}, subs={2: [("d", "O", 2)]}, caption="propanoic acid")
propan1ol = sk("prop1ol", 4, labels={3: "OH"}, caption="propan-1-ol")
na_prop = sk("naprop", 4, labels={3: "ONa"}, subs={2: [("d", "O", 2)]}, caption="sodium propanoate")
but1ene = sk("a_but1ene", 4, {(0, 1)}, caption="but-1-ene")
ethanal = sk("ethanal", 2, subs={1: [("u", "O", 2)]}, caption="ethanal")
propanone = sk("a_propanone", 3, subs={1: [("u", "O", 2)]}, caption="propanone")
pe = sk("pe", 6, labels={2: "O"}, subs={1: [("u", "O", 2)]}, caption="propyl ethanoate")
ep = sk("ep", 6, labels={3: "O"}, subs={2: [("d", "O", 2)]}, caption="ethyl propanoate")
pp = sk("pp", 7, labels={3: "O"}, subs={2: [("d", "O", 2)]}, caption="propyl propanoate")

# but-2-ene E / Z
def but2(z):
    def f(s):
        C = L
        if z:
            at = [[-.866 * C, .5 * C, ""], [0, 0, ""], [C, 0, ""], [1.866 * C, .5 * C, ""]]
        else:
            at = [[-.866 * C, .5 * C, ""], [0, 0, ""], [C, 0, ""], [1.866 * C, -.5 * C, ""]]
        s.mol(at, [(0, 1, 1), (1, 2, 2), (2, 3, 1)])
    return custom("but2" + str(z), f, caption=("(Z)-but-2-ene (cis)" if z else "(E)-but-2-ene (trans)"))


ITEMS.append(item("struct", "Q1", "<p>How many types of alcohols are there?</p>",
    ans("<b>Three</b> types: <b>primary</b> (the C bonded to OH is bonded to one other carbon, R–CH₂OH), <b>secondary</b> (bonded to two other carbons, R₂CHOH) and <b>tertiary</b> (bonded to three other carbons, R₃COH)."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q2", "<p>Identify what type of alcohol each of these is:</p>" + im(pdfimg('al', 1, 1)),
    ans(tab(["structure (left → right)", "name", "type"], [
        ("1st", "2-methylpropan-2-ol", "<b>tertiary</b> (C–OH carbon bonded to 3 carbons)"),
        ("2nd", "butan-1-ol", "<b>primary</b> (OH on a terminal carbon)"),
        ("3rd", "butan-2-ol", "<b>secondary</b> (C–OH carbon bonded to 2 carbons)")])),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q3", "<p>List the 5 types of reactions which alcohols do.</p>",
    ans(ul("<b>Oxidation</b> — to aldehydes/ketones/carboxylic acids (acidified K₂Cr₂O₇ or KMnO₄)",
           "<b>Dehydration (elimination)</b> — to alkenes (conc. H₂SO₄ / H₃PO₄, or hot Al₂O₃)",
           "<b>Esterification (condensation)</b> — with carboxylic acids (conc. H₂SO₄ catalyst) to esters",
           "<b>Substitution</b> — to halogenoalkanes (HX, PBr₃, PCl₅, SOCl₂)",
           "<b>Reaction with sodium metal</b> (redox / acid–metal) — to sodium alkoxide + H₂")
        + "<i>(Combustion is another reaction of alcohols.)</i>"), "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q4", im(pdfimg('al', 1, 2)),
    ans("<b>1.</b> Nucleophilic <b>substitution</b> (–OH replaced by –Br).<br>"
        "<b>2.</b> Two reagents (at least):" + tab(["reagent", "by-products", "conditions"], [
            ("HBr (made in situ from NaBr + conc. H₂SO₄)", "H₂O (and NaHSO₄)", "heat under reflux"),
            ("PBr₃ (or red phosphorus + Br₂, which forms PBr₃)", "H₃PO₃ (phosphorous acid)", "room temperature / gentle warming")])),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q5", im(pdfimg('al', 2, 1)),
    ans("<b>1.</b> Dehydration (elimination of water).<br>"
        "<b>2.</b> Concentrated sulfuric acid, conc. H₂SO₄ (or concentrated H₃PO₄); alternatively hot Al₂O₃ with ethanol vapour.<br>"
        "<b>3.</b> Heat to about 170 °C (high temperature).<br>"
        "<b>4.</b> Other product: water, H₂O:  CH₃CH₂OH → CH₂=CH₂ + H₂O"),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q6", im(pdfimg('al', 2, 2)),
    ans("<b>1.</b> Redox (reaction of an alcohol with a reactive metal; acid–metal type).<br>"
        "<b>2.</b> X = sodium ethoxide, CH₃CH₂ONa.<br>"
        "<b>3.</b> Room temperature (dry alcohol).<br>"
        "<b>4.</b> Other product: hydrogen gas, H₂:  2CH₃CH₂OH + 2Na → 2CH₃CH₂ONa + H₂<br>"
        "<b>5.</b> Effervescence/fizzing (bubbles of H₂ — burns with a squeaky pop); the sodium dissolves."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q7", im(pdfimg('al', 3, 1)),
    ans("The skeletal alcohol is <b>butan-2-ol</b>. Dehydration (conc. H₂SO₄, heat) can remove H from either neighbouring carbon:"
        + row(but1ene, but2(False), but2(True))
        + "<b>X1</b> = but-1-ene, CH₂=CHCH₂CH₃ &nbsp;|&nbsp; <b>X2</b> = but-2-ene, CH₃CH=CHCH₃ (exists as <i>E</i> and <i>Z</i> isomers)."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q8", im(pdfimg('al', 3, 2)),
    ans("<b>1.</b> Combustion (complete combustion — oxidation).<br>"
        "<b>2.</b> C₅H₁₂O + <b>7½</b>O₂ → <b>5</b>CO₂ + <b>6</b>H₂O &nbsp;→ &nbsp;<b>X = 7½ (15/2)</b>, <b>Y = 5</b>, <b>Z = 6</b> "
        "<i>(or ×2: 2C₅H₁₂O + 15O₂ → 10CO₂ + 12H₂O)</i>"),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q9", im(pdfimg('al', 3, 3)),
    ans(row(ethanal)
        + "<b>1.</b> (Partial) oxidation — primary alcohol → aldehyde.<br>"
        "<b>2.</b> Acidified potassium dichromate(VI), K₂Cr₂O₇/H₂SO₄ (or acidified KMnO₄).<br>"
        "<b>3.</b> Heat and <u>distil off the ethanal immediately</u> as it forms (otherwise it is oxidised further to ethanoic acid).<br>"
        "<b>4.</b> Other products: water (and Cr³⁺ ions):  CH₃CH₂OH + [O] → CH₃CHO + H₂O<br>"
        "<b>5.</b> Orange dichromate solution turns <b>green</b>."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q10", im(pdfimg('al', 4, 1)),
    ans(row(propanone)
        + "<b>1.</b> Oxidation — secondary alcohol → ketone.<br>"
        "<b>2.</b> Acidified potassium dichromate(VI), K₂Cr₂O₇/H₂SO₄.<br>"
        "<b>3.</b> Heat under reflux.<br>"
        "<b>4.</b> Other product: water (H₂O):  CH₃CH(OH)CH₃ + [O] → CH₃COCH₃ + H₂O<br>"
        "<b>5.</b> Orange → green."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q11", im(pdfimg('al', 4, 2)),
    ans("<b>No reaction.</b> The skeletal alcohol is 2-methylpropan-2-ol, a <b>tertiary</b> alcohol: the carbon bonded to OH has no hydrogen atom, so it cannot be oxidised. "
        "The purple KMnO₄ stays purple (no colour change)."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q12", "<p>What is the general formula of carboxylic acids?</p>",
    ans("C<sub>n</sub>H<sub>2n+1</sub>COOH &nbsp;(or C<sub>n</sub>H<sub>2n</sub>O<sub>2</sub>; RCOOH)."), "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q13", "<p>Why are carboxylic acids called weak acids?</p>",
    ans("They are only <b>partially dissociated</b> (ionised) in water: RCOOH ⇌ RCOO⁻ + H⁺; the equilibrium lies well to the left, so the H⁺ concentration is low."),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q14", im(pdfimg('al', 5, 1)),
    ans(row(na_prop)
        + tab(["", "reaction", "A / B / C", "other products", "observation"], [
            ("1", "propanoic acid + Na", "A = sodium propanoate, CH₃CH₂COONa", "H₂", "effervescence (H₂), Na dissolves"),
            ("2", "propanoic acid + NaOH", "B = sodium propanoate", "H₂O", "no visible change (heat released)"),
            ("3", "propanoic acid + Na₂CO₃", "C = sodium propanoate", "H₂O and CO₂", "effervescence (CO₂ turns limewater milky)")])
        + "<b>1.</b> Reaction 1 is a redox (acid + metal) reaction; reactions 2 and 3 are acid–base (neutralisation) reactions.<br>"
        "<i>Equations:</i> 2CH₃CH₂COOH + 2Na → 2CH₃CH₂COONa + H₂ &nbsp;|&nbsp; CH₃CH₂COOH + NaOH → CH₃CH₂COONa + H₂O &nbsp;|&nbsp; 2CH₃CH₂COOH + Na₂CO₃ → 2CH₃CH₂COONa + H₂O + CO₂"),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q15", im(pdfimg('al', 5, 2)),
    ans(row(propan1ol)
        + "<b>1.</b> Reduction.<br>"
        "<b>2.</b> X = LiAlH₄ (lithium aluminium hydride) in dry ether.<br>"
        "<b>3.</b> Room temperature (dry ether), followed by addition of dilute acid/water.<br>"
        "<b>4.</b> Other product: water, H₂O:  CH₃CH₂COOH + 4[H] → CH₃CH₂CH₂OH + H₂O"),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q16", "<p>Draw these two esters:</p><ol type='a'><li>Propyl ethanoate</li><li>Ethyl propanoate</li></ol>",
    ans(row(pe, ep)
        + "a) propyl ethanoate, CH₃COOCH₂CH₂CH₃ &nbsp;|&nbsp; b) ethyl propanoate, CH₃CH₂COOCH₂CH₃<br>"
        "<i>Naming: the first word comes from the alcohol (alkyl group), the second from the acid (–oic acid → –oate).</i>"),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q17", im(pdfimg('al', 6, 1)),
    ans("<b>1.</b> The ester is <b>propyl propanoate</b> (CH₃CH₂COOCH₂CH₂CH₃)." + row(pp)
        + "<b>2.</b> Acid hydrolysis: reagent dilute H₂SO₄ (or HCl), heat under reflux (reversible) → <b>propanoic acid + propan-1-ol</b>:" + row(propanoic, propan1ol)
        + "<b>3.</b> Alkali hydrolysis: NaOH(aq), heat under reflux (goes to completion) → <b>sodium propanoate + propan-1-ol</b>:" + row(na_prop, propan1ol)),
    "Alcohols, Acids and Esters Worksheet"))

ITEMS.append(item("struct", "Q18", "<p>Name this compound and write its structural and molecular formula.</p>" + im(pdfimg('al', 6, 2)),
    ans(row(pp)
        + "<b>Name:</b> propyl propanoate &nbsp;|&nbsp; <b>Structural formula:</b> CH₃CH₂COOCH₂CH₂CH₃ &nbsp;|&nbsp; <b>Molecular formula:</b> C₆H₁₂O₂<br>"
        "<i>The acyl part (CH₃CH₂–CO–) has 3 carbons = propanoate; the –O–CH₂CH₂CH₃ part is propyl.</i>"),
    "Alcohols, Acids and Esters Worksheet"))
