"""Alcohols up to elimination (no oxidation, acids or esters) + key alkane / halogenoalkane questions.
Build: python3 toolkit/worksheet.py chemistry/alcohols_ws4"""
from ink import scene

TITLE = "Alcohols Worksheet"
SUBTITLE = "AS Chemistry 9701 &nbsp;|&nbsp; with key questions from alkanes and halogenoalkanes"
SUBJECT = "9701"
PAPERS = "~/Projects/Tuition/Chemistry/AS Level/Past Papers,~/Downloads"
OUTPUT = "Chemistry/Alcohols Worksheet 4"
MAX_PAGES = 10


def sn1():
    def f(s):
        def c(x, right=None, plus=False, extra=()):
            s.text(x, 6, "C", 20)
            s.line((x, -12), (x, -34)); s.text(x, -40, "H", 20)
            s.line((x, 14), (x, 36)); s.text(x + 8, 56, "CH3", 20)
            s.line((x - 12, 0), (x - 36, 0)); s.text(x - 60, 6, "H3C", 20)
        c(70); s.line((82, 0), (118, 0)); s.text(132, 6, "Br", 20)
        s.text(88, -14, "d+", 15); s.text(140, -16, "d-", 15)
        s.curly((100, 3), (128, 14), bend=20)
        s.arrow((172, 0), (222, 0))
        c(310); s.text(328, -8, "+", 22)
        s.text(425, 6, "O", 20); s.text(440, -6, "−", 18);
        s.line((436, 6), (456, 6)); s.text(464, 12, "CH(CH3)2", 20, anchor="start")
        s.dots(410, 0, 2, horizontal=False)
        s.curly((404, 0), (326, 4), bend=-24)
        s.text(310, 88, "+ Br^-", 18)
        s.arrow((572, 0), (622, 0))
        c(710); s.line((722, 0), (748, 0)); s.text(760, 6, "O", 20); s.line((772, 0), (794, 0)); s.text(802, 6, "CH(CH3)2", 20, anchor="start")
        s._bb(905, 0)
    return scene("ws4sn1", f)


P = lambda *a: "".join(f"<p>{x}</p>" for x in a)

SECTIONS = [
 ("Part 1: Alcohols", [
  ("s25_11", 31, "C", "Primary: pentan-1-ol, 2-methylbutan-1-ol, 3-methylbutan-1-ol, 2,2-dimethylpropan-1-ol (4). Secondary: pentan-2-ol, pentan-3-ol, 3-methylbutan-2-ol (3). Tertiary: 2-methylbutan-2-ol (1).", 88),
  ("s23_11", 26, "D", "C<sub>3</sub>H<sub>8</sub>O + 4½O<sub>2</sub> → 3CO<sub>2</sub> + 4H<sub>2</sub>O. The O atom already in the alcohol is why it needs less O<sub>2</sub> than propane (5).", 88),
  ("w23_12", 8, "B", "O<sub>2</sub> needed = 0.100 × 4.5 × 24.0 = 10.8 dm<sup>3</sup>, so 1.2 dm<sup>3</sup> is left. CO<sub>2</sub> made = 0.300 × 24.0 = 7.2 dm<sup>3</sup>. The water is liquid. Total = 8.40 dm<sup>3</sup>.", 88),
  ("s25_12", 32, "D", "SOCl<sub>2</sub> and PCl<sub>5</sub> react quickly with the OH group at room temperature and give off HCl, an acidic gas.", 88),
  ("s23_11", 30, "C", "Losing water from propan-1-ol gives propene. In A the reaction is substitution; in B complete combustion gives CO<sub>2</sub>, not CO.", 88),
  ("s25_12", 36, "D", "Dehydration gives propene, CH<sub>3</sub>CH=CH<sub>2</sub>. Bromine adds across the C=C to give 1,2-dibromopropane.", 82),
  ("s23_13", 28, "B", "M<sub>r</sub> 70 is C<sub>5</sub>H<sub>10</sub>, so the alcohol is C<sub>5</sub>H<sub>12</sub>O. A is tertiary, C has four carbons, D gives cyclopentene (M<sub>r</sub> 68).", 88),
  ("w23_11", 35, "D", "H<sub>2</sub>O is lost from the C–OH carbon and a carbon next to it, so the C=C must include the carbon that carried the OH.", 80),
  ("w24_12", 32, "B", "H can be lost from either side of the C–OH: one side gives but-1-ene, the other gives but-2-ene, which has cis and trans forms.", 72),
  ("s23_13", 29, "C", "Concentrated H<sub>2</sub>SO<sub>4</sub> gives propene. Steam with H<sub>3</sub>PO<sub>4</sub> then adds H<sub>2</sub>O, and propan-2-ol is the major product.", 88),
  ("m25_12", 33, "C", "Concentrated H<sub>3</sub>PO<sub>4</sub> dehydrates propan-2-ol to propene; HCl adds to give mainly 2-chloropropane.", 88),
  ("s24_11", 33, "D", "Dehydrate to but-1-ene, then add HBr: the major product is 2-bromobutane. B would give 1-bromobutane.", 88),
  ("w25_14", 33, "A", "Step 1 removes water to give cyclohexene (Q). Step 2 uses cold dilute acidified KMnO<sub>4</sub>, which oxidises the C=C to a diol.", 86),
  ("w25_12", 28, "A", "Cold dilute acidified MnO<sub>4</sub><sup>−</sup> adds one OH to each carbon of the C=C: pentane-2,3-diol.", 86),
  ("w24_12", 29, "A", "X is 1-bromo-1-methylcyclohexane. Aqueous NaOH substitutes Br with OH; ethanolic NaOH would cause elimination.", 86),
  ("w24_12", 31, "A", "1: electrophilic addition (Markovnikov). 2: SOCl<sub>2</sub> replaces OH with Cl. 3: free-radical substitution can replace the tertiary H.", 88),
 ], [
  ("alc1", "w25_24", "3(b)", 8, "", [(9, "reacts with sodium to produce", "The reaction of 2-bromopropane with", ("", "(a)")),
                                (9, "The reaction of 2-bromopropane with", "Suggest how the rate", ("(b)",)), (9, "Suggest how the rate", "[Total", ("(c)", "(d)"))],
   P("<b>(a)</b> (CH<sub>3</sub>)<sub>2</sub>CHOH + Na → (CH<sub>3</sub>)<sub>2</sub>CHO<sup>−</sup>Na<sup>+</sup> + ½H<sub>2</sub> <b>(1)</b>",
     "<b>(b)</b> Correct dipole and curly arrow from C–Br bond to Br <b>(1)</b>; correct carbocation intermediate <b>(1)</b>; curly arrow from lone pair on O<sup>−</sup> to C<sup>+</sup> <b>(1)</b>") + sn1()
   + P("<b>(c)</b> The rate would decrease <b>(1)</b> because the C–Br bond is weaker than the C–Cl bond, so it breaks more easily <b>(1)</b>",
       "<b>(d)</b> C<sub>6</sub>H<sub>14</sub>O + 9O<sub>2</sub> → 6CO<sub>2</sub> + 7H<sub>2</sub>O <b>(1)</b>")),
  ("alc2", "s25_22", "4(c)", 3, "", [(11, "belong to the alcohol", "shows the results of two tests", ("", "(a)", "(b)", "(c)"))],
   P("<b>(a)</b> sp<sup>3</sup> <b>(1)</b>", "<b>(b)</b> hydrogen, H<sub>2</sub> <b>(1)</b>", "<b>(c)</b> Reducing agent: sodium donates electrons to the alcohol <b>(1)</b>")),
  ("alc3", "s24_21", "6(c)(iii)", 2, "<b>Q</b> is an organic compound that contains <b>only</b> hydroxyl functional groups.",
   [(13, "Under certain conditions", "to describe and explain", ("",))],
   P("Each OH group gives ½H<sub>2</sub>: ROH + Na → RONa + ½H<sub>2</sub> <b>(1)</b>",
     "n(H<sub>2</sub>) = 0.0448 / 22.4 = 0.0020 mol, so 1 mol of Q gives 1 mol of H<sub>2</sub>: <b>2</b> OH groups <b>(1)</b>")),
  ("alc4", "w25_21", "4(a)", 4, "", [(12, "shows a possible synthesis", "Identify the type of reaction that occurs", (), ((60, 15.5, 208, 56),)),
                                   (12, "Suggest a suitable reagent for reaction 2", "Under suitable conditions", ("(a)", "(b)", "(c)"))],
   P("<b>(a)</b> PCl<sub>5</sub> / PCl<sub>3</sub> / SOCl<sub>2</sub>, or KCl / NaCl and concentrated H<sub>2</sub>SO<sub>4</sub> / H<sub>3</sub>PO<sub>4</sub> <b>(1)</b>",
     "<b>(b)</b> C<sub>2</sub>H<sub>5</sub>CH<sub>2</sub>Cl + NaOH → C<sub>3</sub>H<sub>6</sub> + H<sub>2</sub>O + NaCl <b>(1)</b>; ethanol as solvent and heat / reflux <b>(1)</b>",
     "<b>(c)</b> Concentrated H<sub>2</sub>SO<sub>4</sub> or concentrated H<sub>3</sub>PO<sub>4</sub> or Al<sub>2</sub>O<sub>3</sub>, and heat <b>(1)</b>")),
  ("alc5", "s25_24", "4(d)(iii)", 3, "", [(9, "is used to make", "[Total", ("",))],
   P("<b>step 1</b>: PCl<sub>3</sub> and heat, or HCl(g), or PCl<sub>5</sub>, or SOCl<sub>2</sub>, or NaCl / KCl and concentrated H<sub>2</sub>SO<sub>4</sub> / H<sub>3</sub>PO<sub>4</sub> <b>(1)</b>",
     "<b>step 2</b>: KCN <b>(1)</b> dissolved in ethanol and heat <b>(1)</b>")),
  ("alc6", "s23_23", "6(f)", 3, "", [(15, "Propylamine can also", "[Total", ("", "(a)", "(b)"))],
   P("<b>(a)</b> substitution <b>(1)</b>", "<b>(b)</b> ammonia, NH<sub>3</sub> <b>(1)</b>; in ethanol, heat under pressure <b>(1)</b>")),
 ]),
 ("Part 2: Alkanes", [
  ("s24_11", 28, "B", "UV in sunlight splits Cl<sub>2</sub> into radicals. Cl• takes an H atom from ethane, forming HCl.", 88),
  ("s25_13", 36, "D", "Each step uses up one radical and makes another, so both are propagation.", 88),
  ("s24_13", 27, "C", "1-chloro-2-methylbutane (2 optical isomers), 2-chloro-2-methylbutane (1), 2-chloro-3-methylbutane (2 optical isomers), 1-chloro-3-methylbutane (1): 6 in total.", 88),
 ], [
  ("alk1", "w25_22", "4(a), (b)", 7, "Fig. 4.1 shows how propane, C<sub>3</sub>H<sub>8</sub>, can be converted to propan-1-ol, CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>OH.",
   [(10, "reaction 1", "Reaction 1 is initiated", (), ((390, -3, 560, 33),)), (10, "Reaction 1 is initiated", None), (11, "State the reagent and solvent", "takes place when")],
   P("<b>(a)(i)</b> free-radical substitution <b>(1)</b>",
     "<b>(a)(ii)</b> C<sub>3</sub>H<sub>8</sub> + Cl• → CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>• + HCl <b>(1)</b><br>CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>• + Cl<sub>2</sub> → CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Cl + Cl• <b>(1)</b><br>CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>• + Cl• → CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Cl <b>(1)</b>",
     "<b>(a)(iii)</b> homolytic <b>(1)</b>", "<b>(a)(iv)</b> 1,2-dichloropropane <b>(1)</b>", "<b>(b)</b> sodium hydroxide and water <b>(1)</b>")),
 ]),
 ("Part 3: Halogenoalkanes", [
  ("s24_12", 28, "A", "1-bromopropane is primary (S<sub>N</sub>2): the lone pair on OH<sup>−</sup> attacks the δ+ carbon.", 88),
  ("w24_11", 33, "D", "The C–I bond is weaker than C–Cl, so it breaks faster. Both are primary, so the mechanism is S<sub>N</sub>2.", 86),
  ("s23_11", 31, "C", "It is tertiary, so it forms a stable tertiary carbocation: mostly S<sub>N</sub>1.", 88),
  ("s24_12", 35, "A", "Hot ethanolic NaOH causes elimination of HBr, giving propene, C<sub>3</sub>H<sub>6</sub>.", 88),
  ("w24_11", 32, "D", "X is a 2-halogenopentane. CN<sup>−</sup> takes the place of the halogen on carbon 2.", 88),
 ], [
  ("hal1", "s24_22", "4(c), (d)", 5, "", [(10, "Separate samples of", None, ("(a)",), (), 3), (11, "is heated with", "bonds are present in a molecule", ("(b)", "(i)", "(ii)"))],
   P("<b>(a)</b> 6 correct = 3 marks; 4 or 5 = 2; 2 or 3 = 1 <b>(3)</b>")
   + "<table class='t'><tr><th>reagent</th><th>CH<sub>3</sub>(CH<sub>2</sub>)<sub>5</sub>CHBrCH<sub>3</sub></th><th>CH<sub>3</sub>(CH<sub>2</sub>)<sub>5</sub>CH(OH)CH<sub>3</sub></th><th>CH<sub>3</sub>(CH<sub>2</sub>)<sub>5</sub>CHCH<sub>2</sub></th></tr>"
     "<tr><td>Br<sub>2</sub>(l) in the dark</td><td>✗</td><td>–</td><td>orange / brown to colourless</td></tr>"
     "<tr><td>PCl<sub>5</sub>(s)</td><td>–</td><td>steamy fumes</td><td>✗</td></tr>"
     "<tr><td>AgNO<sub>3</sub>(aq)</td><td>cream precipitate</td><td>✗</td><td>–</td></tr></table>"
   + P("<b>(b)(i)</b> elimination <b>(1)</b>", "<b>(b)(ii)</b> sodium hydroxide in ethanol <b>(1)</b>")),
  ("hal2", "s24_23", "4(f)", 3, "", [(11, "by drawing the structural formula of the intermediate", "[Total", ("", "(a)", "(b)"))],
   P("<b>(a)</b> (CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup>: a carbon with three CH<sub>3</sub> groups and a + charge <b>(1)</b>", "<b>(b)</b> 2-bromo-2-methylpropane, because it forms the more stable carbocation <b>(1)</b>. It has more alkyl groups attached to C<sup>+</sup>, and alkyl groups have an electron-donating inductive effect <b>(1)</b>")),
 ]),
]
