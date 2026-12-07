from mjc import *

TITLE = "Atomic Structure, Periodicity & Inorganic Chemistry"
SUB = "Isoelectronic radii, ionisation energy, Period 3 trends and nitrogen/sulfur compounds"
PAGE_PER_ITEM = True
ITEMS = []

# ---------------------------------------------------------------- MCQ 1
ITEMS.append(item("mcq", "1", QI("q1", 86),
    ans(fin("Answer: A — radius falls steadily from O²⁻ to Mg²⁺")
        + H("Step by step")
        + steps("All five species have <b>10 electrons</b> (1s² 2s² 2p⁶) — they are <i>isoelectronic</i>, so they all have the same number of shells and the same shielding.",
                "Going from O²⁻ → F⁻ → Ne → Na⁺ → Mg²⁺ the <b>number of protons rises</b> (8, 9, 10, 11, 12).",
                "More protons = greater nuclear charge pulling the same 10 electrons in harder → the <b>radius decreases</b>.",
                "A falling straight-ish line is therefore graph <b>A</b>.")
        + Z(figs.fig_radius(), .6)
        + why([("B", "radius would increase — the opposite of what a growing nuclear charge does."),
               ("C", "this would need Na⁺ to be bigger than Ne, but Na⁺ has no extra shell; it is smaller."),
               ("D", "a constant radius would need the nuclear charge to stay the same.")])), P1 + " · Q1"))

# ---------------------------------------------------------------- MCQ 2
ITEMS.append(item("mcq", "2", QI("q2", 125),
    ans(fin("Answer: C — in sulfur the electron lost is paired with another electron")
        + H("Step by step")
        + steps("Phosphorus: 3s² 3p³ — the three 3p electrons are in <b>three separate orbitals</b> (Hund's rule), so no repulsion inside an orbital.",
                "Sulfur: 3s² 3p⁴ — one 3p orbital now holds <b>a pair</b> of electrons. The two electrons in the same orbital repel each other.",
                "This extra repulsion makes the paired electron <b>easier to remove</b>, so sulfur's first ionisation energy (1000) is lower than phosphorus (1060).")
        + figs.fig_ie_sp()
        + why([("A", "S is more electronegative — true, but that would suggest a <i>higher</i> ionisation energy, not a lower one."),
               ("B", "forming anions is about electron affinity, not about removing an electron."),
               ("D", "S is actually <i>smaller</i> than P (more protons, same shell).")])), P1 + " · Q2"))

# ---------------------------------------------------------------- MCQ 16
ITEMS.append(item("mcq", "16", QI("q16", 125),
    ans(fin("Answer: D — only reaction 2 gives a basic soluble gas (NH₃)")
        + H("Work out the product of each reaction")
        + figs.fig_cards()
        + tab(["reaction", "equation", "product", "basic + soluble gas?"], [
            ("1", "N₂ + O₂ → 2NO", "NO (neutral oxide)", "✗ not basic"),
            ("2", "NaOH + NH₄Cl → NaCl + H₂O + NH₃", "NH₃ gas", "✓ basic and very soluble"),
            ("3", "NH₃ + HNO₃ → NH₄NO₃", "ammonium nitrate (salt)", "✗ no gas"),
            ("4", "2SO₂ + O₂ → 2SO₃", "SO₃ (acidic oxide)", "✗ acidic")])
        + "<i>Memory trick: any ammonium salt + a strong base (OH⁻) → ammonia gas. NH₄⁺ + OH⁻ → NH₃ + H₂O (gentle warming).</i>"), P1 + " · Q16"))

# ---------------------------------------------------------------- MCQ 17
ITEMS.append(item("mcq", "17", QI("q17", 125),
    ans(fin("Answer: C — both statements in row C are correct")
        + H("Check every statement")
        + tab(["row", "statement 1", "statement 2", "verdict"], [
            ("A", "EN of Na (0.9) &lt; S (2.5) ✓", "Na₂O gives NaOH, pH ≈ 13; SO₂ gives H₂SO₃, pH ≈ 2 — so Na₂O is <b>higher</b> ✗", "✗"),
            ("B", "IE of Mg is <b>higher</b> than Na (more protons, same shell) ✗", "MgO (m.p. ≈ 2850 °C) &gt; Na₂O (≈ 1130 °C) ✓", "✗"),
            ("<b>C</b>", "Al (660 °C) &gt; Na (98 °C) ✓", "AlCl₃ (sublimes ≈ 180 °C) &lt; NaCl (801 °C) ✓", "<b>✓</b>"),
            ("D", "Si is <b>smaller</b> than Na ✗", "SiCl₄ (−70 °C) &lt; NaCl ✓", "✗")])
        + figs.fig_mp3()
        + "<i>Why? Al: more delocalised electrons per atom and a smaller, more highly-charged ion → stronger metallic bonding than Na. NaCl is a giant ionic lattice; AlCl₃ forms simple covalent molecules with weak forces between them.</i>"), P1 + " · Q17"))

# ---------------------------------------------------------------- MCQ 18
ITEMS.append(item("mcq", "18", QI("q18", 125),
    ans(fin("Answer: D — strong covalent bonds must be broken for silicon to melt")
        + H("Step by step")
        + steps("Silicon has a <b>giant covalent (macromolecular) structure</b> like diamond: every Si atom is covalently bonded to 4 others.",
                "To melt it you must break <b>many strong covalent bonds</b> throughout the lattice — this needs a huge amount of energy → highest melting point in Period 3 (1410 °C).")
        + figs.fig_giant_si()
        + why([("A", "silicon is not metallic — its electrons are held in covalent bonds, not delocalised."),
               ("B", "there are no ions in silicon."),
               ("C", "silicon is not made of separate molecules, so there are no intermolecular forces to talk about.")])), P1 + " · Q18"))

# ---------------------------------------------------------------- STRUCTURED Q1(b)
ITEMS.append(item("struct", "!Paper 2 · Question 1(b)(i)", QI("s1bi", 130),
    ans(fin("name: 1s &nbsp;&nbsp; shape: a sphere")
        + "The lowest-energy electron is in the orbital closest to the nucleus, the <b>1s</b> orbital. s orbitals are <b>spherical</b>, centred on the nucleus."
        + figs2.fig_1s()
        + "<i>Sulfur: 1s² 2s² 2p⁶ 3s² 3p⁴ — energy order 1s &lt; 2s &lt; 2p &lt; 3s &lt; 3p.</i>"), P2 + " · Q1(b)(i) [1]"))

ITEMS.append(item("struct", "!Paper 2 · Question 1(b)(ii)", QI("s1bii_a", 130),
    ans(fin("Cl(g) → Cl⁺(g) + e⁻")
        + "First ionisation energy = energy to remove <b>one electron from each atom in one mole of gaseous atoms</b>. State symbols on both the atom and the ion are needed."
        + figs2.fig_ie_eq()), P2 + " · Q1(b)(ii) [1]"))

ITEMS.append(item("struct", "!Paper 2 · Question 1(b)(iii)", QI("s1bii_b", 130),
    ans(fin("Chlorine has the higher first IE: greater nuclear charge, similar shielding, greater nuclear attraction")
        + steps("<b>M1</b> — S and Cl have the electrons being removed in the <b>same shell (3p)</b>, so the shielding is <b>similar</b> (any extra shielding is small and outweighed).",
                "<b>M2</b> — chlorine has <b>one more proton</b> (17 vs 16): greater nuclear charge.",
                "<b>M3</b> — so the outer electron in chlorine is attracted <b>more strongly</b> to the nucleus → more energy needed to remove it (1260 vs 1000 kJ mol⁻¹).")
        + figs2.fig_s_cl()), P2 + " · Q1(b)(iii) [3]"))
