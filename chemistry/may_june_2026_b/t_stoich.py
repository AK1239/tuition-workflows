from mjc import *

TITLE = "Stoichiometry & Redox"
SUB = "Moles, empirical formulae, gas volumes and oxidation numbers"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "1", QI("q1", 125),
    ans(fin("Answer: C — 5.4 g")
        + figs.fig_al()
        + why([("A", "0.54 g is 0.020 mol Al: only a tenth of what is needed."),
               ("B", "2.7 g is 0.10 mol Al: forgets there are 2 Al in Al2Cl6."),
               ("D", "10.8 g is 0.40 mol Al: uses 4 Al.")])), P1 + " · Q1"))

ITEMS.append(item("mcq", "2", QI("q2", 125),
    ans(fin("Answer: C — C₂H₄O")
        + steps("All the C is from CO₂ and all the H is from H₂O; O is found by difference.")
        + figs.fig_emp()
        + why([("A", "CHO₂ has far too much oxygen."), ("B", "C₂H₂O has half the hydrogen found."), ("D", "CH₂O₂ has too much oxygen.")])), P1 + " · Q2"))

ITEMS.append(item("mcq", "8", QI("q8", 125),
    ans(fin("Answer: B — 7.95 dm³")
        + figs.fig_gas()
        + why([("A", "1.62 dm³ is what you get using T = 70 instead of 343 K."),
               ("C", "15.9 dm³ uses Ar(N) = 14 (atoms) instead of N₂ = 28."),
               ("D", "27.7 dm³ is far too large and does not follow from the correct working.")])), P1 + " · Q8"))

ITEMS.append(item("mcq", "11", QI("q11", 125),
    ans(fin("Answer: D — no change in oxidation number")
        + figs.fig_ti()
        + why([("A", "Ti is +4 in FeTiO₃, not +3."), ("B", "Ti is not +3 or reduced."), ("C", "Ti is not +6.")])), P1 + " · Q11"))

ITEMS.append(item("mcq", "12", QI("q12", 125),
    ans(fin("Answer: C — all copper ions act as oxidising agents")
        + figs.fig_cu()
        + why([("A", "iodide is oxidised (to I₂), so it is a reducing agent."),
               ("B", "only half the iodide is oxidised; the other half ends up as I⁻ in CuI."),
               ("D", "Cu²⁺ is reduced to Cu⁺, so it is an oxidising agent.")])), P1 + " · Q12"))
