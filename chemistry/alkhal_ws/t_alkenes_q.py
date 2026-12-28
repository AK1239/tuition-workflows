from base import *

TITLE = "Alkenes"
SUB = "Electrophilic addition, carbocation stability, oxidation and isomerism"
ITEMS = []
MCQ_UNIT = "question"

G = 46.0
c, h = .87 * G, .5 * G


def m_propene_hi():
    alk = ({"C2": (0, 0, "C"), "m": (-c, -h, "CH3"), "h2": (-c, h, "H"), "C1": (G, 0, "C"), "h1a": (G + c, -h, "H"), "h1b": (G + c, h, "H")},
           [("C1", "C2", 2), ("C2", "m", 1), ("C2", "h2", 1), ("C1", "h1a", 1), ("C1", "h1b", 1)])
    base = {"C": (0, 0, "C"), "h": (-G, 0, "H"), "m1": (0, -G, "CH3"), "m2": (G, 0, "CH3")}
    bb = [("C", "h", 1), ("C", "m1", 1), ("C", "m2", 1)]
    prod = (dict(base, i=(0, G, "I")), bb + [("C", "i", 1)])
    return disp_add("propHI", alk, ("C1", "C2"), (base, bb), "C", (14, -15), prod, Y="H", X="I", nuc=(18, 76))


F = sk("F_bromo", 4, subs={1: [("u", "Br", 1)], 2: [("d", "C", 1)]}, caption="F: 2-bromo-3-methylbutane")
maj = sk("IBr_maj", 3, labels={0: "I"}, subs={1: [("u", "Br", 1)]}, caption="2-bromo-1-iodopropane (major)")
mino = sk("IBr_min", 3, labels={0: "Br"}, subs={1: [("u", "I", 1)]}, caption="1-bromo-2-iodopropane (minor)")

ITEMS.append(item("mcq", "1", q(1, w=74),
    ans("<b>Answer: A</b>.<br>"
        "Compound X is CH₃CH=C(C₂H₅)CH₂CH=CH₂. Two moles of HBr add across both C=C bonds, each by Markovnikov addition. "
        "At the first C=C, Br joins the carbon with the ethyl group (<b>tertiary</b> carbocation). "
        "At the terminal C=C, H adds to the CH₂ and Br joins the next carbon (<b>secondary</b> carbocation, not primary). "
        "Product: CH₃CH₂C(Br)(C₂H₅)CH₂CHBrCH₃.")))

ITEMS.append(item("mcq", "2", q(2, w=80),
    ans("<b>Answer: C</b> (methylpropene + bromine).<br>"
        "Methylpropene gives a <b>tertiary</b> carbocation: three alkyl groups donate electrons (positive inductive effect) and spread the positive charge. "
        "A and D give a secondary cation; B gives a primary cation.")))

ITEMS.append(item("mcq", "3", q(3, w=76),
    ans("<b>Answer: B</b> (2,5-dibromo-2-methylhexane).<br>"
        "At (CH₃)₂C=CH the Br joins C2 (tertiary carbocation). At CH=CH₂ the Br joins C5 (secondary carbocation).")))

ITEMS.append(item("struct", "Q1", q(9, w=76),
    ans("<b>(a)</b> Cold, dilute, acidified potassium manganate(VII) (KMnO₄ / H⁺).<br>"
        "<b>(b)(i)</b> step 1: Br₂ (liquid bromine, or bromine in an organic solvent) at room temperature.<br>"
        "step 2: NaOH(aq) (or KOH(aq)), heat under reflux.<br>"
        "<b>(b)(ii)</b> Electrophilic addition.")))

ITEMS.append(item("struct", "Q2", q(10, w=76),
    ans("<b>(c)(i)</b>" + SC(m_c_hbr())
        + "<i>Dipole Hᵟ⁺–Brᵟ⁻; curly arrow from C=C to H; curly arrow from the H–Br bond to Br; tertiary carbocation intermediate; "
          "curly arrow from a lone pair on Br⁻ to C⁺.</i>")))

ITEMS.append(item("struct", "!Question 2 (continued)", q(11, w=76),
    ans("<b>(c)(iii)</b> C forms a <b>tertiary</b> carbocation, but D forms a <b>secondary</b> carbocation. "
        "Alkyl groups have a positive inductive effect (electron-donating), so the tertiary carbocation (three alkyl groups) is more stable than the secondary one. "
        "The major product forms from the more stable carbocation: C gives E, 2-bromo-2-methylbutane; D gives 2-bromo-3-methylbutane." + row(F))))

ITEMS.append(item("struct", "Q3", q(12, w=76),
    ans("<b>(g)(i)</b> 2-iodopropane is the major product. "
        "It forms through the <b>secondary</b> carbocation (two alkyl groups, positive inductive effect), which is more stable than the primary carbocation that gives 1-iodopropane.<br>"
        "<b>(g)(ii)</b>" + SC(m_propene_hi())
        + "<i>Dipole Hᵟ⁺–Iᵟ⁻; curly arrow from C=C to H; curly arrow from the H–I bond to I; secondary carbocation; "
          "curly arrow from a lone pair on I⁻ to C⁺.</i>")))

ITEMS.append(item("struct", "Q4", q(8, w=72),
    ans("<b>(d)(i)</b> Instantaneous dipole–induced dipole (London dispersion) forces and permanent dipole–dipole forces.<br>"
        "<b>(d)(ii)</b> Electrophilic addition.<br>"
        "<b>(d)(iii)</b>" + row(maj, mino)
        + "<b>(d)(iv)</b> Positional isomerism.<br>"
        "<b>(d)(v)</b> Iᵟ⁺ adds first, giving either a secondary or a primary carbocation. The secondary carbocation is more stable (two alkyl groups, positive inductive effect), "
        "so it forms faster and more of it forms. Br⁻ then attacks it, so 2-bromo-1-iodopropane is the major product.")))

ITEMS.append(item("struct", "Q5", q(13, w=76),
    ans("<b>(d)(i)</b> Stereoisomers have the same structural formula (same atoms bonded in the same order) but a different arrangement of the atoms in space.<br>"
        "<b>(d)(ii)</b> 1. One carbon of the C=C carries two identical groups (two H atoms), so there is no cis–trans (E/Z) isomerism.<br>"
        "2. There is no chiral carbon (no carbon bonded to four different groups), so there is no optical isomerism.<br>"
        "<b>(d)(iii)</b> X: 2-chlorobutane &nbsp;&nbsp; Y: 1-chlorobutane<br>"
        "<b>(d)(iv)</b> Optical isomerism (enantiomers).")))
