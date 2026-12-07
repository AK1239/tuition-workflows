from mjc import *

TITLE = "Stoichiometry & Redox"
SUB = "Relative masses, the mole and gas volumes, oxidation numbers, balancing redox and empirical formulae"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "3", QI("q3", 125),
    ans(fin("Answer: C — the relative formula mass of MgCl₂ is 95.3")
        + figs.fig_mass()
        + why([("A", "the unified atomic mass unit is <b>1/12 of the mass of a carbon-12 atom</b> (≈ 1.66 × 10⁻²⁷ kg); the number 12.0 is the relative atomic mass of carbon-12 itself."),
               ("B", "NaCl is ionic, so we use <i>formula</i> mass, and it is 23.0 + 35.5 = 58.5, not 58.1."),
               ("D", "Aᵣ of oxygen is 16.0; 32.0 is the relative <i>molecular</i> mass of O₂.")])
        + "<i>Use “relative molecular mass” for simple molecules and “relative formula mass” for ionic (giant) compounds.</i>"), P1 + " · Q3"))

ITEMS.append(item("mcq", "4", QI("q4", 125),
    ans(fin("Answer: D — 35.5 g Cl₂ is only 0.5 mol, so it has the smallest volume")
        + steps("At the same temperature and pressure, equal moles of any gas occupy the <b>same volume</b> (≈ 24 dm³ at room conditions). So volume ∝ moles.",
                "Convert each mass to moles using n = mass ÷ Mᵣ.")
        + tab(["", "sample", "Mᵣ", "moles"], [
            ("A", "17 g NH₃", "17", "1.0"), ("B", "4 g He", "4", "1.0"), ("C", "4 g H₂", "2", "2.0"), ("<b>D</b>", "35.5 g Cl₂", "71", "<b>0.5</b>")])
        + figs.fig_gas()
        + "<i>Common slip: using Aᵣ(Cl) = 35.5 gives 1 mol — but chlorine gas is the molecule Cl₂ (Mᵣ = 71).</i>"), P1 + " · Q4"))

ITEMS.append(item("mcq", "10", QI("q10", 125),
    ans(fin("Answer: A — Cr₂O₇²⁻ acts as an oxidising agent when it gains electrons")
        + figs.fig_dichromate()
        + why([("B", "CrO₄²⁻ → Cr₂O₇²⁻ is not a redox reaction: chromium is +6 in both (2CrO₄²⁻ + 2H⁺ ⇌ Cr₂O₇²⁻ + H₂O). Disproportionation needs one element to be both oxidised and reduced."),
               ("C", "each chromium is +6; +12 is the total for two chromiums."),
               ("D", "the oxidation numbers add up to the charge on the ion, −2, not zero.")])), P1 + " · Q10"))

ITEMS.append(item("mcq", "11", QI("q11", 125),
    ans(fin("Answer: B — x = 2, y = 3")
        + steps("Find the species that change oxidation number: <b>N</b> in HNO₃ (+5) → NO (+2): gains 3 e⁻ each. <b>As</b> in H₃AsO₃ (+3) → H₃AsO₄ (+5): loses 2 e⁻ each.",
                "Electrons gained = electrons lost: x × 3 = y × 2 → smallest whole numbers x = 2, y = 3 (6 electrons each way).",
                "Balance the rest: 2HNO₃ + 3H₃AsO₃ → 2NO + 3H₃AsO₄ + <b>H₂O</b> (z = 1).")
        + figs.fig_redox11()), P1 + " · Q11"))

ITEMS.append(item("struct", "!Paper 2 · Question 1(e)", QI("s1e", 130),
    ans(fin("X = S₂Cl₂")
        + steps("<b>M1</b> mass of Cl in 100 g = 100 − 47.49 = <b>52.51 g</b>.",
                "<b>M2</b> moles: S = 47.49 ÷ 32.1 = 1.48; Cl = 52.51 ÷ 35.5 = 1.48 → ratio 1 : 1 → empirical formula <b>SCl</b> (mass 67.6).",
                "<b>M3</b> Mᵣ(X) ÷ empirical mass = 135.2 ÷ 67.6 = 2 → molecular formula = 2 × SCl = <b>S₂Cl₂</b>.")
        + figs2.fig_empform()), P2 + " · Q1(e) [3]"))
