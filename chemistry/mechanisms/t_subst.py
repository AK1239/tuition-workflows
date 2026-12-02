import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "organic"))
from common import *

TITLE = "Halogenoalkanes: Nucleophilic Substitution"
SUB = "SₙN1 and SₙN2 mechanisms, carbocation stability"
ITEMS = []

ITEMS.append(item("mcq", "Q25 (9701/12/MJ/25)", dxim('alx', 9),
    ans(mcq_key([("25", "C", "in S<sub>N</sub>1 the carbocation intermediate is stabilised by the positive inductive effect of adjacent alkyl groups.")])), "9701/12/MJ/25"))
ITEMS.append(item("mcq", "Q29 (9701/11/MJ/23)", cr(9, crop=(0.27, 0.52)),
    ans(mcq_key([("29", "A", "elimination to give ethene needs NaOH in <b>ethanol</b> (in water substitution occurs).")])), "9701/11/MJ/23"))
ITEMS.append(item("mcq", "Q31 (9701/11/MJ/23)", cr(9, crop=(0.79, 1.0)),
    ans(mcq_key([("31", "C", "2-chloro-2-methylpropane is a <b>tertiary</b> halogenoalkane and reacts mostly by S<sub>N</sub>1.")])), "9701/11/MJ/23"))
ITEMS.append(item("mcq", "Q31 (9701/11/ON/23)", cr(2, crop=(0.665, 1.0)),
    ans(mcq_key([("31", "D", "the first step is nucleophilic <b>substitution</b> of Cl by OH (CH₃CH₂CHCl(OH) then loses HCl to give propanal).")])), "9701/11/ON/23"))

ITEMS.append(item("struct", "Q1", "<div style='min-height:75mm;break-inside:avoid'><p>What are the 2 substitution mechanisms for nucleophilic substitution, and when does each take place?</p></div>",
    ans(tab(["mechanism", "when it takes place", "features"], [
        ("S<sub>N</sub>2", "primary halogenoalkanes (secondary: mixture)", "one step; the nucleophile attacks the C bonded to the halogen from the opposite side as the C–X bond breaks; one transition state; rate depends on both reactants"),
        ("S<sub>N</sub>1", "tertiary halogenoalkanes (secondary: mixture)", "two steps; the C–X bond breaks first (slow) giving a carbocation, then the nucleophile attacks; rate depends only on the halogenoalkane")])),
    "Halogenoalkanes Worksheet 1"))
ITEMS.append(item("struct", "Q2", "<p>What carbocation is more stable (primary, secondary or tertiary) and why?</p>",
    ans("The <b>tertiary</b> carbocation is the most stable (tertiary &gt; secondary &gt; primary). It has three alkyl groups bonded to C⁺; "
        "alkyl groups have a positive inductive effect (+I), so they push electron density towards the positive carbon and help to stabilise the charge. More alkyl groups give a more stable carbocation."),
    "Halogenoalkanes Worksheet 1"))
