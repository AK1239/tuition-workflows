from mjc import *

TITLE = "Energetics"
SUB = "Hess's law cycles and enthalpy change of neutralisation"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "9", QI("q9", 120),
    ans(fin("Answer: D — ΔH₃ − ΔH₁")
        + steps("ΔH₂ is the arrow from the elements (½N₂ + O₂) to NO + ½O₂, so it is the enthalpy change of formation of NO.",
                "Both routes from the elements to NO₂ must give the same total: ΔH₃ = ΔH₂ + ΔH₁.")
        + figs.fig_cycle()
        + why([("A", "ΔH₁ − ΔH₃ has the wrong sign."), ("B", "−ΔH₁ − ΔH₃ is wrong in both terms."), ("C", "adds ΔH₁ instead of subtracting it.")])), P1 + " · Q9"))

ITEMS.append(item("mcq", "10", QI("q10", 125),
    ans(fin("Answer: C — −(100 × 4.2 × 17) ÷ (0.050 × 2.5) J mol⁻¹")
        + figs.fig_neut()
        + why([("A", "uses a mass of only 50 g; the total solution is 100 g."),
               ("B", "uses a mass of 50 g and the moles of both solutions together (0.10 dm³)."),
               ("D", "uses 50 cm³ without converting to dm³, so the moles are 1000 times too big.")])), P1 + " · Q10"))
