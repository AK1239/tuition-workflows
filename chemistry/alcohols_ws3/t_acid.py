from q import *

TITLE = "Carboxylic Acids, Reduction and Esters"
SUB = "Reducing agents, esterification and ester structures"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, q(25, "q29"), "B",
    "propanoic acid + methanol (conc. H₂SO₄) → methyl propanoate, CH₃CH₂CO₂CH₃ (acid part CH₃CH₂CO–, alcohol part –OCH₃) + H₂O.", "9701/11/MJ/25 · Q29"))

diol = sk("al3_diol", 5, labels={0: "OH"}, subs={2: [("u", "OH", 1)]}, caption="butane-1,2-diol")
P = sk("al3_P", 5, labels={4: "OH"}, subs={2: [("u", "O", 2)], 3: [("d", "O", 2)]}, caption="P  (2-oxobutanoic acid)")
Qs = diol
R = sk("al3_R", 5, labels={4: "OH"}, subs={2: [("u", "OH", 1)], 3: [("d", "O", 2)]}, caption="2-hydroxybutanoic acid")
pe = sk("al3_pe", 6, labels={2: "O"}, subs={1: [("u", "O", 2)]}, caption="propyl ethanoate")
ep = sk("al3_ep", 6, labels={3: "O"}, subs={2: [("d", "O", 2)]}, caption="ethyl propanoate")

ITEMS.append(item("struct", "", q(22, "q12c"),
    ans("<b>(i)</b> reagent: acidified potassium dichromate(VI) (K₂Cr₂O₇ / H₂SO₄) [1]; conditions: heat under reflux (excess oxidising agent) [1]"
        "<br><b>(ii)</b> <b>R</b> is 2-hydroxybutanoic acid. [1]" + row(P, Qs, R)
        + "LiAlH₄ is a <u>stronger</u> reducing agent: it reduces both the ketone C=O and the carboxylic acid, so reaction 2 gives butane-1,2-diol (Q). "
          "NaBH₄ is a <u>weaker</u> reducing agent: it reduces only the ketone C=O and cannot reduce the carboxylic acid, so reaction 3 gives 2-hydroxybutanoic acid (R). [1]"),
    "Own answer — not checked against a mark scheme"))

ITEMS.append(item("struct", "", q(24, "esters", crop=(0.0, 0.155)),
    ans(row(pe, ep) + "a) propyl ethanoate, CH₃COOCH₂CH₂CH₃ &nbsp;|&nbsp; b) ethyl propanoate, CH₃CH₂COOCH₂CH₃<br>"
        "<i>Naming: first word = alcohol (alkyl) part, second word = acid part (–oic acid → –oate).</i>"),
    "Own answer — not checked against a mark scheme"))
