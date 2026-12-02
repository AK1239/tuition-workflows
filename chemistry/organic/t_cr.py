from common import *

TITLE = "Complete Organic Revision"
SUB = "Mixed past-paper questions covering the whole organic syllabus"

ITEMS = []

# ================= MCQ : 9701/11/ON/23 (images pages 1-7)
ITEMS.append(item("mcq", "Set A", cr(1) + cr(2) + cr(3) + "<img class=\"qi\" src=\"crops/cr4_trim.png\">" + cr(5) + cr(6) + cr(7),
    ans("<b>Official mark-scheme answers</b> with working:" + mcq_key([
        ("25", "B", "hexamine = C₆H₁₂N₄ (6 CH₂ + 4 N) ⇒ empirical formula C₃H₆N₂."),
        ("26", "B", "two chiral carbons: the CH bearing NH₂ and the CH bearing NH, C₆H₅CH₂ and CO₂CH₃."),
        ("27", "D", "HC≡C–CH₂–CH₂–CH=C(CH₃)₂: 19 σ bonds and 3 π bonds (2 in C≡C, 1 in C=C)."),
        ("28", "D", "cracking C₁₇H₃₆ gives an alkane + an alkene; C₁₆H₃₄ would require a CH₂ fragment, so it is the least likely."),
        ("29", "D", "needs an alkene of M<sub>r</sub> 84 (C₆H₁₂) that adds HBr: 84 + 80.9 = 164.9; cyclohexane does not react and the ketone does not add HBr; D is the C₆H₁₂ alkene."),
        ("30", "B", "hot concentrated KMnO₄ cleaves every C=C; a ketone group is formed where a C=C carbon carries two carbon groups. Counting the fragments: 2 ring-end fragments + 4 CH₃COCOOH = <b>6</b> product molecules with a ketone group."),
        ("31", "D", "the first step is nucleophilic <b>substitution</b> of Cl by OH (CH₃CH₂CHCl(OH) then loses HCl to give propanal)."),
        ("32", "D", "bromoethane + KCN → propanenitrile, then hydrolysis with dilute HCl → propanoic acid (HCN alone would not substitute)."),
        ("33", "D", "yellow precipitate with alkaline I₂ needs CH₃CH(OH)–: only structure D has this group."),
        ("34", "B", "the electron-donating (+I) ethyl group makes CH₃CH₂O⁻ a stronger base than OH⁻ (Na reacts faster with water, so A is wrong; the charge is not delocalised, so C is wrong; water is more acidic than ethanol, so D is wrong)."),
        ("35", "D", "dehydration with conc. H₂SO₄ removes OH and an adjacent H to give a ring C=C (alkene); structure D."),
        ("36", "D", "2,4-DNPH gives an orange precipitate only with aldehydes/ketones: D is a cyclic ketone (cyclohexanone)."),
        ("37", "C", "ethanal + HCN/CN⁻: <b>nucleophilic addition</b> giving CH₃CH(OH)CN = 2-hydroxypropanenitrile."),
        ("38", "C", "alkali hydrolysis of the cyclic ester X with NaOH(aq) opens the ring to give the sodium carboxylate (–COONa) and an alcohol (–OH)."),
        ("39", "C", "broad O–H (3200–3600), C–O (1040–1300) and no C=O ⇒ HOCH₂CH(OH)CH₂OH."),
        ("40", "A", "M+1 : M = 4 : 91 ⇒ 4.4 % ÷ 1.1 % = 4 carbons; J gives a carboxylic acid on oxidation so it is an aldehyde: butanal."),
    ])), "9701/11/ON/23"))

# ================= MCQ : 9701/11/MJ/23 (pages 8-12)
ITEMS.append(item("mcq", "Set B", cr(8) + cr(9) + cr(10) + cr(11) + cr(12),
    ans("<b>Official mark-scheme answers</b> (Q24 worked out; its mark scheme page is not in the worksheet):" + mcq_key([
        ("24", "C (9)", "tertiary C₇H₁₄O alcohols with a five-membered ring: 1-ethylcyclopentan-1-ol (1) + 1,2-dimethylcyclopentan-1-ol (2 chiral centres → 4) + 1,3-dimethylcyclopentan-1-ol (2 chiral centres → 4) = 9."),
        ("25", "B", "pentan-3-ol + conc. H₂SO₄ → pent-2-ene, which has E/Z stereoisomers (oxidation, esterification and HCl give no stereoisomers)."),
        ("26", "D", "C₃H₈O + 4½O₂ → 3CO₂ + 4H₂O: propan-1-ol (propane needs 5 O₂, propanoic acid 3½, propanone 4)."),
        ("27", "A", "C₄H₁₀ + Cl₂ → C₄H₉Cl + HCl is free-radical substitution (initiation, propagation, termination)."),
        ("28", "C", "14.3 % H ⇒ CₙH₂ₙ; 0.280 g reacts with 0.799 g Br₂ (0.005 mol) ⇒ M<sub>r</sub> = 56 = C₄H₈: but-1-ene, E-but-2-ene, Z-but-2-ene and 2-methylpropene = 4."),
        ("29", "A", "elimination to ethene needs NaOH in <b>ethanol</b> (substitution occurs in water)."),
        ("30", "C", "propan-1-ol → propene is dehydration."),
        ("31", "C", "2-chloro-2-methylpropane is a <b>tertiary</b> halogenoalkane and reacts mostly by S<sub>N</sub>1."),
        ("32", "C", "secondary C₅H₁₂O alcohols: pentan-2-ol, pentan-3-ol, 3-methylbutan-2-ol = 3."),
        ("33", "B", "2,4-DNPH confirms a carbonyl group but does not distinguish aldehydes from ketones (Fehling's/Tollens' do)."),
        ("34", "A", "CH₃COCH₂CH₂OH has CH₃CO– (positive iodoform test) and no chiral carbon."),
        ("35", "D", "reaction 1 oxidises only the CHO to COOH (Tollens', then HCl to free the acid); reaction 2 reduces both C=O groups to OH (NaBH₄)."),
        ("36", "A", "only A gives butanoic acid (sodium butanoate + acid); B (hydrolysis of a 5-carbon nitrile) gives pentanoic acid, and C and D both give propanoic acid."),
        ("37", "B", "hydrolysis gives 2-methylpropanoic acid + 2-methylpropan-1-ol; the acid is reduced to that alcohol."),
        ("38", "C", "Z is glycerol esterified with two ethanoate groups and one propanoate group: from CH₃CO₂H (X) and the monoester Y."),
        ("39", "D", "the repeat unit –CH₂–CH=CH–CH₂– comes from buta-1,3-diene, CH₂=CH–CH=CH₂."),
        ("40", "C", "CHBr₃ with ⁷⁹Br and ⁸¹Br: combinations 3×79, 2×79+81, 79+2×81, 3×81 = 4 peaks."),
    ])), "9701/11/MJ/23"))

# ================= structured: 9701/21/ON/23
glucose_ans = ans(
    "<b>(e)(i)</b> Table 3.1:" + tab(["type of alcohol group", "primary", "secondary", "tertiary"], [("number of groups", "<b>1</b>", "<b>4</b>", "<b>0</b>")])
    + "<b>(e)(ii)</b> Table 3.2:" + tab(["reagent and conditions", "observation with glucose"], [
        ("acidified KMnO₄(aq) and warm", "solution turns from purple to colourless"),
        ("Fehling's reagent and warm", "orange / red precipitate forms"),
        ("alkaline I₂(aq) and warm", "no reaction")])
    + "<b>(e)(iii)</b> Structural isomers are molecules with the <u>same molecular formula</u> but <u>different structural formulae</u>.")
ITEMS.append(item("struct", "Q1", cr(14), glucose_ans, "9701/21/ON/23 — Question 3(e)"))

dD = sk("crD", 4, {(0, 1)}, subs={2: [("d", "C", 1)]}, caption="D = 3-methylbut-1-ene")
dC = sk("crC", 4, {(1, 2)}, subs={1: [("u", "C", 1)]}, caption="C = 2-methylbut-2-ene")
dE = sk("crE", 4, subs={1: [("u", "C", 1), ("d", "Br", 1)]}, caption="E = 2-bromo-2-methylbutane")
dF = sk("crF", 4, subs={1: [("u", "Br", 1)], 2: [("d", "C", 1)]}, caption="F = 2-bromo-3-methylbutane")
dPos = sk("crPos", 4, {(0, 1)}, subs={1: [("u", "C", 1)]}, caption="2-methylbut-1-ene")
dRep = sk("crRep", 4, subs={1: [("u", "C", 1), ("d", "C", 1)], 2: [("d", "C", 1)]}, caption="repeat unit of poly(C)")
mechC = m_c_hbr()

ITEMS.append(item("struct", "Q2", cr(15) + cr(16) + cr(17) + cr(18),
    ans("<b>(a)(i)</b> D = <b>3-methylbut-1-ene</b>.<br>"
        "<b>(a)(ii)</b> One carbon of the C=C (in C: the =C(CH₃)₂ carbon; in D: the =CH₂ carbon) has two identical groups attached, so there is no cis/trans isomerism."
        + row(dD, dC)
        + "<b>(a)(iii)</b> A positional isomer (same C₅H₁₀, C=C in a different position):" + row(dPos)
        + "<b>(a)(iv)</b> D + H₂/Pt → (CH₃)₂CHCH₂CH₃ (2-methylbutane).<br>"
        "<b>(a)(v)</b> Repeat unit of the addition polymer of C:" + row(dRep)
        + "<b>(b)</b> M+1 : M = 2.7 : 48.7 ⇒ number of C atoms = (2.7 ÷ 48.7) × (100 ÷ 1.1) = 5.04 ≈ <b>5</b>; M<sub>r</sub> = 5 × 12 + 10 × 1 = <b>70</b> ✓ (C₅H₁₀).<br>"
        "<b>(c)(i)</b> Electrophilic addition of HBr to C (Markovnikov — the tertiary carbocation forms):" + '<div class="scene">' + mechC.svg() + '</div>'
        + "<i>Dipole Hᵟ⁺–Brᵟ⁻; arrow from C=C to H; arrow from H–Br bond to Br; tertiary carbocation intermediate; lone pair on Br⁻ → C⁺.</i><br>"
        "<b>(c)(ii)</b> F, the chiral bromoalkane formed from D (H adds to C1 giving the more stable secondary carbocation):" + row(dF)
        + "<b>(c)(iii)</b> C gives a <b>tertiary</b> carbocation (more stable) as the major route, whereas D gives a <b>secondary</b> carbocation (more stable than primary) as the major route; "
        "alkyl groups have a positive inductive effect (+I), so more alkyl groups stabilise the carbocation more; the more stable carbocation gives the major product, so the two alkenes give different major products (E and F).<br>"
        "<b>(d)</b> Table 4.1:" + tab(["reaction", "", "reagent and conditions"], [
            ("1", "C → E", "HBr(g)"),
            ("2", "E → J (2-methylbutan-2-ol)", "<b>NaOH(aq)</b>, heat"),
            ("3", "C → G + propanone (G = ethanoic acid)", "<b>hot, acidified, concentrated KMnO₄</b>"),
            ("4", "J + G → H (ester)", "<b>concentrated H₂SO₄</b> catalyst (and heat)")])),
    "9701/21/ON/23 — Question 4"))

# ================= structured: 9701/22/FM/23
butanal = None
mechB = nuc_add("crbut", build(4, subs={3: [("u", "O", 2)]}), 3, build(4, subs={3: [("u", "O", 1), ("d", "CN", 1)]}),
                build(4, subs={3: [("u", "OH", 1), ("d", "CN", 1)]}))


def circled():
    def f(s):
        a, bnd = build(5, labels={4: "CN"}, subs={3: [("u", "OH", 1)]})
        at = s.mol(a, bnd)
        s.ell(at[3][0], at[3][1], 16, 16, color="#c0392b", w=2.2)
    return custom("circ", f, caption="C — chiral carbon circled")


butanalD = sk("butanal", 4, subs={3: [("u", "O", 2)]}, caption="A = butanal")
meprop = sk("meprop", 3, subs={1: [("u", "C", 1)], 2: []}, caption="")
ITEMS.append(item("struct", "Q3", cr(21) + cr(22) + cr(23),
    ans("<b>(a)(i)</b> An addition reaction is one in which two (or more) reactants/molecules combine to form (only) <b>one product</b>.<br>"
        "<b>(a)(ii)</b> Positional isomerism.<br>"
        "<b>(a)(iii)</b> A = <b>butanal</b>:" + row(butanalD)
        + "<b>(a)(iv)</b> n(propene) = 5.00 × 10⁶ g ÷ 42.0; mass of A = 96 % × (5000 ÷ 42.0) × 72.0 = <b>8230 kg</b> (≈ 8229 kg).<br>"
        "<b>(b)(i)</b> Nucleophilic addition of HCN/CN⁻ to butanal (A):" + '<div class="scene">' + mechB.svg() + '</div>'
        + "<i>CN⁻ lone pair → C(δ+); C=O π electrons → O(δ−) giving the alkoxide intermediate; lone pair on O⁻ → H⁺ (from HCN/H₂O) to re-form the alcohol.</i><br>"
        "<b>(b)(ii)</b> Table 3.1:" + tab(["experiment", "reagents", "observation with B"], [
            ("1", "<b>acidified K₂Cr₂O₇</b> (heat)", "solution turns from orange to green"),
            ("2", "<b>Tollens' reagent</b> (warm)", "a silver mirror forms on the sides of the reaction vessel"),
            ("3", "Br₂(aq)", "<b>no reaction</b> (orange colour stays)")])
        + "<b>(b)(iii)</b> C₄H₈O + [O] → C₄H₈O₂<br>"
        "<b>(b)(iv)</b> The chiral centre is the carbon bonded to OH, CN, H and C₃H₇:" + row(circled())
        + "<b>(c)</b> alkane: <b>C₃H₈</b> (propane) &nbsp;|&nbsp; alcohols: <b>C₄H₁₀O</b> (butan-1-ol and 2-methylpropan-1-ol — isomers)."),
    "9701/22/FM/23 — Question 3"))

eBut2 = sk("e_but2", 4, {(1, 2)}, caption="E = but-2-ene")
rep2 = sk("rep_but2", 4, subs={1: [("u", "C", 1)], 2: [("d", "C", 1)]}, caption="repeat unit")
ITEMS.append(item("struct", "Q4", cr(24) + cr(25) + cr(26),
    ans("<b>(a)(i)</b> NaOH in ethanol (alcoholic NaOH / KOH) and heat under reflux — <b>elimination</b> of HBr from 2-bromobutane.<br>"
        "<b>(a)(ii)</b> One repeat unit of the addition polymer of E (but-2-ene):" + row(rep2)
        + "<b>(a)(iii)</b> CH₃CH(OH)CH₂CH₃ → CH₃CH=CHCH₃ + H₂O &nbsp;<i>(C₄H₁₀O → C₄H₈ + H₂O, Al₂O₃ catalyst, heat)</i><br>"
        "<b>(b)(i)</b> A <b>cream</b> (off-white) precipitate of AgBr forms.<br>"
        "<b>(b)(ii)</b> yellow precipitate = <b>CHI₃</b> (triiodomethane / iodoform); organic ion = <b>CH₃CH₂COO⁻</b> (propanoate) — F (butan-2-ol) is oxidised to the CH₃CO– compound.<br>"
        "<b>(c)(i)</b> Nucleophilic <b>substitution</b> (CN⁻ replaces Br).<br>"
        "<b>(c)(ii)</b> LiAlH₄ is a <b>reducing agent</b> (it reduces the C≡N to CH₂NH₂).<br>"
        "<b>(d)(i)</b> <b>G</b> — the absorption at 2200–2250 cm⁻¹ shows a C≡N bond (nitrile), found only in G.<br>"
        "<b>(d)(ii)</b> The M+2 peak of D has relative abundance <b>3.4</b>, because bromine has two isotopes, ⁷⁹Br and ⁸¹Br, in roughly <b>1 : 1</b> (50 : 50) ratio, so M and M+2 are about equal."),
    "9701/22/FM/23 — Question 4"))
