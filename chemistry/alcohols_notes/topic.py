"""Alcohols (9701 topic 16.1). Build with  python3 toolkit/topicnotes.py chemistry/alcohols_notes"""
import notes

SUBJECT = "9701"
PAPERS = "~/Projects/Tuition/Chemistry/AS Level/Past Papers,~/Downloads"     # June 2026 papers are in Downloads
TITLE = "Alcohols"
COURSE = "Cambridge International AS Level Chemistry 9701 · Topic 16.1"
OUTPUT = "Chemistry/Alcohols"
SUMMARY = notes.SUMMARY

SECTIONS = [
    dict(tag="A", title="Classifying and making alcohols", notes=notes.NA, sets=["a"],
         can=["classify alcohols as primary, secondary and tertiary, including alcohols with more than one OH group",
              "recall the reagents and conditions that produce alcohols from alkenes, halogenoalkanes, aldehydes, ketones, carboxylic acids and esters"]),
    dict(tag="B", title="Combustion, sodium and acidity", notes=notes.NB, sets=["b"],
         can=["describe the combustion of alcohols and their reaction with sodium",
              "explain the acidity of alcohols compared with water"]),
    dict(tag="C", title="Halogenoalkanes, alkenes and esters", notes=notes.NC, sets=["c"],
         can=["describe substitution to form halogenoalkanes (HX, KCl with concentrated acid, PCl<sub>3</sub>, PCl<sub>5</sub>, SOCl<sub>2</sub>)",
              "describe dehydration to an alkene",
              "describe the formation of esters with carboxylic acids"]),
    dict(tag="D", title="Oxidation and distinguishing tests", notes=notes.ND, sets=["d"],
         can=["describe oxidation by acidified K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> or KMnO<sub>4</sub>, by distillation and by reflux",
              "state tests that distinguish primary, secondary and tertiary alcohols"]),
    dict(tag="E", title="The tri-iodomethane (iodoform) test", notes=notes.NE, sets=["e"],
         can=["deduce the presence of a CH<sub>3</sub>CH(OH)– group from the reaction with alkaline I<sub>2</sub>(aq)"]),
]
