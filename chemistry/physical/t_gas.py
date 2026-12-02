from pc import *

TITLE = "Ideal Gases"
SUB = "pV = nRT: pressure, volume, moles, relative molecular mass and density of gases"

ITEMS = []


# ------------------------------------------------------------------ drawings
def card(k="gascard"):
    def f(s):
        box(s, 0, 0, 440, 118, INK, 2.2)
        s.text(220, 30, "pV = nRT", 26)
        note(s, 14, 56, "p  in Pa   (kPa × 1000 ;  atm × 101 000)", 15, INK, "start")
        note(s, 14, 77, "V  in m³   (cm³ × 10⁻⁶ ;  dm³ × 10⁻³)", 15, INK, "start")
        note(s, 14, 98, "T  in K   (°C + 273)      R = 8.31 J mol⁻¹ K⁻¹", 15, INK, "start")
    return scn(k, f)


def methane():
    def f(s):
        # two containers -> one
        box(s, 0, 0, 95, 70); box(s, 150, 0, 95, 70)
        s.line((95, 22), (150, 22)); s.line((95, 48), (150, 48))
        s.text(47, 28, "16 g CH₄", 15); s.text(47, 48, "100 kPa", 14)
        s.text(197, 28, "96 g CH₄", 15); s.text(197, 48, "200 kPa", 14)
        s.text(122, -8, "1.00 m³ each", 14, color=RED)
        s.arrow((265, 35), (320, 35))
        s.text(292, 24, "open tap", 13, color=RED)
        box(s, 335, -8, 200, 96, INK, 2.4)
        s.text(430, 24, "n = 1 + 6 = 7 mol", 16)
        s.text(430, 46, "V = 2.00 m³ , T = 800 K", 15)
        s.text(435, 74, "p = nRT / V = 23.3 kPa", 16, color=GRN)
    return scn("methane", f)


def flowZn():
    def f(s):
        items = [("n(H₂)\n0.0636 mol", 0), ("n(HCl)\n0.127 mol", 170), ("V(HCl)\n63.6 cm³", 340)]
        for t, x in items:
            a, b = t.split("\n")
            box(s, x, 0, 130, 50)
            s.text(x + 65, 21, a, 16); s.text(x + 65, 41, b, 15, color=GRN)
        s.arrow((132, 25), (168, 25)); s.arrow((302, 25), (338, 25))
        note(s, 150, -8, "× 2", 15); note(s, 320, -8, "÷ 2.00", 15)
        s.text(235, 78, "Zn + 2HCl → ZnCl₂ + H₂", 17)
    return scn("flowZn", f)


def dipmol(k, kind):
    def f(s):
        if kind in ("co2", "cs2", "cos"):
            a, c, d = {"co2": ("O", "C", "O"), "cs2": ("S", "C", "S"), "cos": ("S", "C", "O")}[kind]
            s.mol([[0, 0, a], [64, 0, c], [128, 0, d]], [(0, 1, 2), (1, 2, 2)])
            if kind == "co2" or kind == "cs2":
                if kind == "co2":
                    dip(s, (54, -26), (14, -26)); dip(s, (74, -26), (114, -26))
                note(s, 64, 46, "dipoles cancel", 14)
            else:
                dip(s, (54, -26), (10, -26)); dip(s, (74, -26), (88, -26), w=1.8)
                note(s, 64, 46, "do not cancel", 14)
        else:  # so2 bent
            s.mol([[64, 0, "S"], [8, 44, "O"], [120, 44, "O"]], [(0, 1, 2), (0, 2, 1)])
            s.dots(64, -20, 2)
            dip(s, (48, 6), (24, 30)); dip(s, (80, 6), (104, 30))
            dip(s, (64, 70), (64, 104), RED, 3.0)
            note(s, 112, 98, "net dipole", 14)
    return custom(k, f, caption={"co2": "O=C=O", "cs2": "S=C=S", "cos": "S=C=O", "so2": "O=S=O"}[kind], scale=.8, pad=8)


# ------------------------------------------------------------------ MCQ
ITEMS.append(item("mcq", "Q1", gi(1, 2), ans(
    A("C", "use pV = nRT, so p = nRT / V (convert every quantity to SI units first).")
    + steps("Moles of N₂: n = m / M<sub>r</sub> = 1.00 / 28.0 = <b>0.0357 mol</b>",
            "Volume: 2.00 dm³ = 2.00 × 10⁻³ m³",
            "Temperature: 40.0 °C + 273 = <b>313 K</b>",
            "p = nRT / V = (0.0357 × 8.31 × 313) / (2.00 × 10⁻³) = 4.64 × 10⁴ Pa")
    + fin("p ≈ 46 400 Pa  →  C") + card()
    + '<div class="hwl">Common slip: leaving V in dm³ gives 46.4 Pa. Using 2.00 × 10⁻⁶ gives 4.64 × 10⁷ Pa. Check the power of ten.</div>'),
    "9701/13/ON/25 Q11"))

ITEMS.append(item("mcq", "Q2", gi(1, 4), ans(
    A("B", "n = pV / RT with every unit converted.")
    + steps("p = 100 kPa = 1.00 × 10⁵ Pa", "V = 240 cm³ = 240 × 10⁻⁶ = 2.40 × 10⁻⁴ m³", "T = 37 + 273 = 310 K",
            "n = pV / RT = (1.00 × 10⁵ × 2.40 × 10⁻⁴) / (8.31 × 310) = 24.0 / 2576")
    + fin("n = 9.32 × 10⁻³ mol  →  B")
    + '<div class="hwl">Sense check: 1 mol of gas is about 24 dm³ at room conditions, so 0.24 dm³ must be about 0.01 mol.</div>'),
    "9701/12/MJ/25 Q12"))

ITEMS.append(item("mcq", "Q3", gi(1, 3), ans(
    A("A", "the pressure after opening the tap depends only on the TOTAL moles, the TOTAL volume and the new temperature. The old pressures are not needed.")
    + steps("M<sub>r</sub>(CH₄) = 16.0, so left container 16 g = <b>1 mol</b>, right container 96 g = <b>6 mol</b>",
            "Total n = 1 + 6 = <b>7 mol</b> (all of it is now free to spread out)",
            "Total volume = 1.00 + 1.00 = <b>2.00 m³</b> (the tap connects the two containers)",
            "p = nRT / V = (7 × 8.31 × 800) / 2.00 = 2.33 × 10⁴ Pa")
    + fin("p = 23.3 kPa  →  A") + methane()),
    "9701/11/MJ/25 Q13"))

ITEMS.append(item("mcq", "Q4", gi(2, 2), ans(
    A("D", "rearrange pV = nRT with n = m / M<sub>r</sub> to make M<sub>r</sub> the subject.")
    + steps("pV = (m / M<sub>r</sub>) RT", "M<sub>r</sub> = mRT / pV  (mass × R × T on top, pressure × volume underneath)",
            "Convert V: 65.0 cm³ = 65.0 × <b>10⁻⁶</b> m³ (cm³ → m³ is 10⁻⁶; 10⁻³ is for dm³)",
            "M<sub>r</sub> = (0.15 × 8.31 × 405) / (1 × 10⁵ × 65 × 10⁻⁶)")
    + wrong(("A", "pV / RT with m in the wrong place: this is a number of moles, not M<sub>r</sub>"),
            ("B", "uses 10⁻³ for cm³: wrong power of ten"),
            ("C", "wrong place AND wrong power of ten"),
            ("<b>D</b>", "<b>correct: mRT on top, pV underneath, cm³ → 10⁻⁶</b>"))
    + fin("→  D")),
    "9701/13/MJ/25 Q14"))

ITEMS.append(item("mcq", "Q5", gi(2, 3), ans(
    A("C", "work backwards: gas volume → moles of H₂ → moles of HCl → volume of acid.")
    + steps("Equation: Zn + 2HCl → ZnCl₂ + H₂ (excess Zn, so all the HCl reacts)",
            "n(H₂) = pV / RT = (101 000 × 1.534 × 10⁻³) / (8.31 × 293) = 154.9 / 2435 = <b>0.0636 mol</b>",
            "Ratio 2 HCl : 1 H₂, so n(HCl) = 2 × 0.0636 = <b>0.127 mol</b>",
            "V = n / c = 0.127 / 2.00 = 0.0636 dm³ = <b>63.6 cm³</b>")
    + fin("x = 63.6 cm³  →  C") + flowZn()),
    "9701/12/FM/25 Q8"))

ITEMS.append(item("mcq", "Q6", gi(2, 4), ans(
    A("C", "convert to SI units, find n = m / M<sub>r</sub>, then V = nRT / p.")
    + steps("1 atm = 101 kPa, so p = 2.0 × 101 000 = <b>2.02 × 10⁵ Pa</b>", "T = 50 + 273 = <b>323 K</b>",
            "n(N₂) = 1.0 / 28.0 = 0.0357 mol (nitrogen is N₂, M<sub>r</sub> = 28.0)",
            "V = nRT / p = (0.0357 × 8.31 × 323) / (2.02 × 10⁵) = 4.74 × 10⁻⁴ m³",
            "Convert to cm³: 4.74 × 10⁻⁴ m³ × 10⁶ = <b>474 cm³</b>")
    + fin("V ≈ 470 cm³  →  C")),
    "9701/12/ON/24 Q7"))

ITEMS.append(item("mcq", "Q7", gi(3, 2), ans(
    A("B", "density = mass / volume. Put m = n M<sub>r</sub> into pV = nRT and the volume cancels out.")
    + steps("pV = (m / M<sub>r</sub>) RT  →  <b>ρ = m / V = p M<sub>r</sub> / RT</b>",
            "M<sub>r</sub>(F₂) = 2 × 19.0 = 38.0 g mol⁻¹; T = 32 + 273 = 305 K; p = 100 000 Pa",
            "ρ = (100 000 × 38.0) / (8.31 × 305) = 1.50 × 10³ g m⁻³",
            "Convert: 1 m³ = 1000 dm³, so 1.50 × 10³ g m⁻³ = <b>1.50 g dm⁻³</b>")
    + fin("ρ ≈ 1.5 g dm⁻³  →  B")),
    "9701/11/MJ/24 Q7"))

ITEMS.append(item("mcq", "Q8", gi(3, 3), ans(
    A("B", "n = m / M<sub>r</sub>, then V = nRT / p in m³, then convert to dm³.")
    + steps("n(N₂) = 1.00 / 28.0 = 0.0357 mol", "T = 50.0 + 273 = 323 K; p = 120 kPa = 1.20 × 10⁵ Pa",
            "V = nRT / p = (0.0357 × 8.31 × 323) / (1.20 × 10⁵) = 7.99 × 10⁻⁴ m³",
            "1 m³ = 1000 dm³, so V = 7.99 × 10⁻⁴ × 1000 = <b>0.799 dm³</b>")
    + fin("V = 0.799 dm³  →  B")
    + '<div class="hwl">Option D (22.4 dm³) is the molar volume at s.t.p. and does not apply to 1.00 g.</div>'),
    "9701/12/MJ/24 Q7"))

# ------------------------------------------------------------------ structured
ITEMS.append(item("struct", "KClO₃ + glucose", gi(4, 2), ans(
    '<div class="hwl">(d)(i)</div>'
    + steps("Use pV = nRT with n = 1 mol: V = nRT / p", "V = (1 × 8.31 × 630) / (1.00 × 10⁵) = 5235.3 / 100 000")
    + fin("volume of 1 mol of gas = 0.0524 m³")
    + '<div class="hwl">(d)(ii)</div>'
    + steps("Moles of glucose: M<sub>r</sub>(C₆H₁₂O₆) = 180, so n = 5.00 / 180 = <b>0.0278 mol</b>",
            "Gases formed per 1 mol glucose: 6 CO₂ + 6 H₂O = <b>12 mol of gas</b> (KC<i>l</i> is not a gas)",
            "Total moles of gas = 12 × 5.00 / 180 = <b>0.333 mol</b>",
            "Volume = moles × volume of 1 mol (from (d)(i)) = 0.333 × 0.0524")
    + fin("total volume of gas released = 0.0175 m³")
    + '<div class="hwl">Mark scheme: M1 moles of gas = 12 × 5.00/180; M2 volume = M1 × (d)(i) = 0.0175 m³.</div>'),
    "9701/21/ON/23 Q3(d)"))

ITEMS.append(item("struct", "Dipole moments of CO₂, SO₂, CS₂ and COS", gi(5, 2), ans(
    '<div class="hwl">(e)(i) A molecule has an overall dipole moment only if its bond dipoles do not cancel.</div>'
    + tab(["compound", "shape", "bond dipoles", "overall dipole moment"], [
        ("O=C=O", "linear", "two equal C→O dipoles pointing in opposite directions", "none — cancel"),
        ("<b>O=S=O</b>", "bent (V-shaped, lone pair on S)", "two S→O dipoles at an angle, they add up", "<b>✓ yes</b>"),
        ("S=C=S", "linear", "two equal C→S dipoles, opposite directions", "none — cancel"),
        ("<b>S=C=O</b>", "linear", "C=O dipole is larger than C=S dipole, so they do not cancel", "<b>✓ yes</b>")])
    + row(dipmol("d_co2", "co2"), dipmol("d_so2", "so2"), dipmol("d_cs2", "cs2"), dipmol("d_cos", "cos"))
    + '<div class="hwl">(e)(ii)</div>'
    + steps("Convert units: p = 103 kPa = 103 000 Pa; V = 127 cm³ = 127 × 10⁻⁶ m³; T = 150 + 273 = 423 K",
            "Use pV = (m / M<sub>r</sub>) RT, so M<sub>r</sub> = mRT / pV",
            "M<sub>r</sub> = (0.284 × 8.31 × 423) / (103 000 × 127 × 10⁻⁶) = 998.3 / 13.08",
            "M<sub>r</sub> = 76.3. Compare with the table: CO₂ = 44, SO₂ = 64, <b>CS₂ = 76</b>, COS = 60")
    + fin("M<sub>r</sub> = 76.3 ; compound = CS₂"
          )),
    "9701/22/FM/23 Q1(e)"))
