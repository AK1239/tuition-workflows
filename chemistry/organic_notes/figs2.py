"""Figures for chapters 6 and 9 to 13 (halogenoalkanes, acids and esters, nitrogen, polymers, synthesis, analysis)."""
from draw import *
from figs1 import disp   # noqa: F401


# ------------------------------------------------------------------ chapter 6
def halo_classes():
    b = []
    for i, (n, col, a, c, d, nm) in enumerate((("Primary (1°)", MINT, "<H3C", "H", "H", "bromoethane"), ("Secondary (2°)", SAND, "<H3C", "CH3", "H", "2-bromopropane"), ("Tertiary (3°)", ROSE, "<H3C", "CH3", "CH3", "2-bromo-2-methylpropane"))):
        x = 4 + i * 230
        cx = x + 111
        b += [panel(x, 4, 222, 178, col, "#c8c8c8"), mol({"c": (cx, 74, "C"), "x": (cx, 32, "Br"), "a": (cx - 42, 74, a), "b": (cx + 42, 74, c), "d": (cx, 114, d)}, [("c", "x"), ("c", "a"), ("c", "b"), ("c", "d")], 18),
              B(cx, 150, n, size=15), T(cx, 170, nm, size=12.5)]
    return svg(690, 186, "".join(b))


def halo_map():
    b = [box(255, 150, 180, 62, ["HALOGENOALKANE", "CH3CH2Br"], fill="#fde9c8", stroke="#b9770e", size=15)]
    N = [(4, 8, "alcohol", "CH3CH2OH", MINT, (110, 64), (268, 148), ["NaOH(aq), heat"], (100, 104), "nucleophile OH^{–}"),
         (494, 8, "nitrile", "CH3CH2CN", LILAC, (580, 64), (422, 148), ["KCN in ethanol, heat"], (606, 104), "nucleophile CN^{–}"),
         (4, 300, "amine", "CH3CH2NH2", SKY, (110, 298), (268, 214), ["NH3 in ethanol,", "heat under pressure"], (92, 246), None),
         (494, 300, "alkene", "CH2=CH2", ROSE, (580, 298), (422, 214), ["NaOH in ethanol, heat", "ELIMINATION"], (606, 246), None)]
    for x, y, n, f, c, e, s, lab, p, ex in N:
        b += [box(x, y, 190, 54, [n, f], fill=c), arrow(*s, *e, NAVY, 2)]
        b += [B(p[0], p[1] + i * 15, l, color=RED, size=12.5) for i, l in enumerate(lab)]
        if ex:
            b.append(T(p[0], p[1] + 16, ex, size=12, color=GREY))
    b += [arrow(345, 148, 345, 66, NAVY, 2), box(258, 8, 174, 54, ["silver halide precipitate", "AgBr (cream)"], fill=LEMON, size=13), B(352, 104, "AgNO3(aq)", color=RED, size=12.5, anchor="start"), B(352, 120, "in ethanol", color=RED, size=12.5, anchor="start")]
    return svg(690, 360, "".join(b))


def sn2():
    b = [B(4, 18, "S_{N}2: one step, two species in it", anchor="start", color=NAVY, size=15),
         B(26, 106, "HO", color=RED, size=18), lp(48, 100, False), B(56, 92, "–", color=RED, size=15),
         mol({"c": (130, 100, "C"), "m": (130, 58, "CH3"), "h": (100, 132, "H"), "k": (150, 138, "H"), "x": (186, 100, "Br")}, [("c", "m"), ("c", "h", "w"), ("c", "k", "d"), ("c", "x")], 18),
         B(142, 90, "δ+", color=BLU, size=12.5), B(204, 88, "δ−", color=BLU, size=12.5), curl(54, 104, 84, 128, 117, 106), curl(160, 95, 174, 68, 187, 88),
         arrow(226, 100, 268, 100, NAVY, 2),
         f'<path d="M292 40 L282 40 L282 152 L292 152" fill="none" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M462 40 L472 40 L472 152 L462 152" fill="none" stroke="{INK}" stroke-width="1.6"/>', B(484, 46, "–", color=RED, size=18),
         mol({"o": (322, 100, "<HO"), "c": (376, 100, "C"), "x": (430, 100, "Br"), "m": (376, 58, "CH3"), "h": (356, 136, "H"), "k": (398, 136, "H")}, [("o", "c", "part"), ("c", "x", "part"), ("c", "m"), ("c", "h", "w"), ("c", "k", "d")], 18),
         T(377, 172, "transition state: C–O forming, C–Br breaking", size=12, color=GREY),
         arrow(494, 100, 527, 100, NAVY, 2),
         mol({"o": (562, 100, "<HO"), "c": (606, 100, "C"), "m": (606, 58, "CH3"), "h": (630, 136, "H"), "k": (590, 138, "H")}, [("o", "c"), ("c", "m"), ("c", "h", "w"), ("c", "k", "d")], 18), B(662, 106, "+ Br^{–}", color=HAL, size=17)]
    return svg(690, 182, "".join(b))


def sn1():
    def tb(x, r, extra="", side=""):
        return mol({"c": (x, 96, "C"), "m": (x, 54, "CH3"), "n": (x, 138, "CH3"), "l": (x - 42, 96, "<H3C"), **({"x": (x + 50, 96, r)} if r else {})}, [("c", "m"), ("c", "n"), ("c", "l")] + ([("c", "x")] if r else []), 18)
    b = [B(4, 18, "S_{N}1: two steps, only the halogenoalkane in the slow step", anchor="start", color=NAVY, size=15),
         tb(80, "Br"), B(94, 86, "δ+", color=BLU, size=12.5), B(146, 82, "δ−", color=BLU, size=12.5), curl(106, 90, 120, 62, 132, 82),
         arrow(176, 96, 246, 96, NAVY, 2), B(215, 86, "slow", color=RED, size=13.5), T(215, 114, "– Br^{–}", size=13, color=HAL),
         tb(328, ""), B(343, 86, "+", color=RED, size=17), T(328, 172, "tertiary carbocation (flat, stable)", size=12, color=GREY),
         lp(394, 96, False), B(402, 102, "OH^{–}", color=RED, size=18, anchor="start"), curl(388, 100, 368, 118, 343, 101),
         arrow(462, 96, 522, 96, NAVY, 2), B(496, 86, "fast", color=RED, size=13.5), tb(606, "OH"), T(606, 172, "2-methylpropan-2-ol", size=12.5, color=GREY)]
    return svg(690, 182, "".join(b))


def profiles():
    b = []
    for x, t, path, labs in ((4, "S_{N}2 (primary): one peak", "M52 124 C100 124 120 38 160 38 C200 38 215 160 290 160", [(160, 30, "transition state")]),
                             (354, "S_{N}1 (tertiary): two peaks", "M52 124 C85 124 95 36 128 36 C156 36 152 86 176 86 C196 86 194 60 214 60 C244 60 240 160 296 160", [(128, 28, "slow step"), (180, 104, "carbocation"), (240, 54, "fast")])):
        b += [f'<g transform="translate({x},0)">', arrow(36, 188, 36, 14, INK, 1.6), arrow(36, 188, 322, 188, INK, 1.6), f'<path d="{path}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>',
              T(180, 206, "progress of reaction", size=12), f'<text transform="translate(24,104) rotate(-90)" text-anchor="middle" font-size="12">energy</text>',
              T(56, 142, "reactants", size=12, anchor="start"), T(300, 178, "products", size=12), B(180, 226, t, size=13.5)]
        b += [T(a, c, s, size=12, color=RED) for a, c, s in labs] + ["</g>"]
    return svg(690, 232, "".join(b))


def agno3():
    b = [tube(70, 4, "#eef3f6", "chloroalkane", "#ffffff", "white AgCl, slowest"), tube(320, 4, "#f6f0d8", "bromoalkane", "#f5e6b0", "cream AgBr"), tube(570, 4, "#fbf3b8", "iodoalkane", "#f2d94e", "yellow AgI, fastest"),
         arrow(150, 62, 290, 62, RED, 2.2), arrow(400, 62, 540, 62, RED, 2.2), T(220, 52, "weaker C–X bond", size=12.5), T(470, 52, "weaker C–X bond", size=12.5), T(220, 80, "340 → 280 kJ mol^{–1}", size=12, color=GREY), T(470, 80, "280 → 240 kJ mol^{–1}", size=12, color=GREY)]
    return svg(690, 142, "".join(b), "warm each with aqueous silver nitrate in ethanol and time the precipitate")


# ------------------------------------------------------------------ chapter 9
def acid_groups():
    def g(x, end, name, ex, col, extra=None):
        at = {"r": (x + 54, 78, "R"), "c": (x + 96, 58, "C"), "o": (x + 96, 20, "O"), "e": (x + 138, 78, end)}
        bd = [("r", "c"), ("c", "o", 2), ("c", "e")]
        if extra:
            at["z"] = (x + 176, 58, extra); bd.append(("e", "z"))
        return panel(x, 4, 222, 142, col, "#c8c8c8") + mol(at, bd, 18) + B(x + 111, 116, name, size=14.5) + T(x + 111, 135, ex, size=12.5)
    return svg(690, 150, g(4, "OH", "carboxylic acid", "ethanoic acid, CH3COOH", ROSE) + g(234, "O", "ester", "ethyl ethanoate, CH3COOC2H5", LEMON, "R′")
               + g(464, "O^{–}", "carboxylate ion (in salts)", "sodium ethanoate, CH3COONa", MINT))


def acid_map():
    b = [box(245, 150, 200, 62, ["CARBOXYLIC ACID", "CH3COOH"], fill="#fde9c8", stroke="#b9770e", size=15)]
    for x, t, s, lab, x2 in ((4, "1° alcohol or aldehyde", "CH3CH2OH / CH3CHO", ["acidified K2Cr2O7 or", "KMnO4, reflux"], 290), (250, "nitrile", "CH3CN", ["dilute acid, heat; or", "dil. alkali, then acid"], 345), (496, "ester", "CH3COOC2H5", ["dilute acid, heat; or dilute", "alkali, heat, then acidify"], 400)):
        b += [box(x, 6, 190, 50, [t, s], fill=SKY, size=13.5), arrow(x + 95, 58, x2, 148, NAVY, 2)]
        lx = {4: 96, 250: 432, 496: 612}[x]
        if x == 250:
            b += [B(352, 84, lab[0], color=RED, size=11.5, anchor="start"), B(352, 98, lab[1], color=RED, size=11.5, anchor="start")]
        else:
            b += [B(lx, 106 + i * 15, l, color=RED, size=12) for i, l in enumerate(lab)]
    for x, t, s, lab, x2, lx in ((4, "salt", "CH3COO^{–}Na^{+}", ["metal, alkali", "or carbonate"], 280, 118), (250, "ester", "CH3COOC2H5", ["alcohol, heat,", "conc. H2SO4"], 345, 352), (496, "primary alcohol", "CH3CH2OH", ["LiAlH4 in", "dry ether"], 410, 560)):
        b += [box(x, 306, 190, 50, [t, s], fill=MINT, size=13.5), arrow(x2, 214, x + 95, 304, NAVY, 2)]
        b += [B(lx, 246 + i * 15, l, color=RED, size=12, anchor="start" if x == 250 else "middle") for i, l in enumerate(lab)]
    return svg(690, 362, "".join(b))


def ester_name():
    # methyl-propanoate style: acid part left, alcohol part right (propyl ethanoate)
    b = [f'<rect x="196" y="6" width="122" height="96" rx="8" fill="{ROSE}"/>', f'<rect x="318" y="6" width="166" height="96" rx="8" fill="{MINT}"/>',
         mol({0: (216, 74, ""), 1: (254, 52, ""), "o": (254, 20, "O"), 2: (292, 74, "O"), 3: (332, 52, ""), 4: (370, 74, ""), 5: (408, 52, "")}, [(0, 1), (1, "o", 2), (1, 2), (2, 3), (3, 4), (4, 5)], 18, 2),
         B(186, 52, "from the ACID:", anchor="end", color=RED, size=13), T(186, 70, "2 C, counting the C=O", anchor="end", size=12.5), B(494, 52, "from the ALCOHOL:", anchor="start", color=GRN, size=13), T(494, 70, "3 C joined to the O", anchor="start", size=12.5),
         B(343, 134, "propyl", anchor="end", color=GRN, size=21), B(352, 134, "ethanoate", anchor="start", color=RED, size=21), T(345, 154, "alcohol part first, acid part second", size=12.5, color=GREY)]
    return svg(690, 160, "".join(b))


def hydrolysis():
    b = [box(12, 62, 180, 56, ["ester", "CH3COOC2H5"], fill=LEMON, size=15), arrow(194, 78, 400, 34, NAVY, 2), arrow(194, 102, 400, 146, NAVY, 2),
         B(286, 34, "dilute H2SO4, heat", color=RED, size=12.5), T(330, 72, "reversible (⇌)", size=12, color=GREY), B(286, 148, "NaOH(aq), heat", color=RED, size=12.5), T(330, 112, "goes to completion (→)", size=12, color=GREY),
         box(404, 6, 280, 56, ["carboxylic acid + alcohol", "CH3COOH + C2H5OH"], fill=ROSE), box(404, 118, 280, 56, ["carboxylate salt + alcohol", "CH3COO^{–}Na^{+} + C2H5OH"], fill=MINT),
         arrow(620, 116, 620, 66, NAVY, 1.8), T(612, 95, "acidify to get the acid", size=12, anchor="end", color=GREY)]
    return svg(690, 180, "".join(b))


# ------------------------------------------------------------------ chapter 10
def n_groups():
    b = [panel(4, 4, 222, 124, SKY, "#c8c8c8"), panel(234, 4, 222, 124, LILAC, "#c8c8c8"), panel(464, 4, 222, 124, ROSE, "#c8c8c8"),
         mol({"r": (72, 50, "R"), "n": (118, 50, "N"), "h": (154, 32, "H"), "k": (154, 68, "H")}, [("r", "n"), ("n", "h"), ("n", "k")], 19), lp(118, 34), B(115, 98, "primary amine", size=14), T(115, 117, "propylamine, CH3CH2CH2NH2", size=12),
         mol({"r": (288, 50, "R"), "c": (336, 50, "C"), "n": (396, 50, "N")}, [("r", "c"), ("c", "n", 3)], 19), lp(413, 50, False), B(345, 98, "nitrile", size=14), T(345, 117, "propanenitrile, CH3CH2CN", size=12),
         mol({"r": (520, 60, "R"), "c": (566, 60, "C"), "n": (626, 60, "N"), "o": (566, 24, "OH"), "h": (566, 90, "H")}, [("r", "c"), ("c", "n", 3), ("c", "o"), ("c", "h")], 17), T(575, 117, "hydroxynitrile: OH and CN on the same C", size=12)]
    return svg(690, 132, "".join(b))


def chain_growth():
    b = [box(4, 44, 150, 52, ["bromoethane", "2 carbons"], fill=SAND), arrow(156, 70, 262, 70, NAVY, 2), B(209, 60, "KCN in ethanol", color=RED, size=12), T(209, 86, "heat", size=12, color=RED),
         box(264, 44, 160, 52, ["propanenitrile", "3 carbons"], fill=LILAC), arrow(426, 70, 532, 70, NAVY, 2), B(479, 60, "dilute H2SO4", color=RED, size=12), T(479, 86, "heat", size=12, color=RED), box(534, 44, 152, 52, ["propanoic acid", "3 carbons"], fill=MINT),
         B(79, 28, "CH3CH2Br", size=15), B(344, 28, "CH3CH2CN", size=15), B(610, 28, "CH3CH2COOH", size=15), T(344, 118, "the C of the CN group is the extra carbon", size=12.5, color=BLU)]
    return svg(690, 126, "".join(b))


# ------------------------------------------------------------------ chapter 11
def polymers():
    b = []
    rows = [("ethene", "poly(ethene)", "bags, bottles, film", "H", "H", "H", "H", MINT), ("chloroethene", "poly(chloroethene), PVC", "pipes, window frames, cable", "H", "Cl", "H", "H", SAND), ("propene", "poly(propene)", "crates, ropes, carpets", "H", "CH3", "H", "H", LILAC)]
    for i, (m, p, use, a, c, d, e, col) in enumerate(rows):
        y = 4 + i * 122
        cy = y + 54
        b += [panel(4, y, 682, 116, col, "#c8c8c8"), B(66, cy + 6, "n", size=19), mol({"c": (112, cy, "C"), "d": (166, cy, "C"), "a": (84, cy - 32, a), "b": (84, cy + 32, d), "e": (194, cy - 32, c), "f": (194, cy + 32, e)}, [("c", "d", 2), ("c", "a"), ("c", "b"), ("d", "e"), ("d", "f")], 17),
              arrow(256, cy, 330, cy, NAVY, 2.2),
              mol({"l": (364, cy, ""), "c": (418, cy, "C"), "d": (468, cy, "C"), "r": (522, cy, ""), "a": (418, cy - 36, a), "b": (418, cy + 36, d), "e": (468, cy - 36, c), "f": (468, cy + 36, e)}, [("l", "c"), ("c", "d"), ("d", "r"), ("c", "a"), ("c", "b"), ("d", "e"), ("d", "f")], 17),
              f'<path d="M392 {cy-42} L382 {cy-42} L382 {cy+42} L392 {cy+42} M494 {cy-42} L504 {cy-42} L504 {cy+42} L494 {cy+42}" fill="none" stroke="{INK}" stroke-width="1.7"/>', B(514, cy + 50, "n", size=15),
              T(138, y + 109, m, size=12.5), B(606, cy - 6, p, size=12 if "PVC" in p else 14), T(606, cy + 14, use, size=11.5, color=GREY)]
    return svg(690, 370, "".join(b))


def find_monomer():
    at, bd = {"l": (24, 60, ""), "r": (424, 60, "")}, []
    prev = "l"
    for i in range(6):
        x = 64 + i * 64
        at[f"c{i}"] = (x, 60, "C"); at[f"t{i}"] = (x, 24, "CH3" if i % 2 else "H"); at[f"b{i}"] = (x, 96, "Cl" if i % 2 == 0 else "H")
        bd += [(prev, f"c{i}"), (f"c{i}", f"t{i}"), (f"c{i}", f"b{i}")]
        prev = f"c{i}"
    bd.append((prev, "r"))
    b = [f'<rect x="168" y="4" width="130" height="112" rx="6" fill="{LEMON}" stroke="#b7950b"/>', mol(at, bd, 16), T(233, 134, "the repeat unit: 2 carbons of the main chain", size=12.5),
         arrow(446, 60, 506, 60, NAVY, 2.2), T(476, 50, "put C=C back", size=11.5, color=RED), mol({"c": (560, 60, "C"), "d": (612, 60, "C"), "a": (534, 28, "H"), "b": (534, 92, "Cl"), "e": (640, 28, "CH3"), "f": (640, 92, "H")}, [("c", "d", 2), ("c", "a"), ("c", "b"), ("d", "e"), ("d", "f")], 17), T(586, 134, "monomer: 1-chloropropene", size=12.5)]
    return svg(690, 142, "".join(b))


# ------------------------------------------------------------------ chapter 12
def big_map():
    P = {"alkane": (10, 14, "ALKANE", "C_{n}H_{2n+2}", MINT), "alkene": (275, 14, "ALKENE", "C=C", "#fde9c8"), "diol": (545, 14, "DIOL", "–CH(OH)–CH(OH)–", LEMON),
         "halo": (102, 184, "HALOGENOALKANE", "R–X", "#fde9c8"), "alc": (420, 184, "ALCOHOL", "R–OH", "#fde9c8"),
         "amine": (4, 356, "AMINE", "R–NH2", SKY), "nit": (164, 356, "NITRILE", "R–CN", LILAC), "ald": (330, 356, "ALDEHYDE", "R–CHO", SAND), "ket": (546, 356, "KETONE", "R–CO–R′", SAND),
         "acid": (170, 520, "CARBOXYLIC ACID", "R–COOH", ROSE), "hn": (546, 520, "HYDROXYNITRILE", "–C(OH)–CN", LILAC), "salt": (4, 650, "SALT", "RCOO^{–}Na^{+}", MINT), "ester": (330, 650, "ESTER", "R–COO–R′", LEMON),
         "poly": (545, 100, "POLYMER", "repeat unit –C–C–", MINT)}
    b = []
    A = [(1, (275, 28, 150, 28)), (2, (148, 48, 273, 48)), (3, (415, 28, 543, 28)), (4, (417, 56, 543, 112)),
         (5, (60, 66, 140, 182)), (6, (290, 66, 200, 182)), (7, (222, 182, 312, 66)), (8, (370, 66, 460, 182)), (9, (482, 182, 392, 66)),
         (10, (252, 200, 418, 200)), (11, (418, 222, 252, 222)), (12, (150, 236, 80, 354)), (13, (200, 236, 226, 354)),
         (14, (440, 236, 384, 354)), (15, (408, 354, 464, 236)), (16, (540, 236, 598, 354)), (17, (622, 354, 556, 230)),
         (18, (234, 408, 238, 518)), (19, (370, 408, 290, 518)), (21, (460, 408, 550, 518)), (22, (616, 408, 616, 518)),
         (23, (190, 572, 104, 648)), (24, (296, 572, 366, 648)), (25, (340, 648, 262, 574))]
    for n, (x1, y1, x2, y2) in A:
        b.append(arrow(x1, y1, x2, y2, NAVY, 1.9))
    b.append(f'<path d="M312 546 L502 546 L502 240" fill="none" stroke="{NAVY}" stroke-width="1.9"/>' + arrow(502, 260, 502, 236, NAVY, 1.9))
    pos = {5: .5, 14: .5}
    for n, (x1, y1, x2, y2) in A + [(20, (400, 546, 440, 546))]:
        t = {6: .35, 7: .35, 8: .35, 9: .35, 14: .55, 15: .3, 16: .55, 17: .35, 21: .72, 24: .6, 25: .35}.get(n, .5)
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10.5" fill="#fff" stroke="{RED}" stroke-width="1.6"/>' + B(x, y + 4.5, str(n), color=RED, size=12.5))
    for x, y, t, f, c in P.values():
        w = 150 if t.startswith('HALO') else 140
        b.append(box(x, y, w, 50, [t, f], fill=c, size=13))
    return svg(690, 706, "".join(b))


def id_flow():
    b = [box(6, 4, 230, 36, ["unknown organic compound"], fill="#fde9c8", stroke="#b9770e")]
    R = [("Na2CO3(aq)", "fizzing (CO2)", "carboxylic acid", "–COOH", ROSE), ("2,4-DNPH", "orange precipitate", "aldehyde or ketone", "Tollens’: mirror = aldehyde", SAND), ("Br2(aq), shake", "orange → colourless", "alkene", "C=C", MINT),
         ("acidified K2Cr2O7, warm", "orange → green", "1° or 2° alcohol", "no change = perhaps 3°", LEMON), ("AgNO3 in ethanol, warm", "white / cream / yellow ppt", "halogenoalkane", "Cl / Br / I", LILAC)]
    for i, (t, r, c, n, col) in enumerate(R):
        y = 62 + i * 66
        b += [arrow(121, y - (22 if i == 0 else 18), 121, y - 1, NAVY, 2), box(6, y, 230, 44, [t], fill=SKY), arrow(238, y + 22, 448, y + 22, NAVY, 2), B(342, y + 15, r, color=RED, size=12.5), box(450, y, 234, 44, [c, n], fill=col)]
        if i:
            b.append(T(130, y - 6, "no change", size=11.5, color=GREY, anchor="start"))
    return svg(690, 374, "".join(b))


def route(steps, fills=None):
    """steps: [(structure, name), [reagent, type], (structure, name), ...] drawn left to right."""
    ns = [s for s in steps if isinstance(s, tuple)]
    ar = [s for s in steps if isinstance(s, list)]
    k = len(ns)
    gap = {2: 220, 3: 118, 4: 80}[k]
    fs, ls = (11.5, 11) if k == 4 else (13.5, 11.5)
    w = (686 - gap * (k - 1)) / k
    b = []
    for i, (f, n) in enumerate(ns):
        x = 2 + i * (w + gap)
        b.append(box(round(x), 18, round(w), 52, [f, n], fill=[MINT, SKY, LILAC, SAND][i if i < k - 1 else 3], size=fs))
        if i < k - 1:
            b.append(arrow(round(x + w + 3), 44, round(x + w + gap - 3), 44, NAVY, 2))
            r = ar[i]
            for j, l in enumerate(r):
                yy = (38 - (len(r) - 2 - j) * 13) if j < len(r) - 1 else 62
                b.append(B(x + w + gap / 2, yy, l, color=RED, size=ls) if j < len(r) - 1 else T(x + w + gap / 2, yy, l, color=GREY, size=ls))
    return svg(690, 78, "".join(b))


# ------------------------------------------------------------------ chapter 13
def ir(peaks, labels, name):
    """simplified IR spectrum. peaks: (centre, depth, width); labels: (wavenumber, text, dy)."""
    X = lambda v: 60 + (4000 - v) / 3500 * 610
    Y = lambda t: 18 + (1 - t) * 114
    b = [f'<rect x="{X(1500):.0f}" y="18" width="{X(500)-X(1500):.0f}" height="118" fill="#f0f0f0"/>', T((X(1500) + X(500)) / 2, 13, "fingerprint region", size=11, color=GREY)]
    pts = []
    for i in range(0, 1401):
        v = 4000 - i * 2.5
        a = 1.0
        for c, dep, wd in peaks:
            a *= 1 - dep * math.exp(-((v - c) / wd) ** 2)
        pts.append(f"{X(v):.1f},{Y(a * .95):.1f}")
    b += [f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RED}" stroke-width="1.7"/>', line(60, 18, 60, 136, INK, 1.4), line(60, 136, 670, 136, INK, 1.4)]
    for v in range(4000, 499, -500):
        b += [line(X(v), 136, X(v), 141, INK, 1.2), T(X(v), 154, str(v), size=11.5)]
    b += [T(365, 171, "wavenumber / cm^{–1}", size=12), f'<text transform="translate(26,76) rotate(-90)" text-anchor="middle" font-size="11.5">transmittance / %</text>', T(54, 28, "100", size=11, anchor="end"), T(54, 138, "0", size=11, anchor="end")]
    for v, t, y in labels:
        b.append(B(X(v), y, t, color=NAVY, size=12.5))
    b.append(B(62, 13, name, anchor="start", size=14))
    return svg(690, 176, "".join(b))


def ir_ethanol():
    return ir([(3350, .78, 170), (2960, .62, 45), (2890, .42, 35), (1450, .3, 30), (1385, .35, 22), (1050, .85, 38), (880, .5, 22)], [(3350, "O–H, broad", 128), (2800, "C–H", 88), (1050, "C–O", 132)], "ethanol")


def ir_acid():
    return ir([(2850, .7, 380), (2940, .15, 40), (1715, .9, 34), (1410, .55, 30), (1280, .7, 36), (930, .5, 40)], [(2850, "O–H, very broad", 116), (2060, "C=O, sharp", 124), (1130, "C–O", 104)], "ethanoic acid")


def ir_propanone():
    return ir([(2925, .22, 40), (1715, .94, 32), (1420, .4, 25), (1360, .65, 22), (1220, .75, 24), (530, .5, 25)], [(2010, "C=O, sharp", 120), (2925, "C–H", 62), (3500, "no O–H here", 44)], "propanone")


def ms(peaks, labels, name, lo, hi, w=690, step=10, cap=""):
    X = lambda v: 56 + (v - lo) / (hi - lo) * (w - 86)
    Y = lambda a: 152 - a * 1.18
    b = [line(56, 20, 56, 152, INK, 1.4), line(56, 152, w - 20, 152, INK, 1.4)]
    for v in range(-(-lo // step) * step, hi + 1, step):
        b += [line(X(v), 152, X(v), 157, INK, 1.2), T(X(v), 170, str(v), size=11.5)]
    for m, a in peaks:
        b.append(line(X(m), 152, X(m), Y(a), NAVY, 3))
    for m, a, t in labels:
        b.append(B(X(m), Y(a) - 6, t, color=RED, size=12))
    b += [T((w + 36) / 2, 187, "m/e", size=12.5), f'<text transform="translate(22,86) rotate(-90)" text-anchor="middle" font-size="11.5">relative abundance</text>', T(50, 38, "100", size=11, anchor="end"), B(w - 24, 30, name, anchor="end", size=14)]
    return svg(w, 192, "".join(b), cap)


def ms_butanone():
    return ms([(15, 12), (27, 9), (29, 20), (43, 100), (57, 7), (72, 24), (73, 1.5)], [(15, 12, "15"), (29, 20, "29"), (43, 100, "43"), (57, 7, "57"), (72, 24, "72 = M^{+}")], "butanone, CH3COCH2CH3", 10, 80)


def ms_frag():
    b = [B(44, 62, "CH3", size=20), line(68, 56, 100, 56, INK, 2), B(120, 62, "CO", size=20), line(140, 56, 168, 56, INK, 2), B(210, 62, "CH2CH3", size=20),
         line(84, 20, 84, 92, RED, 1.8, "5 4"), line(154, 20, 154, 92, RED, 1.8, "5 4"),
         T(312, 30, "break the left bond:", size=13, anchor="start"), B(442, 30, "CH3^{+} = 15    or   C2H5CO^{+} = 57", size=13, anchor="start", color=NAVY),
         T(312, 60, "break the right bond:", size=13, anchor="start"), B(442, 60, "CH3CO^{+} = 43  or   C2H5^{+} = 29", size=13, anchor="start", color=NAVY),
         T(312, 90, "nothing broken:", size=13, anchor="start"), B(442, 90, "M^{+} = 72", size=13, anchor="start", color=NAVY)]
    return svg(690, 98, "".join(b))


def ms_halogen():
    def one(x, name, pk, base, ratio, col):
        o = [panel(x, 4, 222, 196, col, "#c8c8c8"), B(x + 111, 24, name, size=13.5), line(x + 24, 150, x + 200, 150, INK, 1.4)]
        n = len(pk)
        for i, a in enumerate(pk):
            px = x + 111 + (i - (n - 1) / 2) * 60
            o += [line(px, 150, px, 150 - a * 1.0, NAVY, 5), T(px, 166, base[i], size=12.5)]
        return "".join(o) + B(x + 111, 190, ratio, color=RED, size=14)
    return svg(690, 204, one(4, "one Cl atom", [100, 33], ["M", "M+2"], "3 : 1", MINT) + one(234, "one Br atom", [100, 98], ["M", "M+2"], "1 : 1", SAND) + one(464, "two Cl atoms", [100, 66, 11], ["M", "M+2", "M+4"], "9 : 6 : 1", LILAC))


def ms_boron():
    return ms([(10, 23), (11, 100)], [(10, 23, "23"), (11, 100, "100")], "boron", 8, 13, w=400, step=1)
