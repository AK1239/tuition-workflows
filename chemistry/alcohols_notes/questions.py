"""Past-paper questions per part, newest first (June 2026 backwards), with mark-scheme answers.

Every answer is from the official Cambridge 9701 mark scheme. MCQ reasons are own working;
the build checks the letters against the official keys.
"""
from ink import scene, skel, row
from topicnotes import A, table

MCQ = {
    "a": [
        ("s26_11:28", "B", "Steam with H<sub>3</sub>PO<sub>4</sub> gives butan-2-ol; refluxing with acidified dichromate oxidises it to butanone."),
        ("s26_11:36", "A", "LiAlH<sub>4</sub> reduces carboxylic acids; NaBH<sub>4</sub> is not strong enough."),
        ("w25_12:28", "A", "Cold dilute acidified manganate(VII) adds an OH to each carbon of the C=C: pentane-2,3-diol."),
        ("w25_12:32", "C", "Butanoic acid + LiAlH<sub>4</sub> gives butan-1-ol. A gives a secondary alcohol, B mainly propan-2-ol, D breaks the C=C."),
        ("w25_14:33", "A", "Dehydrate to cyclohexene, then oxidise with cold dilute KMnO<sub>4</sub> to the diol."),
        ("s25_11:31", "C", "Primary: 4; secondary: 3; tertiary: 1 (2-methylbutan-2-ol)."),
        ("s25_13:30", "A", "NaBH<sub>4</sub> reduces the ketone to the secondary alcohol, propan-2-ol."),
        ("s25_14:16", "A", "Rate = (0.022 − 0.019) / 60 = 5.00 × 10<sup>−5</sup> mol dm<sup>−3</sup> s<sup>−1</sup>. Alkaline hydrolysis gives the salt, HCOONa."),
        ("s25_14:27", "D", "Only in D do the C–OH carbons carry one, two and three other carbon atoms in that order."),
    ],
    "b": [
        ("w25_11:34", "D", "1 gives propan-1-ol, 2 gives sodium propoxide; only hydrolysis of the nitrile (3) gives sodium propanoate."),
        ("w25_12:37", "C", "Gas per mole: Z three OH groups → 1.5 H<sub>2</sub>; W two → 1 H<sub>2</sub>; X → 0.5 CO<sub>2</sub>; Y (NaOH) → no gas."),
        ("s25_11:28", "A", "Charge −3 with Na: three OH/COOH groups. Charge −1 with NaOH: only one COOH."),
        ("s25_12:30", "A", "A tertiary alcohol: it reacts with Na but cannot be oxidised."),
        ("s24_13:9", "C", "q = 175 × 4.18 × 23.5 = 17 190 J; n = 0.49 / 74 = 6.62 × 10<sup>−3</sup> mol; ΔH = −2600 kJ mol<sup>−1</sup>."),
        ("s24_13:29", "C", "X is butane-2,3-diol and Y is ethanoic acid: both have O–H groups that react with sodium."),
        ("w23_11:34", "B", "The ethyl group pushes electrons on to O<sup>−</sup>, so ethoxide accepts H<sup>+</sup> more readily than OH<sup>−</sup>."),
        ("s23_11:26", "D", "C<sub>3</sub>H<sub>8</sub>O + 4½O<sub>2</sub> → 3CO<sub>2</sub> + 4H<sub>2</sub>O."),
    ],
    "c": [
        ("w25_11:15", "A", "Liquid H<sub>2</sub>SO<sub>4</sub> in a liquid mixture is homogeneous; a catalyst lowers E<sub>a</sub> in both directions."),
        ("w25_14:36", "C", "The alkyl part (ethyl) comes from ethanol and the propanoate from propanoic acid."),
        ("s25_12:32", "D", "SOCl<sub>2</sub> and PCl<sub>5</sub> both give HCl gas at once."),
        ("s25_12:34", "B", "LiAlH<sub>4</sub> gives propan-1-ol; with methanoic acid it forms propyl methanoate."),
        ("s25_12:36", "D", "Dehydration gives propene; bromine adds across the C=C to give 1,2-dibromopropane."),
        ("w24_12:31", "A", "All three work: HCl adds (Markovnikov), SOCl<sub>2</sub> substitutes the OH, and chlorine substitutes in UV light."),
        ("s23_11:30", "C", "Propene from propan-1-ol is dehydration."),
        ("s23_12:33", "C", "Z is tertiary, so only X and Y are oxidised. Only Y (pentan-3-ol) gives pent-2-ene, which has cis/trans forms."),
        ("s23_13:28", "B", "3-methylbutan-2-ol is secondary and gives C<sub>5</sub>H<sub>10</sub>, M<sub>r</sub> 70."),
    ],
    "d": [
        ("s26_11:39", "D", "Reflux gives ethanoic acid: 2.76 / 46 = 0.060 mol; 0.060 × 60 × 0.75 = 2.70 g."),
        ("w25_11:33", "A", "Each CHO needs 1[O] to become COOH and the secondary OH needs 1[O], giving one H<sub>2</sub>O."),
        ("w25_12:33", "C", "Both the primary alcohol and the aldehyde are oxidised to COOH: ethanedioic acid."),
        ("w25_12:35", "B", "Q has an aldehyde (red precipitate) and no methyl ketone. R keeps C=O groups (2,4-DNPH) but has no CH<sub>3</sub>CO."),
        ("w25_12:36", "C", "Propanal is oxidised to propanoic acid in one step."),
        ("s25_14:26", "C", "U gives C<sub>5</sub>H<sub>10</sub>O<sub>2</sub>, pentanoic acid, so U is pentan-1-ol."),
        ("s25_14:34", "C", "Immediate distillation gives propanal; HCN adds to give the hydroxynitrile."),
        ("s24_12:31", "D", "Only the primary alcohol gives an aldehyde, which reacts with Fehling’s reagent."),
    ],
    "e": [
        ("s26_11:34", "D", "Three are carbonyl compounds (2,4-DNPH). Three have CH<sub>3</sub>CO or CH<sub>3</sub>CH(OH)."),
        ("w25_11:38", "C", "Ethanal, propanone and butanone."),
        ("w25_14:34", "B", "Orange precipitate and no silver mirror: a ketone. Yellow precipitate: a methyl ketone."),
        ("m25_12:31", "B", "Only 3-methylbutan-2-ol has CH<sub>3</sub>CH(OH)."),
        ("s25_11:27", "B", "A secondary alcohol on reduction, so a ketone; iodoform positive, so a methyl ketone: butanone."),
        ("s25_12:31", "D", "The test gives the propanoate ion; acid turns it into propanoic acid."),
        ("s25_13:32", "C", "Pentan-2-ol and 3-methylbutan-2-ol, each with two optical isomers: 4."),
        ("w24_11:34", "D", "Pentane-2,4-diol has two CH<sub>3</sub>CH(OH) groups, leaving HOOCCH<sub>2</sub>COOH."),
        ("w24_12:34", "B", "Butanone: a methyl ketone, no aldehyde and no OH group."),
        ("s24_12:27", "B", "Butan-2-ol oxidises to butanone, which has CH<sub>3</sub>CO."),
        ("s24_13:32", "C", "Propan-2-ol gives CHI<sub>3</sub> and CH<sub>3</sub>COO<sup>−</sup>."),
    ],
}


# ---------------------------------------------------------------- drawings for answers
def written(key, lines, width=560):
    """a few lines of hand-written formulae."""
    def f(s):
        for i, t in enumerate(lines):
            s.text(0, i * 34, t, 20, anchor="start")
        s._bb(0, -20); s._bb(width, (len(lines) - 1) * 34 + 8)
    return scene(key, f)


def two_alcohols():
    return row(skel("p2ol", 3, subs={1: [("u", "OH", 1)]}, caption="propan-2-ol"),
               skel("p1ol", 4, labels={3: "OH"}, caption="propan-1-ol"))


def propanone():
    return skel("propanone", 3, subs={1: [("u", "O", 2)]}, caption="K: propanone, CH<sub>3</sub>COCH<sub>3</sub>")


# (image name, source label, [(paper, page, start-at phrase, stop-before phrase)], answer)
ST = {
    "a": [
        ("a1", "9701/21/M/J/25 Q5(d), (e)",
         [("s25_21", 12, "A student suggests", None), ("s25_21", 13, None, None)],
         A("<b>(d)(i)</b> step 1: NaOH(aq) and heat <b>(1)</b> &nbsp; step 2: acidified potassium dichromate(VI), heat under reflux <b>(1)</b>",
           "<b>(d)(ii)</b> oxidation <b>(1)</b>",
           "<b>(e)(i)</b> LiAlH<sub>4</sub> <b>(1)</b>",
           "<b>(e)(ii)</b> HOOCCH<sub>2</sub>COOH + 8[H] → HOCH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>OH + 2H<sub>2</sub>O <b>(2)</b>",
           "<b>(e)(iii)</b> 1,3-dichloropropane <b>(1)</b>")),
        ("a2", "9701/22/O/N/24 Q2(b)(iii)",
         [("w24_22", 5, "Draw the structures of the two alcohols", "Explain why alcohols are less")],
         A("One mark for each structure: <b>(2)</b>") + two_alcohols()),
        ("a3", "9701/23/M/J/23 Q5",
         [("s23_23", 10, None, None), ("s23_23", 11, None, None)],
         A("<b>(a)</b> C<sub>3</sub>H<sub>7</sub>O <b>(1)</b>",
           "<b>(b)(i)</b> C<sub>6</sub>H<sub>10</sub>O<sub>3</sub> + 6[H] → C<sub>6</sub>H<sub>14</sub>O<sub>2</sub> + H<sub>2</sub>O <b>(1)</b>",
           "<b>(b)(ii)</b> LiAlH<sub>4</sub> (in dry ether) <b>(1)</b>",
           "<b>(c)</b> sp<sup>2</sup>: 2 &nbsp; sp<sup>3</sup>: 4 <b>(2)</b>",
           "<b>(d)</b> <b>(3)</b>")
         + table(["reagent", "X", "Y"],
                 [["sodium carbonate solution", "effervescence", "no change"],
                  ["2,4-DNPH", "orange precipitate", "no change"],
                  ["alkaline aqueous iodine", "yellow precipitate", "yellow precipitate"]])),
    ],
    "b": [
        ("b1", "9701/24/O/N/25 Q3(b)(i)",
         [("w25_24", 9, "reacts with sodium to produce", "The reaction of 2-bromopropane")],
         A("(CH<sub>3</sub>)<sub>2</sub>CHOH + Na → (CH<sub>3</sub>)<sub>2</sub>CHO<sup>−</sup>Na<sup>+</sup> + ½H<sub>2</sub> <b>(1)</b>")),
        ("b2", "9701/22/O/N/24 Q2(b)(iv)",
         [("w24_22", 5, "Explain why alcohols are less", None)],
         A("Alkyl groups are electron-donating (have a positive inductive effect). <b>(1)</b>",
           "This strengthens the O–H bond / makes H<sup>+</sup> less likely to be donated. <b>(1)</b>")),
    ],
    "c": [
        ("c1", "9701/21/O/N/25 Q4(a)",
         [("w25_21", 12, "shows a possible synthesis", "Under suitable conditions")],
         A("<b>(a)(i)</b> reduction <b>(1)</b>",
           "<b>(a)(ii)</b> PCl<sub>5</sub> / PCl<sub>3</sub> / SOCl<sub>2</sub>, or KCl (NaCl) and concentrated H<sub>2</sub>SO<sub>4</sub> or H<sub>3</sub>PO<sub>4</sub> <b>(1)</b>",
           "<b>(a)(iii)</b> C<sub>2</sub>H<sub>5</sub>CH<sub>2</sub>Cl + NaOH → C<sub>3</sub>H<sub>6</sub> + H<sub>2</sub>O + NaCl <b>(1)</b>; ethanol as solvent and heat <b>(1)</b>",
           "<b>(a)(iv)</b> concentrated H<sub>2</sub>SO<sub>4</sub> or H<sub>3</sub>PO<sub>4</sub>, or Al<sub>2</sub>O<sub>3</sub>, and heat <b>(1)</b>")),
        ("c2", "9701/24/M/J/25 Q4(a)–(c)",
         [("s25_24", 8, None, None)],
         A("<b>(a)</b> C<sub>5</sub>H<sub>10</sub>O<sub>2</sub> <b>(1)</b>", "<b>(b)</b> propyl ethanoate <b>(1)</b>",
           "<b>(c)(i)</b> condensation <b>(1)</b>",
           "<b>(c)(ii)</b> CH<sub>3</sub>COOH + CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>OH → CH<sub>3</sub>COOCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub> + H<sub>2</sub>O <b>(1)</b>",
           "<b>(c)(iii)</b> propan-1-ol <b>(1)</b>")),
    ],
    "d": [
        ("d1", "9701/21/M/J/26 Q4",
         [("s26_21", 10, None, None), ("s26_21", 11, None, None)],
         A("<b>(a)(i)</b> start: orange; after: green <b>(1)</b>",
           "<b>(a)(ii)</b> C<sub>5</sub>H<sub>12</sub>O<sub>4</sub> + 2Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup> + 16H<sup>+</sup> → C<sub>5</sub>H<sub>6</sub>O<sub>7</sub> + 4Cr<sup>3+</sup> + 11H<sub>2</sub>O <b>(1)</b>",
           "<b>(b)(i)</b> <b>(2)</b>")
         + table(["reagent", "observation with A"],
                 [["Na(s)", "effervescence (fizzing)"], ["2,4-DNPH", "none: stays orange, no precipitate"], ["Fehling’s reagent", "none"]])
         + A("<b>(b)(ii)</b> Alcohol groups are not oxidised by Fehling’s reagent (aldehydes are). <b>(1)</b>",
             "<b>(b)(iii)</b> Y: <b>(2)</b>")
         + written("s26y", ["HOOC–CO–CO–CH2–COOH"], 260)
         + A("<b>(c)</b> C <b>(1)</b>, and 8[H] with H<sub>2</sub>O to balance <b>(1)</b>:")
         + written("s26c", ["C:  CH3CH(OH)CH2CH(OH)C(OH)(CH3)CH2OH", "B + 8[H]  →  C + H2O"], 500)),
        ("d2", "9701/22/O/N/25 Q4(c)",
         [("w25_22", 11, "takes place when", None)],
         A("<b>(c)(i)</b> orange to green <b>(1)</b>",
           "<b>(c)(ii)</b> CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>OH + 2[O] → CH<sub>3</sub>CH<sub>2</sub>COOH + H<sub>2</sub>O <b>(1)</b>")),
        ("d3", "9701/22/M/J/25 Q4(c), (d)",
         [("s25_22", 11, "belong to the alcohol", None)],
         A("<b>(c)(i)</b> sp<sup>3</sup> <b>(1)</b>", "<b>(c)(ii)</b> hydrogen <b>(1)</b>",
           "<b>(c)(iii)</b> Sodium is a reducing agent (it reduces the alcohol / donates electrons to it). <b>(1)</b>",
           "<b>(d)(i)</b> (CH<sub>3</sub>)<sub>3</sub>COH <b>(1)</b>",
           "<b>(d)(ii)</b> butan-1-ol or 2-methylpropan-1-ol <b>(1)</b>",
           "<b>(d)(iii)</b> butan-2-ol, CH<sub>3</sub>CH<sub>2</sub>CH(OH)CH<sub>3</sub> <b>(1)</b>")),
    ],
    "e": [
        ("e1", "9701/24/O/N/25 Q3(a)(i)–(iii)",
         [("w25_24", 8, None, "Complete Fig. 3.2")],
         A("<b>(a)(i)</b> <b>(1)</b>") + propanone()
         + A("<b>(a)(ii)</b> yellow precipitate <b>(1)</b>", "<b>(a)(iii)</b> elimination <b>(1)</b>")),
        ("e2", "9701/22/F/M/25 Q4(a)",
         [("m25_22", 10, None, None)],
         A("<b>(a)</b> <b>(5)</b>")
         + table(["reagent", "observation", "positive result"],
                 [["acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>(aq)", "orange to green", "J and L"],
                  ["alkaline I<sub>2</sub>(aq)", "yellow precipitate", "K and L"],
                  ["2,4-DNPH", "orange precipitate", "J and K"],
                  ["Na(s)", "effervescence", "L and M"]])),
    ],
}
