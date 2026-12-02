from common import *

TITLE = "Analytical Chemistry"
SUB = "Mass spectrometry and infrared spectroscopy"

ITEMS = []

ITEMS.append(item("mcq", "Set A", dxim('an', 1) + dxim('an', 2) + dxim('an', 3) + dxim('an', 4),
    ans(mcq_key([
        ("40 (1st)", "D", "M : M+1 = 91 : 6.07 ≈ 15 : 1 ⇒ about 6 C atoms (M+1 ≈ 1.1 % per C). M and M+2 equal height ⇒ one Br atom (⁷⁹Br : ⁸¹Br = 1 : 1). 3-bromo-2,2-dimethylbutane is C₆H₁₃Br. (A and B contain Cl, which gives M : M+2 = 3 : 1; C has 7 carbons.)"),
        ("40 (IR)", "C", "peaks: C–H ≈ 2950, strong C=O ≈ 1735 and C–O ≈ 1250, and <u>no</u> broad O–H ⇒ an ester."),
        ("40 (Sb)", "B", "let the heavier isotope (¹²³Sb) be x: 121 + 2x = 121.76 ⇒ x = 0.38 ⇒ <b>38 %</b>."),
        ("40 (X → Y)", "A", "Y shows a broad O–H (2500–3000) and C=O (≈1700) ⇒ a carboxylic acid. Oxidation of a primary alcohol with acidified K₂Cr₂O₇ gives the acid: X = propan-1-ol (propan-2-ol → ketone; propanone/propanoic acid are not oxidised to an acid)."),
    ])), "Analytical Chemistry Worksheet"))

ITEMS.append(item("mcq", "Set B", dxim('an', 5) + dxim('an', 6) + dxim('an', 7),
    ans(mcq_key([
        ("40 (but-2-enoic acid)", "D", "a broad peak at 2500–3000 cm⁻¹ is the O–H bond of a carboxylic acid."),
        ("40 (Cl₂ spectrum)", "A", "1 ✓ (V and W are ³⁵Cl⁺ and ³⁷Cl⁺: A<sub>r</sub> can be calculated from their m/e and abundances); 2 ✓ (peak Z, m/e 74 = ³⁷Cl–³⁷Cl: 37.0 g = 0.5 mol = 3.011 × 10²³ molecules); 3 ✓ (peaks X, Y, Z = 70, 72, 74 give M<sub>r</sub>)."),
        ("40 (vitamin C)", "A", "vitamin C = C₆H₈O₆ (6 carbons): M+1 = 6 × 1.1 % × 7.0 = <b>0.462 %</b>."),
    ])), "Analytical Chemistry Worksheet"))

ITEMS.append(item("struct", "Q1", dxim('an', 9) + dxim('an', 10),
    ans("<b>(f)(i)</b> All three compounds (A, B and C) contain C–H bonds, so every spectrum would show an absorption at 2850–2950 cm⁻¹; it cannot distinguish them.<br>"
        "<b>(f)(ii)</b> <b>Compound A.</b> The spectrum has an absorption at 2200–2250 cm⁻¹, which is the C≡N bond (nitrile) found only in A "
        "(B would show a broad O–H of COOH and a C=O near 1700; C has no C≡N or C=O)."),
    "Analytical Chemistry Worksheet — Question 4(f)"))

h_acid = sk("h_acid", 3, labels={2: "OH"}, subs={1: [("u", "O", 2)]}, caption="H = ethanoic acid")
f_ethanal = sk("f_ethanal", 2, subs={1: [("u", "O", 2)]}, caption="F = ethanal")
ITEMS.append(item("struct", "Q2", dxim('an', 11) + dxim('an', 12),
    ans("<b>(e)(i)</b> F = ethanal; <b>H = ethanoic acid, CH₃COOH</b> (M<sub>r</sub> = 60):" + row(f_ethanal, h_acid)
        + "• a broad absorption within 3600–2500 cm⁻¹ ⇒ O–H (of a carboxylic acid);<br>"
        "• an absorption within 1670–1750 cm⁻¹ ⇒ C=O;<br>"
        "• an absorption within 1040–1300 cm⁻¹ ⇒ C–O; and the molecular ion peak m/e = 60 ⇒ M<sub>r</sub> = 60, which fits CH₃COOH.<br>"
        "<b>(e)(ii)</b> Reagent G is an <b>oxidising agent</b> (e.g. acidified K₂Cr₂O₇ — it oxidises the aldehyde to the carboxylic acid)."),
    "Analytical Chemistry Worksheet — Question 4(e)"))

ITEMS.append(item("struct", "Q3", dxim('an', 13) + dxim('an', 14),
    ans("<b>(c)(i)</b> Q has one carbon fewer than Y (CH₃OH is lost), so Q has <b>n = 12</b> carbons.<br>"
        "x = (100 × x) ÷ (1.1 × 100) = 12 ⇒ <b>x = 13.2</b> &nbsp;<i>(M+1 abundance = 12 × 1.1 % × 100 = 13.2)</i><br>"
        "<b>(c)(ii)</b> Table 6.1:" + tab(["", "observation with 2,4-DNPH"], [("Y", "orange precipitate (Y has a C=O)"), ("Q", "no precipitate (Q has only hydroxyl groups)")])
        + "<b>(c)(iii)</b> n(H₂) = 44.8 ÷ 22 400 = 0.0020 mol. &nbsp;ROH + Na → RONa + ½H₂, so 1 mol OH → ½ mol H₂.<br>"
        "0.0020 mol Q gives 0.0020 mol H₂ ⇒ 1 mol Q gives 1 mol H₂ = 2 × ½ mol ⇒ <b>2 hydroxyl groups</b>.<br>"
        "<b>(c)(iv)</b> Y has an absorption between 1670–1740 cm⁻¹ (C=O) which Q does not have; "
        "Q has a (broad) absorption between 3200–3600 cm⁻¹ (O–H) which Y does not have."),
    "9701/21/MJ/24 — Question 6(c)"))

but2one = sk("but2one", 4, subs={1: [("u", "O", 2)]}, caption="X = butanone")
but2ol = sk("but2ol_an", 4, subs={1: [("u", "OH", 1)]}, caption="W = butan-2-ol")
ITEMS.append(item("struct", "Q4", dxim('an', 15) + dxim('an', 16),
    ans("<b>(a)(i)</b> W = C₄H₁₀O has 4 C: x = (4 × 1.1 × 50) ÷ 100 = <b>2.2</b>.<br>"
        "<b>(a)(ii)</b> m/e = 29: <b>CH₃CH₂⁺</b> (C₂H₅⁺) &nbsp;|&nbsp; m/e = 59: <b>C₃H₇O⁺</b> (M⁺ − CH₃, loss of 15).<br>"
        "<b>(b)(i)</b> Table 5.3:" + tab(["absorption", "bond", "functional group containing the bond"], [("A", "O–H", "hydroxy (alcohol)"), ("B", "C=O", "carbonyl (ketone)")])
        + "<i>W has an O–H absorption and, after oxidation, X shows C=O but no O–H, so W is a secondary alcohol:</i>" + row(but2ol, but2one)),
    "Analytical Chemistry Worksheet — Question 5"))
