from pc import *

TITLE = "Chemical Equilibria"
SUB = "K<sub>c</sub> and K<sub>p</sub>, Le Chatelier's principle, ICE tables, weak acids and pH curves"

ITEMS = []


# ------------------------------------------------------------------ drawings
def bars():
    def f(s):
        axes(s, 0, 0, 330, 120, "", "amount / mol")
        data = [("SO₂", 1.0, 0.2), ("O₂", 1.0, 0.6), ("SO₃", 0.0, 0.8)]
        for i, (n, a, b_) in enumerate(data):
            x = 30 + i * 100
            if a:
                box(s, x, -a * 100, 28, a * 100, INK, 2, "#cfd8f3")
            box(s, x + 32, -b_ * 100, 28, max(b_ * 100, 1), RED, 2, "#f7d4d1")
            s.text(x + 30, 26, n, 17)
        note(s, 60, -118, "start (blue)", 14, INK); note(s, 250, -118, "equilibrium (red)", 14, RED)
    return custom("bars", f, caption="1.0 mol SO₂ + 1.0 mol O₂ → 0.8 mol SO₃ at equilibrium")


def tube(s, cx, col, label, top=0):
    pts = [(cx - 16, top), (cx - 16, top + 70), (cx - 8, top + 92), (cx + 8, top + 92), (cx + 16, top + 70), (cx + 16, top)]
    liq = [(cx - 16, top + 24), (cx - 16, top + 70), (cx - 8, top + 92), (cx + 8, top + 92), (cx + 16, top + 70), (cx + 16, top + 24)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in liq) + " Z"
    s.p.append(f'<path d="{d}" fill="{col}" stroke="none"/>')
    dpath(s, pts, INK, 2.2)
    s.text(cx, top + 118, label, 14)


def tubes():
    def f(s):
        tube(s, 0, "#d9382c", "20 °C")
        tube(s, 120, "#e8903a", "50 °C")
        s.arrow((30, 50), (92, 50)); note(s, 61, 38, "heat", 14)
        note(s, 60, 150, "less red / more yellow at 50 °C", 14, GRN)
    return custom("tubes", f, caption="Fe³⁺ + SCN⁻ ⇌ FeSCN²⁺")


def ph_curve():
    def f(s):
        axes(s, 0, 0, 300, 150, "volume of Q added / cm³", "pH")
        for v in (0, 10, 20, 30):
            s.line((v * 9, 0), (v * 9, 5), 1.6); s.text(v * 9, 18, str(v), 12, bold=False)
        for p in (0, 7, 14):
            s.line((-5, -p * 10), (0, -p * 10), 1.6); s.text(-14, -p * 10 + 4, str(p), 12, bold=False)
        pts = [(0, -8), (50, -9), (80, -12), (86, -18), (89, -40), (90, -70), (91, -110), (94, -124), (110, -131), (200, -134), (280, -135)]
        dpath(s, pts, INK, 2.4)
        dline(s, (90, 0), (90, -70), RED); dline(s, (0, -70), (90, -70), RED)
        note(s, 90, 40, "end-point 10 cm³", 14, RED)
        note(s, 190, -90, "pH 7 at equivalence", 14, RED, "start")
        note(s, 12, -28, "pH ≈ 1: strong acid", 14, GRN, "start")
    return custom("phc", f, caption="20 cm³ of acid P needs only 10 cm³ of Q")


def hq_shift():
    def f(s):
        s.text(0, 0, "HQ", 24); s.text(150, 0, "H^+ + Q^-", 24)
        s.arrow((34, -8), (100, -8)); s.arrow((100, 6), (34, 6))
        s.text(260, 0, "← add NaQ", 18, color=RED, anchor="start")
        s.text(330, 0, "", 12)
        s.arrow((236, -4), (200, -4), 2.6)
        note(s, 100, 38, "extra Q⁻ → equilibrium shifts LEFT (to remove it)", 14, GRN)
        note(s, 100, 60, "[H⁺] falls → pH rises", 14, GRN)
    return custom("hq", f, caption="")


def ice(rows, headers=("", "initial / mol", "change / mol", "equilibrium / mol")):
    return tab(list(headers), rows, "")


# ------------------------------------------------------------------ MCQ
ITEMS.append(item("mcq", "Q1", ei(1, 1, (0.14, 1.0)), ans(
    A("A", "write K<sub>c</sub> for the forward reaction, then put in the concentrations given.")
    + steps("Equation: Hb + 4O₂ ⇌ Hb(O₂)₄. Products on top, reactants underneath. The power of each concentration is its coefficient",
            "K<sub>c</sub> = [Hb(O₂)₄] / ([Hb][O₂]<sup>4</sup>)",
            "At equilibrium [Hb] = [Hb(O₂)₄], so these two cancel in the fraction",
            "K<sub>c</sub> = 1 / [O₂]<sup>4</sup> = 1 / (7.6 × 10⁻⁶)<sup>4</sup> = 1 / (3.34 × 10⁻²¹)")
    + fin("K<sub>c</sub> = 3.0 × 10²⁰  →  A")
    + '<div class="hwl">Check: the power 4 matters. 1 / 7.6 × 10⁻⁶ = 1.3 × 10⁵ is option B (forgot the power).</div>'),
    "9701/11/ON/25 Q12"))

ITEMS.append(item("mcq", "Q2", ei(1, 2), ans(
    A("D", "build an ICE table (initial / change / equilibrium) for 2SO₂ + O₂ ⇌ 2SO₃.")
    + ice([("SO₂", "1.0", "−0.8", "0.2"), ("O₂", "1.0", "−0.4", "0.6"), ("SO₃", "0", "+0.8", "0.8")])
    + steps("0.8 mol SO₃ formed, so 0.8 mol SO₂ used (2 : 2) and 0.4 mol O₂ used (2 : 1)",
            "Total moles of gas at equilibrium = 0.2 + 0.6 + 0.8 = <b>1.6 mol</b>",
            "Mole fraction of SO₃ = 0.8 / 1.6 = <b>0.5</b>, which is less than 0.8 → <b>D is true</b>")
    + wrong(("A", "p(SO₂) ∝ 0.2 mol is <u>less</u> than p(O₂) ∝ 0.6 mol: false"),
            ("B", "K<sub>p</sub> units are Pa⁻¹ (or atm⁻¹): mol dm⁻³ belongs to K<sub>c</sub>: false"),
            ("C", "the reaction is exothermic (ΔH = −197), so LOWER temperature gives MORE SO₃: false"),
            ("<b>D</b>", "<b>mole fraction 0.5 &lt; 0.8: true</b>"))
    + fin("→  D") + bars()),
    "9701/11/ON/25 Q4"))

ITEMS.append(item("mcq", "Q3", ei(2, 1), ans(
    A("C", "read three things from the curve: the starting pH, the end-point volume and the final pH.")
    + steps("Starting pH is about 1 → P is a <b>strong acid</b>. (A weak acid such as CH₃COOH starts near pH 3, so D is wrong)",
            "Final pH is about 13 → Q is a <b>strong base</b>. (NH₃ is a weak base and would level off near pH 11, so B is wrong)",
            "Same concentration, but it takes only <b>10 cm³</b> of Q to neutralise <b>20 cm³</b> of P: only half the volume. So Q supplies <b>2 OH⁻</b> per formula unit (a metal hydroxide M(OH)₂) reacting with an acid that supplies 1 H⁺ (HC<i>l</i>)",
            "Option A: HC<i>l</i> + NaOH react 1 : 1, so 20 cm³ of NaOH would be needed: wrong. Options C and D both have M(OH)₂ and fit the volume, but D has a weak acid (CH₃COOH), which would not start near pH 1")
    + fin("P = HC<i>l</i>, Q = Ba(OH)₂  →  C")
    + ph_curve() + own("Working derived independently; the typed key in the worksheet (Rate section) agrees: C")),
    "9701/11/ON/25 Q13 (also in the Rate of Reactions worksheet)"))

ITEMS.append(item("mcq", "Q4", ei(2, 2), ans(
    A("D", "a catalyst changes the SPEED at which equilibrium is reached, never the position of equilibrium.")
    + wrong(("A", "Haber K<sub>p</sub> = p(NH₃)² / (p(N₂) p(H₂)³): units Pa⁻² (or atm⁻²), not unitless: false"),
            ("B", "K<sub>p</sub> depends ONLY on temperature. Raising the pressure shifts the position but K<sub>p</sub> does not change: false"),
            ("C", "iron is a solid and the reactants are gases: a <b>heterogeneous</b> catalyst, not homogeneous: false"),
            ("<b>D</b>", "<b>V₂O₅ speeds up both forward and reverse reactions equally, so the position of equilibrium is unchanged: true</b>"))
    + fin("→  D")),
    "9701/12/ON/25 Q13"))

ITEMS.append(item("mcq", "Q5", ri(5, 3), ans(
    A("B", "adding the salt NaQ adds Q⁻ ions (common-ion effect).")
    + steps("NaQ is a soluble salt: it dissociates completely and <b>increases [Q⁻]</b>",
            "By Le Chatelier's principle the equilibrium HQ ⇌ H⁺ + Q⁻ shifts <b>left</b> to remove the extra Q⁻",
            "More H⁺ is used up, so <b>[H⁺] decreases</b>",
            "pH = −log[H⁺], so a lower [H⁺] means a <b>higher pH</b>")
    + fin("[H⁺] decreases, pH increases  →  B")
    + hq_shift()),
    "9701/11/MJ/25 Q9 (key B supplied in the worksheet)"))

# ------------------------------------------------------------------ structured
ITEMS.append(item("struct", "Le Chatelier and the Fe³⁺ / SCN⁻ equilibrium", ei(3, 1, (0.07, 0.97)) + ei(4, 1), ans(
    '<div class="hwl">(a)</div>'
    + fin("If a change is made to a system in dynamic equilibrium, the position of equilibrium moves to oppose (minimise) that change.")
    + '<div class="hwl">(b) Reaction 1 is exothermic (ΔH = −x). Raising the temperature from 20 °C to 50 °C:</div>'
    + steps("The system opposes the increase in temperature by absorbing heat, which means favouring the <b>endothermic (reverse)</b> reaction",
            "The equilibrium shifts <b>left</b>: FeSCN²⁺ (red) is converted back to Fe³⁺ (yellow) + SCN⁻ (colourless)")
    + tab(["change", "answer"], [
        ("appearance", "less red (paler red / more yellow / orange)"),
        ("relative concentration of FeSCN²⁺(aq)", "decreases"),
        ("value of K<sub>c</sub>", "<b>decreases</b> (for an exothermic reaction K<sub>c</sub> falls as T rises; K<sub>c</sub> changes only with temperature)")])
    + '<div class="hwl">(c)(i) Initial amount of Fe³⁺</div>'
    + steps("Fe³⁺ and SCN⁻ were mixed in <b>equal amounts</b> at the start, and they react 1 : 1",
            "Initial [SCN⁻] = [SCN⁻]<sub>eq</sub> + [FeSCN²⁺] = 1.30 × 10⁻³ + 0.300 × 10⁻³ = <b>1.60 × 10⁻³ mol dm⁻³</b>",
            "Volume = 25.0 cm³ = 0.0250 dm³, so n = c × V = 1.60 × 10⁻³ × 0.0250")
    + fin("initial amount of Fe³⁺ = 4.00 × 10⁻⁵ mol")
    + '<div class="hwl">(c)(ii) K<sub>c</sub></div>'
    + steps("K<sub>c</sub> = [FeSCN²⁺] / ([Fe³⁺][SCN⁻])",
            "Equal starting amounts reacting 1 : 1 means [Fe³⁺]<sub>eq</sub> = [SCN⁻]<sub>eq</sub> = 1.30 × 10⁻³",
            "K<sub>c</sub> = 0.300 × 10⁻³ / (1.30 × 10⁻³ × 1.30 × 10⁻³) = 0.300 × 10⁻³ / 1.69 × 10⁻⁶",
            "Units: mol dm⁻³ / (mol dm⁻³)² = <b>dm³ mol⁻¹</b>")
    + fin("K<sub>c</sub> = 178 dm³ mol⁻¹")
    + ice([("Fe³⁺", "1.60 × 10⁻³ (conc.)", "−0.30 × 10⁻³", "1.30 × 10⁻³"), ("SCN⁻", "1.60 × 10⁻³", "−0.30 × 10⁻³", "1.30 × 10⁻³"), ("FeSCN²⁺", "0", "+0.30 × 10⁻³", "0.30 × 10⁻³")],
           ("", "initial / mol dm⁻³", "change", "equilibrium / mol dm⁻³"))
    + tubes() + own("Answers derived from first principles (the worksheet has no mark scheme for this question) — please check")),
    "9701/21/MJ/24 Q3 (the (c) page appears 3 times in the worksheet: kept once)"))

ITEMS.append(item("struct", "H₂ / I₂ / HI equilibrium and thermal stability of hydrogen halides", ei(7, 1), ans(
    '<div class="hwl">(c) Amount of HI</div>'
    + steps("K<sub>c</sub> = [HI]² / ([H₂][I₂]). The equation has the same number of moles of gas on each side (2 = 1 + 1), so the volume V cancels and amounts in mol can be used directly",
            "K<sub>c</sub> = n(HI)² / (n(H₂) × n(I₂))  →  n(HI)² = 7.94 × 10² × 0.0772 × 0.0986 = 6.044",
            "n(HI) = √6.044")
    + fin("amount of HI = 2.46 mol")
    + '<div class="hwl">(d)(i)</div>'
    + fin("A covalent bond is the electrostatic attraction between the nuclei of two atoms and the shared pair of electrons between them.")
    + '<div class="hwl">(d)(ii)</div>'
    + steps("K<sub>c</sub> for dissociation: HC<i>l</i> = 5.50 × 10⁻³⁴ (almost no dissociation). HI: reverse of the formation reaction, so K<sub>c</sub> = 1 / 794 = 1.26 × 10⁻³ (much more dissociation)",
            "HC<i>l</i> is <b>more thermally stable</b> than HI",
            "C<i>l</i> is a smaller atom than I, so the H–C<i>l</i> bond is shorter and has better orbital overlap: the H–C<i>l</i> bond is <b>stronger</b> (432 vs 299 kJ mol⁻¹) and needs more energy to break")
    + '<div class="hwl">(d)(iii)</div>'
    + steps("HBr lies between HC<i>l</i> and HI in the group, so its dissociation constant lies between 5.50 × 10⁻³⁴ and 1.26 × 10⁻³")
    + fin("K<sub>c</sub> (HBr dissociation) ≈ 10⁻¹⁹ (any value between 10⁻³⁴ and 10⁻³ is acceptable)")
    + ice([("H₂", "0.0772", "—", "0.0772"), ("I₂", "0.0986", "—", "0.0986"), ("HI", "?", "—", "2.46")], ("", "", "", "equilibrium amount / mol"))
    + own("Source paper not named in the worksheet and no mark scheme supplied: all of this question is own working — please check")),
    "Equilibria Worksheet (paper code not shown)"))

ITEMS.append(item("struct", "CO + 2H₂ ⇌ CH₃OH", ei(8, 1), ans(
    '<div class="hwl">(b)(i) Units of K<sub>c</sub></div>'
    + steps("K<sub>c</sub> = [CH₃OH] / ([CO][H₂]²) → units = (mol dm⁻³) / ((mol dm⁻³)(mol dm⁻³)²) = 1 / (mol dm⁻³)²")
    + fin("units = dm⁶ mol⁻²")
    + '<div class="hwl">(b)(ii) Calculate K<sub>c</sub></div>'
    + ice([("CO", "0.400", "−0.280", "0.120"), ("H₂", "0.800", "−0.560 (2 × 0.280)", "0.240"), ("CH₃OH", "0", "+0.280", "0.280")])
    + steps("Divide each amount by the volume 5.00 dm³ to get concentrations: [CO] = 0.0240, [H₂] = 0.0480, [CH₃OH] = 0.0560 mol dm⁻³",
            "K<sub>c</sub> = 0.0560 / (0.0240 × 0.0480²) = 0.0560 / (5.53 × 10⁻⁵)")
    + fin("K<sub>c</sub> = 1.01 × 10³ dm⁶ mol⁻²")
    + '<div class="hwl">(b)(iii)</div>'
    + steps("Raising the pressure shifts the <u>position</u> of equilibrium to the right (3 mol of gas → 1 mol of gas), so more CH₃OH forms",
            "But K<sub>c</sub> is fixed by the temperature alone")
    + fin("No effect on K<sub>c</sub>: K<sub>c</sub> depends only on temperature")
    + own("Source paper not named in the worksheet and no mark scheme supplied: all of this question is own working — please check")),
    "Equilibria Worksheet (paper code not shown)"))
