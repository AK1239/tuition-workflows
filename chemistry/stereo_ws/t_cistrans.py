from q import *

TITLE = "Cis–Trans (Geometrical) Isomerism"
SUB = "Restricted rotation about C=C and two different groups on each carbon"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, q(1), "B",
    "the two molecules differ only in the arrangement of CH₂OH and H about one C=C, so they are <b>geometrical (<i>cis/trans</i>)</b> isomers."))
ITEMS.append(mcq(2, q(7), "A",
    "1,1,2-trichloropropene is CCl₂=CClCH₃: one carbon of the C=C has <u>two identical groups</u> (two Cl)."))
ITEMS.append(mcq(3, q(4), "C",
    "<b>3</b> isomers: <i>cis,cis</i>; <i>trans,trans</i>; <i>cis,trans</i> (the same molecule as <i>trans,cis</i> because the two ends are identical)."))


def iso():
    return row(sk("ws_mbut1", 4, {(0, 1)}, subs={1: [("u", "C", 1)]}, caption="2-methylbut-1-ene", scale=0.8))


ITEMS.append(item("struct", "", q(10, blank=[(0, 0, 90, 100)], cut=(760, 920)),
    ans("<b>(a)(i)</b> <b>3-methylbut-1-ene</b>. [1]<br>"
        "<b>(a)(ii)</b> In each molecule one carbon of the C=C has <u>two identical groups</u> attached (C: two CH₃ groups; D: two H atoms). [1]<br>"
        "<b>(a)(iii)</b> CH₂=C(CH₃)CH₂CH₃ [1]" + iso()), ""))
