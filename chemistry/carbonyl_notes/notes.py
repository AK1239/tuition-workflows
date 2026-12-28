"""The notes, one block of HTML per part of topic 17.1."""
import re
from diagrams import *
from topicnotes import h, keep, d, eq, ex, table


def small(s, pt=13):
    return f'<span style="font-size:{pt}pt">{s}</span>'


def c(s):
    """formula text: CH3CH2OH -> subscripts; ^{2+} -> superscript."""
    out = []
    for p in re.split(r"(\^\{[^}]*\})", s):
        out.append(f"<sup>{p[2:-1]}</sup>" if p.startswith("^{") else re.sub(r"(?<=[A-Za-z\)])(\d+)", r"<sub>\1</sub>", p))
    return "".join(out)


H2O = c("H2O")
CR = c("Cr2O7^{2−}")

SYLLABUS = keep(
    '<div class="def" style="border-left-color:#1b2a6b;background:#eef2fa"><b style="font-size:13pt">17 Carbonyl compounds &nbsp;·&nbsp; 17.1 Aldehydes and ketones</b>'
    "<br><b>Learning outcomes.</b> Candidates should be able to:"
    "<ol style='margin:1mm 0'>"
    "<li>recall the reactions (reagents and conditions) by which aldehydes and ketones can be produced:"
    "<br>(a) the oxidation of primary alcohols using acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or acidified KMnO<sub>4</sub> and distillation to produce aldehydes"
    "<br>(b) the oxidation of secondary alcohols using acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or acidified KMnO<sub>4</sub> and distillation to produce ketones</li>"
    "<li>describe:<br>(a) the reduction of aldehydes and ketones using NaBH<sub>4</sub> or LiAlH<sub>4</sub> to produce alcohols"
    "<br>(b) the reaction of aldehydes and ketones with HCN, KCN as catalyst, and heat to produce hydroxynitriles as exemplified by ethanal and propanone</li>"
    "<li>describe the mechanism of the nucleophilic addition reactions of hydrogen cyanide with aldehydes and ketones in 17.1.2(b)</li>"
    "<li>describe the use of 2,4-dinitrophenylhydrazine (2,4-DNPH reagent) to detect the presence of carbonyl compounds</li>"
    "<li>deduce the nature (aldehyde or ketone) of an unknown carbonyl compound from the results of simple tests (Fehling’s and Tollens’ reagents; ease of oxidation)</li>"
    "<li>deduce the presence of a CH<sub>3</sub>CO– group in an aldehyde or ketone, CH<sub>3</sub>CO–R, from its reaction with alkaline I<sub>2</sub>(aq) to form a yellow precipitate of tri-iodomethane and an ion, RCO<sub>2</sub><sup>−</sup></li>"
    "</ol>"
    "<span style='font-size:9.5pt;color:#444'>Sections A to F follow these six outcomes in order. After each section, do its past-paper questions, then move on.</span></div>")

# ===================================================================== A
NA = "".join([
    SYLLABUS,
    keep(h("What are aldehydes and ketones?"),
         d("Carbonyl compound", "an organic compound that contains the carbonyl group, C=O."),
         carbonyl_group(),
         "<ul><li><b>Aldehyde</b>: the C=O is at the <b>end</b> of the chain, so the carbonyl carbon is bonded to one H. The group is written <b>–CHO</b> (never –COH).</li>"
         "<li><b>Ketone</b>: the C=O is in the <b>middle</b> of the chain, bonded to <b>two carbon groups</b>. The group is written <b>–CO–</b>.</li>"
         f"<li>Both have the general formula <b>{c('CnH2nO')}</b>, so an aldehyde and a ketone with the same number of carbons are <b>isomers</b> (propanal and propanone are both {c('C3H6O')}).</li></ul>"),
    keep(h("Naming"),
         table(["", "ending", "rule", "examples"],
               [["aldehyde", "<b>–al</b>", "the CHO carbon is always C1, so it needs no number",
                 "<br>".join(map(c, ["methanal HCHO", "ethanal CH3CHO", "propanal CH3CH2CHO", "butanal CH3CH2CH2CHO", "2-methylbutanal CH3CH2CH(CH3)CHO"]))],
                ["ketone", "<b>–one</b>", "number the carbon of the C=O so that it gets the lowest number (a number is needed from pentanone upwards)",
                 "<br>".join(map(c, ["propanone CH3COCH3", "butanone CH3COCH2CH3", "pentan-2-one CH3COCH2CH2CH3", "pentan-3-one CH3CH2COCH2CH3"]))]]),
         "<p>Pentan-2-one and pentan-3-one are <b>structural (position) isomers</b>. This matters later: pentan-2-one has a CH<sub>3</sub>CO– group and pentan-3-one does not.</p>",
         ex("find the isomers", "Draw and name every aldehyde and ketone with the formula C<sub>4</sub>H<sub>8</sub>O.",
            ["C=O at the end of the chain: <b>butanal</b> CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CHO, and the branched <b>2-methylpropanal</b> (CH<sub>3</sub>)<sub>2</sub>CHCHO.",
             "C=O in the middle: <b>butanone</b> CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub> (the only place it can go).",
             "Three isomers in all."])),
    keep(h("Boiling points and solubility (extra)"),
         "<ul><li>Molecules are held together by <b>dipole–dipole forces</b> (C=O is polar), plus London forces. They have <b>no O–H</b>, so no hydrogen bonding between their own molecules.</li>"
         "<li>So they boil <b>higher than alkanes</b> of similar size but <b>lower than alcohols</b> of similar size. This is why an aldehyde can be distilled out of an alcohol/oxidant mixture.</li>"
         "<li>Small members (up to about four carbons) <b>dissolve in water</b>: the O of C=O forms hydrogen bonds with water.</li></ul>"),
    keep(h("Making aldehydes and ketones by oxidation of alcohols"),
         d("Oxidation (organic)", "an increase in the number of C–O bonds, or loss of hydrogen, shown in equations by [O]."),
         oxidation_paths(),
         table(["alcohol", "reagent", "conditions", "product", "observation"],
               [["primary", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or acidified KMnO<sub>4</sub>", "warm, and <b>distil off</b> the product as it forms", "aldehyde", f"orange → green ({CR} → Cr<sup>3+</sup>)<br>or purple → colourless"],
                ["secondary", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or acidified KMnO<sub>4</sub>", "heat (distillation or reflux)", "ketone", "orange → green<br>or purple → colourless"],
                ["tertiary", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>", "heat", "no reaction", "stays orange"]])),
    keep(h("Why distil an aldehyde, but not reflux?"), apparatus(),
         "<ul><li>An aldehyde is itself easily oxidised. If it stays in the hot mixture (reflux) it goes on to a <b>carboxylic acid</b>. Distilling at once removes it, and it boils lower than the alcohol and the acid.</li>"
         "<li>For the <b>acid</b>: excess oxidising agent, heat under <b>reflux</b>. A <b>ketone</b> cannot be oxidised further, so distillation or reflux both give it.</li></ul>"),
    keep(h("Equations"),
         eq(c("CH3CH2OH + [O] → CH3CHO + H2O"), "primary alcohol → aldehyde (distil)"),
         eq(c("CH3CHO + [O] → CH3COOH"), "aldehyde → carboxylic acid (excess oxidant, reflux)"),
         eq(c("CH3CH(OH)CH3 + [O] → CH3COCH3 + H2O"), "secondary alcohol → ketone"),
         ex("work out the product", "Name the product when pentan-2-ol is heated with acidified potassium dichromate(VI), and when pentan-1-ol is warmed with it and distilled at once.",
            ["Pentan-2-ol is <b>secondary</b> (OH on a carbon bonded to two other carbons): it gives the ketone <b>pentan-2-one</b>, CH<sub>3</sub>COCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>.",
             "Pentan-1-ol is <b>primary</b> and the product is distilled out: the aldehyde <b>pentanal</b>, CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CHO.",
             "Colour change in both: orange → green."])),
])

# ===================================================================== B
NB = "".join([
    keep(h("Reducing aldehydes and ketones"),
         d("Reduction (organic)", "a gain of hydrogen, or loss of oxygen. In this topic the C=O becomes CH–OH, shown in equations by 2[H]."),
         reduction_diag(),
         table(["reagent", "conditions", "what it reduces"],
               [["<b>NaBH<sub>4</sub></b> (sodium tetrahydridoborate)", "in <b>aqueous</b> (or ethanol) solution, room temperature or gentle warming", "aldehydes and ketones <b>only</b>. It does not reduce C=C, or carboxylic acids."],
                ["<b>LiAlH<sub>4</sub></b> (lithium tetrahydridoaluminate)", "in <b>dry ether</b> (it reacts violently with water), then water or dilute acid is added", "a stronger reducing agent: aldehydes, ketones <b>and carboxylic acids</b> (also esters, nitriles)"]])),
    keep(eq(c("CH3CHO + 2[H] → CH3CH2OH"), "aldehyde → primary alcohol (ethanal → ethanol)"),
         eq(c("CH3COCH3 + 2[H] → CH3CH(OH)CH3"), "ketone → secondary alcohol (propanone → propan-2-ol)"),
         "<ul><li>Both reagents act as a source of <b>hydride ions, H<sup>−</sup></b>, which attack the δ+ carbon of C=O (another nucleophilic addition), then the O picks up H<sup>+</sup>.</li>"
         "<li>LiAlH<sub>4</sub> is stronger, so if a question says the compound is reduced by LiAlH<sub>4</sub> <b>but not by NaBH<sub>4</sub></b>, it is a carboxylic acid (or ester), not an aldehyde or ketone.</li>"
         "<li>A ketone with two different groups, such as butanone, gives a <b>chiral</b> alcohol, butan-2-ol, because the C–OH carbon now has four different groups.</li></ul>"),
    keep(ex("working backwards", "Reduction of compound R with LiAlH<sub>4</sub> gives 4-methylpentane-2,3-diol, CH<sub>3</sub>CH(OH)CH(OH)CH(CH<sub>3</sub>)<sub>2</sub>. Identify R.",
            ["Each C–OH in the product came from a C=O, because reduction adds 2[H] across each C=O.",
             "The two CH(OH) groups are on C2 and C3, so put C=O on both of those carbons.",
             "R = CH<sub>3</sub>COCOCH(CH<sub>3</sub>)<sub>2</sub>, <b>4-methylpentane-2,3-dione</b>. Check the H count: it takes 4[H], one 2[H] for each C=O."])),
    keep(ex("what is formed?", "Butanal is warmed with NaBH<sub>4</sub>(aq). Write the equation and name the product.",
            ["Aldehyde → <b>primary</b> alcohol.", "CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CHO + 2[H] → CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>OH: <b>butan-1-ol</b>."])),
])

# ===================================================================== C
NC = "".join([
    keep(h("Nucleophilic addition of HCN"),
         d("Nucleophile", "a species that donates a pair of electrons to form a covalent bond. It is attracted to a δ+ (electron-poor) atom. Example: CN<sup>−</sup>, with its lone pair on carbon."),
         d("Nucleophilic addition", "a reaction in which a nucleophile attacks a δ+ carbon and a molecule adds across the double bond to give <b>one</b> product."),
         table(["", "details"],
               [["reagents", "the aldehyde or ketone with <b>HCN</b>, and a little <b>KCN</b> (or NaCN) as the catalyst"],
                ["conditions", "<b>heat</b> (the syllabus condition; some textbooks quote room temperature)"],
                ["product", "a <b>hydroxynitrile</b> (cyanohydrin): the product contains both –OH and –C≡N on the same carbon"],
                ["why KCN?", "HCN is a <b>weak acid</b> and gives very few CN<sup>−</sup> ions. KCN supplies CN<sup>−</sup>, the nucleophile, so the reaction is faster. HCN is very poisonous."]]),
         eq(c("CH3CHO + HCN → CH3CH(OH)CN"), "ethanal → 2-hydroxypropanenitrile"),
         eq(c("CH3COCH3 + HCN → (CH3)2C(OH)CN"), "propanone → 2-hydroxy-2-methylpropanenitrile"),
         "<ul><li>The product has <b>one more carbon</b> than the carbonyl compound: this is a way to lengthen a carbon chain.</li>"
         "<li>Naming: the nitrile carbon is C1, so the OH is on C2. Propanal + HCN gives <b>2-hydroxybutanenitrile</b>.</li></ul>"),
    keep(h("The mechanism"), mechanism(),
         "<p>The carbon of C=O is δ+ because oxygen is more electronegative. The lone pair on the carbon of CN<sup>−</sup> attacks it, the C=O π bond moves onto oxygen, and the O<sup>−</sup> then takes H<sup>+</sup> from HCN.</p>"),
    keep(h("What the curly arrows must show (mark scheme)"),
         "<ol><li>a curly arrow from the <b>lone pair on the C of :CN<sup>−</sup></b> to the carbonyl carbon;</li>"
         "<li>the <b>dipole</b> δ+ on C and δ− on O of C=O, and a curly arrow from the <b>C=O bond to the O</b>;</li>"
         "<li>the <b>intermediate</b>, with a negative charge on O (and a lone pair on the O);</li>"
         "<li>a curly arrow from the <b>lone pair on O<sup>−</sup> to the H</b> of H–CN, then the product (and CN<sup>−</sup>).</li></ol>"
         "<p>Start each arrow on a lone pair or a bond, and end it on the atom that receives the electrons.</p>"),
    keep(h("Why nucleophilic, not electrophilic?"),
         table(["", "alkene + HBr", "carbonyl + HCN"],
               [["the double bond is…", "C=C: <b>electron-rich</b>", "C=O: carbon is <b>δ+</b> (electron-poor)"],
                ["so it is attacked by…", "an <b>electrophile</b> (H<sup>δ+</sup>)", "a <b>nucleophile</b> (CN<sup>−</sup>)"],
                ["mechanism", "electrophilic addition", "<b>nucleophilic addition</b>"]]),
         "<p>Aldehydes are generally <b>more reactive</b> than ketones to nucleophiles: the carbonyl carbon of an aldehyde has an H, so it is less crowded, and ketones have two electron-donating alkyl groups that reduce the δ+ charge.</p>"),
    keep(h("The product can be chiral"), mirror_products(),
         "<ul><li>The C=O group is <b>flat</b>, so CN<sup>−</sup> can attack from <b>either face</b> with equal chance. The two products are non-superimposable mirror images (<b>enantiomers</b>), made in equal amounts: a <b>racemic mixture</b>, which does not rotate plane-polarised light.</li>"
         "<li>The product is chiral only if the carbon has <b>four different groups</b>. Aldehydes (except methanal) and ketones with two different alkyl groups give chiral products. <b>Propanone</b> and <b>pentan-3-one</b> do not: two of the groups are identical.</li></ul>"),
    keep(h("What can be done with the hydroxynitrile?"),
         table(["reaction", "reagents and conditions", "equation (from CH<sub>3</sub>CH(OH)CN)"],
               [["<b>hydrolysis</b> to a hydroxy-carboxylic acid", "dilute H<sub>2</sub>SO<sub>4</sub> or HCl(aq), heat", c("CH3CH(OH)CN + 2H2O + H^{+} → CH3CH(OH)COOH + NH4^{+}")],
                ["<b>reduction</b> of the nitrile to an amine", "LiAlH<sub>4</sub> in dry ether, or H<sub>2</sub> with a Ni catalyst", c("R–CN + 4[H] → R–CH2NH2")],
                ["<b>dehydration</b> to an alkene", "concentrated H<sub>2</sub>SO<sub>4</sub> or H<sub>3</sub>PO<sub>4</sub>, heat (or Al<sub>2</sub>O<sub>3</sub>, heat)", c("CH3CH(OH)CN → CH2=CHCN + H2O")]]),
         "<p>This makes a useful route: ethanal → CH<sub>3</sub>CH(OH)CN → <b>CH<sub>2</sub>=CHCN</b> (propenenitrile), the monomer of the addition polymer in carbon fibres.</p>"),
    keep(ex("name and decide", "Butanone reacts with HCN and a little KCN. Name the product and say whether it is chiral.",
            ["CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub> + HCN → CH<sub>3</sub>CH<sub>2</sub>C(CH<sub>3</sub>)(OH)CN.",
             "Name: nitrile carbon = C1, so OH and CH<sub>3</sub> sit on C2: <b>2-hydroxy-2-methylbutanenitrile</b>.",
             "The central carbon has CH<sub>3</sub>, CH<sub>2</sub>CH<sub>3</sub>, OH and CN: four different groups, so it is <b>chiral</b>, formed as a racemic mixture."])),
    keep(ex("work back from M<sub>r</sub>", "Carbonyl compound X reacts with HCN to give a product with M<sub>r</sub> 85. X does not react with Fehling’s reagent. Identify X.",
            ["HCN adds as a whole molecule (M<sub>r</sub> = 27), so M<sub>r</sub>(X) = 85 − 27 = <b>58</b>.",
             "C<sub>3</sub>H<sub>6</sub>O has M<sub>r</sub> 58: propanal or propanone. Not reacting with Fehling’s reagent means <b>not an aldehyde</b>.",
             "X = <b>propanone</b>."])),
])

# ===================================================================== D
ND = "".join([
    keep(h("The 2,4-DNPH test"),
         d("2,4-DNPH test for a carbonyl group", "add 2,4-dinitrophenylhydrazine solution to the compound at room temperature: an <b>orange (or yellow-orange) precipitate</b> shows a C=O group is present."),
         table(["", "details"],
               [["reagent", "2,4-dinitrophenylhydrazine (2,4-DNPH, also called Brady’s reagent)"],
                ["conditions", "no special conditions (room temperature)"],
                ["type of reaction", "<b>condensation</b>: the two molecules join and <b>water</b> is lost"],
                ["observation", "<b>orange precipitate</b> (2,4-dinitrophenylhydrazone)"]]),
         dnph_fig()),
    keep(h("What the test does and does not tell you"),
         "<ul><li>Positive for <b>aldehydes and ketones</b> (any C=O of that type), so it <b>cannot tell them apart</b>: use Tollens’ or Fehling’s for that.</li>"
         "<li><b>Negative</b> for alcohols, alkenes and, importantly, <b>carboxylic acids and esters</b>, even though they contain C=O: the C=O in those groups does not react.</li>"
         "<li>(Extra) The crystals can be filtered off, recrystallised and their <b>melting point</b> compared with a data table to identify the original carbonyl compound.</li></ul>",
         table(["compound", "2,4-DNPH"],
               [["butanal, CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CHO", "orange precipitate"], ["butanone, CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>", "orange precipitate"],
                ["butanoic acid, CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>COOH", "no reaction"], ["ethyl ethanoate, CH<sub>3</sub>COOC<sub>2</sub>H<sub>5</sub>", "no reaction"],
                ["butan-1-ol, CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>OH", "no reaction"]]),
         ex("pick out the carbonyl compounds", "Which of these give a positive test with 2,4-DNPH: cyclohexene, cyclohexanone, cyclohexanecarboxylic acid, a cyclic ester?",
            ["The test looks for an <b>aldehyde or ketone</b> C=O.",
             "Cyclohexene has C=C only: no. The acid and the ester have a C=O but are not aldehydes or ketones: no.",
             "Only <b>cyclohexanone</b>, the ketone, gives the orange precipitate."])),
])

# ===================================================================== E
NE = "".join([
    keep(h("Ease of oxidation"), ald_vs_ket(),
         "<p>This is the difference that the next two tests use. Tollens’ reagent and Fehling’s solution are <b>mild oxidising agents</b>: strong enough to oxidise an aldehyde, too weak to oxidise a ketone.</p>"),
    keep(h("The two tests"), tollens_fehling(),
         table(["", "Tollens’ reagent", "Fehling’s solution"],
               [["what it is", "ammoniacal silver nitrate: AgNO<sub>3</sub> in NH<sub>3</sub>(aq), containing [Ag(NH<sub>3</sub>)<sub>2</sub>]<sup>+</sup>", "alkaline solution containing Cu<sup>2+</sup> ions (complexed), a blue solution"],
                ["conditions", "warm in a water bath", "heat (warm to boiling)"],
                ["aldehyde", "<b>silver mirror</b> (Ag<sup>+</sup> → Ag)", "blue solution → <b>brick-red precipitate</b> (Cu<sup>2+</sup> → Cu<sub>2</sub>O)"],
                ["ketone", "no change", "no change (stays blue)"],
                ["the aldehyde becomes", "carboxylate ion, RCOO<sup>−</sup> (the acid in alkali)", "carboxylate ion, RCOO<sup>−</sup>"]])),
    keep(eq(small(c("CH3CHO + 2Ag^{+} + 3OH^{−} → CH3COO^{−} + 2Ag + 2H2O")), "Tollens’ (simplified: the Ag<sup>+</sup> is really the [Ag(NH<sub>3</sub>)<sub>2</sub>]<sup>+</sup> complex)"),
         eq(small(c("CH3CHO + 2Cu^{2+} + 5OH^{−} → CH3COO^{−} + Cu2O + 3H2O")), "Fehling’s"),
         "<ul><li>In these equations the aldehyde is oxidised (like CH<sub>3</sub>CHO + [O] → CH<sub>3</sub>COOH) and the metal ion is <b>reduced</b>: Ag<sup>+</sup> + e<sup>−</sup> → Ag, and 2Cu<sup>2+</sup> + 2OH<sup>−</sup> + 2e<sup>−</sup> → Cu<sub>2</sub>O + H<sub>2</sub>O.</li>"
         "<li>Acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> also separates them: an aldehyde turns it <b>orange → green</b>; a ketone leaves it orange. (Alcohols also turn it green, so it cannot be used alone.)</li></ul>"),
    keep(h("Test results at a glance"),
         table(["compound", "2,4-DNPH", "Tollens’", "Fehling’s", "alkaline I<sub>2</sub>"],
               [["ethanal, CH<sub>3</sub>CHO", "orange ppt", "silver mirror", "red ppt", "yellow ppt"],
                ["propanal, CH<sub>3</sub>CH<sub>2</sub>CHO", "orange ppt", "silver mirror", "red ppt", "no ppt"],
                ["propanone, CH<sub>3</sub>COCH<sub>3</sub>", "orange ppt", "no change", "no change", "yellow ppt"],
                ["pentan-3-one", "orange ppt", "no change", "no change", "no ppt"],
                ["ethanol, CH<sub>3</sub>CH<sub>2</sub>OH", "no reaction", "no change", "no change", "yellow ppt"],
                ["ethanoic acid", "no reaction", "no change", "no change", "no ppt"]])),
    keep(ex("identify the compound", "Compound P, C<sub>3</sub>H<sub>6</sub>O, gives an orange precipitate with 2,4-DNPH and a silver mirror with Tollens’ reagent. Name P and write the equation for its reaction with HCN.",
            ["Orange precipitate: it has a C=O. Silver mirror: it is an <b>aldehyde</b>.",
             "C<sub>3</sub>H<sub>6</sub>O as an aldehyde = CH<sub>3</sub>CH<sub>2</sub>CHO, <b>propanal</b> (propanone would not give a mirror).",
             "CH<sub>3</sub>CH<sub>2</sub>CHO + HCN → CH<sub>3</sub>CH<sub>2</sub>CH(OH)CN, 2-hydroxybutanenitrile."])),
])

# ===================================================================== F
NF = "".join([
    keep(h("The tri-iodomethane (iodoform) test"),
         d("Tri-iodomethane test", "warm the compound with <b>alkaline aqueous iodine</b>, I<sub>2</sub>(aq) with NaOH(aq). A <b>pale yellow precipitate of tri-iodomethane, CHI<sub>3</sub></b>, shows a <b>CH<sub>3</sub>CO–</b> group (or a CH<sub>3</sub>CH(OH)– group)."),
         iodo_groups(), iodo_tubes(),
         table(["", "details"],
               [["reagent", "alkaline aqueous iodine: I<sub>2</sub>(aq) and NaOH(aq)"], ["conditions", "warm / heat"],
                ["type of reaction", "oxidation (and halogenation)"],
                ["observation", "<b>pale yellow precipitate</b> of CHI<sub>3</sub>, which has an antiseptic smell"],
                ["the other product", "a carboxylate ion, <b>RCO<sub>2</sub><sup>−</sup></b>, with <b>one carbon fewer</b> than the carbonyl compound"]])),
    keep(h("What happens"), iodoform_steps(),
         eq(small(c("R–CO–CH3 + 3I2 + 4OH^{−} → RCOO^{−} + CHI3 + 3I^{−} + 3H2O")), "balanced ionic equation"),
         "<p>The CH<sub>3</sub> next to the C=O has all three hydrogens replaced by iodine (step 1), then the alkali breaks the C–C bond, releasing the CHI<sub>3</sub> (step 2).</p>"),
    keep(h("Which compounds give a positive test?"),
         table(["positive (yellow precipitate)", "negative"],
               [["<b>ethanal</b> (the only aldehyde that works)", "methanal, propanal, butanal (no CH<sub>3</sub>CO–)"],
                ["methyl ketones: propanone, butanone, pentan-2-one", "ketones without CH<sub>3</sub>CO–: pentan-3-one"],
                ["alcohols with CH<sub>3</sub>CH(OH)–: <b>ethanol</b>, propan-2-ol, butan-2-ol (oxidised to the methyl ketone first)", "other alcohols: methanol, propan-1-ol, butan-1-ol, 2-methylpropan-2-ol"],
                ["", "ethanoic acid and ethyl ethanoate: the CH<sub>3</sub>C=O is joined to O, not to C or H"]]),
         "<p>The group must be <b>CH<sub>3</sub>–C(=O)–</b> joined to <b>H or a carbon</b>. The same test finds CH<sub>3</sub>CH(OH)– groups in alcohols (covered in the alcohols notes).</p>"),
    keep(ex("name the products", "Butanone is warmed with alkaline iodine. Name the two products.",
            ["Butanone is CH<sub>3</sub>CO–CH<sub>2</sub>CH<sub>3</sub>, so R = CH<sub>2</sub>CH<sub>3</sub> (R = C<sub>2</sub>H<sub>5</sub>).",
             "Products: <b>tri-iodomethane</b>, CHI<sub>3</sub>, and RCOO<sup>−</sup> = CH<sub>3</sub>CH<sub>2</sub>COO<sup>−</sup>, the <b>propanoate</b> ion (one carbon fewer than butanone).",
             "CH<sub>3</sub>COC<sub>2</sub>H<sub>5</sub> + 3I<sub>2</sub> + 4OH<sup>−</sup> → C<sub>2</sub>H<sub>5</sub>COO<sup>−</sup> + CHI<sub>3</sub> + 3I<sup>−</sup> + 3H<sub>2</sub>O."])),
    keep(ex("use all the tests", "Three liquids are ethanal, propanal and propanone. F gives no silver mirror but a yellow precipitate with alkaline I<sub>2</sub>. G gives both. H gives a silver mirror only. Identify F, G, H.",
            ["No silver mirror means a <b>ketone</b>: F = <b>propanone</b>.",
             "Silver mirror and yellow precipitate: an aldehyde with CH<sub>3</sub>CO–: G = <b>ethanal</b>.",
             "Silver mirror only: an aldehyde without CH<sub>3</sub>CO–: H = <b>propanal</b>."])),
])

SUMMARY = "".join([
    carbonyl_map(),
    table(["reaction", "reagents and conditions", "result"],
          [["primary alcohol → aldehyde", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> (or KMnO<sub>4</sub>), heat, <b>distil</b> off", "aldehyde; orange → green"],
           ["secondary alcohol → ketone", "acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> (or KMnO<sub>4</sub>), heat", "ketone; orange → green"],
           ["aldehyde → acid", "excess oxidant, reflux", "RCOOH"],
           ["reduction", "NaBH<sub>4</sub>(aq); or LiAlH<sub>4</sub> in dry ether", "aldehyde → 1° alcohol; ketone → 2° alcohol"],
           ["HCN addition", "HCN + a little KCN, heat", "hydroxynitrile (nucleophilic addition)"]]),
    table(["test", "reagent", "positive result", "tells you"],
          [["2,4-DNPH", "2,4-dinitrophenylhydrazine", "orange precipitate", "C=O (aldehyde or ketone)"],
           ["Tollens’", "ammoniacal AgNO<sub>3</sub>, warm", "silver mirror", "aldehyde (not ketone)"],
           ["Fehling’s", "alkaline Cu<sup>2+</sup>, heat", "blue → brick-red precipitate", "aldehyde (not ketone)"],
           ["tri-iodomethane", "I<sub>2</sub>(aq) + NaOH(aq), warm", "pale yellow precipitate, CHI<sub>3</sub> (and RCO<sub>2</sub><sup>−</sup>)", "CH<sub>3</sub>CO– (or CH<sub>3</sub>CH(OH)–)"]]),
    d("Nucleophile", "a species that donates a pair of electrons to a δ+ atom to form a covalent bond (e.g. CN<sup>−</sup>)."),
    d("Nucleophilic addition", "a nucleophile attacks the δ+ carbon of C=O and a molecule adds across the double bond."),
    d("Aldehyde / ketone", "C=O at the end of a chain (–CHO) / C=O bonded to two carbon groups (–CO–). General formula C<sub>n</sub>H<sub>2n</sub>O."),
    d("Condensation reaction", "two molecules join and a small molecule, such as water, is lost (2,4-DNPH + C=O)."),
    eq(c("CH3CHO + 2[H] → CH3CH2OH"), "reduction"),
    eq(c("CH3CHO + HCN → CH3CH(OH)CN"), "nucleophilic addition"),
])
