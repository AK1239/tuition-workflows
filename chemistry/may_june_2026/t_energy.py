from mjc import *

TITLE = "Energetics"
SUB = "Enthalpy changes, endothermic and exothermic reactions and Hess's law"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "8", QI("q8", 115),
    ans(fin("Answer: B — the reaction absorbs heat from its surroundings")
        + steps("ΔH is <b>positive</b> (+172 kJ mol⁻¹), so the reaction is <b>endothermic</b>: the products have more energy than the reactants and heat flows <b>in</b> from the surroundings.")
        + figs.fig_endo()
        + why([("A", "an endothermic reaction takes in heat; a fuel is used because its reaction <i>releases</i> heat (and this reaction is not a combustion)."),
               ("C", "ΔH<sub>c</sub> is for burning in oxygen, C + O₂ → CO₂, and is negative. This is C reacting with CO₂."),
               ("D", "ΔH<sub>f</sub>(CO) is for C + ½O₂ → CO. Using ΔH<sub>f</sub>(CO₂) = −394: ΔH = 2ΔH<sub>f</sub>(CO) − (−394) = +172 → ΔH<sub>f</sub>(CO) = −111, not +86 (that would be just 172 ÷ 2).")])), P1 + " · Q8"))

ITEMS.append(item("mcq", "9", QI("q9", 125),
    ans(fin("Answer: A — ΔH = −196 kJ mol⁻¹")
        + steps("Both equations start from the same elements, S(s) + O₂(g), so we can use an <b>energy cycle (Hess's law)</b>.",
                "Make 2 mol SO₃: 2 × (−395) = <b>−790</b>. Make 2 mol SO₂: 2 × (−297) = <b>−594</b>.",
                "ΔH = ΣΔH<sub>f</sub>(products) − ΣΔH<sub>f</sub>(reactants) = −790 − (−594) = <b>−196 kJ mol⁻¹</b>.")
        + figs.fig_hess()
        + "<i>Check: the equation 2SO₂ + O₂ → 2SO₃ makes <u>two</u> moles of SO₃ from <u>two</u> moles of SO₂, so double both values — forgetting this gives −98 (option B).</i>"), P1 + " · Q9"))
