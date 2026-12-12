"""The notes, one block of HTML per part of topic 16.1."""
from diagrams import *
from topicnotes import h, keep, d, eq, ex, table

H2 = "H<sub>2</sub>"
H2O = "H<sub>2</sub>O"
CR = "Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup>"

NA = "".join([
    keep(h("What is an alcohol?"),
         d("Alcohol", "an organic compound containing a hydroxyl group, –OH, bonded to a saturated carbon atom."),
         "<ul><li>General formula of the simple alcohols: C<sub>n</sub>H<sub>2n+1</sub>OH.</li>"
         "<li>Names end in <b>-ol</b>, with a number for the position: propan-1-ol, propan-2-ol.</li>"
         "<li>Two OH groups = <b>diol</b> (ethane-1,2-diol); three = <b>triol</b> (propane-1,2,3-triol).</li>"
         "<li>Small alcohols mix with water and have high boiling points because of <b>hydrogen bonding</b>.</li></ul>"),
    keep(h("Primary, secondary, tertiary"),
         "<p>Look at the carbon that carries the OH and count the <b>carbon atoms joined to it</b>.</p>", classes(),
         "<p>Methanol is counted as primary. In a diol or triol, classify <b>each</b> OH group separately: "
         "propane-1,2,3-triol has two primary OH groups and one secondary.</p>"),
    keep(h("Making alcohols"), making_map()),
    keep(table(["from", "reagents and conditions", "type of reaction", "example"],
               [["alkene", f"{H2O}(g), H<sub>3</sub>PO<sub>4</sub> catalyst, heat and pressure", "electrophilic addition", f"C<sub>2</sub>H<sub>4</sub> + {H2O} → C<sub>2</sub>H<sub>5</sub>OH"],
                ["alkene", "cold, dilute, acidified KMnO<sub>4</sub>", "oxidation (to a diol)", f"C<sub>2</sub>H<sub>4</sub> + [O] + {H2O} → HOCH<sub>2</sub>CH<sub>2</sub>OH"],
                ["halogenoalkane", "NaOH(aq), heat under reflux", "nucleophilic substitution", "C<sub>2</sub>H<sub>5</sub>Br + NaOH → C<sub>2</sub>H<sub>5</sub>OH + NaBr"],
                ["aldehyde", "NaBH<sub>4</sub>, or LiAlH<sub>4</sub>", "reduction → 1°", "CH<sub>3</sub>CHO + 2[H] → CH<sub>3</sub>CH<sub>2</sub>OH"],
                ["ketone", "NaBH<sub>4</sub>, or LiAlH<sub>4</sub>", "reduction → 2°", "CH<sub>3</sub>COCH<sub>3</sub> + 2[H] → CH<sub>3</sub>CH(OH)CH<sub>3</sub>"],
                ["carboxylic acid", "LiAlH<sub>4</sub> in dry ether", "reduction → 1°", f"CH<sub>3</sub>COOH + 4[H] → CH<sub>3</sub>CH<sub>2</sub>OH + {H2O}"],
                ["ester", "dilute acid, heat (reversible)", "hydrolysis", f"CH<sub>3</sub>COOC<sub>2</sub>H<sub>5</sub> + {H2O} ⇌ CH<sub>3</sub>COOH + C<sub>2</sub>H<sub>5</sub>OH"],
                ["ester", "dilute alkali, heat (goes to completion)", "hydrolysis", "CH<sub>3</sub>COOC<sub>2</sub>H<sub>5</sub> + NaOH → CH<sub>3</sub>COONa + C<sub>2</sub>H<sub>5</sub>OH"]])),
    keep("<ul><li><b>[H]</b> stands for one hydrogen atom from a reducing agent; <b>[O]</b> for one oxygen atom from an oxidising agent.</li>"
         "<li><b>NaBH<sub>4</sub> cannot reduce carboxylic acids.</b> Only LiAlH<sub>4</sub> can.</li>"
         "<li>Steam on an unsymmetrical alkene gives mostly the secondary alcohol (the OH joins the carbon with fewer H atoms, through the more stable carbocation).</li></ul>",
         ex("working backwards", "Which compound gives butan-2-ol when warmed with NaBH<sub>4</sub>?",
            ["Butan-2-ol is a <b>secondary</b> alcohol, so it comes from a <b>ketone</b>.",
             "Put C=O where the CH(OH) is: CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>, <b>butanone</b>."])),
])

NB = "".join([
    keep(h("Combustion"),
         "<p>Alcohols burn in a good supply of oxygen with a clean blue flame, giving carbon dioxide and water. Ethanol is used as a fuel (bioethanol).</p>",
         eq(f"C<sub>2</sub>H<sub>5</sub>OH + 3O<sub>2</sub> → 2CO<sub>2</sub> + 3{H2O}"),
         ex("balancing", "Write the equation for the complete combustion of butan-1-ol, C<sub>4</sub>H<sub>10</sub>O.",
            ["4 C give 4CO<sub>2</sub>; 10 H give 5H<sub>2</sub>O: that needs 13 O atoms.",
             "The alcohol already has 1 O, so 12 come from 6O<sub>2</sub>.",
             f"<b>C<sub>4</sub>H<sub>9</sub>OH + 6O<sub>2</sub> → 4CO<sub>2</sub> + 5{H2O}</b>"])),
    keep(h("Reaction with sodium"),
         eq(f"2C<sub>2</sub>H<sub>5</sub>OH + 2Na → 2C<sub>2</sub>H<sub>5</sub>O<sup>−</sup>Na<sup>+</sup> + {H2}", "product: sodium ethoxide &nbsp;·&nbsp; a redox reaction: sodium is the reducing agent"),
         "<ul><li>Observations: steady <b>effervescence</b>; the sodium dissolves; a white solid is left if the excess alcohol is evaporated.</li>"
         "<li>The reaction is <b>slower and gentler than with water</b>.</li>"
         "<li>Every OH group (in an alcohol or a carboxylic acid) gives <b>½ mol of H<sub>2</sub></b>.</li></ul>",
         ex("gas volume", "What volume of hydrogen, at room conditions, is made when 0.10 mol of ethane-1,2-diol reacts with excess sodium?",
            ["Two OH groups per molecule, so 1 mol gives 1 mol of H<sub>2</sub>.",
             "Volume = 0.10 × 24.0 = <b>2.4 dm<sup>3</sup></b>"])),
    keep(h("Acidity: alcohols compared with water"),
         "<p>An acid is a proton (H<sup>+</sup>) donor. Alcohols can donate H<sup>+</sup>, but <b>even less well than water</b>: "
         "ROH ⇌ RO<sup>−</sup> + H<sup>+</sup></p>", acidity()),
    keep('<div class="def"><b>The explanation to write:</b> the alkyl group is <b>electron-donating</b> (positive inductive effect). '
         "This pushes electron density onto the oxygen, so the O–H bond is less likely to lose H<sup>+</sup>, and the alkoxide ion, with more concentrated negative charge, "
         "accepts H<sup>+</sup> more readily. So alcohols are <b>weaker acids</b> than water, and ethoxide is a <b>stronger base</b> than OH<sup>−</sup>.</div>",
         table(["does it react with…", "water", "ethanol", "ethanoic acid"],
               [["Na(s)", "yes (fast)", "yes (slow)", "yes"],
                ["NaOH(aq)", "—", "no", "yes"],
                ["Na<sub>2</sub>CO<sub>3</sub>(aq)", "—", "no", "yes: CO<sub>2</sub> fizzes"]]),
         "<p>Acid strength: ethanoic acid &gt; water &gt; ethanol.</p>"),
])

NC = "".join([
    keep(h("Substitution: alcohol → halogenoalkane"),
         "<p>The whole –OH group is replaced by a halogen atom.</p>",
         table(["reagent", "conditions", "equation (ethanol)", "also seen"],
               [["HX(g), e.g. HBr", "heat", f"C<sub>2</sub>H<sub>5</sub>OH + HBr → C<sub>2</sub>H<sub>5</sub>Br + {H2O}", "—"],
                ["KCl + conc. H<sub>2</sub>SO<sub>4</sub> or conc. H<sub>3</sub>PO<sub>4</sub>", "heat", f"C<sub>2</sub>H<sub>5</sub>OH + HCl → C<sub>2</sub>H<sub>5</sub>Cl + {H2O}", "HCl is made in the flask"],
                ["PCl<sub>3</sub>", "heat", "3C<sub>2</sub>H<sub>5</sub>OH + PCl<sub>3</sub> → 3C<sub>2</sub>H<sub>5</sub>Cl + H<sub>3</sub>PO<sub>3</sub>", "—"],
                ["PCl<sub>5</sub>", "room temperature", "C<sub>2</sub>H<sub>5</sub>OH + PCl<sub>5</sub> → C<sub>2</sub>H<sub>5</sub>Cl + POCl<sub>3</sub> + HCl", "misty fumes of HCl"],
                ["SOCl<sub>2</sub>", "room temperature", "C<sub>2</sub>H<sub>5</sub>OH + SOCl<sub>2</sub> → C<sub>2</sub>H<sub>5</sub>Cl + SO<sub>2</sub> + HCl", "both by-products are gases"]]),
         "<p><b>Test for an –OH group:</b> add solid PCl<sub>5</sub> to the dry liquid: steamy fumes that turn damp blue litmus red. (Carboxylic acids do this too.)</p>"),
    keep(h("Dehydration: alcohol → alkene"),
         d("Dehydration", "an elimination reaction in which a molecule of water is removed."),
         eq(f"C<sub>2</sub>H<sub>5</sub>OH → C<sub>2</sub>H<sub>4</sub> + {H2O}", "pass the vapour over heated Al<sub>2</sub>O<sub>3</sub>, or heat with concentrated H<sub>2</sub>SO<sub>4</sub> or H<sub>3</sub>PO<sub>4</sub>"),
         dehydration()),
    keep(h("Esterification: alcohol → ester"),
         d("Condensation reaction", "two molecules join together and a small molecule, such as water, is eliminated."),
         ester()),
    keep("<p><b>Naming:</b> the alkyl part comes from the <b>alcohol</b>, the “-oate” part from the <b>acid</b>. "
         "The reaction is reversible, so the yield is less than 100%.</p>",
         ex("name the ester", "Name the ester made from propan-1-ol and methanoic acid.",
            ["alcohol: propan-1-ol → <b>propyl</b>; acid: methanoic → <b>methanoate</b>",
             "<b>propyl methanoate</b>, HCOOCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>"])),
])

ND = "".join([
    keep(h("The oxidising agents"),
         table(["oxidising agent", "colour change when it oxidises something"],
               [["K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> + dilute H<sub>2</sub>SO<sub>4</sub>", f"<b>orange → green</b> ({CR} → Cr<sup>3+</sup>)"],
                ["KMnO<sub>4</sub> + dilute H<sub>2</sub>SO<sub>4</sub>", "<b>purple → colourless</b> (MnO<sub>4</sub><sup>−</sup> → Mn<sup>2+</sup>)"]]),
         "<p>What you get depends on the class of alcohol and, for a primary alcohol, on how you heat it.</p>", oxidation_paths()),
    keep(h("Distillation or reflux?"), apparatus(),
         "<p>An aldehyde has no hydrogen bonds between its molecules, so it boils <b>lower</b> than the alcohol and the acid. "
         "Distilling at once removes it before it can be oxidised again. To get the acid, use <b>excess</b> oxidising agent and reflux.</p>"),
    keep(h("Equations with [O]"),
         eq(f"CH<sub>3</sub>CH<sub>2</sub>OH + [O] → CH<sub>3</sub>CHO + {H2O}", "distil"),
         eq(f"CH<sub>3</sub>CH<sub>2</sub>OH + 2[O] → CH<sub>3</sub>COOH + {H2O}", "reflux, excess oxidising agent"),
         eq(f"CH<sub>3</sub>CH(OH)CH<sub>3</sub> + [O] → CH<sub>3</sub>COCH<sub>3</sub> + {H2O}", "secondary alcohol")),
    keep(h("Telling the three classes apart"), dichromate_tubes(),
         table(["alcohol", "with warm acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>", "distil, then test the product with Fehling’s or Tollens’"],
               [["primary", "orange → green", "aldehyde: red precipitate / silver mirror"],
                ["secondary", "orange → green", "ketone: no change"],
                ["tertiary", "stays orange", "not needed"]])),
    keep("<p>2,4-dinitrophenylhydrazine gives an orange precipitate with <b>both</b> aldehydes and ketones, and none with alcohols or carboxylic acids.</p>",
         ex("yield", "4.60 g of ethanol is refluxed with excess acidified dichromate and 4.20 g of ethanoic acid is collected. Find the percentage yield.",
            ["moles of ethanol = 4.60 / 46.0 = 0.100, so at most 0.100 mol of acid",
             "maximum mass = 0.100 × 60.0 = 6.00 g",
             "yield = 4.20 / 6.00 × 100 = <b>70.0%</b>"])),
])

NE = "".join([
    keep(h("What the test finds"),
         d("Tri-iodomethane (iodoform) test", "warm with alkaline aqueous iodine; a pale yellow precipitate of tri-iodomethane, CHI<sub>3</sub>, shows a CH<sub>3</sub>CH(OH)– group (or a CH<sub>3</sub>CO– group)."),
         iodo_groups(), iodo_tubes()),
    keep(h("What happens"),
         "<ol><li>The iodine first <b>oxidises</b> CH<sub>3</sub>CH(OH)R to CH<sub>3</sub>COR.</li>"
         "<li>The three H atoms of that CH<sub>3</sub> are replaced by I, giving CI<sub>3</sub>COR.</li>"
         "<li>The alkali breaks the C–C bond: <b>CHI<sub>3</sub></b> (yellow solid) and the ion <b>RCO<sub>2</sub><sup>−</sup></b>.</li></ol>",
         eq(f"CH<sub>3</sub>CH(OH)R + 4I<sub>2</sub> + 6NaOH → CHI<sub>3</sub> + RCOONa + 5NaI + 5{H2O}"),
         "<p>The acid ion has <b>one carbon fewer</b> than the starting compound. Adding dilute acid afterwards turns RCOO<sup>−</sup> into RCOOH.</p>"),
    keep(table(["gives a yellow precipitate", "does not"],
               [["ethanol (the only primary alcohol that does)", "methanol, propan-1-ol, butan-1-ol"],
                ["propan-2-ol, butan-2-ol, pentan-2-ol", "pentan-3-ol, 2-methylpropan-2-ol"],
                ["ethanal, propanone, butanone", "propanal, pentan-3-one"],
                ["", "ethanoic acid, ethyl ethanoate (CH<sub>3</sub>CO joined to O)"]]),
         ex("deduce the structure", "An alcohol C<sub>4</sub>H<sub>10</sub>O turns warm acidified dichromate green and gives a yellow precipitate with alkaline I<sub>2</sub>(aq). Identify it.",
            ["Oxidised, so it is not tertiary. Yellow precipitate, so it contains CH<sub>3</sub>CH(OH)–.",
             "What is left is C<sub>2</sub>H<sub>5</sub>: <b>butan-2-ol</b>, CH<sub>3</sub>CH(OH)CH<sub>2</sub>CH<sub>3</sub>.",
             "Products of the test: CHI<sub>3</sub> and CH<sub>3</sub>CH<sub>2</sub>COO<sup>−</sup> (propanoate)."])),
])

SUMMARY = "".join([
    table(["making an alcohol", "reagents and conditions"],
          [["alkene → alcohol", f"{H2O}(g), H<sub>3</sub>PO<sub>4</sub> catalyst"],
           ["alkene → diol", "cold dilute acidified KMnO<sub>4</sub>"],
           ["halogenoalkane → alcohol", "NaOH(aq), heat"],
           ["aldehyde / ketone → 1° / 2°", "NaBH<sub>4</sub> or LiAlH<sub>4</sub>"],
           ["carboxylic acid → 1°", "LiAlH<sub>4</sub>"],
           ["ester → alcohol", "dilute acid or dilute alkali, heat"]]),
    table(["reaction of an alcohol", "reagents and conditions", "product"],
          [["combustion", "O<sub>2</sub>", f"CO<sub>2</sub> + {H2O}"],
           ["with sodium", "Na(s)", f"sodium alkoxide + {H2}"],
           ["substitution", "HX(g); KCl + conc. acid; PCl<sub>3</sub> heat; PCl<sub>5</sub>; SOCl<sub>2</sub>", "halogenoalkane"],
           ["dehydration", "heated Al<sub>2</sub>O<sub>3</sub> or concentrated acid", "alkene"],
           ["esterification", "carboxylic acid, conc. H<sub>2</sub>SO<sub>4</sub>, reflux", "ester"],
           ["mild oxidation of 1°", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>, distil", "aldehyde"],
           ["full oxidation of 1°", "excess oxidising agent, reflux", "carboxylic acid"],
           ["oxidation of 2°", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>, reflux", "ketone"],
           ["oxidation of 3°", "—", "no reaction"],
           ["iodoform test", "I<sub>2</sub>(aq) + NaOH(aq), warm", "CHI<sub>3</sub> (yellow) + RCOO<sup>−</sup>"]]),
    d("Primary / secondary / tertiary", "the carbon bonded to OH is joined to one / two / three other carbon atoms."),
    d("Why alcohols are weaker acids than water", "the electron-donating alkyl group pushes electron density to the oxygen, so H<sup>+</sup> is lost less readily."),
    d("Condensation", "molecules join with loss of a small molecule such as water."),
])
