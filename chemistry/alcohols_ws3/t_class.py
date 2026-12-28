from q import *

TITLE = "Classifying Alcohols"
SUB = "Primary, secondary and tertiary alcohols; acidity of alcohols"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, q(2, "cortisone"), "1, 2 and 3 (all three)",
    "cortisone has a <b>primary</b> alcohol (the –CH₂OH side chain), a <b>secondary</b> alcohol (ring HO–CH) and a <b>tertiary</b> alcohol (ring C–OH with no H). Own working.", "Original Q37"))

ITEMS.append(mcq(2, q(3, "c5h12o"), "C",
    "C₅H₁₂O alcohols: <b>4 primary</b> (pentan-1-ol, 2-methylbutan-1-ol, 3-methylbutan-1-ol, 2,2-dimethylpropan-1-ol), <b>3 secondary</b> (pentan-2-ol, pentan-3-ol, 3-methylbutan-2-ol), <b>1 tertiary</b> (2-methylbutan-2-ol) = 4, 3, 1.", "Original Q31"))

prop1 = sk("al3_p1", 4, labels={3: "OH"}, caption="propan-1-ol")
prop2 = sk("al3_p2", 3, subs={1: [("u", "OH", 1)]}, caption="propan-2-ol")

ITEMS.append(item("struct", "", q(4, "3b"),
    ans("<b>(iii)</b> Propene + H₂O (H₃PO₄ catalyst) can give two alcohols (OH on C1 or on C2): [2]" + row(prop1, prop2)
        + "<b>(iv)</b> The alkyl group (C₂H₅– / CH₃CH₂–) is <b>electron-donating</b> (positive inductive effect) [1], so it pushes electron density onto oxygen: the O–H bond is stronger / the alkoxide ion RO⁻ is <u>less stable</u> than OH⁻ (its negative charge is intensified), so alcohols lose H⁺ less easily than water. [1]"),
    "Own answer — not checked against a mark scheme"))

ITEMS.append(item("struct", "", q(5, "glucose"),
    ans("<b>(e)(i)</b> [1]" + tab(["type of alcohol group", "primary", "secondary", "tertiary"], [("number of groups", "<b>1</b>", "<b>4</b>", "<b>0</b>")])
        + "<i>HO–CH₂– is primary; the four CH(OH) groups are secondary; the C=O at the end is an aldehyde, not an alcohol.</i>"),
    "Own answer — not checked against a mark scheme"))
