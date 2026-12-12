"""The notes, one block of HTML per syllabus section."""
from topicnotes import h, keep, d, eq, ex, table, frac
# from diagrams import *          # this topic's diagrams; start diagrams.py with: from svgkit import *

N1 = "".join([
    keep(h("Density"),
         d("Density", "mass per unit volume."),
         eq("ρ = " + frac("m", "V"), "unit: kg m⁻³")),
    keep(ex("a block", "A block of volume 4.0 × 10⁻⁵ m³ has a mass of 0.108 kg.",
            ["ρ = 0.108 / 4.0 × 10⁻⁵ = <b>2700 kg m⁻³</b>"])),
])

SUMMARY = table(["Quantity", "Say it exactly like this", "Equation"], [["density", "mass per unit volume", "ρ = m / V"]])
