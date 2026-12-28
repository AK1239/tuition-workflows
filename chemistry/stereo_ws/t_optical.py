from q import *

TITLE = "Optical Isomerism"
SUB = "Chiral carbon atoms: a carbon bonded to four different groups"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, q(6), "C",
    "2-chloro-3-methylbutane, CH₃C*HClCH(CH₃)₂: C2 is bonded to H, Cl, CH₃ and CH(CH₃)₂. A, B and D have no chiral carbon."))
ITEMS.append(mcq(2, q(5), "D",
    "CH₃CH(CH₃)CH₂CH(CH₃)₂ (2,4-dimethylpentane) has <u>no chiral centre</u>. Every other hydrocarbon listed is 3-methylhexane or 2,3-dimethylpentane, both chiral."))
ITEMS.append(mcq(3, q(3), "B",
    "<b>2</b> chiral carbons: the CH bonded to NH₂, and the CH bonded to NH, CO₂CH₃ and CH₂C₆H₅.", "9701/11/ON/23 · Q26"))
ITEMS.append(mcq(4, q(2), "C",
    "CH₃CH=CHCH(OH)CH₃ has <i>cis–trans</i> isomerism at C=C and one chiral carbon, so 2 × 2 = <b>4</b> stereoisomers."))


def halothane():
    def f(s):
        at = [[0, 0, "C"], [62, 0, "C"], [-52, 0, "F"], [0, -50, "F"], [0, 50, "F"], [62, -50, "Cl"], [62, 50, "Br"], [114, 0, "H"]]
        s.mol(at, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1), (1, 6, 1), (1, 7, 1)])
        s.text(78, -9, "*", 30, color="#c0392b")
    return row(custom("ws_halo", f, caption="chiral centre marked *"))


ITEMS.append(item("struct", "", q(12),
    ans("<b>(a)</b> <b>Optical</b> isomerism. [1]<br>"
        "T has a <u>chiral carbon</u> (the CH carrying CH₃): it is bonded to four different groups (H, CH₃, CH₂CHO and CH₂CH₂CH=C(CH₃)₂). [1]<br>"
        "<i>No cis–trans isomerism: one carbon of the C=C has two CH₃ groups.</i>"), ""))
ITEMS.append(item("struct", "", q(13),
    ans("<b>(i)</b> The carbon bonded to H, Cl, Br and CF₃. [1]" + halothane()), ""))
