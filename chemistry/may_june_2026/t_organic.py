from mjc import *

TITLE = "Organic Chemistry"
SUB = "Empirical formulae, isomerism, electrophilic addition and heterolytic fission"
PAGE_PER_ITEM = True
ITEMS = []

diol, ethanol, metmeth, prop = figs.fig_empirical()
X, A_, B_, C_, D_ = figs.fig_ethers()
ZM, PZ = figs.fig_z()

# ---------------------------------------------------------------- MCQ 26
ITEMS.append(item("mcq", "26", QI("q26", 125),
    ans(fin("Answer: C — methyl methanoate, HCOOCH₃ (C₂H₄O₂ → CH₂O)")
        + steps("The <b>empirical formula</b> is the simplest whole-number ratio of atoms. For CH₂O the ratio is C : H : O = 1 : 2 : 1.",
                "Work out each molecular formula from the structure, then divide by the highest common factor.")
        + row(diol.html("A  butane-2,3-diol<br>C₄H₁₀O₂ → C₂H₅O"), ethanol.html("B  ethanol<br>C₂H₆O → C₂H₆O"),
              metmeth.html("<b>C  methyl methanoate</b><br>C₂H₄O₂ → <b>CH₂O</b> ✓"), prop.html("D  propanoic acid<br>C₃H₆O₂ → C₃H₆O₂"))
        + "<i>Methyl methanoate is an ester: HCOOCH₃ = C₂H₄O₂; dividing by 2 gives CH₂O.</i>"), P1 + " · Q26"))

# ---------------------------------------------------------------- MCQ 27
ITEMS.append(item("mcq", "27", QI("q27", 76),
    ans(fin("Answer: B — pentan-2-ol")
        + steps("X is an ether, CH₃CH₂CH₂–O–CH₂CH₃ = C₅H₁₂O.",
                "Y is a <b>functional-group isomer</b> of X: same formula C₅H₁₂O but a different functional group — an <b>alcohol</b>. (A, B, C are alcohols; D is another ether, so D is only a chain isomer.)",
                "Y must be <b>optically active</b>: it needs a <b>chiral carbon</b> — a carbon bonded to four <i>different</i> groups.",
                "Pentan-2-ol, CH₃–C*H(OH)–CH₂CH₂CH₃: the C* carries H, OH, CH₃ and C₃H₇ — all different. ✓")
        + Z(row(X.html("X  (ether)"), A_.html("A  pentan-1-ol"), B_.html("<b>B  pentan-2-ol</b>"), C_.html("C  pentan-3-ol"), D_.html("D  2-methoxybutane")), .7)
        + Z(figs2.fig_enantiomers(), .5)
        + "<i><b>A</b> pentan-1-ol: no chiral C (the C–OH carbon has two H). <b>C</b> pentan-3-ol: two identical ethyl groups → not chiral. <b>D</b> an ether like X → chain isomer only.</i>"), P1 + " · Q27"))

# ---------------------------------------------------------------- MCQ 30
ITEMS.append(item("mcq", "30", QI("q30", 76),
    ans(fin("Answer: A — Br on the tertiary carbon and on the secondary carbon")
        + steps("Z has <b>two C=C bonds</b>, so 1 mol of Z adds <b>2 mol of HBr</b> (one HBr across each double bond).",
                "Each addition is <b>electrophilic addition</b> and follows <b>Markovnikov's rule</b>: H⁺ adds to the C=C carbon that already has more H atoms, so Br ends up on the carbon that forms the <b>more stable carbocation</b> (3° &gt; 2° &gt; 1°).",
                "Left double bond, CH₃CH=C(CH₃)–: the C bearing the CH₃ group gives a <b>tertiary</b> cation → Br goes on that carbon.",
                "Right double bond, –CH=CH₂: Br adds to the CH (<b>secondary</b> cation), not the terminal CH₂ (primary).")
        + Z(row(ZM.html("compound Z"), PZ.html("<b>product (A)</b>")), .8)
        + Z(figs2.fig_carbocation(), .55)
        + why([("B", "Br on the terminal CH₂ would come from a primary carbocation — the minor product."),
               ("C, D", "Br on the CH of the left alkene instead of the tertiary carbon — the less stable carbocation.")])), P1 + " · Q30"))

# ---------------------------------------------------------------- Q5
ITEMS.append(item("struct", "!Paper 2 · Question 5(a)", QI("s5a", 130),
    ans(fin("1,2-dichloroethane: sp³ &nbsp;&nbsp; chloroethene: sp²")
        + figs2.fig_pvc()
        + "Count the σ-bonds and π-bonds on each carbon: <b>4 σ, 0 π → sp³</b> (tetrahedral, 109.5°); <b>3 σ + 1 π → sp²</b> (trigonal planar, 120°)."
        + figs2.fig_hybrid()), P2 + " · Q5(a) [2]"))

ITEMS.append(item("struct", "!Paper 2 · Question 5(b)", QI("s5b", 130),
    ans(fin("electrophilic addition")
        + "The C=C of ethene is a region of high electron density (π bond). It <b>attracts and polarises</b> Cl₂ so that one Cl becomes δ+ — an <b>electrophile</b> (electron-pair acceptor). Two species join to make one → <b>addition</b>."), P2 + " · Q5(b) [1]"))

ITEMS.append(item("struct", "!Paper 2 · Question 5(c)", QI("s5c", 130),
    ans(fin("one atom takes both electrons of the shared pair when the bond breaks")
        + "In <b>heterolytic fission</b> a covalent bond breaks <b>unevenly</b>: <b>one atom takes both</b> electrons from the shared pair, forming a negative ion; the other atom becomes a positive ion."
        + figs2.fig_hetero()), P2 + " · Q5(c) [2]"))

ITEMS.append(item("struct", "!Paper 2 · Question 5(d)", QI("s5d", 130),
    ans(fin("Mechanism: electrophilic addition of Cl₂ to ethene")
        + steps("<b>M1</b> — curly arrow from the <b>C=C double bond</b> to the Cl atom closest to it.",
                "<b>M2</b> — show the dipole on Cl₂ as Cl<sup>δ+</sup>–Cl<sup>δ−</sup>, and a curly arrow from the <b>Cl–Cl bond</b> onto the δ− Cl (it leaves as Cl⁻).",
                "<b>M3</b> — draw the <b>carbocation intermediate</b>: one carbon with + charge, the other carrying the Cl atom.",
                "<b>M4</b> — curly arrow from a <b>lone pair on Cl⁻</b> to the C⁺, giving 1,2-dichloroethane.")
        + figs2.m_ethene_cl2()
        + "<i>Curly arrows show the movement of an <u>electron pair</u>: they start at a bond or a lone pair, and finish where the pair ends up. Include the charges, dipoles and the lone pair on Cl⁻.</i>"), P2 + " · Q5(d) [4]"))
