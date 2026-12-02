from common import *

TITLE = "Hydrocarbons"
SUB = "Alkanes, alkenes, free-radical substitution, electrophilic addition, polymers"

ITEMS = []

# ---------- Q1 (alkanes/alkenes + bromine)
ethene_br2 = scene("ethBr2", lambda _: None)  # placeholder (overwritten below)
s = m_ethene_br2()
ethene_br2 = '<div class="scene">' + s.svg() + '</div>'

pvc = sk("pvc", 8, subs={2: [("d", "Cl", 1)], 4: [("d", "Cl", 1)], 6: [("d", "Cl", 1)]}, caption="PVC (3 repeat units)")

ITEMS.append(item("struct", "Q1",
    im(pdfimg('hy', 1, 1)) + im(pdfimg('hy', 2, 1)) + im(pdfimg('hy', 2, 2)),
    ans("<b>(a)</b> Bromine (orange/brown) is <u>decolourised</u> by an alkene quickly at room temperature because the alkene contains a C=C double (π) bond; "
        "an alkane has no π bond and reacts only slowly, in UV light, so it does not decolourise bromine in the dark.<br>"
        "<b>(b)(i)</b> UV light (sunlight) / high temperature.<br>"
        "<b>(b)(ii)</b> Free-radical substitution.<br>"
        "<b>(b)(iii)</b> Termination: •C₂H₅ + •C₂H₅ → C₄H₁₀<br>"
        "<b>(b)(iv)</b> Propagation: C₂H₅Br + Br• → •C₂H₄Br + HBr &nbsp;<i>(or: •C₂H₄Br + Br₂ → C₂H₄Br₂ + Br•)</i><br>"
        "<b>(c)(i)</b> Electrophilic addition.<br>"
        "<b>(c)(ii)</b> Mechanism (curly arrows show movement of electron pairs; the dipole on Br–Br is induced by the C=C):" + ethene_br2
        + "<i>Arrow 1: from the C=C π bond to Brᵟ⁺; arrow 2: from the Br–Br bond to Brᵟ⁻. A carbocation intermediate forms, then a lone pair on Br⁻ attacks C⁺ giving 1,2-dibromoethane.</i><br>"
        "<b>(d)</b> PVC — poly(chloroethene), three repeat units (–CH₂–CHCl–)₃:" + row(pvc)),
    "Hydrocarbons Worksheet"))

# ---------- Q2 (crude oil)
ITEMS.append(item("struct", "Q2", im(pdfimg('hy', 3, 1)) + im(pdfimg('hy', 3, 2)),
    ans("<b>(a)</b> physical process: <u>fractional distillation</u> &nbsp;|&nbsp; chemical process: <u>cracking</u> (thermal/catalytic)<br>"
        "<b>(b)(i)</b> Alkanes are unreactive because they have strong C–C and C–H bonds (high bond energies) and these bonds are non-polar "
        "(C and H have very similar electronegativities), so they are not attacked by nucleophiles/electrophiles.<br>"
        "<b>(b)(ii)</b> ethane: 109.5° &nbsp;|&nbsp; ethene: 120°<br>"
        "<b>(b)(iii)</b> ethane: tetrahedral &nbsp;|&nbsp; ethene: trigonal planar<br>"
        "<b>(b)(iv)</b> Each carbon in ethane has four σ bonds (4 bonding regions); each carbon in ethene has three σ bonds and one π bond (3 bonding regions about each carbon), so the shapes differ.<br>"
        "<b>(c)(i)</b> Free-radical substitution:<br>"
        "&nbsp;&nbsp;<b>Initiation:</b> Cl₂ → 2Cl• &nbsp;(UV light)<br>"
        "&nbsp;&nbsp;<b>Propagation:</b> C₂H₆ + Cl• → •C₂H₅ + HCl<br>"
        "&nbsp;&nbsp;<b>Propagation:</b> •C₂H₅ + Cl₂ → C₂H₅Cl + Cl•<br>"
        "&nbsp;&nbsp;<b>Termination:</b> •C₂H₅ + Cl• → C₂H₅Cl<br>"
        "<b>(c)(ii)</b> By-product butane (termination): •C₂H₅ + •C₂H₅ → C₄H₁₀"),
    "Hydrocarbons Worksheet"))

# ---------- Q3 (H = (CH3)2C=C(CH3)CH2OH)
diol = sk("diol", 5, labels={4: "OH"}, subs={1: [("u", "OH", 1), ("d", "C", 1)], 2: [("d", "OH", 1), ("u", "C", 1)]}, caption="diol")
propanone = sk("propanone", 3, subs={1: [("u", "O", 2)]}, caption="propanone")
pyruvic = sk("pyruvic", 4, labels={3: "OH"}, subs={1: [("u", "O", 2)], 2: [("d", "O", 2)]}, caption="2-oxopropanoic acid")


def mech_H():
    return m_h_br2()


def enantiomers():
    def one(key, wedge_ch3):
        def f(s):
            s.text(0, -26, "CH2OH", 18)
            s.line((0, -17), (0, -4))
            s.line((-4, 2), (-26, 14))
            s.line((-31, 18), (-31, 50)); s.text(-31, 66, "Br", 18)
            s.line((-31, 18), (-60, 2)); s.line((-31, 18), (-58, 36))
            if wedge_ch3:
                s.wedge((4, 2), (38, -10)); s.text(52, -4, "CH3", 16)
                s.dash((4, 4), (36, 28)); s.text(46, 40, "Br", 18)
            else:
                s.dash((4, 2), (38, -10)); s.text(52, -4, "CH3", 16)
                s.wedge((4, 4), (36, 28)); s.text(46, 40, "Br", 18)
        return custom(key, f, caption="J — enantiomer " + ("1" if wedge_ch3 else "2"))
    return row(one("enJ1", True), one("enJ2", False))


ITEMS.append(item("struct", "Q3", im(pdfimg('hy', 4, 1)) + im(pdfimg('hy', 4, 2)) + im(pdfimg('hy', 5, 1)),
    ans("<b>(a)(i)</b> Cold, dilute, acidified KMnO₄ (mild oxidation of C=C) gives a <b>diol</b>:" + row(diol)
        + "<b>(a)(ii)</b> Hot, concentrated, acidified KMnO₄ <u>breaks the C=C</u>: each carbon becomes C=O (ketone / carboxylic acid):" + row(propanone, pyruvic)
        + "<b>(b)(i)</b> Electrophilic addition of Br₂ to H:" + '<div class="scene">' + mech_H().svg() + '</div>'
        + "<i>M1: two curly arrows (C=C → Brᵟ⁺ and Br–Br → Brᵟ⁻); M2: correct intermediate (carbocation); M3: lone pair on Br⁻ → C⁺.</i><br>"
        "<b>(b)(ii)</b> The dipole on the bromine molecule is <u>induced</u> by the electron-rich C=C π bond (it repels the electrons of the Br–Br bond), making the nearer Br δ+ and the further Br δ−.<br>"
        "<b>(b)(iii)</b> J shows <b>optical isomerism</b> (it has a chiral carbon).<br>"
        "<b>(b)(iv)</b> The two isomers of J are non-superimposable mirror images (enantiomers):" + enantiomers()),
    "Hydrocarbons Worksheet"))

# ---------- Q4 (d) but-1-ene + HCl
ITEMS.append(item("struct", "Q4", im(pdfimg('hy', 6, 1)),
    ans("<b>(d)(i)</b> Stereoisomers are compounds with the <u>same structural formula</u> but a <u>different arrangement of atoms in space</u>.<br>"
        "<b>(d)(ii)</b> But-1-ene does not show stereoisomerism because (1) one carbon of the C=C (the =CH₂ end) has two identical groups (two H atoms), so there is no E/Z isomerism; "
        "(2) it has no chiral carbon (mirror images are superimposable).<br>"
        "<b>(d)(iii)</b> X = 2-chlorobutane &nbsp;|&nbsp; Y = 1-chlorobutane<br>"
        "<b>(d)(iv)</b> Optical isomerism (enantiomers): X has a chiral carbon (C2 is bonded to H, Cl, CH₃ and C₂H₅)."),
    "Hydrocarbons Worksheet — part (d)"))

# ---------- free-radical practice (Organic Worksheet 2)
ITEMS.append(item("struct", "Q5", im(pdfimg('oc2', 3, 1)),
    ans("<b>(b)(i)</b> A free radical is a species with an <u>unpaired electron</u>.<br>"
        "<b>(b)(ii)</b> UV light (ultraviolet radiation / sunlight).<br>"
        "<b>(b)(iii)</b> Propagation steps: <b>1</b> Cl• + C₂H₆ → •C₂H₅ + HCl &nbsp;&nbsp; <b>2</b> •C₂H₅ + Cl₂ → C₂H₅Cl + Cl•"),
    "Organic Worksheet 2 — Question 1(b)"))

ITEMS.append(item("struct", "Q6", im(pdfimg('oc2', 3, 2)),
    ans("<b>(d)(i)</b> UV light (sunlight).<br>"
        "<b>(d)(ii)</b> Table 3.2:" + tab(["name of step", "equation"], [
            ("initiation", "Cl₂ → 2Cl•"),
            ("propagation", "CH₂Cl₂ + Cl• → •CHCl₂ + HCl"),
            ("termination", "•CHCl₂ + Cl• → CHCl₃")])),
    "Organic Worksheet 2 — Question 2(d)"))

ITEMS.append(item("struct", "Q7", im(pdfimg('oc2', 5, 1)) + im(pdfimg('oc2', 6, 1)),
    ans("<b>(a)(i)</b> Aluminium oxide (Al₂O₃) — or zeolite / silicon dioxide — heated as a catalyst with the long-chain hydrocarbons (catalytic cracking) at high temperature.<br>"
        "<b>(b)(i)</b> Nickel (Ni) catalyst for C₄H₈ + H₂ → C₄H₁₀ <i>(platinum or palladium also accepted)</i>."),
    "9701/23/MJ/25 — Question 3"))
