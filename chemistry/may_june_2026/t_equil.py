from mjc import *

TITLE = "Equilibria, Titrations & Rates of Reaction"
SUB = "Kc calculations, pH curves, effects of changing conditions and the Boltzmann distribution"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "12", QI("q12", 125),
    ans(fin("Answer: B — Kc = 0.0452 mol dm⁻³")
        + steps("Moles of O₂ at equilibrium = 7.04 ÷ 32.0 = <b>0.22 mol</b>.",
                "From 2NO₂ ⇌ 2NO + O₂: NO formed = 2 × 0.22 = 0.44 mol, so NO₂ used = 0.44 mol → NO₂ left = 0.75 − 0.44 = <b>0.31 mol</b>.",
                "Divide by the volume (9.80 dm³) to get concentrations: [NO₂] = 0.0316, [NO] = 0.0449, [O₂] = 0.0225 mol dm⁻³.",
                "Kc = [NO]²[O₂] ÷ [NO₂]² = (0.0449)² × 0.0225 ÷ (0.0316)² = <b>0.0452</b>.")
        + figs.fig_ice()
        + "<i>Tip: the volume appears in Kc here because 2 moles of gas become 3 moles — it does not cancel, so you must divide by 9.80 dm³.</i>"), P1 + " · Q12"))

ITEMS.append(item("mcq", "13", QI("q13", 100),
    ans(fin("Answer: A — starts at about pH 13–14, ends at pH 4–5")
        + steps("<b>Strong alkali</b> in the flask → the curve <b>starts high</b> (pH 13–14).",
                "Adding a <b>weak acid</b>: at the end-point the salt formed is alkaline (conjugate base of a weak acid), so the vertical section sits <b>above 7</b>.",
                "With excess weak acid the pH levels out at about <b>pH 4–5</b>, <b>not</b> down at pH 1 (that needs a strong acid).")
        + figs.fig_ph()
        + why([("B, D", "these start at pH 11–12, which is a <i>weak</i> alkali."),
               ("C", "starts correctly but ends at pH ≈ 1 → that is a strong acid being added.")])), P1 + " · Q13"))

ITEMS.append(item("mcq", "14", QI("q14", 125),
    ans(fin("Answer: D — the rate of the backward reaction will decrease")
        + steps("Moving to a <b>much larger vessel</b> lowers the concentration (pressure) of every gas → fewer collisions per second.",
                "Cooling from 500 K to 300 K means fewer particles have energy ≥ E<sub>a</sub> → fewer <b>successful</b> collisions.",
                "Both effects slow <b>both</b> the forward and the backward reaction. So the backward rate definitely decreases (D) and the forward rate cannot increase (C).")
        + figs.fig_vessels()
        + why([("A", "a sealed vessel always re-establishes dynamic equilibrium."),
               ("B", "the position will shift — lower T favours the exothermic forward reaction, but lower pressure favours the side with more moles (reactants), so the net direction is not certain; “will not change” is wrong."),
               ("C", "the forward rate also falls — lower concentration and lower temperature.")])), P1 + " · Q14"))

ITEMS.append(item("mcq", "15", QI("q15", 105),
    ans(fin("Answer: D — peak P is lower and more molecules have energy greater than Eₐ")
        + steps("Raising the temperature gives particles more kinetic energy: the whole curve <b>flattens and moves to the right</b>.",
                "The <b>total area</b> under the curve stays the same (same number of molecules), so if the curve spreads out, the <b>peak P gets lower</b>.",
                "The area to the right of E<sub>a</sub> grows → <b>more molecules</b> have E ≥ E<sub>a</sub> → a faster reaction.")
        + figs.fig_boltz()), P1 + " · Q15"))
