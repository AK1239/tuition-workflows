from base import *

TITLE = "Carbocation Stability and Major Products"
SUB = "Markovnikov addition: the more stable carbocation gives the major product"
ITEMS = []
MCQ_UNIT = "question"


def m_propene_hi():
    G = 46.0
    c, h = .87 * G, .5 * G
    alk = ({"C2": (0, 0, "C"), "m": (-c, -h, "CH3"), "h2": (-c, h, "H"), "C1": (G, 0, "C"), "h1a": (G + c, -h, "H"), "h1b": (G + c, h, "H")},
           [("C1", "C2", 2), ("C2", "m", 1), ("C2", "h2", 1), ("C1", "h1a", 1), ("C1", "h1b", 1)])
    base = {"C": (0, 0, "C"), "h": (-G, 0, "H"), "m1": (0, -G, "CH3"), "m2": (G, 0, "CH3")}
    bb = [("C", "h", 1), ("C", "m1", 1), ("C", "m2", 1)]
    prod = (dict(base, i=(0, G, "I")), bb + [("C", "i", 1)])
    return disp_add("propHI", alk, ("C1", "C2"), (base, bb), "C", (14, -15), prod, Y="H", X="I", nuc=(18, 76))


F = sk("F_bromo", 4, subs={1: [("u", "Br", 1)], 2: [("d", "C", 1)]}, caption="F: 2-bromo-3-methylbutane")

ITEMS.append(item("mcq", "1", q(6, w=72),
    ans("<b>Answer: A</b> (3,6-dibromo-3-methylheptane).<br>"
        "At the more substituted C=C, Br⁻ joins the carbon with the CH₃ group (<b>tertiary</b> carbocation). "
        "At the end C=C, H adds to the CH₂ and Br joins the next carbon (<b>secondary</b> carbocation, not primary).")))

ITEMS.append(item("mcq", "2", q(7, w=76),
    ans("<b>Answer: C</b> (methylpropene + bromine).<br>"
        "Methylpropene gives a <b>tertiary</b> carbocation: three alkyl groups donate electrons (positive inductive effect). "
        "A and D give at best a secondary cation; B gives a primary cation.")))

ITEMS.append(item("mcq", "3", q(11),
    ans("<b>Answer: B</b> (2,5-dibromo-2-methylhexane).<br>"
        "At (CH₃)₂C=CH the Br joins C2 (tertiary carbocation). At CH=CH₂ the Br joins C5 (secondary carbocation).")))

ITEMS.append(item("struct", "Q1", q("9a", w=74),
    ans("<b>(c)(i)</b>" + SC(m_c_hbr())
        + "<i>Dipole Hᵟ⁺–Brᵟ⁻; curly arrow from C=C to H; curly arrow from the H–Br bond to Br; tertiary carbocation intermediate; "
          "curly arrow from a lone pair on Br⁻ to C⁺.</i><br>")))

ITEMS.append(item("struct", "!Question 1 (continued)", q("9b", w=68),
    ans("<b>(c)(ii)</b>" + row(F))))

ITEMS.append(item("struct", "!Question 1 (continued)", q(12, w=78),
    ans("<b>(c)(iii)</b> C forms a <b>tertiary</b> carbocation, whereas D forms a <b>secondary</b> carbocation (each more stable than the alternative). "
          "The positive inductive effect of the alkyl groups stabilises the carbocation, and the more stable carbocation gives the major product.")))

ITEMS.append(item("struct", "!Question 2", q(13, w=74),
    ans("<b>(g)(i)</b> <b>2-iodopropane</b> is the major product. It forms through the secondary carbocation, which is more stable than the primary one "
        "because two alkyl groups give a greater positive inductive effect.<br>"
        "<b>(g)(ii)</b>" + SC(m_propene_hi()))))

ITEMS.append(item("struct", "!Question 3", q(5, w=74),
    ans("<b>(d)(i)</b> Molecules with the same molecular formula and the same structural formula (atoms bonded in the same order) "
        "but a different arrangement of atoms in space.<br>"
        "<b>(d)(ii)</b> 1. One carbon of the C=C has two identical atoms (two H atoms) attached, so there is no cis/trans (geometrical) isomerism.<br>"
        "2. It has no chiral carbon (no carbon with four different groups), so there is no optical isomerism.<br>"
        "<b>(d)(iii)</b> X: 2-chlorobutane &nbsp;|&nbsp; Y: 1-chlorobutane<br>"
        "<b>(d)(iv)</b> Optical isomerism.")))
