from q import *

TITLE = "Reactions of Alcohols"
SUB = "Dehydration, substitution, oxidation and distinguishing tests"
MCQ_UNIT = "MCQ"
ITEMS = []

ITEMS.append(mcq(1, q(9, "q40"), "1, 2 and 3 (all three)",
    "1 propan-1-ol over hot Al₂O₃ → propene + H₂O (dehydration); 2 propan-1-ol + ethanoic acid (conc. H₂SO₄) → propyl ethanoate + H₂O (esterification); 3 propan-1-ol + HBr → 1-bromopropane + H₂O (substitution).", "Original Q40"))
ITEMS.append(mcq(2, q(10, "q32"), "D",
    "liquid SOCl₂ → SO₂ + HCl and solid PCl₅ → POCl₃ + HCl; HCl is a steamy acidic gas that turns blue litmus red (3 and 4). Aqueous KCl and dilute HCl do not react with ethanol.", "Original Q32"))
ITEMS.append(mcq(3, q(11, "menthol"), "D",
    "menthol (a secondary alcohol) is <b>dehydrated</b> by hot conc. H₂SO₄: –OH and an H from a neighbouring carbon are lost, giving a C=C between the C that carried the OH and the adjacent ring carbon (the one with the isopropyl group). A has the C=C outside the ring, B is a ketone (oxidation, not dehydration) and C has the C=C next to the methyl group, which is not next to the OH carbon.", "Original Q10"))
ITEMS.append(mcq(4, q(12, "q36"), "D",
    "propan-1-ol + hot Al₂O₃ → propene (CH₃CH=CH₂); propene + Br₂ → 1,2-dibromopropane (Br on C2 and C3 as drawn in D).", "Original Q36"))
ITEMS.append(mcq(5, q(16, "q26p"), "D",
    "reflux with excess acidified dichromate: a primary alcohol → carboxylic acid (higher b.p., hydrogen bonding), a secondary alcohol → ketone (<b>lower</b> b.p. than the alcohol, no O–H hydrogen bonding). Of the choices only pentan-2-ol (D) is secondary; B is tertiary (no reaction).", "Original Q26 (compound P)"))
ITEMS.append(mcq(6, q(17, "q26x"), "A",
    "hexan-2-ol dehydrates to hex-1-ene and hex-2-ene, which are <b>structural (positional) isomers</b>. Pentan-3-ol gives only pent-2-ene (E/Z = stereoisomers), pentan-1-ol gives only pent-1-ene and propan-2-ol only propene.", "Original Q26 (alcohol X)"))
ITEMS.append(mcq(7, q(18, "q30"), "A",
    "(CH₃)₃COH is a <b>tertiary</b> alcohol: no H on the C–OH carbon, so dichromate cannot oxidise it, but the O–H still reacts with sodium (H₂). B is a ketone (no O–H), C is primary and D is secondary (both oxidised).", "Original Q30"))
ITEMS.append(mcq(8, q(19, "leaf"), "C",
    "excess hot acidified K₂Cr₂O₇ oxidises the <b>primary alcohol</b> to a carboxylic acid (via the aldehyde); dichromate does not attack the C=C, so the product is CH₃CH₂CH=CHCH₂CO₂H. Own working.", "Original Q (leaf alcohol)"))
ITEMS.append(mcq(9, q(20, "dist"), "D",
    "mild oxidation (distil) gives propanal from propan-1-ol, which forms a red precipitate with Fehling's reagent; propan-2-ol gives propanone, which does not. A and B oxidise both alcohols (purple → colourless / orange → green), and C gives propene from both.", "Original Q (propan-1-ol vs propan-2-ol)"))

ITEMS.append(item("struct", "", q(13, "q10b"),
    ans("<b>(ii)</b> (Nucleophilic) <b>substitution</b> — the –OH of the secondary alcohol (butan-2-ol) is replaced by –Br (T = 2-bromobutane). [1]"),
    "Own answer — not checked against a mark scheme"))

ITEMS.append(item("struct", "", q(15, "q11"),
    ans("<b>(a)(i)</b> reagent(s): <u>acidified potassium dichromate(VI)</u>, K₂Cr₂O₇ / H₂SO₄ (or acidified KMnO₄) [1]<br>"
        "conditions: <u>heat under reflux</u> (with excess oxidising agent, so the ethanal is fully oxidised to ethanoic acid) [1]<br>"
        "<b>(ii)</b> C₂H₅OH + 2[O] → CH₃COOH + H₂O [1]"),
    "Own answer — not checked against a mark scheme"))
