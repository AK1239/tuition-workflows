from mjc import *

TITLE = "Chemical Bonding & Structure"
SUB = "Intermolecular forces, orbital overlap and giant lattice structures"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "5", QI("q5", 115),
    ans(fin("Answer: B — helium")
        + steps("Instantaneous dipole–induced dipole (id–id) forces act between <b>all</b> particles, but they are the <b>only</b> intermolecular force in non-polar substances.",
                "Helium is a single non-polar atom, so id–id is the only intermolecular force.")
        + why([("A", "ethyl ethanoate is a polar ester: it also has permanent dipole–dipole forces."),
               ("C", "HCl is polar (H–Cl bond): permanent dipole–dipole as well."),
               ("D", "water has hydrogen bonding.")])), P1 + " · Q5"))

ITEMS.append(item("mcq", "6", QI("q6", 120),
    ans(fin("Answer: B — 1 and 2 only")
        + steps("HCN is H–C≡N. The H–C σ bond is s–sp overlap (no s–s). The C≡N triple bond is one σ bond (sp–sp) and two π bonds (sideways p–p).")
        + figs.fig_hcn()
        + why([("A", "includes 3: there is no overlap of two s orbitals, because the only s-orbital atom is H and it bonds to a carbon sp orbital."),
               ("C", "needs the s–s overlap (3) and misses sp–sp (2)."),
               ("D", "misses the p–p (π) overlap, which forms the triple bond.")])), P1 + " · Q6"))

ITEMS.append(item("mcq", "7", QI("q7", 125),
    ans(fin("Answer: B — structure 1 ionic, 2 covalent, 3 metallic")
        + figs.fig_key()
        + why([("A", "swaps ionic and covalent; a compound whose melt conducts is ionic."),
               ("C", "a solid with more than one element whose melt conducts is ionic, not metallic; and a single element cannot be ionic."),
               ("D", "a single element that contains ions (cations in a sea of electrons) is metallic, not covalent, and structure 2 is not metallic.")])), P1 + " · Q7"))
