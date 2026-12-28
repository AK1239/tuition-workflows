"""Figures for chapters 1 to 5 (introduction, bonding, isomerism, alkanes, alkenes)."""
from draw import *


def disp(x, y, tops, bots, left="H", right="H", step=36, size=15, cols=None):
    """displayed formula of a straight chain: tops/bots are labels above/below each carbon ('' = nothing)."""
    at, bd = {}, []
    for i, (t, b) in enumerate(zip(tops, bots)):
        cx = x + i * step
        at[f"c{i}"] = (cx, y, "C")
        if i:
            bd.append((f"c{i-1}", f"c{i}"))
        if t == "OH":
            at[f"t{i}"] = (cx, y - 32, "O"); at[f"tt{i}"] = (cx, y - 62, "H"); bd += [(f"c{i}", f"t{i}"), (f"t{i}", f"tt{i}")]
        elif t:
            at[f"t{i}"] = (cx, y - 32, t); bd.append((f"c{i}", f"t{i}"))
        if b:
            at[f"b{i}"] = (cx, y + 32, b); bd.append((f"c{i}", f"b{i}"))
    at["l"] = (x - 32, y, left); bd.append(("l", "c0"))
    n = len(tops) - 1
    at["r"] = (x + n * step + 32, y, right); bd.append((f"c{n}", "r"))
    return mol(at, bd, size, 1.6)


# ------------------------------------------------------------------ chapter 1
def formula_types():
    b = [panel(4, 6, 214, 64), T(14, 25, "molecular formula", color=GREY, anchor="start", size=12.5), B(111, 54, "C4H10O", size=20),
         panel(4, 78, 214, 64), T(14, 97, "empirical formula", color=GREY, anchor="start", size=12.5), B(111, 126, "C4H10O", size=20),
         panel(4, 150, 214, 64), T(14, 169, "structural formula", color=GREY, anchor="start", size=12.5), B(111, 199, "CH3CH(OH)CH2CH3", size=18),
         panel(228, 6, 240, 208), T(238, 25, "displayed formula", color=GREY, anchor="start", size=12.5),
         disp(294, 140, ["H", "OH", "H", "H"], ["H"] * 4), T(348, 205, "every atom and every bond, including O–H", size=11.5, color=GREY),
         panel(478, 6, 208, 208), T(488, 25, "skeletal formula", color=GREY, anchor="start", size=12.5),
         skel(dict(n=4, br={1: ["OH"]}), 528, 104, dx=36, dy=21, size=18),
         T(582, 170, "every corner and end is a carbon;", size=11.5, color=GREY), T(582, 186, "H atoms on carbon are not drawn", size=11.5, color=GREY)]
    return svg(690, 220, "".join(b), "Five ways to write butan-2-ol")


def naming():
    x0, y0, dx, dy = 190, 74, 54, 30
    b = [skel(dict(n=5, br={1: ["OH"], 3: [""]}), x0, y0, dx=dx, dy=dy, size=20)]
    for i in range(5):
        x, y = x0 + i * dx, y0 + (0 if i % 2 else dy)
        b.append(B(x + (0 if i % 2 == 0 else 0), y + (21 if i % 2 == 0 else 20), str(i + 1), color=BLU, size=14))
    b += [B(x0 + 3 * dx + 14, y0 - 24, "CH3 branch on carbon 4", color=HAL, size=13, anchor="start"),
          B(x0 + dx - 22, y0 - 26, "OH on carbon 2", color=RED, size=13, anchor="end"),
          B(268, 166, "4-methyl", color=HAL, size=22, anchor="end"), B(268, 166, "pentan", color=BLU, size=22, anchor="start"),
          B(346, 166, "-2-ol", color=RED, size=22, anchor="start"),
          T(225, 186, "branch and its position", size=12, color=HAL), T(304, 202, "longest chain, 5 C", size=12, color=BLU),
          T(376, 186, "functional group and position", size=12, color=RED, anchor="start")]
    return svg(690, 210, "".join(b))


# ------------------------------------------------------------------ chapter 2
def fission():
    b = [panel(4, 4, 336, 156, MINT, "#9bc9a8"), panel(350, 4, 336, 156, ROSE, "#e0a9a9"),
         B(172, 24, "HOMOLYTIC: one electron each", size=14), B(518, 24, "HETEROLYTIC: both electrons to one atom", size=14),
         mol({"a": (50, 84, "Cl"), "b": (104, 84, "Cl")}, [("a", "b")], 20),
         fish(75, 78, 62, 48, 46, 68, side=-1), fish(79, 78, 92, 48, 108, 68, side=1),
         arrow(146, 84, 186, 84, NAVY, 2), B(222, 91, "Cl•", color=HAL, size=20), T(252, 90, "+", size=18), B(284, 91, "Cl•", color=HAL, size=20),
         T(172, 124, "gives two free radicals", size=13), T(172, 144, "half-headed arrows: one electron moves", size=12, color=GREY),
         mol({"a": (394, 84, "H"), "b": (446, 84, "Cl")}, [("a", "b")], 20),
         curl(418, 77, 436, 42, 452, 66),
         arrow(488, 84, 528, 84, NAVY, 2), B(562, 91, "H^{+}", size=20), T(592, 90, "+", size=18), B(626, 91, ":Cl^{–}", color=HAL, size=20),
         T(518, 124, "gives a positive and a negative ion", size=13), T(518, 144, "full arrow: a pair of electrons moves", size=12, color=GREY)]
    return svg(690, 164, "".join(b))


def hybrid():
    b = []
    for i, (t, f, s) in enumerate((("sp^{3}   tetrahedral", MINT, "4 σ bonds"), ("sp^{2}   trigonal planar", SAND, "3 σ bonds + 1 π bond"), ("sp   linear", LILAC, "2 σ bonds + 2 π bonds"))):
        b += [panel(4 + i * 230, 4, 222, 212, f, "#c8c8c8"), B(115 + i * 230, 26, t, size=15), T(115 + i * 230, 206, s, size=13)]
    # methane
    b.append(mol({"c": (112, 98, "C"), "h1": (112, 52, "H"), "h2": (68, 116, "H"), "h3": (104, 146, "H"), "h4": (156, 122, "H")},
                 [("c", "h1"), ("c", "h2"), ("c", "h3", "w"), ("c", "h4", "d")], 18))
    b += [B(158, 82, "109.5°", color=RED, size=14), f'<path d="M112 74 A24 24 0 0 1 134 106" fill="none" stroke="{RED}" stroke-width="1.5"/>', T(112, 184, "methane, and every C in an alkane", size=12.5)]
    # ethene
    b.append(mol({"c": (318, 98, "C"), "d": (374, 98, "C"), "h1": (288, 62, "H"), "h2": (288, 134, "H"), "h3": (404, 62, "H"), "h4": (404, 134, "H")},
                 [("c", "d", 2), ("c", "h1"), ("c", "h2"), ("d", "h3"), ("d", "h4")], 18))
    b += [B(344, 66, "120°", color=RED, size=14), f'<path d="M304 78 A22 22 0 0 1 338 88" fill="none" stroke="{RED}" stroke-width="1.5"/>', T(345, 184, "ethene: all six atoms in one plane", size=12.5)]
    # ethyne
    b.append(mol({"h": (504, 98, "H"), "c": (544, 98, "C"), "d": (602, 98, "C"), "k": (642, 98, "H")}, [("h", "c"), ("c", "d", 3), ("d", "k")], 18))
    b += [B(544, 70, "180°", color=RED, size=14), f'<path d="M520 92 A24 18 0 0 1 568 92" fill="none" stroke="{RED}" stroke-width="1.5"/>',
          mol({"r": (520, 146, "R"), "c": (564, 146, "C"), "n": (620, 146, "N")}, [("r", "c"), ("c", "n", 3)], 17),
          T(574, 184, "ethyne, and the C≡N of a nitrile", size=12.5)]
    return svg(690, 220, "".join(b))


def sigma_pi():
    b = []
    el = lambda x, y, rx, ry, f, o=.75: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="#555" stroke-width="1.2" opacity="{o}"/>'
    b += [panel(4, 4, 220, 176), panel(234, 4, 220, 176), panel(464, 4, 222, 176),
          B(114, 24, "σ bond: end-on overlap", size=13.5), B(344, 24, "π bond: sideways overlap", size=13.5), B(575, 24, "together: the C=C bond", size=13.5)]
    b += [el(92, 92, 34, 14, "#9ec5f0"), el(136, 92, 34, 14, "#9ec5f0"), dot(64, 92, 5), dot(164, 92, 5),
          B(64, 124, "C"), B(164, 124, "C"), T(114, 150, "electron density lies directly", size=12), T(114, 166, "between the two nuclei", size=12)]
    for x in (302, 386):
        b += [el(x, 66, 13, 24, "#f5b7a5"), el(x, 118, 13, 24, "#f5b7a5"), dot(x, 92, 5)]
    b += [arrow(320, 64, 340, 64, GREY, 1.6), arrow(368, 64, 348, 64, GREY, 1.6), arrow(320, 120, 340, 120, GREY, 1.6), arrow(368, 120, 348, 120, GREY, 1.6),
          T(344, 96, "p orbitals", size=12), T(344, 166, "density above and below the plane", size=12)]
    b += [el(575, 62, 62, 16, "#f5b7a5"), el(575, 116, 62, 16, "#f5b7a5"), el(575, 89, 36, 8, "#9ec5f0"),
          mol({"c": (532, 89, "C"), "d": (618, 89, "C"), "a": (500, 70, "H"), "e": (500, 108, "H"), "f": (650, 70, "H"), "g": (650, 108, "H")}, [("c", "a"), ("c", "e"), ("d", "f"), ("d", "g")], 15),
          B(575, 66, "π", size=13), B(575, 120, "π", size=13), B(575, 94, "σ", size=13), T(575, 150, "one σ bond and one π bond", size=12), T(575, 166, "the π bond stops C=C from rotating", size=12, color=RED)]
    return svg(690, 184, "".join(b))


def chain_shapes():
    b = [skel(dict(n=5), 40, 30, dx=30, dy=18), T(100, 92, "straight-chained: pentane", size=13),
         skel(dict(n=4, br={1: [""]}), 300, 38, dx=30, dy=18), T(345, 92, "branched: 2-methylbutane", size=13),
         poly(ring(590, 40, 5, 28)), T(590, 92, "cyclic: cyclopentane, C5H10", size=13)]
    return svg(690, 100, "".join(b))


# ------------------------------------------------------------------ chapter 3
def iso_tree():
    b = [box(255, 4, 180, 48, ["ISOMERS", "same molecular formula"], fill="#fde9c8", stroke="#b9770e"),
         arrow(290, 54, 190, 84, NAVY, 2), arrow(400, 54, 505, 84, NAVY, 2),
         box(65, 86, 240, 48, ["Structural isomers", "atoms joined in a different order"], fill=MINT), box(385, 86, 250, 48, ["Stereoisomers", "same order, different arrangement in space"], fill=LILAC, size=13.5)]
    for x, t, s in ((4, "Chain", "different skeleton"), (122, "Positional", "group on another C"), (240, "Functional group", "different group")):
        w = 130 if x == 240 else 112
        b += [arrow(185, 136, x + 57, 164, NAVY, 1.7), box(x, 166, w, 48, [t, s], fill=MINT, size=13)]
    for x, t, s in ((385, "Geometrical", "cis / trans"), (520, "Optical", "mirror images")):
        b += [arrow(510, 136, x + 60, 164, NAVY, 1.7), box(x, 166, 120, 48, [t, s], fill=LILAC, size=13)]
    return svg(690, 220, "".join(b))


def struct_iso():
    b = []
    rows = [("CHAIN", MINT, dict(n=4), "butane", dict(n=3, br={1: [""]}), "methylpropane", "both C4H10"),
            ("POSITIONAL", SAND, dict(n=4, lab={3: "OH"}), "propan-1-ol", dict(n=3, br={1: ["OH"]}), "propan-2-ol", "both C3H8O"),
            ("FUNCTIONAL GROUP", LILAC, dict(n=4, lab={3: "O"}, dbl=[(2, 3)]), "propanal", dict(n=3, br={1: ["=O"]}), "propanone", "both C3H6O")]
    for i, (t, f, s1, n1, s2, n2, c) in enumerate(rows):
        x = 4 + i * 230
        b += [panel(x, 4, 222, 128, f, "#c8c8c8"), B(x + 111, 23, t, size=13), skel(s1, x + 22, 62), skel(s2, x + 142, 62),
              T(x + 58, 106, n1, size=12.5), T(x + 166, 106, n2, size=12.5), T(x + 111, 124, c, size=12, color=GREY)]
    return svg(690, 136, "".join(b))


def cis_trans():
    def m(x, y, a, c, d, e):
        return mol({"c": (x, y, "C"), "k": (x + 54, y, "C"), "a": (x - 30, y - 34, a), "d": (x - 30, y + 34, c), "e": (x + 84, y - 34, d), "f": (x + 84, y + 34, e)},
                   [("c", "k", 2), ("c", "a"), ("c", "d"), ("k", "e"), ("k", "f")], 17)
    b = [panel(4, 4, 336, 158, MINT, "#9bc9a8"), panel(350, 4, 336, 158, SAND, "#e3c48f"),
         m(140, 74, "<H3C", "H", "CH3", "H"), m(486, 74, "<H3C", "H", "H", "CH3"),
         B(172, 134, "cis-but-2-ene", size=14.5), T(172, 152, "matching groups on the SAME side of C=C", size=12.5),
         B(518, 134, "trans-but-2-ene", size=14.5), T(518, 152, "matching groups on OPPOSITE sides", size=12.5)]
    return svg(690, 166, "".join(b))


def enantiomers():
    def m(cx, s, y=84):
        return mol({"c": (cx, y, "C"), "t": (cx, y - 44, "CH3" if s > 0 else "CH3"), "o": (cx - s * 44, y + 14, "<HO" if s > 0 else "OH"),
                    "h": (cx + s * 12, y + 46, "H"), "a": (cx + s * 46, y + 18, "COOH" if s > 0 else "<HOOC")},
                   [("c", "t"), ("c", "o"), ("c", "h", "d"), ("c", "a", "w")], 17)
    b = [m(190, 1), m(500, -1), line(345, 14, 345, 146, GREY, 1.4, "5 4"), T(345, 162, "mirror plane", size=12.5, color=GREY),
         B(190, 162, "enantiomer 1", size=13), B(500, 162, "enantiomer 2", size=13),
         f'<circle cx="190" cy="84" r="13" fill="none" stroke="{RED}" stroke-width="1.6"/>', T(60, 44, "chiral centre: four", size=12.5, color=RED), T(60, 60, "different groups", size=12.5, color=RED), arrow(112, 58, 174, 78, RED, 1.6)]
    return svg(690, 170, "".join(b), "2-hydroxypropanoic acid (lactic acid): wedge = towards you, dashes = away from you")


def cyclic_iso():
    b = [panel(4, 4, 336, 130), panel(350, 4, 336, 130)]
    for cx, k in ((92, "w"), (252, "d")):
        p = ring(cx, 62, 4, 24, 45)
        b += [poly(p), wedge(*p[1], p[1][0] - 16, p[1][1] - 16), (wedge if k == "w" else dashes)(*p[0], p[0][0] + 16, p[0][1] - 16)]
    b += [T(92, 108, "cis", size=13.5, bold=True), T(252, 108, "trans", size=13.5, bold=True), T(172, 126, "1,2-dimethylcyclobutane: the ring stops rotation", size=12)]
    p = ring(480, 62, 6, 27, 90)
    b += [poly(p), line(p[3][0] + 5, p[3][1] - 6, p[4][0] - 5, p[4][1] - 5 + 0, INK, 1.8), line(*p[0], p[0][0], p[0][1] - 17, INK, 1.8), dot(*p[0], 4.6, RED)]
    b += [T(590, 44, "the red carbon has:", size=12.5, color=RED), T(590, 61, "H, CH3, and two ring paths", size=12), T(590, 77, "that are different, so it", size=12), T(590, 93, "is a chiral centre", size=12), T(518, 126, "4-methylcyclohexene", size=12)]
    return svg(690, 138, "".join(b))


def c4h8():
    b = []
    items = [("but-1-ene", dict(n=4, dbl=[(0, 1)])), ("cis-but-2-ene", None), ("trans-but-2-ene", dict(n=4, dbl=[(1, 2)])), ("methylpropene", "iso"), ("cyclobutane", 4), ("methylcyclopropane", 3)]
    for i, (nm, s) in enumerate(items):
        x = 4 + i * 115
        b.append(panel(x, 4, 108, 96)); b.append(T(x + 54, 90, nm, size=11.5))
        if isinstance(s, dict):
            b.append(skel(s, x + 18, 38))
        elif s is None:
            b.append(mol({0: (x + 20, 54, ""), 1: (x + 40, 36, ""), 2: (x + 68, 36, ""), 3: (x + 88, 54, "")}, [(0, 1), (1, 2, "in"), (2, 3)]))
        elif s == "iso":
            b.append(mol({0: (x + 30, 58, ""), 1: (x + 54, 44, ""), 2: (x + 78, 58, ""), 3: (x + 54, 18, "")}, [(0, 1), (1, 2), (1, 3, 2)]))
        elif s == 4:
            b.append(poly(ring(x + 54, 44, 4, 23, 45)))
        else:
            p = ring(x + 46, 48, 3, 18, 90)
            b.append(poly(p) + line(*p[0], p[0][0] + 20, p[0][1] - 12, INK, 1.8))
    return svg(690, 104, "".join(b), "The six isomers of C4H8".replace("C4H8", "C<sub>4</sub>H<sub>8</sub>"))


# ------------------------------------------------------------------ chapter 4
def cracking():
    b = [skel(dict(n=10), 14, 40, dx=22, dy=14), B(113, 86, "decane, C10H22", size=13.5), T(113, 103, "long chain: little demand", size=12, color=GREY),
         arrow(240, 48, 352, 48, NAVY, 2.2), B(296, 38, "heat, Al2O3", color=RED, size=13.5), T(296, 68, "cracking", size=12.5),
         skel(dict(n=8), 380, 40, dx=22, dy=14), B(457, 86, "octane, C8H18", size=13.5), T(457, 103, "petrol", size=12, color=GREY), T(560, 54, "+", size=20),
         mol({0: (594, 56, ""), 1: (628, 40, "")}, [(0, 1, 2)]), B(618, 86, "ethene, C2H4", size=13.5), T(618, 103, "polymers, ethanol", size=12, color=GREY)]
    return svg(690, 110, "".join(b))


def radical():
    b = []
    rows = [(4, 58, "INITIATION", MINT, "UV light splits Cl2 homolytically", ["Cl–Cl  →  2Cl•"]),
            (70, 88, "PROPAGATION", SAND, "a radical goes in, a radical comes out", ["CH3CH3  +  Cl•  →  •CH2CH3  +  HCl", "•CH2CH3  +  Cl2  →  CH3CH2Cl  +  Cl•"]),
            (166, 112, "TERMINATION", ROSE, "two radicals join: the chain stops", ["Cl•  +  Cl•  →  Cl2", "•CH2CH3  +  Cl•  →  CH3CH2Cl", "•CH2CH3  +  •CH2CH3  →  C4H10  (butane)"])]
    for y, h, t, f, note, eqs in rows:
        b += [panel(4, y, 682, h, f, "#c8c8c8"), B(20, y + h / 2 - 4, t, anchor="start", size=15, color=NAVY), T(20, y + h / 2 + 15, note, anchor="start", size=12, color=GREY)]
        for i, e in enumerate(eqs):
            b.append(B(450, y + h / 2 + 6 + (i - (len(eqs) - 1) / 2) * 32, e, size=17))
    b += [f'<path d="M640 133 Q672 118 640 100" fill="none" stroke="{RED}" stroke-width="2"/>', arrow(646, 102, 632, 97, RED, 2), T(664, 88, "chain", size=11.5, color=RED)]
    return svg(690, 282, "".join(b))


def converter():
    b = [box(6, 20, 170, 70, ["from the engine", "CO,  NO,  NO2,", "unburnt hydrocarbons"], fill=ROSE), arrow(178, 55, 228, 55, NAVY, 2.4)]
    b.append(f'<rect x="232" y="10" width="220" height="90" rx="30" fill="#dfe4ea" stroke="#111" stroke-width="1.5"/>')
    for i in range(9):
        for j in range(3):
            b.append(f'<circle cx="{262+i*20}" cy="{36+j*19}" r="7" fill="#fff" stroke="#8895a7"/>')
    b += [arrow(456, 55, 506, 55, NAVY, 2.4), box(510, 20, 174, 70, ["to the exhaust", "CO2,  N2,  H2O", ""], fill=MINT), T(342, 118, "catalytic converter: Pt, Pd and Rh on a honeycomb (large surface area)", size=12.5)]
    return svg(690, 124, "".join(b))


# ------------------------------------------------------------------ chapter 5
def alkene_map():
    b = [box(255, 146, 180, 66, ["PROPENE", "CH3CH=CH2"], fill="#fde9c8", stroke="#b9770e", size=16)]
    N = [(6, 8, "propane", "CH3CH2CH3", MINT, (120, 64), (268, 144), ["H2(g), Pt/Ni, heat"], (96, 104)),
         (250, 8, "1,2-dibromopropane", "CH3CHBrCH2Br", MINT, (345, 64), (345, 144), ["Br2, room temp."], (408, 100)),
         (494, 8, "2-bromopropane", "CH3CHBrCH3", MINT, (570, 64), (422, 144), ["HBr(g), room temp."], (612, 104)),
         (6, 150, "propan-2-ol", "CH3CH(OH)CH3", SAND, (198, 179), (253, 179), ["H2O(g),", "H3PO4"], (226, 150)),
         (494, 150, "poly(propene)", "–[CH(CH3)CH2]_{n}–", LILAC, (492, 179), (437, 179), ["high P,", "catalyst"], (466, 150)),
         (70, 294, "propane-1,2-diol", "CH3CH(OH)CH2OH", LEMON, (170, 292), (292, 214), ["cold, dilute,", "acidified KMnO4"], (150, 238)),
         (430, 294, "ethanoic acid + CO2", "CH3COOH + CO2 + H2O", ROSE, (522, 292), (398, 214), ["hot, concentrated,", "acidified KMnO4"], (540, 238))]
    for x, y, n, f, c, e, s, lab, lpos in N:
        b += [box(x, y, 190, 54, [n, f], fill=c), arrow(*s, *e, NAVY, 2)]
        for i, l in enumerate(lab):
            b.append(B(lpos[0], lpos[1] + i * 15, l, color=RED, size=12.5))
    return svg(690, 352, "".join(b))


def _ethene(x, y, r1="H", r2="H"):
    return mol({"c": (x, y, "C"), "d": (x + 58, y, "C"), "a": (x - 28, y - 30, r1), "e": (x - 28, y + 30, r2), "f": (x + 86, y - 30, "H"), "g": (x + 86, y + 30, "H")},
               [("c", "d", 2), ("c", "a"), ("c", "e"), ("d", "f"), ("d", "g")], 17)


def _ethane(x, y, lt, lb, ll, rt, rb, rr, plus=False):
    at = {"c": (x, y, "C"), "d": (x + 50, y, "C")}
    bd = [("c", "d")]
    for k, l, p, q in (("a", lt, (x, y - 40), "c"), ("b", lb, (x, y + 40), "c"), ("e", ll, (x - 40, y), "c"), ("f", rt, (x + 50, y - 40), "d"), ("g", rb, (x + 50, y + 40), "d"), ("h", rr, (x + 90, y), "d")):
        if l:
            at[k] = (*p, l); bd.append((q, k))
    return mol(at, bd, 17)


def br2_mech():
    b = [B(4, 16, "Step 1", anchor="start", color=NAVY), B(400, 16, "Step 2", anchor="start", color=NAVY),
         _ethene(70, 72), mol({"p": (99, 130, "Br"), "q": (99, 184, "Br")}, [("p", "q")], 17), B(122, 126, "δ+", color=BLU, size=13), B(122, 198, "δ−", color=BLU, size=13),
         curl(97, 80, 76, 98, 93, 118), curl(103, 158, 134, 162, 114, 178),
         arrow(186, 108, 234, 108, NAVY, 2),
         _ethane(290, 108, "H", "Br", "H", "H", "", "H"), B(356, 98, "+", color=RED, size=17), T(316, 178, "carbocation", size=12.5, color=GREY),
         B(392, 178, ":Br^{–}", color=HAL, size=18), curl(376, 170, 344, 156, 341, 122),
         arrow(446, 108, 494, 108, NAVY, 2),
         _ethane(556, 108, "H", "Br", "H", "H", "Br", "H"), T(580, 178, "1,2-dibromoethane", size=13, bold=True)]
    return svg(690, 206, "".join(b))


def hbr_mech():
    b = [mol({"m": (44, 118, "<H3C"), "c": (92, 118, "C"), "d": (150, 118, "C"), "h": (92, 84, "H"), "f": (178, 90, "H"), "g": (178, 146, "H")},
             [("m", "c"), ("c", "d", 2), ("c", "h"), ("d", "f"), ("d", "g")], 17),
         mol({"p": (121, 178, "H"), "q": (121, 228, "Br")}, [("p", "q")], 17), B(140, 176, "δ+", color=BLU, size=13), B(146, 242, "δ−", color=BLU, size=13),
         curl(120, 126, 98, 146, 114, 168), curl(125, 204, 154, 208, 136, 222),
         arrow(212, 104, 268, 70, NAVY, 2), arrow(212, 136, 262, 172, "#999", 2),
         panel(276, 6, 410, 116, MINT, "#9bc9a8"), panel(276, 132, 410, 116, ROSE, "#e0a9a9"),
         mol({"m": (322, 52, "<H3C"), "c": (362, 52, "C"), "n": (408, 52, "CH3"), "h": (362, 22, "H")}, [("m", "c"), ("c", "n"), ("c", "h")], 17), B(375, 44, "+", color=RED, size=16),
         B(366, 98, ":Br^{–}", color=HAL, size=16), curl(350, 88, 340, 74, 354, 64), T(462, 84, "secondary", size=12.5, color=GREY), T(462, 98, "carbocation", size=12.5, color=GREY),
         arrow(478, 52, 520, 52, NAVY, 2), B(604, 50, "CH3CHBrCH3", size=17), T(604, 70, "2-bromopropane", size=13), B(604, 102, "MAJOR product", color=GRN, size=14),
         mol({"m": (346, 184, "<CH3CH2"), "c": (386, 184, "C"), "h": (386, 152, "H"), "k": (386, 216, "H")}, [("m", "c"), ("c", "h"), ("c", "k")], 17), B(400, 176, "+", color=RED, size=16),
         T(456, 226, "primary carbocation", size=12.5, color=GREY),
         arrow(430, 184, 500, 184, "#999", 2), B(465, 174, ":Br^{–}", color=HAL, size=14), B(604, 182, "CH3CH2CH2Br", size=17), T(604, 202, "1-bromopropane", size=13), B(604, 234, "minor product", color=RED, size=14)]
    return svg(690, 254, "".join(b))


def carbocations():
    b = []
    for i, (n, f, a, c, d, t) in enumerate((("primary", ROSE, "R", "H", "H", "1 alkyl group"), ("secondary", SAND, "R", "R", "H", "2 alkyl groups"), ("tertiary", MINT, "R", "R", "R", "3 alkyl groups"))):
        x = 4 + i * 230
        cx = x + 111
        b += [panel(x, 4, 222, 140, f, "#c8c8c8"), B(cx, 122, n, size=14.5), T(cx, 138, t, size=12), B(cx, 66, "C", size=20), B(cx + 13, 54, "+", color=RED, size=16)]
        for lab, (px, py, qx, qy, tx, ty) in zip((a, c, d), ((cx - 50, 60, cx - 12, 60, cx - 62, 66), (cx + 50, 60, cx + 12, 60, cx + 62, 66), (cx, 88, cx, 72, cx, 104))):
            b.append(B(tx, ty, lab, size=18, color=BLU if lab == "R" else INK))
            b.append(arrow(px, py, qx + (3 if qx > px else -3) * 0, qy, BLU, 2) if lab == "R" else line(px, py, qx, qy, INK, 1.8))
    b.append(arrow(30, 162, 660, 162, RED, 2.4)); b.append(B(345, 182, "more alkyl groups push electrons to C⁺  →  charge spread out  →  MORE STABLE", color=RED, size=13.5))
    return svg(690, 190, "".join(b))


def hot_kmno4():
    b = [T(170, 18, "what is on the C=C carbon", size=12.5, color=GREY), T(530, 18, "what that half becomes", size=12.5, color=GREY)]
    rows = [("H", "H", "carbon dioxide", "CO2 + H2O", "bubbles; limewater turns milky", ROSE), ("R", "H", "carboxylic acid", "RCOOH", "through the aldehyde RCHO", SAND), ("R", "R′", "ketone", "RCOR′", "not oxidised further", MINT)]
    for i, (a, c, n, f, note, col) in enumerate(rows):
        y = 28 + i * 76
        b += [panel(4, y, 682, 70, col, "#c8c8c8"),
              mol({"a": (110, y + 14, a), "c": (142, y + 35, "C"), "b": (110, y + 56, c)}, [("a", "c"), ("c", "b")], 16),
              line(156, y + 32, 188, y + 32, INK, 1.8), line(156, y + 38, 188, y + 38, INK, 1.8), line(178, y + 12, 178, y + 58, RED, 1.8, "4 3"),
              arrow(230, y + 35, 340, y + 35, NAVY, 2), B(470, y + 32, n, size=16), T(470, y + 51, note, size=12, color=GREY), B(606, y + 41, f, size=17)]
    return svg(690, 258, "".join(b))


def br_water():
    b = [tube(150, 6, "#e67e22", "bromine water"), arrow(200, 60, 290, 60, NAVY, 2), B(245, 50, "+ alkene, shake", color=RED, size=12.5), tube(310, 6, "#f3f8fc", "colourless", None, ""),
         tube(500, 6, "#e67e22", "+ alkane: stays orange")]
    return svg(690, 126, "".join(b))
