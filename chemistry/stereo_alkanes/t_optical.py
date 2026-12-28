from sa import *
import figs2

TITLE = "Stereoisomerism: Optical Isomerism"
SUB = "Chiral carbon atoms and non-superimposable mirror images"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, dxim('alx', 14, crop=(0.39, 1.0)), "C",
    "1,2-dichloropropane, CH₃C*HClCH₂Cl, has a chiral carbon (H, Cl, CH₃, CH₂Cl). A, B and D have no chiral carbon and no <i>cis–trans</i> isomers.", "9701/12/MJ/25 · Q39"))
ITEMS.append(mcq(2, '<img class="qi" src="mj/q27.png" style="max-width:112mm">', "B",
    "pentan-2-ol is an alcohol (a functional group isomer of the ether X) and C2 is chiral (H, OH, CH₃, C₃H₇).",
    "9701/11/MJ/26 · Q27", figs2.fig_enantiomers().replace('class="scene"', 'class="scene" style="zoom:.8"')))
ITEMS.append(mcq(3, cr(1, crop=(0.345, 0.74)), "B",
    "<b>2</b> chiral carbons: the CH bonded to NH₂ and the CH bonded to NH, CO₂CH₃ and CH₂C₆H₅.", "9701/11/ON/23 · Q26"))
ITEMS.append(mcq(4, cr(10, crop=(0.625, 1.0)), "A",
    "CH₃COCH₂CH₂OH has the CH₃CO– group (yellow precipitate with alkaline I₂) and no chiral carbon. B and C have a chiral carbon; D has no CH₃CO– or CH₃CH(OH)– group.", "9701/11/MJ/23 · Q34"))
ITEMS.append(mcq(5, dxim('cb', 8, crop=(0.605, 1.0)), "B",
    "pentan-2-one + HCN gives CH₃C*(OH)(CN)CH₂CH₂CH₃, which has a chiral carbon.", "Carbonyl Worksheet · Q28"))
ITEMS.append(mcq(6, dxim('cb', 7, crop=(0.0, 0.375)), "D",
    "CN⁻ ions are needed as the catalyst. The product from pentan-3-one has two identical ethyl groups, so it has no chiral centre; the mechanism is nucleophilic addition through a C–O⁻ intermediate.", "Carbonyl Worksheet · Q26"))
ITEMS.append(mcq(7, cr(8, crop=(0.0, 0.29)), "C",
    "<b>9</b> isomers: 1-ethylcyclopentan-1-ol (1) + 1,2-dimethylcyclopentan-1-ol (two chiral carbons, 4) + 1,3-dimethylcyclopentan-1-ol (two chiral carbons, 4).", "9701/11/MJ/23 · Q24"))

ITEMS.append(item("struct", "", im(pdfimg('hy', 4, 2)) + im(pdfimg('hy', 5, 1)),
    ans("<b>(b)(i)</b> Electrophilic addition of Br₂ to H:" + '<div class="scene">' + t_hydro.mech_H().svg() + '</div>'
        + "<i>Curly arrows: C=C → Brᵟ⁺ and Br–Br → Brᵟ⁻; carbocation intermediate; lone pair on Br⁻ → C⁺.</i><br>"
        "<b>(b)(ii)</b> The dipole is <u>induced</u>: the electron-rich C=C π bond repels the electrons of the Br–Br bond, so the nearer Br is δ+.<br>"
        "<b>(b)(iii)</b> <b>Optical isomerism</b> (J has a chiral carbon).<br>"
        "<b>(b)(iv)</b> Two non-superimposable mirror images:" + t_hydro.enantiomers()),
    "Hydrocarbons Worksheet · Q3(b)"))

ITEMS.append(item("struct", "", dxim('cb', 3, crop=(0.125, 0.225)) + dxim('cb', 4),
    ans("<b>(c)(i)</b> C = <b>pent-4-en-2-ol</b>, CH₂=CHCH₂CH(OH)CH₃: no reaction with 2,4-DNPH (no C=O), decolourises Br₂(aq) (C=C), yellow precipitate with alkaline I₂ (CH₃CH(OH)–)."
        + row(sk("sa_pen", 5, {(0, 1)}, subs={3: [("u", "OH", 1)]}, caption="C = pent-4-en-2-ol"))
        + "<b>(c)(ii)</b> <b>Optical isomerism</b>. C2 is chiral; there is no <i>cis–trans</i> isomerism because one carbon of the C=C has two H atoms."),
    "9701/22/MJ/23 · Q5(c)"))


def circled():
    def f(s):
        a, bnd = build(5, labels={4: "CN"}, subs={3: [("u", "OH", 1)]})
        at = s.mol(a, bnd)
        s.ell(at[3][0], at[3][1], 16, 16, color="#c0392b", w=2.2)
    return custom("sa_circ", f, caption="chiral carbon of C circled")


ITEMS.append(item("struct", "", cr(23, crop=(0.0, 0.585)),
    ans("<b>(b)(iv)</b> Circle the carbon bonded to OH, CN, H and C₃H₇ (the left-hand carbon in Fig. 3.2):" + row(circled())),
    "9701/22/FM/23 · Q3(b)(iv)"))

compact(ITEMS)
