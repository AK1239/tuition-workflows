from common import *

TITLE = "Carbonyl Compounds"
SUB = "Aldehydes and ketones — tests, nucleophilic addition, oxidation and reduction"

ITEMS = []

# ===== MCQ (images 6-9 of the docx)
ITEMS.append(item("mcq", "Set A", dxim('cb', 6) + dxim('cb', 7) + dxim('cb', 8) + dxim('cb', 9),
    ans(mcq_key([
        ("36", "D", "X + HCN → product, M<sub>r</sub> 85 ⇒ M<sub>r</sub>(X) = 85 − 27 = 58 = propanone (C₃H₆O). It is a ketone so does not react with Fehling's reagent (propanal also 58 but reacts)."),
        ("27 (diol)", "A", "LiAlH₄ reduces both C=O groups: CH₃COCOCH(CH₃)₂ (4-methylpentane-2,3-dione) → CH₃CH(OH)CH(OH)CH(CH₃)₂ (4-methylpentane-2,3-diol)."),
        ("26 (cyanohydrin)", "D", "CN⁻ acts as the catalyst (the nucleophile that adds first). The product of pentan-3-one has no chiral centre (two identical ethyl groups); the reaction is nucleophilic (not electrophilic) addition; the intermediate has a C–O⁻ (not C–OH)."),
        ("27 (HCN)", "D", "the product (C(CH₃)(C₄H₉)(OH)CN) comes from a <b>ketone</b> by <b>nucleophilic addition</b>."),
        ("26 (R, S, T)", "A", "only R (an aldehyde, a C=O compound) reacts with 2,4-DNPH; S is a carboxylic acid and T an ester — neither gives an orange precipitate."),
        ("28", "B", "pentan-2-one + HCN → CH₃C(OH)(CN)CH₂CH₂CH₃, which has a chiral carbon (four different groups). A, C and D are wrong (CN⁻ catalyst; it is addition not condensation; nucleophilic <i>addition</i>)."),
        ("24", "D", "a secondary alcohol is oxidised to a ketone: 3-methylbutan-2-ol. (2-methylbutan-1-ol and pentan-1-ol give acids/aldehydes; 2-methylbutan-2-ol is tertiary.)"),
    ])), "Past-paper MCQs (R, S, T question and others)"))

# ===== structured
ethanal = sk("c_ethanal", 2, subs={1: [("u", "O", 2)]}, caption="ethanal (G)")
propanal = sk("c_propanal", 3, subs={2: [("d", "O", 2)]}, caption="propanal (H)")
propanone = sk("c_propanone", 3, subs={1: [("u", "O", 2)]}, caption="propanone (F)")
ethanol = sk("c_ethanol", 3, labels={2: "OH"}, caption="ethanol")
propan2ol = sk("c_p2ol", 3, subs={1: [("u", "OH", 1)]}, caption="propan-2-ol")
w_unit = sk("w_unit", 4, subs={2: [("d", "CN", 1)]}, caption="repeat unit of the polymer")
pentanal = sk("pentanal", 5, subs={4: [("d", "O", 2)]}, caption="A = pentanal")
pentan3one = sk("pentan3one", 5, subs={2: [("d", "O", 2)]}, caption="B = pentan-3-one")
penten2ol = sk("penten2ol", 5, {(0, 1)}, subs={3: [("u", "OH", 1)]}, caption="C = pent-4-en-2-ol")
d_acid = sk("d_acid", 6, labels={5: "OH"}, subs={1: [("u", "OH", 1)], 4: [("d", "O", 2)]}, caption="D = 4-hydroxypentanoic acid")

mech = nuc_add("cn_ethanal", build(2, subs={1: [("u", "O", 2)]}), 1,
               build(2, subs={1: [("u", "O", 1), ("d", "CN", 1)]}), build(2, subs={1: [("u", "OH", 1), ("d", "CN", 1)]}))

ITEMS.append(item("struct", "Q1", dxim('cb', 1),
    ans("<b>(a)</b> The carbonyl group, C=O (in ethanal, propanal and propanone).<br>"
        "<b>(b)</b> reagent: <b>2,4-dinitrophenylhydrazine (2,4-DNPH, Brady's reagent)</b> &nbsp;|&nbsp; observation: an <b>orange (yellow-orange) precipitate</b> forms with F, G and H.<br>"
        "<b>(c)(i)</b> Tollens': a silver mirror = aldehyde (G, H); no change = ketone (F). Alkaline I₂: pale yellow precipitate = contains CH₃CO– (F, G; not H)."
        + row(propanone, ethanal, propanal)
        + "<b>F</b> = propanone, <b>G</b> = ethanal, <b>H</b> = propanal.<br>"
        "<b>(c)(ii)</b> The yellow precipitate is <b>triiodomethane, CHI₃</b> (iodoform).<br>"
        "<b>(c)(iii)</b> J reacts with alkaline I₂ but is not a carbonyl compound: it contains the CH₃CH(OH)– group, e.g. <b>ethanol</b> or <b>propan-2-ol</b>:"
        + row(ethanol, propan2ol)),
    "9701/21/MJ/25 — Question 6"))

ITEMS.append(item("struct", "Q2", dxim('cb', 2),
    ans("<b>(a)</b> Repeat unit of poly(propenenitrile) (addition polymer of CH₂=CHCN):" + row(w_unit)
        + "i.e. –CH₂–CH(CN)–<br>"
        "<b>(b)(i)</b> Nucleophilic addition.<br>"
        "<b>(b)(ii)</b> Mechanism of step 1 (CN⁻ attacks the δ+ carbon of C=O; the C=O π electrons move onto O; then O⁻ picks up H⁺):"
        + '<div class="scene">' + mech.svg() + '</div>'
        + "<b>(b)(iii)</b> Dehydration of CH₃CH(OH)CN: concentrated H₂SO₄ (or H₃PO₄), heat — or Al₂O₃ with heat — to give CH₂=CHCN."),
    "9701/23/MJ/23 — Question 6"))

ITEMS.append(item("struct", "Q3", dxim('cb', 3) + dxim('cb', 4) + dxim('cb', 5),
    ans("<b>(a)</b> Structural isomerism: compounds with the <u>same molecular formula</u> but <u>different structural formulae</u>.<br>"
        "<b>(b)(i)</b> Carbonyl group (C=O) — both give an orange precipitate with 2,4-DNPH.<br>"
        "<b>(b)(ii)</b> A gives a silver mirror (aldehyde) with no yellow precipitate; B gives no reaction with Tollens' or alkaline I₂ (a ketone without CH₃CO–). "
        "A and B are straight chain, C₅H₁₀O:" + row(pentanal, pentan3one)
        + "<b>A</b> = pentanal, CH₃CH₂CH₂CH₂CHO &nbsp;|&nbsp; <b>B</b> = pentan-3-one, CH₃CH₂COCH₂CH₃ <i>(pentan-2-one would give a yellow precipitate with alkaline I₂)</i>.<br>"
        "<b>(c)(i)</b> C is a straight-chain C₅H₁₀O isomer with <b>two</b> functional groups: no 2,4-DNPH reaction (no C=O); decolourises Br₂(aq) (C=C); yellow precipitate with alkaline I₂ (CH₃CH(OH)–). "
        "Only one type of stereoisomerism ⇒ <b>C = pent-4-en-2-ol</b>, CH₂=CHCH₂CH(OH)CH₃:" + row(penten2ol)
        + "<b>(c)(ii)</b> <b>Optical isomerism</b> (enantiomers) — C₂ is a chiral carbon (H, OH, CH₃, CH₂CH=CH₂); there is no E/Z isomerism because the C=C is terminal (=CH₂).<br>"
        "<b>(d)(i)</b> Ester (a cyclic ester / lactone).<br>"
        "<b>(d)(ii)</b> Condensation (intramolecular esterification) — water is lost.<br>"
        "<b>(d)(iii)</b> D = 4-hydroxypentanoic acid, CH₃CH(OH)CH₂CH₂COOH (the –OH and –COOH join to form the ring):" + row(d_acid)),
    "9701/22/MJ/23 — Question 5"))
