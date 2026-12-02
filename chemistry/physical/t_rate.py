import math
from pc import *

TITLE = "Rate of Reaction"
SUB = "Collision theory, Boltzmann distributions, activation energy, catalysis and measuring rates"

ITEMS = []
W, H = 260, 150
ZERO = lambda t: 0.0


# ------------------------------------------------------------------ drawing helpers
def bz(k, temps=(.18,), ea=(), labels=(), ealab=(), colors=None, dashes=None, shades=(), caption=None, extra=None, scale=1.0):
    """generic Boltzmann scene.  shades = [(fi, fj, ta, tb, colour)] with fi/fj indexes into temps (or -1 for zero)."""
    def f(s):
        fs = boltzmann(s, 0, H, W, H, temps, ea, labels, ealab, colors, shade_ea=None, dashes=dashes)
        for fi, fj, ta, tb, col in shades:
            shade(s, fs[fi], (ZERO if fj < 0 else fs[fj]), ta, tb, 0, H, W, H, col)
        if extra:
            extra(s, fs)
    return custom(k, f, caption=caption, scale=scale, pad=16)


def prof(s, pts, x0=0, y0=130, w=260, h=130, color=INK, dash=None):
    P = [(x0 + w * t, y0 - h * l) for t, l in pts]
    dpath(s, P, color, 2.4, dash)
    return P


def prof_axes(s, w=260, h=140, x0=0, y0=140, yl="energy"):
    axes(s, x0, y0, w, h, "progress of reaction", yl)


def vt_graph():
    def f(s):
        axes(s, 0, 0, 330, 170, "time / s", "volume of H₂ / cm³")
        pts = [(0, 0), (30, 64), (60, 105), (90, 132), (120, 151), (150, 161), (180, 167)]
        P = [(x * 1.7, -y * .9) for x, y in pts]
        dpath(s, P, INK, 2.4)
        for x, y in P:
            s.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{INK}"/>')
        for t in (0, 60, 120, 180):
            s.line((t * 1.7, 0), (t * 1.7, 5), 1.5); s.text(t * 1.7, 18, str(t), 12, bold=False)
        s.line((0, 0), (30 * 1.7, -64 * .9), 2.6) if False else None
        dline(s, (0, 0), (51, -57.6), RED, 2.4, "none")
        s.arrow((0, 0), (51, -57.6), 2.4)
        note(s, 70, -40, "P = 64 / 30 = 2.13", 14, RED, "start")
        s.line((150 * 1.7, -161 * .9), (180 * 1.7, -167 * .9), 2.6)
        note(s, 262, -134, "Q = 6 / 30 = 0.20", 14, GRN, "start")
    return custom("vt", f, caption="steepest at the start, flattening as reactant is used up")


def flow(k, boxes, notes=()):
    def f(s):
        x = 0
        for i, (a, b_) in enumerate(boxes):
            box(s, x, 0, 126, 50)
            s.text(x + 63, 21, a, 15); s.text(x + 63, 41, b_, 14, color=GRN)
            if i < len(boxes) - 1:
                s.arrow((x + 128, 25), (x + 160, 25))
                if i < len(notes):
                    note(s, x + 144, -8, notes[i], 13)
            x += 162
    return scn(k, f)


def cat_profile():
    def f(s):
        prof_axes(s, 280, 150)
        prof(s, [(.02, .6), (.2, .6), (.35, .72), (.5, .95), (.65, .5), (.8, .18), (.98, .18)], 0, 140, 280, 150)
        prof(s, [(.02, .6), (.2, .6), (.35, .66), (.5, .78), (.65, .45), (.8, .18), (.98, .18)], 0, 140, 280, 150, RED, "5 4")
        note(s, 140, -8, "uncatalysed", 14, INK); note(s, 230, 64, "catalysed: lower E", 14, RED, "start")
        note(s, 40, 70, "reactants", 13); note(s, 232, 124, "products", 13)
    return custom("cat1", f, caption="a catalyst lowers E for the forward AND the reverse reaction")


def two_step_c():
    def f(s):
        prof_axes(s, 280, 150)
        prof(s, [(.02, .25), (.14, .25), (.24, .85), (.34, .5), (.42, .45), (.55, .65), (.66, .58), (.82, .58), (.98, .58)], 0, 140, 280, 150)
        note(s, 70, 4, "step 1: high E, slow", 13, RED); note(s, 168, 50, "step 2: lower E, faster", 13, GRN, "start")
        dline(s, (4, 100), (275, 100), GREY)
        s.arrow((258, 104), (258, 54), 2.0); note(s, 262, 84, "ΔH +", 13, INK, "start")
    return custom("pwC", f, caption="endothermic, two steps, second step easier")


def ph(k, sx=8, ex=-20):
    pass


def hump_ccl4():
    def f(s):
        prof_axes(s, 280, 150, yl="enthalpy")
        prof(s, [(.02, .70), (.2, .70), (.34, .78), (.5, 1.0), (.62, .75), (.75, .22), (.98, .22)], 0, 140, 280, 150)
        dline(s, (0, 140 - 150 * .70), (270, 140 - 150 * .70), GREY)
        s.arrow((140, 140 - 150 * .70), (140, 140 - 150 * 1.0), 2.0); note(s, 146, 140 - 150 * .85, "+62", 13, RED, "start")
        s.arrow((230, 140 - 150 * .70), (230, 140 - 150 * .22), 2.0); note(s, 236, 140 - 150 * .46, "ΔH = −61.5", 13, GRN, "start")
        note(s, 36, 140 - 150 * .76, "CCl₄ + 2H₂O", 13); note(s, 232, 140 - 150 * .12, "CO₂ + 4HCl", 13)
    return custom("ccl4", f, caption="exothermic AND E = +62: peak ≈ 62 above reactants")


def conc_time():
    def f(s):
        axes(s, 0, 0, 150, 110, "time", "concentration")
        dpath(s, [(4, -100), (20, -66), (50, -40), (90, -22), (140, -12)], INK, 2.4)
        dpath(s, [(4, -100), (10, -50), (24, -24), (50, -12), (140, -5)], RED, 2.4)
        note(s, 90, -62, "higher T: steeper", 14, RED, "start"); note(s, 76, -32, "", 12)
        s.text(240, -50, "E and ΔH unchanged", 15, color=GRN, anchor="start")
    return custom("ct", f, caption="")


def tangent_rate():
    def f(s):
        axes(s, 0, 0, 260, 140, "time / s", "absorbance")
        pts = [(0, .5), (10, .4), (20, .3), (30, .2), (40, .1), (50, .05), (60, 0)]
        P = [(x * 4, -y * 230) for x, y in pts]
        dpath(s, P, INK, 2.4)
        dline(s, (40, -130), (120, -30), RED, 2.2, "none")
        s.line((40, -130), (120, -30), 2.2)
        note(s, 90, -122, "tangent at 20 s", 14, RED, "start")
        note(s, 90, -104, "gradient ≈ −0.01 s⁻¹", 14, RED, "start")
    return custom("tang", f, caption="")


# ------------------------------------------------------------------ MCQ
ITEMS.append(item("mcq", "Q1", ri(2, 2), ans(
    A("A", "both statements are correct.")
    + steps("<b>Statement 1</b>: the catalyst (conc. H₂SO₄) and the reactants (liquid methanol and ethanoic acid) are all in the same <b>liquid phase</b> → a <b>homogeneous</b> catalyst. True",
            "<b>Statement 2</b>: the reaction is reversible. A catalyst gives a new route with a lower activation energy and it works equally on the forward and the reverse reaction. It lowers E<sub>a</sub> of the reverse reaction too. True",
            "A catalyst does not change ΔH or the position of equilibrium: it only makes the equilibrium be reached faster")
    + fin("→  A") + cat_profile()
    + '<div class="hwl">The same question (paper 13) was in the worksheet twice: kept once.</div>'),
    "9701/11/ON/25 Q15 and 9701/13/ON/25 Q15 (identical)"))

ITEMS.append(item("mcq", "Q2", ri(3, 2, (0.0, 0.34)), ans(
    A("B", "average rate = amount of H₂O₂ used ÷ time. Get the moles from the oxygen volume.")
    + steps("Room conditions: 1 mol of gas = 24.0 dm³ = 24 000 cm³",
            "n(O₂) = 160 / 24 000 = <b>6.67 × 10⁻³ mol</b>",
            "Equation 2H₂O₂ → 2H₂O + O₂: 2 mol H₂O₂ per 1 mol O₂, so n(H₂O₂) used = 2 × 6.67 × 10⁻³ = <b>1.33 × 10⁻² mol</b>",
            "Time = 5.00 min × 60 = <b>300 s</b>",
            "Rate = 1.33 × 10⁻² / 300")
    + fin("rate = 4.44 × 10⁻⁵ mol s⁻¹  →  B")
    + flow("flow2", [("160 cm³ O₂", "6.67×10⁻³ mol"), ("mol H₂O₂", "1.33×10⁻² mol"), ("rate", "4.44×10⁻⁵ mol s⁻¹")], ("× 2", "÷ 300 s"))),
    "9701/12/ON/25 Q14"))

ITEMS.append(item("mcq", "Q3", ri(3, 2, (0.35, 1.0)), ans(
    A("C", "check two things: (1) is the reaction endothermic (products HIGHER than reactants)? (2) is the second hump LOWER than the first?")
    + wrong(("A", "products lower than reactants: exothermic: ✗"),
            ("B", "exothermic: ✗"),
            ("<b>C</b>", "<b>products higher (endothermic ✓); step 1 has the tall hump (slow), step 2 the small hump (faster) ✓</b>"),
            ("D", "endothermic, but step 2 has the BIGGER hump, so step 2 is slower ✗"))
    + steps("A step with a lower activation energy has more molecules able to react, so it is faster")
    + fin("→  C") + two_step_c()),
    "9701/12/ON/25 Q15"))

ITEMS.append(item("mcq", "Q4", ri(4, 3), ans(
    A("B", "rate = (change in volume) ÷ (time). Work out P and Q from the table.")
    + steps("<b>P</b> (first 30 s) = (64 − 0) / 30 = <b>2.133 cm³ s⁻¹</b>",
            "<b>Q</b> (last 30 s, from 150 s to 180 s) = (167 − 161) / 30 = <b>0.200 cm³ s⁻¹</b>",
            "P − Q = 2.133 − 0.200 = 1.93 cm³ s⁻¹")
    + fin("P − Q = 1.93 cm³ s⁻¹  →  B") + vt_graph()),
    "9701/11/MJ/25 Q2"))

ITEMS.append(item("mcq", "Q5", ri(5, 2), ans(
    A("B", "curve Y is SLOWER to start than X but ends at a HIGHER volume: so there is more H₂O₂ in total, but it is more dilute.")
    + wrong(("A", "more MnO₂ (catalyst): faster rate, but the same final volume of O₂ ✗"),
            ("<b>B</b>", "<b>adding 0.1 mol dm⁻³ H₂O₂ dilutes the solution (slower start) but adds more H₂O₂, so more O₂ in the end ✓</b>"),
            ("C", "adding water: slower, but no extra H₂O₂ so the same final volume ✗"),
            ("D", "raising the temperature: faster and the same final volume ✗"))
    + fin("→  B")
    + custom("xy", lambda s: (axes(s, 0, 0, 220, 130, "time", "volume of O₂"),
                               dpath(s, [(4, -4), (30, -70), (60, -92), (110, -96), (210, -96)], INK, 2.4),
                               dpath(s, [(4, -4), (40, -46), (90, -86), (150, -108), (210, -112)], RED, 2.4),
                               note(s, 218, -92, "X", 15, INK, "start"), note(s, 218, -112, "Y", 15, RED, "start")), caption="")
    + own("The worksheet gave no key for this question: answer is my own working — please check")),
    "9701/11/MJ/25 Q3"))

ITEMS.append(item("mcq", "Q6", ri(6, 2), ans(
    A("D", "the highest rate needs the HIGHER temperature (T₂) AND the LOWER activation energy (E<sub>A(1)</sub>).")
    + steps("Higher temperature: the curve is flatter and moved to the right, with more molecules in the high-energy tail. That is <b>T₂</b>",
            "Lower activation energy is the line closer to the origin (left): <b>E<sub>A(1)</sub></b>",
            "The rate depends on the number of molecules with E ≥ E<sub>a</sub> (the area to the right of the E<sub>a</sub> line). That area is biggest for T₂ with E<sub>A(1)</sub>")
    + fin("T₂ and E<sub>A(1)</sub>  →  D")
    + bz("bz6", temps=(.16, .24), ea=(.5, .66), labels=[(30, 140, "T₁", INK), (84, 104, "T₂", RED)], ealab=[(.5, "EA(1)", INK), (.66, "EA(2)", INK)],
         shades=[(1, -1, .5, .98, RED)], caption="red area = molecules able to react (T₂, E_A(1))")),
    "9701/12/MJ/25 Q3"))

ITEMS.append(item("mcq", "Q7", ri(6, 3), ans(
    A("C", "rate = change in concentration ÷ time, so I need the concentration of H₂O₂ that has decomposed (in mol dm⁻³).")
    + steps("n(O₂) = 120 / 24 000 = <b>5.00 × 10⁻³ mol</b>",
            "2H₂O₂ → 2H₂O + O₂, so n(H₂O₂) decomposed = 2 × 5.00 × 10⁻³ = <b>1.00 × 10⁻² mol</b>",
            "Change in concentration = n / V = 1.00 × 10⁻² / 0.0500 dm³ = <b>0.200 mol dm⁻³</b>",
            "Time = 2.0 min = 120 s",
            "Rate = 0.200 / 120")
    + fin("rate = 0.0017 mol dm⁻³ s⁻¹  →  C")
    + '<div class="hwl">Note the units asked: mol dm⁻³ s⁻¹. The start concentration (0.50) was not needed.</div>'),
    "9701/12/MJ/25 Q9"))

ITEMS.append(item("mcq", "Q8", ri(7, 2), ans(
    A("D", "two pieces of data: ΔH is NEGATIVE (exothermic) and the activation energy is +62 kJ mol⁻¹.")
    + steps("ΔH = −61.5 kJ mol⁻¹: <b>products at a lower enthalpy than the reactants</b>. This rules out B and C (products higher)",
            "E<sub>a</sub> = +62 kJ mol⁻¹: the peak sits about 62 kJ <b>above the reactants</b>. In A the peak is almost level with the reactants (E<sub>a</sub> ≈ 0)",
            "In D the peak is about as far above the reactants as the products are below them (62 ≈ 61.5) ✓")
    + fin("→  D") + hump_ccl4()),
    "9701/12/MJ/25 Q13"))

ITEMS.append(item("mcq", "Q9", ri(8, 2), ans(
    A("C", "increasing temperature makes the reaction faster but does NOT change the activation energy or ΔH.")
    + steps("Diagram 1 (the pathway) must stay the <b>same height</b>: E<sub>A</sub> is unchanged. Options B and D show a taller hump: ✗",
            "Diagram 2: the concentration must fall <b>faster</b> (steeper curve). Option A has the same curve as the original: ✗",
            "Only C has the same E<sub>A</sub> and a steeper curve")
    + fin("→  C") + conc_time()),
    "9701/13/MJ/25 Q2"))

ITEMS.append(item("mcq", "Q10", ri(9, 2), ans(
    A("C", "higher temperature = curve Q (broader, lower peak, shifted to the right). Catalyst = lower E<sub>a</sub> = the line further left, X.")
    + steps("Compare the two curves: Q has a lower peak and a longer tail → it is the <b>higher temperature</b>",
            "A catalyst provides a route with a <b>lower</b> activation energy, so it moves the E<sub>a</sub> line to the <b>left</b>: X (nearer the origin)",
            "Higher temperature = Q, catalyst present = X")
    + fin("Q and X  →  C")
    + bz("bz10", temps=(.16, .24), ea=(.6, .72), labels=[(34, 140, "P", INK), (84, 96, "Q", RED)], ealab=[(.6, "X (catalysed)", INK), (.72, "Y", INK)])),
    "9701/13/MJ/25 Q7"))

ITEMS.append(item("mcq", "Q11", ri(10, 2), ans(
    A("D", "cooling changes the shape of the curve: the peak moves LEFT and gets HIGHER, and the tail (energy ≥ E<sub>A</sub>) gets smaller.")
    + steps("E<sub>A</sub> stays at the same energy, so the vertical dotted line does not move",
            "At the lower temperature fewer particles have energy equal to E<sub>A</sub>: the new curve passes <b>below</b> the original ×",
            "The only point below × is <b>D</b>")
    + fin("→  D")
    + bz("bz11", temps=(.2, .14), ea=(.6,), labels=[(130, 90, "lower T", RED), (150, 20, "original", INK)], colors=[INK, RED],
         extra=lambda s, fs: (s.text(W * .6, H - fs[0](.6) * H - 6, "×", 20, color=INK), s.p.append(f'<circle cx="{W * .6:.1f}" cy="{H - fs[1](.6) * H:.1f}" r="4" fill="{RED}"/>')))),
    "9701/12/FM/25 Q1"))

ITEMS.append(item("mcq", "Q12", ri(10, 3), ans(
    A("D", "the rate formula is moles of H₂O₂ per MINUTE, so keep the time in minutes.")
    + steps("n(O₂) = 180 / 24 000 = <b>7.50 × 10⁻³ mol</b>",
            "2H₂O₂ → 2H₂O + O₂: n(H₂O₂) = 2 × 7.50 × 10⁻³ = <b>1.50 × 10⁻² mol</b>",
            "Time = 90 s = <b>1.5 min</b>",
            "rate = 1.50 × 10⁻² / 1.5")
    + fin("rate = 0.010 mol min⁻¹  →  D")),
    "9701/12/FM/25 Q9"))

ITEMS.append(item("mcq", "Q13", ri(11, 2), ans(
    A("A", "the rate is the gradient of the concentration–time curve at 20 s. Convert absorbance to concentration using the calibration graph.")
    + steps("Calibration graph: 0.25 × 10⁻³ mol dm⁻³ ↔ absorbance 0.5, so <b>concentration = 0.5 × 10⁻³ × absorbance</b> (a straight line through the origin)",
            "Draw a <b>tangent</b> to the absorbance–time curve at 20 s: the gradient is about −0.010 absorbance s⁻¹",
            "Rate = −d[I₂]/dt = 0.5 × 10⁻³ × 0.010 = <b>5 × 10⁻⁶ mol dm⁻³ s⁻¹</b>")
    + fin("→  A") + tangent_rate()
    + '<div class="hwl">Iodine is the only coloured species, so its fading gives the rate of the reaction.</div>'),
    "9701/11/ON/24 Q14"))

ITEMS.append(item("mcq", "Q14", ri(12, 2), ans(
    A("A", "read what each point on the y-axis is level with on the curve.")
    + steps("<b>Point X</b> is level with the curve at E<sub>A</sub> (dotted horizontal line). So it is the number of molecules with energy <u>equal to</u> E<sub>A</sub> (a single energy value, not 'or greater')",
            "<b>Point Y</b> is level with the PEAK of the curve. So it is the largest number of molecules with the <u>same</u> energy (the most probable energy)")
    + fin("→  A")
    + bz("bz14", temps=(.18,), ea=(.62,), labels=[], extra=lambda s, fs: (dline(s, (0, H - fs[0](.62) * H), (W * .62, H - fs[0](.62) * H), RED), dline(s, (0, H - fs[0](.18) * H), (W * .18, H - fs[0](.18) * H), RED),
                                                                             note(s, -8, H - fs[0](.62) * H + 4, "X", 16, RED, "end"), note(s, -8, H - fs[0](.18) * H + 4, "Y", 16, RED, "end")))),
    "9701/11/ON/24 Q15"))

ITEMS.append(item("mcq", "Q15", ri(13, 2, (0.0, 0.245)), ans(
    A("D", "at constant temperature the SPEED and the ENERGY of the particles do not change.")
    + steps("Higher pressure squeezes the same gas into a smaller volume: <b>more particles per unit volume</b>",
            "Particles are closer together and collide <b>more frequently</b>, so more successful collisions per second → faster rate")
    + wrong(("A", "the fraction of particles with E ≥ E<sub>a</sub> depends on temperature, not pressure ✗"),
            ("B", "higher pressure means LESS space ✗"), ("C", "same temperature = same average speed ✗"),
            ("<b>D</b>", "<b>more frequent collisions ✓</b>"))
    + fin("→  D")),
    "9701/12/ON/24 Q15"))

ITEMS.append(item("mcq", "Q16", ri(13, 2, (0.25, 1.0)), ans(
    A("D", "the number of particles that can react is the area under the curve to the RIGHT of the activation energy line.")
    + steps("Catalysed reaction → lower E<sub>a</sub> (the left line). At <b>25 °C</b> (lower curve) the area to the right of it is <b>y + z</b>",
            "Uncatalysed reaction → higher E<sub>a</sub> (the right line). At <b>35 °C</b> (upper curve) the area to the right of it is <b>x + z</b>",
            "(x is the extra area under the 35 °C curve compared with 25 °C; y is the extra area gained by lowering E<sub>a</sub>.)")
    + fin("catalysed 25 °C = y + z ; uncatalysed 35 °C = x + z  →  D")
    + bz("bz16", temps=(.15, .18), ea=(.45, .6), labels=[(34, 140, "25 °C", RED), (92, 74, "35 °C", INK)], ealab=[(.45, "Ea cat.", INK), (.6, "Ea uncat.", INK)],
         colors=[RED, INK], shades=[(0, -1, .45, .6, "#2e8b3d"), (0, -1, .6, .98, RED), (1, 0, .6, .98, "#d4a017")],
         caption="green = y   red = z   yellow = x")),
    "9701/12/ON/24 Q16"))

ITEMS.append(item("mcq", "Q17", ri(14, 2), ans(
    A("B", "endothermic means products HIGHER than reactants. E<sub>a</sub> = 2 × ΔH means the peak is twice as far above the reactants as the products are.")
    + steps("Endothermic → ΔH is positive: the products line is <b>above</b> the reactants line. This rules out C and D (products lower)",
            "In A the reactants and products are at nearly the same level (ΔH ≈ 0) and the peak is tall: E<sub>a</sub> is much bigger than 2 × ΔH ✗",
            "In B the products are 1 square above the reactants (ΔH = 1) and the peak is 2 squares above the reactants (E<sub>a</sub> = 2) ✓")
    + fin("→  B")
    + custom("pwB", lambda s: (prof_axes(s, 240, 120), prof(s, [(.02, .25), (.25, .25), (.4, .4), (.5, .55), (.62, .42), (.78, .37), (.98, .37)], 0, 120, 240, 120),
                                dline(s, (4, 120 - 120 * .55), (230, 120 - 120 * .55), GREY), s.arrow((200, 90), (200, 76), 2), note(s, 206, 90, "E = 2·ΔH", 13, RED, "start")), caption="")
    + own("The key printed in the worksheet is B for this question; the explanation is my own working")),
    "9701/11/MJ/24 Q10"))

ITEMS.append(item("mcq", "Q18", ri(14, 3), ans(
    A("C", "a catalyst lowers E<sub>a</sub>. It does not change the temperature, so it cannot change the shape of the Boltzmann distribution.")
    + steps("The Boltzmann curve shows how the energies of the molecules are spread. It only changes if the <b>temperature</b> changes",
            "A (nickel) catalyst gives an alternative reaction path with <b>lower activation energy</b>: the E<sub>a</sub> line moves to the left on the same curve")
    + fin("shape does not change, E<sub>a</sub> decreases  →  C")),
    "9701/11/MJ/24 Q15"))

ITEMS.append(item("mcq", "Q19", ri(15, 2), ans(
    A("D", "experiment 2 reaches equilibrium FASTER (steeper) but gives LESS ammonia at equilibrium (lower plateau).")
    + steps("N₂ + 3H₂ ⇌ 2NH₃ is <b>exothermic</b> (ΔH = −92). A higher temperature speeds up the rate, but moves the equilibrium to the left, so the yield falls",
            "Check each option: <b>A</b> catalyst: faster, same yield ✗. <b>B</b> adding He at constant volume changes neither rate nor yield (partial pressures unchanged) ✗. <b>C</b> higher pressure: faster AND higher yield ✗. <b>D</b> 600 °C: faster, lower yield ✓")
    + fin("→  D")),
    "9701/12/MJ/24 Q13"))

ITEMS.append(item("mcq", "Q20", ri(16, 2), ans(
    A("B", "a catalyst lowers E<sub>a</sub> so a larger fraction of molecules has enough energy to react.")
    + wrong(("A", "the peak (most probable energy) stays put: the temperature has not changed ✗"),
            ("<b>B</b>", "<b>E<sub>a</sub> is lower, so more particles have E ≥ E<sub>a</sub> ✓</b>"),
            ("C", "kinetic energy depends on temperature, which is unchanged ✗"),
            ("D", "E<sub>a</sub> does decrease, but the dotted line then moves to the LEFT, not the right ✗"))
    + fin("→  B")
    + bz("bz20", temps=(.18,), ea=(.62,), labels=[(150, 28, "E_a (catalysed)", RED)], shades=[(0, -1, .45, .62, RED)],
         extra=lambda s, fs: dline(s, (W * .45, H), (W * .45, H - 60), RED, 1.8))),
    "9701/12/MJ/24 Q15"))

ITEMS.append(item("mcq", "Q21", ri(16, 3), ans(
    A("A", "experiment 2 is at a LOWER temperature (slower) but finishes at the same time, so the second change must speed the reaction up.")
    + wrong(("<b>A</b>", "<b>a catalyst speeds up the reaction without changing the amount of gas ✓ (compensates the lower temperature)</b>"),
            ("B", "more zinc: the zinc is the limiting reagent, so more gas would form: different total volume ✗"),
            ("C", "acid is already in excess, so more acid changes nothing ✗"),
            ("D", "larger lumps have a smaller surface area, so slower still ✗"))
    + fin("→  A")),
    "9701/12/FM/24 Q15"))


# ------------------------------------------------------------------ structured
def haber_profile():
    def f(s):
        prof_axes(s, 300, 150, yl="enthalpy")
        prof(s, [(.02, .8), (.2, .8), (.35, .86), (.5, .98), (.65, .5), (.8, .3), (.98, .3)], 0, 140, 300, 150)
        prof(s, [(.02, .8), (.2, .8), (.35, .82), (.5, .88), (.65, .5), (.8, .3), (.98, .3)], 0, 140, 300, 150, RED, "5 4")
        dline(s, (4, 140 - 150 * .8), (294, 140 - 150 * .8), GREY); dline(s, (4, 140 - 150 * .3), (294, 140 - 150 * .3), GREY)
        s.arrow((250, 140 - 150 * .8), (250, 140 - 150 * .3), 2.0); note(s, 256, 140 - 150 * .55, "ΔH = −92", 13, GRN, "start")
        note(s, 70, 140 - 150 * .86, "N₂ + 3H₂", 13); note(s, 260, 140 - 150 * .2, "2NH₃", 13)
        note(s, 160, 140 - 150 * 1.06, "uncatalysed", 13); note(s, 215, 140 - 150 * .9, "catalysed", 13, RED, "start")
    return custom("haberp", f, caption="")


ITEMS.append(item("struct", "Haber process: enthalpy of formation, catalyst and pressure", ri(17, 2), ans(
    '<div class="hwl">(c)(i) Table 3.1</div>'
    + steps("The enthalpy change of formation of an <b>element in its standard state</b> is zero by definition: N₂ and H₂ → <b>0</b>",
            "N₂ + 3H₂ → 2NH₃ makes <b>2</b> mol NH₃ with ΔH = −92 kJ. ΔH<sub>f</sub> is per mole: −92 / 2 = <b>−46</b>")
    + tab(["compound", "ΔH<sub>f</sub> / kJ mol⁻¹"], [("N₂", "0"), ("H₂", "0"), ("NH₃", "−46")])
    + '<div class="hwl">(c)(ii)</div>'
    + fin("The catalyst increases the rate by providing a different mechanism (alternative route) with a lower activation energy.")
    + '<div class="hwl">(c)(iii)</div>'
    + steps("Lower pressure → the gas molecules are further apart (fewer per unit volume)",
            "Collisions are less frequent, so the number of successful collisions per unit time decreases")
    + fin("The rate is lowered, because the frequency of successful collisions (number per unit time) is lower.")
    + haber_profile()
    + '<div class="hwl">Mark scheme: (i) 0 for N₂ and H₂, −46 for NH₃; (ii) lower activation energy via different mechanism; (iii) rate lowered; lower frequency of successful collisions.</div>'),
    "9701/22/FM/24 Q3(c) (mark scheme supplied)"))


def yield_bar():
    def f(s):
        pass
    return ""


ITEMS.append(item("struct", "Haber process: conditions A, B and C", ri(18, 2) + ri(19, 2), ans(
    '<div class="hwl">(a) B compared with A</div>'
    + steps("The only difference is that B contains an iron catalyst")
    + fin("No change: 58 %. A catalyst speeds up forward and reverse reactions equally, so it does not change the equilibrium yield.")
    + '<div class="hwl">(b)(i) C compared with A (temperature 500 °C → 1000 °C; same pressure)</div>'
    + steps("The forward reaction is exothermic (ΔH = −x). A higher temperature moves the equilibrium to the left (endothermic direction)")
    + fin("Yield is less in C than in A, because the forward reaction is exothermic.")
    + '<div class="hwl">(b)(ii) Rate of the forward reaction in C compared with A</div>'
    + steps("Higher temperature → molecules have more energy: <b>more collisions with energy ≥ E<sub>a</sub></b>",
            "So the <b>frequency of effective collisions increases</b>")
    + fin("The (initial) rate of the forward reaction increases.")
    + '<div class="hwl">(c)(i) K<sub>p</sub> and units</div>'
    + steps("Products over reactants, each partial pressure raised to its coefficient: p(NH₃)² / (p(N₂) × p(H₂)³)",
            "Units: atm² / (atm × atm³) = atm² / atm⁴ = <b>atm⁻²</b>")
    + fin("K<sub>p</sub> = (p<sub>NH₃</sub>)² / ((p<sub>N₂</sub>)(p<sub>H₂</sub>)³) ; units = atm⁻²")
    + '<div class="hwl">(c)(ii) Mole fraction of NH₃ in mixture D</div>'
    + ice([("N₂", "1.0", "−0.58", "0.42"), ("H₂", "3.0", "−1.74", "1.26"), ("NH₃", "0", "+1.16", "1.16")])
    + steps("1.16 mol NH₃ formed: N₂ used = 1.16 / 2 = 0.58, H₂ used = 1.16 × 3/2 = 1.74",
            "Total moles at equilibrium = 0.42 + 1.26 + 1.16 = <b>2.84</b>",
            "Mole fraction = 1.16 / 2.84")
    + fin("mole fraction of NH₃ = 0.408")
    + '<div class="hwl">(c)(iii) Partial pressure of N₂ in E</div>'
    + steps("Partial pressure = mole fraction × total pressure = 0.625 × 1000")
    + fin("p(N₂) = 625 atm")
    + '<div class="hwl">Mark scheme supplied; part (d) of this question was not in the worksheet.</div>'),
    "9701/23/MJ/24 Q2(a)–(c) (mark scheme supplied)"))


def sketch_ai():
    def f(s):
        fs = boltzmann(s, 0, H, W, H, (.18, .27), (.55,), [(40, 128, "T", INK), (118, 100, "higher T", RED)], [(.55, "EA", INK)], [INK, RED], dashes=[None, "6 4"])
    return custom("sk1", f, caption="start at origin · lower peak · peak to the right · crosses once, right of the original peak")


def sketch_iv():
    def f(s):
        fs = boltzmann(s, 0, H, W, H, (.18,), (.55,), [], [(.55, "EA", INK)])
        dline(s, (W * .36, H), (W * .36, H - 76), RED, 2.2)
        note(s, W * .36, H + 16, "new EA (Ni)", 14, RED)
        s.arrow((W * .53, H - 90), (W * .38, H - 90), 2.2)
    return custom("sk2", f, caption="nickel lowers E: the new line is to the LEFT of the original")


ITEMS.append(item("struct", "Hydrogenation of hexene, temperature, catalyst and Le Chatelier", ri(20, 2) + ri(21, 2), ans(
    '<div class="hwl">(a)(i) Sketch of the curve at a higher temperature</div>'
    + steps("Start at the origin (no molecules have zero energy / area stays the same)",
            "The peak is <b>lower</b> and moves <b>to the right</b> (more molecules with high energy)",
            "The new curve crosses the original <b>once</b>, to the right of the original peak. It ends above the original in the tail")
    + sketch_ai()
    + '<div class="hwl">(a)(ii)</div>'
    + steps("A <b>greater proportion</b> of H₂ molecules has energy ≥ the activation energy",
            "So the <b>frequency of successful collisions</b> between H₂ and C₆H₁₂ increases")
    + '<div class="hwl">(a)(iii)</div>' + fin("catalyst")
    + '<div class="hwl">(a)(iv)</div>'
    + steps("A catalyst gives an alternative route with <b>lower E<sub>A</sub></b>: draw a new vertical line to the left of the original, labelled E<sub>A</sub> (nickel / catalyst)")
    + sketch_iv()
    + '<div class="hwl">(b) Le Chatelier\'s principle</div>'
    + fin("If a change is made to a system at dynamic equilibrium, the equilibrium moves to minimise (oppose) that change in conditions.")
    + '<div class="hwl">(c) Two conclusions from Fig. 3.3</div>'
    + steps("At every pressure the 300 K (lower temperature) curve gives the <b>higher yield</b>. Lower temperature favours the product, so the <b>forward reaction is exothermic</b>",
            "The yield <b>increases</b> as the pressure rises. High pressure favours the side with <b>fewer moles of gas</b>, so (a + b) &gt; c")
    + fin("1) forward reaction is exothermic   2) (a + b) &gt; c")
    + '<div class="hwl">Mark scheme supplied. The sketches are redrawn here in the same style as the rest of the document.</div>'),
    "9701/21/MJ/25 Q3 (mark scheme supplied)"))
