"""Topic 4: what to build. Build with  python3 toolkit/topicnotes.py physics/forces_density_pressure"""
import notes

SUBJECT = "9702"
PAPERS = "~/Projects/Tuition/Physics/AS Level/Past Papers"
TITLE = "Forces, Density and Pressure"
COURSE = "Cambridge International AS Level Physics 9702 · Topic 4"
OUTPUT = "Physics/Forces, Density and Pressure"        # folder under output/, also the PDF name
SUMMARY = notes.SUMMARY

SECTIONS = [
    dict(tag="4.1", title="Turning effects of forces", notes=notes.N41, sets=["a"],
         can=["understand that the weight of an object may be taken as acting at its centre of gravity",
      "define and apply the moment of a force",
      "understand that a couple is a pair of forces that acts to produce rotation only",
      "define and apply the torque of a couple"]),
    dict(tag="4.2", title="Equilibrium of forces", notes=notes.N42, sets=["b"],
         can=["state and apply the principle of moments",
      "understand that with no resultant force and no resultant torque a system is in equilibrium",
      "use a vector triangle to represent coplanar forces in equilibrium"]),
    dict(tag="4.3", title="Density and pressure", notes=notes.N43, sets=["c", "d"],
         can=["define and use density and pressure",
      "derive, and use, the equation for hydrostatic pressure Δp = ρgΔh",
      "understand that upthrust is due to a difference in hydrostatic pressure",
      "calculate upthrust using F = ρgV (Archimedes’ principle)"]),
]
SET_TITLES = {"c": "density and pressure", "d": "upthrust and mixed review"}
