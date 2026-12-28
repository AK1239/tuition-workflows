"""Past-paper questions per section (newest first), with step-by-step solutions.

MCQ letters are checked by the build against the official mark schemes; the step-by-step reasons are our own writing.
Structured answers are the official mark scheme (with marks) plus our step-by-step working and drawings.
The 'ws' questions come from Akil's own worksheet (images in src/ws_q*.png): no official mark scheme on file, answers worked by us.
"""
from ink import skel, row, scene, build
from mech import nuc_add
from topicnotes import A, table
from notes import c


def W(head, *steps, no=None):
    """head line, numbered steps, and (optionally) why the other options fail."""
    li = "".join(f"<li>{s}</li>" for s in steps)
    out = f'{head}<ol style="margin:1mm 0 .5mm;padding-left:6mm">{li}</ol>'
    if no:
        out += f'<div style="margin-top:.5mm"><b>Why not the others:</b> {no}</div>'
    return out


def mol(key, n, caption, **kw):
    return skel(key, n, caption=caption, **kw)


def ketone(n, pos, key, cap):
    return mol(key, n, cap, subs={pos: [("u", "O", 2)]})


MCQ = {
    "a": [
        ("s26_11:28", "B", W("Hydrate the alkene to an alcohol, then oxidise the alcohol.",
                             "But-2-ene + steam with H<sub>3</sub>PO<sub>4</sub> catalyst → <b>butan-2-ol</b> (a secondary alcohol).",
                             "Heat butan-2-ol under reflux with acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>: a secondary alcohol is oxidised to the ketone <b>butanone</b>.",
                             no="A: hot concentrated KMnO<sub>4</sub> splits the C=C and gives ethanoic acid. C: HBr then NaOH(aq) only reaches the alcohol, with no oxidising step. D: there is no alcohol to oxidise.")),
        ("s25_14:34", "C", W("Distil the aldehyde out at once, then add HCN.",
                             "Propan-1-ol is a <b>primary</b> alcohol. Acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> with <b>immediate distillation</b> gives the aldehyde propanal, CH<sub>3</sub>CH<sub>2</sub>CHO.",
                             "Propanal + HCN (KCN catalyst) → CH<sub>3</sub>CH<sub>2</sub>CH(OH)CN, <b>2-hydroxybutanenitrile</b>.",
                             no="A would come from propanone. B is the acid (it needs reflux, and no HCN is involved). D has no OH group, so it is not an addition product.")),
        ("w25_12:25", "A", W("Methanal, H<sub>2</sub>C=O, has the structure of every carbonyl compound: flat, with three σ bonds on carbon.",
                             "The carbon has three regions of electron density (two C–H, one C=O), so it is <b>trigonal planar</b>, 120°: statement 1 is true.",
                             "σ bonds in the molecule: two C–H + one σ in the C=O = <b>three</b> (the second bond of C=O is a π bond): statement 2 is true.",
                             "Both are correct.")),
        ("w23_12:35", "A", W("Work out what Y must contain, then which alcohol gives it.",
                             "Y reacts with <b>sodium</b> to give H<sub>2</sub>: it has an –OH or –COOH. Y gives orange crystals with <b>2,4-DNPH</b>: it has a C=O (aldehyde or ketone).",
                             "Excess hot acidified dichromate under reflux oxidises a <b>primary</b> CH<sub>2</sub>OH all the way to –COOH, and a <b>secondary</b> alcohol to a ketone. So X needs one of each.",
                             "A has CH<sub>2</sub>OH (→ COOH) and a ring secondary OH (→ ketone). Y has COOH (Na ✓) and ketone (2,4-DNPH ✓).",
                             no="B: both OH groups are secondary, so Y is a diketone with nothing to react with sodium. C and D: the tertiary OH cannot be oxidised, so Y has an acid but no C=O to react with 2,4-DNPH.")),
        ("s24_12:24", "A", W("Compare H:C ratios from the general formulae.",
                             "Alcohols C<sub>n</sub>H<sub>2n+2</sub>O: H:C = (2n+2)/n = 2 + 2/n.",
                             "Aldehydes C<sub>n</sub>H<sub>2n</sub>O and carboxylic acids C<sub>n</sub>H<sub>2n</sub>O<sub>2</sub>: H:C = exactly 2. Halogenoalkanes C<sub>n</sub>H<sub>2n+1</sub>X: 2 + 1/n.",
                             "The alcohols have the highest ratio.")),
        ("s24_12:29", "A", W("An organic compound is oxidised when it gains O (or loses H).",
                             "A: an aldehyde with Tollens’ reagent becomes a carboxylate: <b>oxidised</b> (silver ions are reduced).",
                             no="B: aldehyde + LiAlH<sub>4</sub> is a reduction. C: concentrated H<sub>3</sub>PO<sub>4</sub> dehydrates the alcohol (elimination). D: dilute acid hydrolyses the ester (no change in oxidation level).")),
        ("ws:24", "D", W("A secondary alcohol is oxidised to a ketone, so classify each alcohol.",
                         "Pentan-1-ol and 2-methylbutan-1-ol: the OH is on a carbon with one carbon attached, so they are <b>primary</b> (→ aldehyde / acid).",
                         "2-Methylbutan-2-ol: the C–OH carbon has three carbons attached: <b>tertiary</b>, no oxidation.",
                         "3-Methylbutan-2-ol: the C–OH carbon has two carbons (CH<sub>3</sub> and CH(CH<sub>3</sub>)<sub>2</sub>): <b>secondary</b>, giving the ketone 3-methylbutan-2-one.")),
    ],
    "b": [
        ("w25_12:32", "C", W("A primary alcohol needs a reduction of a carboxylic acid (or aldehyde).",
                             "C: butanoic acid + LiAlH<sub>4</sub> → <b>butan-1-ol</b>, a primary alcohol.",
                             no="A: propanone + NaBH<sub>4</sub> gives propan-2-ol (secondary). B: steam hydration of propene gives mainly propan-2-ol. D: hot concentrated KMnO<sub>4</sub> splits ethene into CO<sub>2</sub> and water.")),
        ("m25_12:26", "D", W("Find the empirical formulae, then use the clue about the two reducing agents.",
                             "Empirical formula C<sub>2</sub>H<sub>4</sub>O: ethanal C<sub>2</sub>H<sub>4</sub>O ✓; butanoic acid C<sub>4</sub>H<sub>8</sub>O<sub>2</sub> ✓ (÷2); ethanoic acid C<sub>2</sub>H<sub>4</sub>O<sub>2</sub> ✗ (CH<sub>2</sub>O); butan-1-ol C<sub>4</sub>H<sub>10</sub>O ✗.",
                             "Reduced by LiAlH<sub>4</sub> but <b>not by NaBH<sub>4</sub></b>: only the stronger reagent works, so it is a carboxylic acid. NaBH<sub>4</sub> would reduce ethanal.",
                             "X = <b>butanoic acid</b>.")),
        ("s23_11:35", "D", W("Look at what changes in each reaction.",
                             "Reaction 1: only the CHO has become COOH. The ketone and the secondary alcohol are untouched, so the oxidant must be <b>mild</b>: Tollens’ reagent (then HCl to give the acid).",
                             "Reaction 2: the aldehyde and the ketone C=O have both become OH, so a reducing agent is needed: <b>NaBH<sub>4</sub></b>.",
                             no="Hot acidified dichromate would also oxidise the secondary alcohol to a ketone. Sodium only reacts with –OH or –COOH; it does not reduce C=O.")),
        ("s24_13:38", "A", W("Both reactions must give a carbon with four different groups.",
                             "NaBH<sub>4</sub> turns C=O into CH–OH. For the alcohol to be chiral the carbonyl carbon needs <b>two different carbon groups</b>. HCN gives C(OH)(CN) and needs the same.",
                             "Butanone: reduction gives butan-2-ol (chiral); HCN gives 2-hydroxy-2-methylbutanenitrile (chiral). ✓",
                             no="Ethanal and propanal give non-chiral alcohols (ethanol, propan-1-ol). Propanone has two identical CH<sub>3</sub> groups and gives no chiral product.")),
        ("ws:27a", "A", W("Add 2[H] to each C=O in the options; the diol has OH on C2 and C3.",
                          "4-Methylpentane-2,3-diol is CH<sub>3</sub>CH(OH)CH(OH)CH(CH<sub>3</sub>)<sub>2</sub>.",
                          "Replace each CH–OH by C=O: CH<sub>3</sub>COCOCH(CH<sub>3</sub>)<sub>2</sub>, with ketone groups on carbons 2 and 3 and a branch on carbon 4: option <b>A</b>.",
                          no="B has only one C=O, and C and D have C=O groups in different positions or a different chain.")),
        ("s23_13:34", "D", W("Check each statement about butanone, CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>.",
                             "NaBH<sub>4</sub> reduces it to <b>butan-2-ol</b>. Its C2 has H, OH, CH<sub>3</sub> and C<sub>2</sub>H<sub>5</sub>: four different groups, so the product is <b>chiral</b>. ✓",
                             no="A: dehydration needs an alcohol. B: a ketone gives no silver mirror with Tollens’. C: the reaction with HCN is nucleophilic addition, not electrophilic.")),
        ("s25_13:30", "A", W("NaBH<sub>4</sub> reduces a ketone to a secondary alcohol.",
                             "CH<sub>3</sub>COCH<sub>3</sub> + 2[H] → CH<sub>3</sub>CH(OH)CH<sub>3</sub>: <b>propan-2-ol</b>.",
                             no="B (propan-1-ol) would need propanal. C is an oxidation product. D (propane) would need the C=O removed completely.")),
    ],
    "c": [
        ("w23_11:37", "C", W("Decide the mechanism, then name the product.",
                             "The C of C=O is δ+ and CN<sup>−</sup> is the attacking species: <b>nucleophilic addition</b>.",
                             "CH<sub>3</sub>CHO + HCN → CH<sub>3</sub>CH(OH)CN. The nitrile carbon is C1, the OH is on C2, so there are three carbons: <b>2-hydroxypropanenitrile</b>.",
                             no="“Electrophilic” is wrong for a δ+ carbon. “Ethanenitrile” names have too few carbons: HCN adds a carbon to ethanal.")),
        ("w23_12:36", "C", W("Nucleophilic addition happens at C=O.",
                             "C: propanone + HCN: CN<sup>−</sup> attacks the δ+ carbon of C=O.",
                             no="A: propene + HBr is electrophilic addition. B: 2-bromopropane + NaOH in ethanol is elimination. D: methane + chlorine is free-radical substitution.")),
        ("m25_12:27", "C", W("The C of propanone is δ+, so the attacking CN<sup>−</sup> is a nucleophile.",
                             "CN<sup>−</sup> adds to C=O, then H<sup>+</sup> adds: two species add across one double bond: <b>nucleophilic addition</b>.")),
        ("s25_13:29", "C", W("Go through the statements about the mechanism.",
                             "C: the O<sup>−</sup> of the intermediate takes a proton from HCN, regenerating CN<sup>−</sup>. ✓",
                             no="A: HCN does have lone pairs (on N), and CN<sup>−</sup> is the catalyst for a different reason. B: the O<sup>δ−</sup> does not attack K<sup>+</sup>; the nucleophile attacks the carbon. D: it is addition, not substitution.")),
        ("s23_12:35", "D", W("After CN<sup>−</sup> attacks the carbon, the C=O π electrons move on to oxygen.",
                             "The intermediate is an <b>alkoxide</b>: O<sup>−</sup> with two lone pairs, and C–C≡N with a <b>triple</b> bond.",
                             "The next step: a curly arrow from the lone pair on O<sup>−</sup> to the H of H–CN, and from the H–CN bond to CN. That is shown in D.",
                             no="A and C show a positive O (wrong charge). B shows C=N (a double bond) instead of C≡N.")),
        ("s26_11:33", "D", W("The intermediate is the ion formed when CN<sup>−</sup> has attacked and before H<sup>+</sup> adds.",
                             "Propanone + CN<sup>−</sup> → (CH<sub>3</sub>)<sub>2</sub>C(CN)–O<sup>−</sup>: carbon bonded to CH<sub>3</sub>, CH<sub>3</sub>, CN and O<sup>−</sup>.",
                             no="A and B carry a positive charge, which is impossible after a nucleophile attacks. C is not a complete structure: CN<sup>−</sup> is still free instead of bonded.")),
        ("w25_11:36", "D", W("HCN adds one carbon, so Q must have three carbons.",
                             "R has four carbons and R = Q + HCN, so Q has <b>3 C</b> and must be an aldehyde or ketone.",
                             "Of the options only the three-carbon carbonyl compound, <b>propanal</b> (D), fits: CH<sub>3</sub>CH<sub>2</sub>CHO + HCN → CH<sub>3</sub>CH<sub>2</sub>CH(OH)CN (4 C).",
                             no="A is an acid (no addition of HCN). B is butanone and would give a five-carbon product. C is a chloroalkane, which does not add HCN.")),
        ("s24_11:36", "D", W("Make the hydroxynitrile, then hydrolyse the –CN to –COOH.",
                             "Propanone + HCN → (CH<sub>3</sub>)<sub>2</sub>C(OH)CN.",
                             "Acid hydrolysis changes –C≡N into –COOH and leaves –OH alone: (CH<sub>3</sub>)<sub>2</sub>C(OH)COOH.",
                             no="A would come from ethanal, not propanone. B has lost the OH. C is only the amide (partial hydrolysis) and has no OH.")),
        ("s24_12:37", "C", W("A chiral carbon has four different groups.",
                             "C: propanal + HCN → CH<sub>3</sub>CH<sub>2</sub>CH(OH)CN. The carbon has H, OH, CN and C<sub>2</sub>H<sub>5</sub>: <b>chiral</b>.",
                             no="A: 2-bromopropane has two identical CH<sub>3</sub>. B: propan-2-ol has two CH<sub>3</sub>. D: ethyl ethanoate has no chiral carbon.")),
        ("w24_12:35", "B", W("Nucleophiles attack a δ+ carbon, such as the C of a carbonyl group.",
                             "Ethanal, CH<sub>3</sub>CHO, has a δ+ carbon in C=O: it undergoes nucleophilic addition.",
                             no="Bromoethane reacts by nucleophilic <i>substitution</i>. Ethane is saturated and unreactive. Ethene is electron-rich and undergoes electrophilic addition.")),
        ("ws:26a", "D", W("Pentan-3-one, CH<sub>3</sub>CH<sub>2</sub>COCH<sub>2</sub>CH<sub>3</sub>, + HCN → CH<sub>3</sub>CH<sub>2</sub>C(OH)(CN)CH<sub>2</sub>CH<sub>3</sub>.",
                          "D: the cyanide ion is needed as the catalyst (it is the nucleophile that attacks first). ✓",
                          no="A: the product has two identical ethyl groups, so it has <b>no</b> chiral centre. B: it is nucleophilic, not electrophilic, addition. C: the intermediate has a C–O<sup>−</sup>, not C–OH; the OH forms only in the last step.")),
        ("ws:27b", "D", W("Read the product backwards.",
                          "The carbon has CH<sub>3</sub>, C<sub>4</sub>H<sub>9</sub>, CN and OH. The CN and OH were added across C=O, so the carbonyl carbon was bonded to CH<sub>3</sub> and C<sub>4</sub>H<sub>9</sub>: two carbon groups, so X is a <b>ketone</b> (an aldehyde would leave an H on this carbon).",
                          "Adding HCN across C=O is <b>nucleophilic addition</b>.")),
        ("ws:28", "B", W("Check each statement.",
                         "Pentan-2-one + HCN → CH<sub>3</sub>C(OH)(CN)CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>. The carbon has CH<sub>3</sub>, C<sub>3</sub>H<sub>7</sub>, OH, CN: four different groups, so it is <b>chiral</b>. ✓",
                         no="A: the catalyst is cyanide ions (KCN), not concentrated acid. C: nothing is lost, so it is addition, not condensation. D: it is nucleophilic <i>addition</i>.")),
    ],
    "d": [
        ("w23_11:36", "D", W("2,4-DNPH reacts only with the C=O of an aldehyde or ketone.",
                             "A: cyclohexene has only C=C. B: the C=O is part of a ring ester (lactone). C: the C=O is part of a carboxylic acid. D: <b>cyclohexanone</b>, a ketone.",
                             no="Esters and acids contain C=O but do not give the test.")),
        ("s23_11:33", "B", W("The reagent must find C=O but not separate aldehydes from ketones.",
                             "2,4-DNPH gives an orange precipitate with <b>both</b> aldehydes and ketones, so it confirms C=O but does not distinguish them.",
                             no="K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> and Fehling’s reagent react only with aldehydes (or alcohols), so they distinguish; LiAlH<sub>4</sub> reduces many groups and gives no confirming result.")),
        ("s24_13:34", "B", W("Butanedione is CH<sub>3</sub>COCOCH<sub>3</sub>.",
                             "It has two C=O groups, both of ketone type: <b>positive</b> with 2,4-DNPH.",
                             "It has no CHO group, so it is <b>negative</b> with Fehling’s reagent (ketones are not oxidised).")),
        ("ws:26b", "A", W("Identify R, S and T, then decide which have an aldehyde or ketone C=O.",
                          "R: CH<sub>3</sub>CH=O is the aldehyde <b>ethanal</b>. S: CH<sub>3</sub>C(=O)OH is the carboxylic acid ethanoic acid. T: CH<sub>3</sub>C(=O)OC<sub>2</sub>H<sub>5</sub> is an ester.",
                          "Only R is an aldehyde or ketone: <b>R only</b>.",
                          no="The C=O in acids and esters is deactivated by the neighbouring O and does not react with 2,4-DNPH.")),
        ("s23_12:36", "A", W("The compound must have an aldehyde or ketone C=O, but no CHO.",
                             "A: CH<sub>3</sub>COCO<sub>2</sub>H has a ketone C=O (2,4-DNPH ✓) and no CHO, so Tollens’ gives no mirror. ✓",
                             no="B and C contain a CHO group, so they give a silver mirror. D is an alcohol: no C=O, no 2,4-DNPH reaction.")),
        ("m25_12:30", "D", W("Combine the three results.",
                             "Orange precipitate with 2,4-DNPH: has an aldehyde or ketone C=O.",
                             "No Fehling’s result: <b>not an aldehyde</b>, so a ketone. No reaction with acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>: no OH group to oxidise.",
                             "(CH<sub>3</sub>)<sub>2</sub>CHCOCH<sub>3</sub> is a ketone with no OH.",
                             no="A is an aldehyde (Fehling’s +). B is an alcohol (no C=O). C has a secondary OH, which dichromate would oxidise.")),
    ],
    "e": [
        ("w23_12:31", "D", W("Decide which compound is which.",
                             "C<sub>3</sub>H<sub>7</sub>CHO is an <b>aldehyde</b> (silver mirror). C<sub>2</sub>H<sub>5</sub>COCH<sub>3</sub> is a ketone (neither test). CH<sub>2</sub>=CHCH<sub>2</sub>CH<sub>2</sub>OH has a C=C (decolourises bromine water).",
                             "Bromine water: the alkenol. Silver mirror: the aldehyde. That is row <b>D</b>.")),
        ("s24_11:35", "C", W("Collect the properties of Y.",
                             "Fehling’s reagent: no change, so <b>not an aldehyde</b>. 2,4-DNPH: orange precipitate, so it has a <b>C=O (a ketone)</b>. Acidified dichromate turns green, so it also has an <b>oxidisable OH</b>.",
                             "CH<sub>3</sub>COCH<sub>2</sub>CH<sub>2</sub>OH has a ketone and a primary alcohol. ✓",
                             no="A has a CHO (Fehling’s +). B has nothing oxidisable by dichromate. D has no C=O.")),
        ("s25_13:37", "D", W("P needs a CHO group and cis/trans isomerism.",
                             "Fehling’s gives a red-brown precipitate: an <b>aldehyde</b>. Cis/trans isomerism needs <b>two different groups on each carbon</b> of C=C.",
                             "D: one carbon has H and CH<sub>3</sub>, the other has H and CHO. ✓ (but-2-enal)",
                             no="A and C have two H atoms (or two identical groups) on one C=C carbon. B is a ketone.")),
        ("s23_12:37", "D", W("Fehling’s positive means an aldehyde; stereoisomers means cis/trans or a chiral carbon.",
                             "D: 2-methylpentanal has a chiral carbon (H, CH<sub>3</sub>, CHO, C<sub>3</sub>H<sub>7</sub>): <b>optical isomers</b>, and it is an aldehyde. ✓",
                             no="A is an aldehyde, but its C=C carbon has two CH<sub>3</sub> groups, so no stereoisomers. B and C are ketones: no reaction with Fehling’s.")),
        ("s25_13:39", "C", W("Empirical formula C<sub>2</sub>H<sub>4</sub>O, one functional group.",
                             "Ethanal C<sub>2</sub>H<sub>4</sub>O is an aldehyde (2 ✓). Ethyl ethanoate C<sub>4</sub>H<sub>8</sub>O<sub>2</sub> has the same empirical formula and one ester group (3 ✓).",
                             no="An alcohol or ketone cannot have the empirical formula C<sub>2</sub>H<sub>4</sub>O with only one functional group: ketones (C<sub>n</sub>H<sub>2n</sub>O) start at C<sub>3</sub>H<sub>6</sub>O, and a molecule such as C<sub>4</sub>H<sub>8</sub>O<sub>2</sub> would need two oxygen-containing groups.")),
        ("ws:36", "D", W("Use the M<sub>r</sub> and the Fehling’s clue (the same method as the worked example).",
                         "HCN adds as a whole molecule (M<sub>r</sub> 27): M<sub>r</sub>(X) = 85 − 27 = 58.",
                         "C<sub>3</sub>H<sub>6</sub>O = 58: propanal or propanone. X does <b>not</b> react with Fehling’s, so it is not an aldehyde.",
                         "X = <b>propanone</b>.",
                         no="Butanal and butanone have M<sub>r</sub> 72, which would give 99.")),
        ("w24_11:37", "B", W("Ethanal with each reagent, in turn.",
                             "Acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>, heat: the aldehyde is oxidised and the solution turns <b>green</b> (Cr<sup>3+</sup>).",
                             "Alkaline I<sub>2</sub>, heat: ethanal has CH<sub>3</sub>CO–, so a <b>yellow</b> solid, CHI<sub>3</sub>.",
                             "Fehling’s, boil: aldehyde → a <b>red</b> precipitate of Cu<sub>2</sub>O. Row B.")),
    ],
    "f": [
        ("m23_12:35", "C", W("W gives an aldehyde and X gives a ketone.",
                             "W → aldehyde (red precipitate with Fehling’s): W is a <b>primary</b> alcohol. X → ketone (no red precipitate): X is a <b>secondary</b> alcohol, butan-2-ol.",
                             "Butan-2-ol is CH<sub>3</sub>CH(OH)C<sub>2</sub>H<sub>5</sub>, so it oxidises to butanone, CH<sub>3</sub>COC<sub>2</sub>H<sub>5</sub>: a methyl ketone, <b>yellow precipitate</b> with alkaline I<sub>2</sub>. Primary butanols have no CH<sub>3</sub>CH(OH)–.",
                             "<b>X only</b>.")),
        ("m24_12:34", "A", W("Only a CH<sub>3</sub>CO– group reacts, and propanone has one.",
                             "Alkaline I<sub>2</sub>(aq) gives a yellow precipitate with propanone (a methyl ketone).",
                             no="Bromine water needs a C=C. Fehling’s and Tollens’ reagents need an aldehyde.")),
        ("s24_11:34", "B", W("Find X from the M<sub>r</sub> clue, then its isomers.",
                             "NaBH<sub>4</sub> adds 2 H: 2/M<sub>r</sub> = 0.023256, so M<sub>r</sub> = <b>86</b>: C<sub>5</sub>H<sub>10</sub>O.",
                             "C<sub>5</sub>H<sub>10</sub>O ketones: pentan-2-one, pentan-3-one, 3-methylbutan-2-one.",
                             "The yellow precipitate needs CH<sub>3</sub>CO–: pentan-2-one and 3-methylbutan-2-one. Pentan-3-one has none. <b>Two</b> isomers.")),
        ("s25_14:35", "C", W("Q needs CH<sub>3</sub>CO– (or CH<sub>3</sub>CH(OH)–) and a CHO group.",
                             "Positive Tollens’: an aldehyde group, CHO. Positive alkaline I<sub>2</sub>: CH<sub>3</sub>CO–.",
                             "CH<sub>3</sub>COCH<sub>2</sub>CHO has both. ✓",
                             no="A has CHO only. B has CH<sub>3</sub>CH<sub>2</sub>CO–, not CH<sub>3</sub>CO–. D is a diketone with no CHO.")),
        ("w25_14:34", "B", W("Read the three tests together.",
                             "2,4-DNPH positive: C=O. Tollens’ negative: not an aldehyde, so a ketone. Alkaline I<sub>2</sub> positive: CH<sub>3</sub>CO–.",
                             "B (pentane-2,4-dione) is a ketone with CH<sub>3</sub>CO– groups. ✓",
                             no="A and C are aldehydes. D is a ketone with no CH<sub>3</sub>CO– group.")),
        ("s25_11:27", "B", W("Use the two clues.",
                             "LiAlH<sub>4</sub> gives a <b>secondary</b> alcohol, so X is a <b>ketone</b>. The yellow precipitate means it has CH<sub>3</sub>CO–.",
                             "Butanone, CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>.",
                             no="Butanal and ethanal are aldehydes (primary alcohols on reduction). Pentan-3-one has no CH<sub>3</sub>CO–.")),
        ("w24_12:34", "B", W("Three negative or positive results narrow it down.",
                             "No Tollens’ reaction: not an aldehyde. No reaction with sodium: no OH or COOH. Yellow precipitate: CH<sub>3</sub>CO–.",
                             "C<sub>2</sub>H<sub>5</sub>COCH<sub>3</sub>, butanone. ✓",
                             no="A is an aldehyde. C is an ester (no CH<sub>3</sub>C=O joined to carbon). D is an alcohol and would react with sodium.")),
    ],
}


# worksheet questions have no official mark scheme on file: say so under the answer
for _s, _items in MCQ.items():
    MCQ[_s] = [(a, b, why + '<div class="own">Own answer: from your worksheet, no official mark scheme on file.</div>' if a.startswith("ws:") else why)
               for a, b, why in _items]


# ---------------------------------------------------------------- drawings for answers
def scn(key, ald, inter, prod, cidx=1):
    return '<div class="scene">' + nuc_add(key, ald, cidx, inter, prod).svg() + "</div>"


def mech_for(key, n, pos):
    return scn(key, build(n, subs={pos: [("u", "O", 2)]}), build(n, subs={pos: [("u", "O", 1), ("d", "CN", 1)]}),
               build(n, subs={pos: [("u", "OH", 1), ("d", "CN", 1)]}))


propanone_mech = mech_for("c1_mech", 3, 1)
butanone_mech = mech_for("c2_mech", 4, 1)
ethanal_mech = mech_for("c3_mech", 2, 1)

w_unit = skel("w_unit", 4, subs={2: [("d", "CN", 1)]}, caption="repeat unit of poly(propenenitrile): –CH<sub>2</sub>–CH(CN)–")
pentanal = skel("pentanal", 5, subs={4: [("d", "O", 2)]}, caption="A = pentanal")
pentan3one = skel("pentan3one", 5, subs={2: [("d", "O", 2)]}, caption="B = pentan-3-one")
penten2ol = skel("penten2ol", 5, {(0, 1)}, subs={3: [("u", "OH", 1)]}, caption="C = pent-4-en-2-ol")
ethanal = skel("c_ethanal", 2, subs={1: [("u", "O", 2)]}, caption="G = ethanal")
propanal = skel("c_propanal", 3, subs={2: [("d", "O", 2)]}, caption="H = propanal")
propanone = skel("c_propanone", 3, subs={1: [("u", "O", 2)]}, caption="F = propanone")
ethanol = skel("c_ethanol", 3, labels={2: "OH"}, caption="J could be ethanol")
propan2ol = skel("c_p2ol", 3, subs={1: [("u", "OH", 1)]}, caption="or propan-2-ol")


def tests_table(head, rows):
    return table(head, rows)


ST = {
    "c": [
        ("c1", "9701/21/O/N/24 Q4",
         [("w24_21", 12, None, None), ("w24_21", 13, None, None)],
         A("<b>(a)(i)</b> mechanism <b>(3)</b>. Step by step:",
           "<b>1.</b> Draw the C=O dipole: δ+ on C, δ− on O. <b>2.</b> Curly arrow from the lone pair on the C of :CN<sup>−</sup> to the carbonyl carbon. <b>3.</b> Curly arrow from the C=O bond to the O. "
           "<b>4.</b> Intermediate: C bonded to CH<sub>3</sub>, CH<sub>3</sub>, CN and O<sup>−</sup>. <b>5.</b> Curly arrow from the lone pair on O<sup>−</sup> to the H of H–CN, giving the hydroxynitrile A (and CN<sup>−</sup>).")
         + propanone_mech
         + A("<b>(a)(ii)</b> A’s central carbon atom is not bonded to four different atoms/groups of atoms <b>(1)</b>. <i>Step by step:</i> the carbon has two CH<sub>3</sub> groups (identical), OH and CN, so it is not a chiral centre and there is no optical isomerism.",
             "<b>(b)</b> H<sub>2</sub>SO<sub>4</sub>(aq) or HCl(aq) <b>(1)</b>. <i>Step by step:</i> reaction 2 changes –CN into –COOH: acid hydrolysis, with heat.",
             "<b>(c)(i)</b> CH<sub>3</sub>COCH<sub>3</sub> + 2[H] → CH<sub>3</sub>CH(OH)CH<sub>3</sub> <b>(1)</b>. <i>Step by step:</i> C=O + 2[H] becomes CH–OH: balance by adding one [H] to the C and one to the O.",
             "<b>(c)(ii)</b> propan-2-ol <b>(1)</b>. <i>Step by step:</i> the OH is on carbon 2 of a three-carbon chain.",
             "<b>(d)</b> red / orange / yellow precipitate <b>(1)</b> (with 2,4-DNPH, reaction 4).",
             "<b>(e)</b> Fehling’s solution cannot oxidise ketones, or ketones are not easily oxidised <b>(1)</b>. <i>Step by step:</i> propanone has no H on the C=O carbon, so there is nothing to swap for OH.")),
        ("c2", "9701/22/F/M/25 Q4(b)",
         [("m25_22", 11, "K reacts with HCN", "Important values")],
         A("<b>(b)(i)</b> mechanism <b>(4)</b>. Step by step:",
           "<b>1.</b> Curly arrow from the lone pair on :CN<sup>−</sup> to C(δ+). <b>2.</b> Curly arrow from C=O to O(δ−) and the dipole drawn. <b>3.</b> Correct intermediate (O<sup>−</sup>). <b>4.</b> Curly arrow from the lone pair on O<sup>−</sup> to H<sup>+</sup>.")
         + butanone_mech
         + A("<b>(ii)</b> hydroxynitrile <b>(1)</b>. <i>Step by step:</i> the product has both OH and CN on one carbon.",
             "<b>(iii)</b> an atom / carbon with four different atoms / (functional) groups attached / bonded <b>(1)</b>. <i>Here:</i> the central carbon of N has CH<sub>3</sub>, C<sub>2</sub>H<sub>5</sub>, OH and CN.")),
        ("c3", "9701/23/M/J/23 Q6(a)–(b)",
         [("s23_23", 12, None, None)],
         A("<b>(a)</b> one repeat unit <b>(1)</b>. <i>Step by step:</i> open the C=C of CH<sub>2</sub>=CHCN and join the carbons in a chain:")
         + row(w_unit)
         + A("<b>(b)(i)</b> nucleophilic addition <b>(1)</b>.",
             "<b>(b)(ii)</b> mechanism <b>(3)</b>: M1 correct dipole on C=O, a curly arrow from the C=O bond to O, and from the lone pair on C of :CN<sup>−</sup>; M2 correct intermediate; M3 curly arrow from the lone pair on O<sup>−</sup> to H<sup>+</sup> and the correct organic product (+ CN<sup>−</sup>).")
         + ethanal_mech
         + A("<b>(b)(iii)</b> heat + concentrated H<sub>2</sub>SO<sub>4</sub> or concentrated H<sub>3</sub>PO<sub>4</sub>, OR heat + Al<sub>2</sub>O<sub>3</sub> <b>(1)</b>. <i>Step by step:</i> CH<sub>3</sub>CH(OH)CN → CH<sub>2</sub>=CHCN + H<sub>2</sub>O is a dehydration (elimination of water).")),
    ],
    "d": [
        ("d1", "9701/21/M/J/25 Q6(a), (b)",
         [("s25_21", 14, None, "Separate samples of F, G and H")],
         A("<b>(a)</b> carbonyl <b>(1)</b>. <i>Step by step:</i> in ethanal (CH<sub>3</sub>CHO), propanal (CH<sub>3</sub>CH<sub>2</sub>CHO) and propanone (CH<sub>3</sub>COCH<sub>3</sub>) the shared group is C=O.",
           "<b>(b)</b> reagent: (2,4-)dinitrophenylhydrazine / (2,4-)DNPH <b>(1)</b>; observation: orange / red / yellow precipitate <b>(1)</b>. <i>Step by step:</i> any aldehyde or ketone gives this precipitate, so it shows F, G and H all have a C=O.")),
    ],
    "e": [
        ("e1", "9701/22/F/M/25 Q4(a)",
         [("m25_22", 10, None, None)],
         A("<b>(a)</b> <b>(5)</b>. Step by step: J is an aldehyde (butanal), K a ketone (butanone), L a secondary alcohol (butan-2-ol), M a carboxylic acid (butanoic acid).")
         + tests_table(["reagent", "observation", "positive result", "why"],
                       [["acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>(aq)", "(solution) turns from orange to green", "J and L", "an aldehyde and a secondary alcohol are oxidised; a ketone and an acid are not"],
                        ["alkaline I<sub>2</sub>(aq)", "yellow precipitate forms", "K and L", "K is a methyl ketone; L has CH<sub>3</sub>CH(OH)–"],
                        ["2,4-DNPH", "orange precipitate forms", "J and K", "the aldehyde and the ketone have a C=O"],
                        ["Na(s)", "effervescence", "L and M", "the alcohol and the acid have an –OH"]])),
    ],
    "f": [
        ("f1", "9701/22/M/J/23 Q5(b), (c)",
         [("s23_22", 10, "A and B are structural isomers", None), ("s23_22", 11, None, None)],
         A("<b>(b)(i)</b> carbonyl (group) <b>(1)</b>. <i>Step by step:</i> both give an orange precipitate with 2,4-DNPH.",
           "<b>(b)(ii)</b> <b>(2)</b>. Step by step: A gives a silver mirror (aldehyde) with <b>no</b> yellow precipitate: straight-chain C<sub>5</sub>H<sub>10</sub>O with CHO at the end, <b>pentanal</b>. "
           "B gives no silver mirror (ketone) and no yellow precipitate (no CH<sub>3</sub>CO–): the C=O is in the middle, <b>pentan-3-one</b> (pentan-2-one would give the yellow precipitate).")
         + row(pentanal, pentan3one)
         + A("<b>(c)(i)</b> <b>(2)</b>. Step by step: no 2,4-DNPH reaction means no C=O. Br<sub>2</sub>(aq) decolourises: a C=C. Yellow precipitate: CH<sub>3</sub>CH(OH)–. "
             "Five carbons in a chain, C<sub>5</sub>H<sub>10</sub>O: CH<sub>3</sub>CH(OH) takes two carbons, the C=C takes the other three. Only <b>one</b> type of stereoisomerism: put the C=C at the end of the chain (no cis/trans), so the molecule is <b>pent-4-en-2-ol</b>, CH<sub>2</sub>=CHCH<sub>2</sub>CH(OH)CH<sub>3</sub>.")
         + row(penten2ol)
         + A("<b>(c)(ii)</b> optical <b>(1)</b>. <i>Step by step:</i> C2 has H, OH, CH<sub>3</sub> and CH<sub>2</sub>CH=CH<sub>2</sub>: four different groups, so it is chiral.")),
        ("f2", "9701/21/M/J/25 Q6(c)",
         [("s25_21", 14, "Separate samples of F, G and H", None)],
         A("<b>(c)(i)</b> F = propanone, G = ethanal, H = propanal <b>(2)</b>. Step by step: use Tollens’ first (aldehyde or ketone?), then alkaline I<sub>2</sub> (CH<sub>3</sub>CO– or not?).")
         + table(["", "Tollens’", "alkaline I<sub>2</sub>", "conclusion"],
                 [["F", "no change", "yellow ppt", "ketone with CH<sub>3</sub>CO–: <b>propanone</b>"],
                  ["G", "silver mirror", "yellow ppt", "aldehyde with CH<sub>3</sub>CO–: <b>ethanal</b>"],
                  ["H", "silver mirror", "no ppt", "aldehyde without CH<sub>3</sub>CO–: <b>propanal</b>"]])
         + row(propanone, ethanal, propanal)
         + A("<b>(c)(ii)</b> tri-iodomethane / CHI<sub>3</sub> <b>(1)</b>.",
             "<b>(c)(iii)</b> CH<sub>3</sub>CH(OH)–R, where R is H or any alkyl group <b>(1)</b>. <i>Step by step:</i> J is not a carbonyl compound, yet it gives the test: alkaline iodine first oxidises CH<sub>3</sub>CH(OH)R to the methyl ketone CH<sub>3</sub>COR, so J is an alcohol such as ethanol or propan-2-ol.")
         + row(ethanol, propan2ol)),
    ],
}
