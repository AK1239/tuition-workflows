from q import *

TITLE = "Alkanes"
SUB = "Free-radical substitution, combustion, crude oil and cracking"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, q(8, blank=[(0, 0, 40, 130)]), "A",
    "alkane + Cl₂ is free-radical substitution (initiation, propagation, termination). B is nucleophilic substitution, C electrophilic addition, D nucleophilic addition.", "9701/11/MJ/23 · Q27"))
ITEMS.append(mcq(2, q(9), "A",
    "a propagation step uses one radical and makes another. B and C involve H•, which is not formed; D is a termination step."))

ITEMS.append(item("struct", "", q(14),
    ans("<b>(b)(i)</b> A species with an <u>unpaired electron</u>. [1]<br>"
        "<b>(b)(ii)</b> Ultraviolet light. [1]<br>"
        "<b>(b)(iii)</b> 1&nbsp; C₂H₆ + Cl• → C₂H₅• + HCl<br>&emsp;&emsp;&emsp; 2&nbsp; C₂H₅• + Cl₂ → C₂H₅Cl + Cl• [2]"), ""))
ITEMS.append(item("struct", "", q(18),
    ans("<b>(c)(i)</b> C₁₂H₂₆ → 2C₂H₄ + C₈H₁₈ [1]"), ""))
ITEMS.append(item("struct", "", q(15),
    ans("<b>(d)(i)</b> Ultraviolet light (sunlight). [1]<br><b>(d)(ii)</b> [3]"
        + tab(["name of step", "equation"], [("initiation", "Cl₂ → 2Cl•"),
              ("propagation", "CH₂Cl₂ + Cl• → •CHCl₂ + HCl"), ("termination", "•CHCl₂ + Cl• → CHCl₃")])), ""))
ITEMS.append(item("struct", "", q(16, "16a", crop=(0.0, 0.52), blank=[(0, 0, 90, 90)]),
    ans("<b>(a)(i)</b> 2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O [2]<br>"
        "<b>(a)(ii)</b> Carbon monoxide and/or carbon (soot) is formed [1] instead of some or all of the carbon dioxide; water is still formed [1]."), ""))
ITEMS.append(item("struct", "", q(16, "16b", crop=(0.52, 1.0), blank=[(0, 530, 90, 610)]),
    ans("<b>(a)(i)</b> A compound containing carbon and hydrogen <u>only</u>. [1]<br>"
        "<b>(a)(ii)</b> Crude oil (petroleum). [1]"), ""))
ITEMS.append(item("struct", "", q(17),
    ans("<b>(a)(i)</b> Cracking. [1]<br>"
        "<b>(a)(ii)</b> They are volatile / easily vaporised, so they ignite and burn easily. [1]"), ""))
