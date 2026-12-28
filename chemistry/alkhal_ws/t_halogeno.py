from base import *

TITLE = "Halogenoalkanes"
SUB = "Making and reacting halogenoalkanes: substitution, elimination and nitriles"
ITEMS = []
MCQ_UNIT = "question"

ITEMS.append(item("mcq", "4", q("4_1", w=78),
    ans("<b>Answer: D</b>.<br>"
        "Concentrated H₂SO₄ dehydrates butan-1-ol to but-1-ene. HBr then adds by Markovnikov addition: H goes to the CH₂ carbon and Br to the carbon with fewer H atoms, "
        "giving 2-bromobutane as the major product. "
        "A (UV light) gives a mixture by substitution, B gives 1-bromobutane, and C needs no further Br₂ step.")))

ITEMS.append(item("mcq", "5", q("4_2", w=78),
    ans("<b>Answer: C</b>.<br>"
        "2-chloro-2-methylpropane is a <b>tertiary</b> halogenoalkane. Its carbocation is stable (three alkyl groups), so it reacts mostly by S<sub>N</sub>1. "
        "A and B wrongly call it secondary; D is wrong because hydroxide does substitute it.")))

ITEMS.append(item("mcq", "6", q("4_3", w=78),
    ans("<b>Answer: C</b> (ethene).<br>"
        "Hot ethanolic NaOH causes <b>elimination</b> of HBr: CH₃CH₂Br → CH₂=CH₂ + HBr. Ethene is a colourless gas, and its C=C decolourises aqueous bromine.")))

ITEMS.append(item("mcq", "7", q("5_1", w=70),
    ans("<b>Answer: D</b> (propene).<br>"
        "Hot ethanolic NaOH causes <b>elimination</b>, not substitution: CH₃CHBrCH₃ → CH₃CH=CH₂ + HBr. Substitution (to propan-2-ol) needs aqueous NaOH.")))

ITEMS.append(item("mcq", "8", q("5_2", w=70),
    ans("<b>Answer: D</b> (2-chloro-2-methylpropane).<br>"
        "Dilute aqueous NaOH, warm: hydrolysis by S<sub>N</sub>1 first forms a carbocation. The tertiary halogenoalkane gives a tertiary carbocation, "
        "which is the most stable because of the positive inductive effect of three alkyl groups.")))

ITEMS.append(item("struct", "Q1", q(6, w=76),
    ans("<b>(iii)</b> step 1: PCl₅ at room temperature (or SOCl₂; or HCl with ZnCl₂).<br>"
        "step 2: KCN (or NaCN) in ethanol, heat under reflux.")))

ITEMS.append(item("struct", "Q2", q(7, w=76),
    ans("<b>(c)(i)</b> KCN (or NaCN) in ethanol, heat under reflux.<br>"
        "<b>(c)(ii)</b> Hydrolysis (acid hydrolysis).<br>"
        "<b>(c)(iii)</b> HOCH₂CH₂CN + 2H₂O + HCl → HOCH₂CH₂COOH + NH₄Cl")))
