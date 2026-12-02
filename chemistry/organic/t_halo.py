from common import *

TITLE = "Halogenoalkanes"
SUB = "Nucleophilic substitution, elimination, mechanisms and tests"

ITEMS = []


def dichloroethane():
    def f(s):
        at = [[0, DY, ""], [DX, 0, ""], [DX, -L, "Cl"], [2 * DX, DY, "Cl"]]
        s.mol(at, [(0, 1, 1), (1, 2, 1), (1, 3, 1)])
    return custom("dce", f, caption="1,1-dichloroethane")


ITEMS.append(item("struct", "Q1", "<p>Draw 1,1-dichloroethane.</p>",
    ans(row(dichloroethane()) + "Formula: CH₃CHCl₂ (both Cl atoms on carbon 1)."), "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q2", "<p>List down all reactions of halogenoalkanes.</p>",
    ans(tab(["reaction", "reagent", "conditions", "product"], [
        ("nucleophilic substitution (hydrolysis)", "NaOH(aq) or KOH(aq) <i>(water, slowly)</i>", "heat under reflux", "alcohol"),
        ("nucleophilic substitution", "KCN or NaCN in ethanol", "heat under reflux", "nitrile (one extra carbon)"),
        ("nucleophilic substitution", "excess concentrated NH₃ in ethanol", "heat in a sealed tube", "primary amine"),
        ("elimination", "NaOH or KOH in ethanol (ethanolic)", "heat under reflux", "alkene (+ NaX + H₂O)"),
        ("test for the halogen", "acidified AgNO₃(aq) after hydrolysis", "warm", "precipitate of AgX")])),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q3", im(pdfimg('h1', 1, 1)),
    ans("<b>1.</b> Nucleophilic substitution (hydrolysis): CH₃CH₂CH₂Br + OH⁻ → CH₃CH₂CH₂OH + Br⁻<br>"
        "<b>2.</b> Reagents: aqueous sodium hydroxide, NaOH(aq) (or KOH(aq)), or water. <b>NaOH(aq) makes the reaction faster</b> (OH⁻ is a stronger nucleophile than H₂O).<br>"
        "<b>3.</b> Conditions: heat under reflux."),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q4",
    "<p>What test is used for halide ions (chloride, bromide and iodide ions) and what are the positive results for the test (what colour change?).</p>",
    ans("Add dilute nitric acid (to remove carbonate/hydroxide), then add <b>aqueous silver nitrate, AgNO₃(aq)</b>. "
        "<i>(For a halogenoalkane, first warm with NaOH(aq) to release the halide ion, then acidify with HNO₃ before adding AgNO₃.)</i>"
        + tab(["halide ion", "precipitate", "colour", "solubility in NH₃(aq)"], [
            ("Cl⁻", "AgCl", "white", "soluble in dilute NH₃(aq)"),
            ("Br⁻", "AgBr", "cream", "soluble in concentrated NH₃(aq)"),
            ("I⁻", "AgI", "yellow", "insoluble in concentrated NH₃(aq)")])),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q5", im(pdfimg('h1', 1, 2)),
    ans("<b>1.</b> Elimination (of HCl).<br>"
        "<b>2.</b> Ethanolic (alcoholic) sodium hydroxide or potassium hydroxide, NaOH/KOH dissolved in ethanol.<br>"
        "<b>3.</b> Heat under reflux.<br>"
        "<b>4.</b> Other products: sodium chloride (NaCl) and water (H₂O):  CH₃CH₂Cl + NaOH → CH₂=CH₂ + NaCl + H₂O"),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q6", im(pdfimg('h1', 2, 1)),
    ans("<b>X = CH₃CH₂CN</b> (propanenitrile).<br>"
        "<b>1.</b> A: nucleophilic substitution &nbsp;|&nbsp; B: (acid) hydrolysis.<br>"
        "<b>2.</b> A: KCN (or NaCN) in ethanol &nbsp;|&nbsp; B: dilute HCl or dilute H₂SO₄ (aq).<br>"
        "<b>3.</b> A: heat under reflux &nbsp;|&nbsp; B: heat under reflux.<br>"
        "<b>4.</b> Other product of A: potassium chloride, KCl:  CH₃CH₂Cl + KCN → CH₃CH₂CN + KCl"),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q7", im(pdfimg('h1', 2, 2)),
    ans("<b>X = CH₃CH₂NH₂</b> (ethylamine).<br>"
        "<b>1.</b> Nucleophilic substitution.<br>"
        "<b>2.</b> Excess ammonia, NH₃ (concentrated, dissolved in ethanol) is the nucleophile.<br>"
        "<b>3.</b> Heat in a sealed tube (under pressure) — excess NH₃ stops further substitution.<br>"
        "<b>4.</b> Other product: hydrogen bromide, HBr (which reacts with excess NH₃ to give NH₄Br):  CH₃CH₂Br + 2NH₃ → CH₃CH₂NH₂ + NH₄Br"),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q8", "<p>What are the 2 substitution mechanisms for nucleophilic substitution, and when does each take place?</p>",
    ans(tab(["mechanism", "when it takes place", "features"], [
        ("S<sub>N</sub>2", "primary halogenoalkanes (secondary: mixture)", "one step; the nucleophile attacks the C bonded to the halogen from the opposite side as the C–X bond breaks; one transition state; rate depends on both reactants"),
        ("S<sub>N</sub>1", "tertiary halogenoalkanes (secondary: mixture)", "two steps; the C–X bond breaks first (slow) giving a carbocation, then the nucleophile attacks; rate depends only on the halogenoalkane")])),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q9", "<p>What carbocation is more stable (primary, secondary or tertiary) and why?</p>",
    ans("The <b>tertiary</b> carbocation is the most stable (tertiary &gt; secondary &gt; primary). It has three alkyl groups bonded to C⁺; "
        "alkyl groups have a positive inductive effect (+I) so they push electron density towards the positive carbon and help to spread/stabilise the charge. "
        "More alkyl groups give a more stable carbocation."),
    "Halogenoalkanes Worksheet 1"))

ITEMS.append(item("struct", "Q10", "<p>What are 2 problems associated with the usage of halogenoalkanes?</p>",
    ans(ul("<b>Ozone depletion:</b> CFCs (chlorofluorocarbons) are broken down by UV in the stratosphere (C–Cl bond breaks) to give chlorine radicals, Cl•, which catalyse the destruction of the ozone layer.",
           "<b>Toxicity / persistence:</b> many halogenoalkanes are toxic, non-biodegradable and persist/accumulate in the environment and in living things (e.g. some solvents and pesticides).")),
    "Halogenoalkanes Worksheet 1"))

# ----------------------------------------------- worksheet 2
ITEMS.append(item("struct", "Q11", im(pdfimg('h2', 1, 1)),
    ans("<b>step 1:</b> any one of PCl₅ (room temperature), PCl₃, SOCl₂, or concentrated HCl with ZnCl₂ (or NaCl + concentrated H₂SO₄ to generate HCl) — CH₃OH → CH₃Cl.<br>"
        "<b>step 2:</b> KCN (or NaCN) in ethanol, heat under reflux — CH₃Cl → CH₃CN (nucleophilic substitution)."),
    "Halogenoalkanes Worksheet 2 — Qn1"))

ITEMS.append(item("struct", "Q12", im(pdfimg('h2', 2, 1)),
    ans("<b>(c)(i)</b> KCN (potassium cyanide) in ethanol and heat (under reflux).<br>"
        "<b>(c)(ii)</b> (Acid) hydrolysis.<br>"
        "<b>(c)(iii)</b> HOCH₂CH₂CN + 2H₂O + HCl → HOCH₂CH₂COOH + NH₄Cl"),
    "9701/23/MJ/25 (Halogenoalkanes Worksheet 2 — Qn3)"))

hbr_mech = m_propene_hbr()
ITEMS.append(item("struct", "Q13", im(pdfimg('h2', 3, 1)),
    ans("<b>(a)(i)</b> An addition reaction is one in which two (or more) reactants/molecules react to form (only) one product.<br>"
        "<b>(a)(ii)</b> Electrophilic addition of HBr to propene:" + '<div class="scene">' + hbr_mech.svg() + '</div>'
        + "<i>M1: arrow from C=C to H (of HBr); M2: arrow from the H–Br bond to Br, with the dipole Hᵟ⁺–Brᵟ⁻ shown; M3: correct (secondary) carbocation; M4: arrow from a lone pair on Br⁻ to C⁺.</i><br>"
        "<b>(a)(iii)</b> 2-bromopropane is formed from the <u>more stable carbocation</u> (secondary, CH₃C⁺HCH₃) — the positive inductive effect of <u>two</u> methyl groups stabilises it more than the single ethyl group in the primary carbocation that would give 1-bromopropane."),
    "9701/22/MJ/25 (Halogenoalkanes Worksheet 2 — Qn4)"))

pa = sk("ibr1", 3, labels={2: "Br"}, subs={1: [("u", "I", 1)]}, caption="2-iodo-1-bromopropane")
pb = sk("ibr2", 3, labels={2: "I"}, subs={1: [("u", "Br", 1)]}, caption="2-bromo-1-iodopropane")
ITEMS.append(item("struct", "Q14", im(pdfimg('h2', 4, 1)),
    ans("<b>(d)(i)</b> Instantaneous dipole–induced dipole (London / dispersion) forces <b>and</b> permanent dipole–permanent dipole forces (IBr is polar).<br>"
        "<b>(d)(ii)</b> Electrophilic addition.<br>"
        "<b>(d)(iii)</b> The two structural isomers formed:" + row(pa, pb)
        + "<b>(d)(iv)</b> Positional (regio-) isomerism.<br>"
        "<b>(d)(v)</b> • the secondary carbocation (CH₃C⁺HCH₂I) is more stable, so the major product is preferred; "
        "• the electrophile (Iᵟ⁺) attacks first, so I ends up on the carbon that gets the Br; • I and Br have different electronegativities, so IBr is polar and the addition is not random."),
    "9701/22/FM/25 (Halogenoalkanes Worksheet 2 — Qn5)"))

ITEMS.append(item("struct", "Q15", im(pdfimg('h2', 5, 1)),
    ans("<b>(a)</b> Cold, dilute (acidified) KMnO₄ (potassium manganate(VII)) — gives the diol R.<br>"
        "<b>(b)(i)</b> step 1: Br₂ (in the dark / at room temperature, e.g. in an inert solvent) &nbsp;|&nbsp; step 2: NaOH(aq), heat.<br>"
        "<b>(b)(ii)</b> Electrophilic addition."),
    "9701/23/MJ/24 (Halogenoalkanes Worksheet 2 — Qn6)"))


def orbitals():
    def sig(s):
        s.ell(-19, 0, 26, 15); s.ell(19, 0, 26, 15)
        s.dots(-19, 0, 1); s.dots(19, 0, 1)
        s.text(0, 44, "σ bond: head-on overlap of orbitals", 15, sub=False)

    def pi(s):
        for x in (-16, 16):
            s.ell(x, -22, 11, 20); s.ell(x, 22, 11, 20)
        s.line((-34, 0), (34, 0), 1.6)
        s.text(0, 68, "π bond: sideways overlap of two p orbitals", 15, sub=False)
    return row(custom("sig", sig), custom("pi", pi))


mp2 = m_mp2_hbr()
ITEMS.append(item("struct", "Q16", im(pdfimg('h2', 6, 1)),
    ans("<b>(a)</b> A covalent bond is the (electrostatic) attraction between the nuclei of two atoms and a shared pair of electrons.<br>"
        "<b>(b)(i)</b> sp² hybridised.<br>"
        "<b>(b)(ii)</b> Orbital overlap:" + orbitals()
        + "<b>(c)(i)</b> The electrons in the π bond are further from the two nuclei (and more exposed) than the σ-bond electrons, so the π bond is weaker and is the one that breaks.<br>"
        "<b>(c)(ii)</b> Electrophilic addition of HBr to 2-methylpropene (major product: 2-bromo-2-methylpropane, via the tertiary carbocation):"
        + '<div class="scene">' + mp2.svg() + '</div>'),
    "9701/21/MJ/24 (Halogenoalkanes Worksheet 2 — Qn7)"))
