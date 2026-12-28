"""Carbonyl compounds: aldehydes and ketones (9701 topic 17.1). Build with  python3 toolkit/topicnotes.py chemistry/carbonyl_notes"""
import notes

SUBJECT = "9701"
PAPERS = "~/Projects/Tuition/Chemistry/AS Level/Past Papers,~/Downloads"     # June 2026 papers are in Downloads
TITLE = "Carbonyl Compounds"
COURSE = "Cambridge International AS Level Chemistry 9701 · Topic 17.1 Aldehydes and ketones"
OUTPUT = "Chemistry/Carbonyl Compounds"
SUMMARY = notes.SUMMARY

SECTIONS = [
    dict(tag="A", title="Aldehydes and ketones: structure, naming and making them", notes=notes.NA, sets=["a"],
         can=["recall how aldehydes and ketones are produced (learning outcome 1)",
              "oxidation of primary alcohols using acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or acidified KMnO<sub>4</sub> and distillation to produce aldehydes",
              "oxidation of secondary alcohols using acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or acidified KMnO<sub>4</sub> and distillation to produce ketones"]),
    dict(tag="B", title="Reduction to alcohols", notes=notes.NB, sets=["b"],
         can=["describe the reduction of aldehydes and ketones using NaBH<sub>4</sub> or LiAlH<sub>4</sub> to produce alcohols (2a)"]),
    dict(tag="C", title="Addition of HCN and the mechanism", notes=notes.NC, sets=["c"],
         can=["describe the reaction of aldehydes and ketones with HCN, KCN as catalyst, and heat to produce hydroxynitriles, as exemplified by ethanal and propanone (2b)",
              "describe the mechanism of the nucleophilic addition of hydrogen cyanide to aldehydes and ketones (3)"]),
    dict(tag="D", title="Detecting a carbonyl group: 2,4-DNPH", notes=notes.ND, sets=["d"],
         can=["describe the use of 2,4-dinitrophenylhydrazine (2,4-DNPH reagent) to detect the presence of carbonyl compounds (4)"]),
    dict(tag="E", title="Aldehyde or ketone? Tollens’ and Fehling’s", notes=notes.NE, sets=["e"],
         can=["deduce the nature (aldehyde or ketone) of an unknown carbonyl compound from the results of simple tests (Fehling’s and Tollens’ reagents; ease of oxidation) (5)"]),
    dict(tag="F", title="The tri-iodomethane (iodoform) test", notes=notes.NF, sets=["f"],
         can=["deduce the presence of a CH<sub>3</sub>CO– group in an aldehyde or ketone, CH<sub>3</sub>CO–R, from its reaction with alkaline I<sub>2</sub>(aq) to form a yellow precipitate of tri-iodomethane and an ion, RCO<sub>2</sub><sup>−</sup> (6)"]),
]
