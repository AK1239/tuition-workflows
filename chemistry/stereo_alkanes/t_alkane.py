from sa import *

TITLE = "Alkanes"
SUB = "Unreactivity, free-radical substitution, cracking and isomers of alkanes"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, cr(8, crop=(0.77, 1.0)), "A",
    "C₄H₁₀ + Cl₂ → C₄H₉Cl + HCl is free-radical substitution (initiation, propagation, termination).", "9701/11/MJ/23 · Q27"))
ITEMS.append(mcq(2, dxim('alx', 7), "C",
    "HBr forms in a propagation step and butane in a termination step (2 •C₂H₅ → C₄H₁₀). H₂ is not formed, so 1 and 3 only.", "9701/11/MJ/25 · Q37"))
ITEMS.append(mcq(3, dxim('alx', 12), "C",
    "termination: •CH₂Cl + •CH₂Cl → CH₂ClCH₂Cl.", "9701/12/MJ/25 · Q35"))
ITEMS.append(mcq(4, cr(1, crop=(0.845, 1.0)), "D",
    "cracking C₁₇H₃₆ gives at least one alkane and one alkene; C₁₆H₃₄ would leave only CH₂, which is not a stable molecule.", "9701/11/ON/23 · Q28"))

ITEMS.append(item("struct", "", im(pdfimg('hy', 1, 1)),
    ans("<b>(a)</b> Add bromine: an alkene <u>decolourises</u> it quickly at room temperature because of its C=C π bond; an alkane does not (it reacts only in UV light).<br>"
        "<b>(b)(i)</b> UV light (sunlight).<br>"
        "<b>(b)(ii)</b> Free-radical substitution.<br>"
        "<b>(b)(iii)</b> •C₂H₅ + •C₂H₅ → C₄H₁₀<br>"
        "<b>(b)(iv)</b> C₂H₅Br + Br• → •C₂H₄Br + HBr &nbsp;<i>(or •C₂H₄Br + Br₂ → C₂H₄Br₂ + Br•)</i>"),
    "Hydrocarbons Worksheet · Q1(a)–(b)"))
ITEMS.append(from_bank(t_hydro, "Q2", "Hydrocarbons Worksheet · Q2"))
ITEMS.append(from_bank(t_hydro, "Q5", "Organic Worksheet 2 · Q1(b)"))
ITEMS.append(from_bank(t_hydro, "Q6", "Organic Worksheet 2 · Q2(d)"))
x = from_bank(t_hydro, "Q7", "9701/23/MJ/25 · Q3")
x['q'] = im(pdfimg('oc2', 5, 1), crop=(0.27, 1.0)) + im(pdfimg('oc2', 6, 1))
ITEMS.append(x)
ITEMS.append(from_bank(t_intro, "Q4", "Organic Worksheet 1"))

compact(ITEMS)
