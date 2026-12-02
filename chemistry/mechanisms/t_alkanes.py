import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "organic"))
from common import *

TITLE = "Alkanes: Free-Radical Substitution"
SUB = "Initiation, propagation and termination"
ITEMS = []

ITEMS.append(item("mcq", "Q37 (9701/11/MJ/25)", dxim('alx', 7),
    ans(mcq_key([("37", "C", "ethane + Br₂ (free radical): propagation gives C₂H₅Br + HBr; termination 2 •C₂H₅ → butane. H₂ is not formed. So 1 (butane) and 3 (HBr) only.")])), "9701/11/MJ/25"))
ITEMS.append(item("mcq", "Q35 (9701/12/MJ/25)", dxim('alx', 12),
    ans(mcq_key([("35", "C", "termination: •CH₂Cl + •CH₂Cl → CH₂ClCH₂Cl (HCl forms in a propagation step; H₂ and CH₂=CH₂ are not formed).")])), "9701/12/MJ/25"))
ITEMS.append(item("mcq", "Q27 (9701/11/MJ/23)", cr(8, crop=(0.77, 1.0)),
    ans(mcq_key([("27", "A", "C₄H₁₀ + Cl₂ → C₄H₉Cl + HCl is free-radical substitution (initiation, propagation, termination).")])), "9701/11/MJ/23"))

ITEMS.append(item("struct", "Q1", im(pdfimg('hy', 1, 1), crop=(0.37, 1.0)),
    ans("<b>(b)(i)</b> UV light (sunlight) / high temperature.<br>"
        "<b>(b)(ii)</b> Free-radical substitution.<br>"
        "<b>(b)(iii)</b> Termination: •C₂H₅ + •C₂H₅ → C₄H₁₀<br>"
        "<b>(b)(iv)</b> Propagation: C₂H₅Br + Br• → •C₂H₄Br + HBr &nbsp;<i>(or: •C₂H₄Br + Br₂ → C₂H₄Br₂ + Br•)</i>"),
    "Hydrocarbons Worksheet — Q1(b)"))
ITEMS.append(item("struct", "Q2", im(pdfimg('hy', 3, 2)),
    ans("<b>(c)(i)</b> Free-radical substitution:<br>"
        "&nbsp;&nbsp;<b>Initiation:</b> Cl₂ → 2Cl• &nbsp;(UV light)<br>"
        "&nbsp;&nbsp;<b>Propagation:</b> C₂H₆ + Cl• → •C₂H₅ + HCl<br>"
        "&nbsp;&nbsp;<b>Propagation:</b> •C₂H₅ + Cl₂ → C₂H₅Cl + Cl•<br>"
        "&nbsp;&nbsp;<b>Termination:</b> •C₂H₅ + Cl• → C₂H₅Cl<br>"
        "<b>(c)(ii)</b> Termination (two ethyl radicals): •C₂H₅ + •C₂H₅ → C₄H₁₀"),
    "Hydrocarbons Worksheet — Q2(c)"))
ITEMS.append(item("struct", "Q3", im(pdfimg('oc2', 3, 1)),
    ans("<b>(b)(i)</b> A free radical is a species with an <u>unpaired electron</u>.<br>"
        "<b>(b)(ii)</b> UV light (ultraviolet radiation / sunlight).<br>"
        "<b>(b)(iii)</b> Propagation: <b>1</b> Cl• + C₂H₆ → •C₂H₅ + HCl &nbsp;&nbsp; <b>2</b> •C₂H₅ + Cl₂ → C₂H₅Cl + Cl•"),
    "Organic Worksheet 2 — Q1(b)"))
ITEMS.append(item("struct", "Q4", im(pdfimg('oc2', 3, 2)),
    ans("<b>(d)(i)</b> UV light (sunlight).<br>"
        "<b>(d)(ii)</b> Table 3.2:" + tab(["name of step", "equation"], [
            ("initiation", "Cl₂ → 2Cl•"),
            ("propagation", "CH₂Cl₂ + Cl• → •CHCl₂ + HCl"),
            ("termination", "•CHCl₂ + Cl• → CHCl₃")])),
    "Organic Worksheet 2 — Q2(d)"))
