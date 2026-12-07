from mjc import *

TITLE = "Chemical Bonding & Structure"
SUB = "Types of structure, dot-and-cross diagrams, VSEPR shapes, dipoles and intermolecular forces"
PAGE_PER_ITEM = True
ITEMS = []

# ---------------------------------------------------------------- MCQ 6
ITEMS.append(item("mcq", "6", QI("q6", 115),
    ans(fin("Answer: B — 113 °C, insoluble in water, always a poor conductor")
        + H("Use the three properties to identify each structure")
        + Z(figs.fig_structures(), .8)
        + tab(["", "m.p.", "water", "conductivity", "structure"], [
            ("A", "64 °C", "reacts", "good as solid", "metallic (a reactive, low-m.p. metal such as K)"),
            ("<b>B</b>", "113 °C", "insoluble", "always poor", "<b>simple molecular</b> — weak forces between molecules, no ions, no free electrons"),
            ("C", "767 °C", "soluble", "(good when solid as printed)", "ionic — high m.p., soluble. <i>An ionic solid normally does NOT conduct; the printed entry does not change the answer.</i>"),
            ("D", "1600 °C", "insoluble", "always poor", "giant molecular — very high m.p., strong covalent bonds throughout")])), P1 + " · Q6"))

# ---------------------------------------------------------------- STRUCTURED Q1(a)
ITEMS.append(item("struct", "!Paper 2 · Question 1(a)", QI("s1a", 88),
    ans(fin("(i) 6 shared pairs between S and F, 3 lone pairs on each F &nbsp;&nbsp;|&nbsp;&nbsp; (ii) octahedral")
        + H("(i) Dot-and-cross diagram")
        + steps("S has 6 outer electrons (●), each F has 7 (✕).",
                "Each S–F bond is a <b>shared pair</b>: one S electron + one F electron in the overlap. Draw 6 of them.",
                "Each F keeps its other 6 electrons as <b>3 lone pairs</b> (8 outer electrons around each F).",
                "S now has 6 bonding pairs = <b>12 electrons</b> — an expanded octet, possible because S is in Period 3.")
        + Z(figs2.fig_sf6dc(), .65)
        + H("(ii) Shape")
        + "6 bonding pairs and <b>no lone pairs</b> around S repel equally and spread as far apart as possible → <b>octahedral</b>, all bond angles 90°."
        + Z(figs2.fig_octa(), .62)), P2 + " · Q1(a)(i),(ii) [2]"))

# ---------------------------------------------------------------- Q1(c)(i)
ITEMS.append(item("struct", "!Paper 2 · Question 1(c)(i)", QI("s1ci_a", 130),
    ans(fin("bond angle x = 104.5° (accept 103–105°)")
        + steps("<b>M1</b> — S has 6 outer electrons: 2 are used for bonds to the Cl atoms, so S has <b>2 bonding pairs and 2 lone pairs</b> (4 pairs in total).",
                "<b>M2</b> — 4 electron pairs would give a tetrahedral arrangement (109.5°).",
                "<b>M3</b> — but <b>lone pairs repel more than bonding pairs</b> (lp–lp &gt; lp–bp &gt; bp–bp), so they push the two S–Cl bonds closer together: the angle shrinks to ≈ 104.5°.")
        + figs2.fig_scl2_shape()), P2 + " · Q1(c)(i) [3]"))

ITEMS.append(item("struct", "!Paper 2 · Question 1(c)(ii)", QI("s1cii_b", 130),
    ans(fin("S is δ+ and each Cl is δ−, with dipole arrows pointing from S to each Cl")
        + "Cl is more electronegative than S, so in each S–Cl bond the electrons are pulled towards Cl: draw <b>δ+ on S</b> and <b>δ− on both Cl</b> (or a dipole arrow, with a small cross at the S end, pointing to each Cl). "
          "Because the molecule is <b>bent</b>, the two dipoles do not cancel — SCl₂ is polar."
        + figs2.fig_scl2_dip()), P2 + " · Q1(c)(ii) [1]"))

# ---------------------------------------------------------------- Q1(d)
ITEMS.append(item("struct", "!Paper 2 · Question 1(d)", QI("s1d", 92),
    ans(fin("(i) SCl₂ = 50 &nbsp;|&nbsp; (ii) SCl₂ has the stronger id–id &nbsp;|&nbsp; (iii) O–H has a bigger electronegativity difference than S–Cl")
        + H("(i) Electrons per molecule")
        + "SCl₂: S (16) + 2 × Cl (17) = <b>50</b>. H₂O: 2 × 1 + 8 = 10 (given)."
        + H("(ii) Stronger instantaneous dipole–induced dipole attractions")
        + "<b>SCl₂</b> — it has <b>more electrons per molecule</b> (50 vs 10). A bigger electron cloud is more easily distorted, so larger temporary dipoles form and the id–id attractions are stronger."
        + Z(figs2.fig_electrons(), .62)
        + H("(iii) Why H₂O has the greater dipole moment")
        + "The <b>electronegativity difference</b> between O and H (3.5 − 2.1 = 1.4) is <b>greater</b> than between Cl and S (3.0 − 2.5 = 0.5), so the bond dipoles — and the overall dipole of the bent molecule — are larger."
        + Z(figs2.fig_dipmoment(), .6)), P2 + " · Q1(d)(i)–(iii) [3]"))
