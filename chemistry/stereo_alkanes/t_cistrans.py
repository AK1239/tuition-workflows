from sa import *

TITLE = "Stereoisomerism: Cis–Trans (E/Z) Isomerism"
SUB = "Meaning of stereoisomerism, restricted rotation about C=C, cis and trans forms"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, dxim('alx', 14, crop=(0.0, 0.39)), "B",
    "three isomers of C₂H₂Br₂: 1,1-dibromoethene, <i>cis</i>-1,2-dibromoethene and <i>trans</i>-1,2-dibromoethene.", "9701/12/MJ/25 · Q38"))
ITEMS.append(mcq(2, cr(8, crop=(0.29, 0.51)), "B",
    "concentrated H₂SO₄ dehydrates pentan-3-ol to pent-2-ene, which exists as <i>cis</i> and <i>trans</i> isomers. A, C and D give a single product with no stereoisomers.", "9701/11/MJ/23 · Q25"))
ITEMS.append(mcq(3, cr(9, crop=(0.0, 0.27)), "C",
    "14.3 % H gives CH₂ (alkenes, CₙH₂ₙ). 0.799 g Br₂ = 0.0050 mol, so M<sub>r</sub> = 0.280 ÷ 0.0050 = 56 = C₄H₈: "
    "but-1-ene, <i>cis</i>-but-2-ene, <i>trans</i>-but-2-ene and 2-methylpropene = <b>4</b>.", "9701/11/MJ/23 · Q28"))

ITEMS.append(from_bank(t_intro, "Q6"))
ITEMS.append(from_bank(t_intro, "Q1"))
x = from_bank(t_intro, "Q7", "Organic Worksheet 2")
x['q'] = im(pdfimg('oc2', 4, 1), crop=(0.0, 0.84)) + im(pdfimg('oc2', 4, 1), crop=(0.94, 1.0))
ITEMS.append(x)
ITEMS.append(item("struct", "", cr(15, crop=(0.0, 0.39)),
    ans("<b>(a)(i)</b> <b>3-methylbut-1-ene</b>.<br>"
        "<b>(a)(ii)</b> In each one, a carbon of the C=C has <u>two identical groups</u> attached: in C it has two CH₃ groups, in D it has two H atoms."),
    "9701/21/ON/23 · Q4(a)(i)–(ii)"))
ITEMS.append(from_bank(t_hydro, "Q4", "Hydrocarbons Worksheet · part (d)"))

compact(ITEMS)
