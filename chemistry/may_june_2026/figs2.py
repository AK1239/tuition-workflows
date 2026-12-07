"""Structured-question figures (Paper 2 Q1 and Q5) - handwritten look."""
import math
from ink import S, scene, INK
from graphs import dpath, dline, box, note, dip, RED, GRN, GREY, axes
from figs import T, ion, tick, cross, dot, xmark, soft, block, table, uarrow, obox, ORG, GRNF, ell
import disp
from disp import disp_add, G, c, h


def scn(s, pad=14):
    return f'<div class="scene">{s.svg(pad=pad)}</div>'


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


# ----------------------------------------------------------------- Q1(a)(i) SF6 dot-and-cross
def fig_sf6dc():
    def f(s):
        cx, cy = 200, 190
        ell(s, cx, cy, 62, 62, INK, 2.2)
        T(s, cx, cy + 6, "S", 22)
        for i in range(6):
            th = -90 + 60 * i
            fx, fy = pol(cx, cy, 90, th)
            ell(s, fx, fy, 38, 38, INK, 2.2)
            T(s, fx, fy + 6, "F", 20)
            # bonding pair (dot = S, cross = F) in overlap
            ux, uy = math.cos(math.radians(th)), math.sin(math.radians(th))
            nx, ny = -uy, ux
            px, py = cx + ux * 53, cy + uy * 53
            dot(s, px + nx * 5, py + ny * 5, 3.0, INK)
            xmark(s, px - nx * 5, py - ny * 5, RED, 3.6)
            # three lone pairs on F (crosses)
            for rel in (-95, 0, 95):
                ang = th + rel
                ax, ay = pol(fx, fy, 27, ang)
                tx, ty = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
                if rel == 0:
                    ax, ay = pol(fx, fy, 27, th)
                xmark(s, ax + tx * 4, ay + ty * 4, RED, 3.4)
                xmark(s, ax - tx * 4, ay - ty * 4, RED, 3.4)
        T(s, 400, 60, "● = S electron", 15, "start")
        T(s, 400, 84, "✕ = F electron", 15, "start", RED)
        T(s, 400, 120, "6 shared pairs", 15, "start", GRN)
        T(s, 400, 142, "= 12 e⁻ around S", 15, "start", GRN)
        T(s, 400, 166, "(expanded octet)", 14, "start", GRN, bold=False)
        T(s, 400, 200, "each F: 1 bonding pair", 14, "start", bold=False)
        T(s, 400, 220, "+ 3 lone pairs = 8 e⁻", 14, "start", bold=False)
    return scn(scene_s("sf6dc", f))


def scene_s(key, fn):
    s = S(key)
    fn(s)
    return s


def fig_octa():
    def f(s):
        cx, cy = 150, 110
        T(s, cx, cy + 7, "S", 22)
        tips = {"up": (150, 22), "down": (150, 198), "l": (60, 110), "r": (240, 110)}
        for k, (x, y) in tips.items():
            sh = 16
            dx, dy = x - cx, y - cy
            ln = math.hypot(dx, dy)
            s.line((cx + dx / ln * 14, cy + dy / ln * 14), (x - dx / ln * 14, y - dy / ln * 14), 2.4)
            T(s, x, y + 7, "F", 20)
        # wedge toward viewer (down-left) and dash away (up-right)
        s.wedge((cx - 6, cy + 12), (102, 164), 9)
        T(s, 92, 182, "F", 20)
        s.dash((cx + 8, cy - 12), (200, 62), 7)
        T(s, 208, 56, "F", 20)
        T(s, 190, 94, "90°", 15, color=RED, sub=False, anchor="start")
        T(s, 240, 160, "octahedral", 18, "start", GRN)
        T(s, 240, 182, "6 bonding pairs, 0 lone pairs", 13, "start", bold=False)
        T(s, 240, 200, "all F–S–F = 90°", 13, "start", bold=False)
    return scn(scene_s("octa", f))


# ----------------------------------------------------------------- Q1(b)(i) 1s orbital
def fig_1s():
    def f(s):
        soft(s, 80, 80, 52, 52, "#5b8fd9", .35)
        ell(s, 80, 80, 52, 52, INK, 2.4)
        dot(s, 80, 80, 3.4, RED)
        T(s, 80, 156, "1s", 22, color=GRN)
        T(s, 80, 176, "spherical", 14, bold=False)
        # energy ladder
        base = 190
        for i, (nm, y) in enumerate([("3p", 20), ("3s", 52), ("2p", 100), ("2s", 128), ("1s", 175)]):
            s.line((230, y), (300, y), 2.6 if nm == "1s" else 2.0)
            T(s, 218, y + 6, nm, 15, "end", GRN if nm == "1s" else INK)
        s.arrow((345, 190), (345, 10), 2.2)
        T(s, 365, 100, "energy", 14, "start", bold=False)
        T(s, 365, 175, "lowest", 14, "start", GRN)
        T(s, 360, 20, "highest", 14, "start", RED)
        T(s, 250, 205, "S: 1s² 2s² 2p⁶ 3s² 3p⁴", 14, "start")
    return scn(scene_s("o1s", f))


# ----------------------------------------------------------------- Q1(b)(ii) equation
def fig_ie_eq():
    def f(s):
        T(s, 10, 25, "1st ionisation energy: remove ONE electron from each", 15, "start", RED)
        T(s, 10, 48, "of one mole of GASEOUS atoms", 15, "start", RED)
        T(s, 10, 100, "Cl(g)", 26, "start")
        s.arrow((95, 92), (165, 92), 2.6)
        T(s, 180, 100, "Cl", 26, "start")
        T(s, 212, 82, "+", 16, "start", sub=False)
        T(s, 226, 100, "(g)", 26, "start")
        T(s, 275, 100, "+  e", 26, "start", sub=False)
        T(s, 330, 82, "−", 16, "start", sub=False)
        T(s, 346, 112, "(", 1, "start")
        T(s, 10, 140, "✓ state symbols (g) on BOTH atom and ion      ✓ ONE electron lost", 13, "start", GRN, bold=False)
        T(s, 10, 160, "✗ do not write Cl(g) + e⁻ → Cl⁻(g): that is ELECTRON AFFINITY", 13, "start", RED, bold=False)
    return scn(scene_s("ieeq", f))


# ----------------------------------------------------------------- Q1(b)(iii) S vs Cl
def fig_s_cl():
    def f(s):
        for k, (nm, z, ie, big) in enumerate((("sulfur", 16, 1000, 1.0), ("chlorine", 17, 1260, 1.25))):
            x = 90 + k * 270
            ell(s, x, 90, 62, 62, INK, 1.8, "none")
            ell(s, x, 90, 38, 38, GREY, 1.6, "none")
            ell(s, x, 90, 17, 17, GREY, 1.6, "none")
            T(s, x, 96, f"+{z}", 19, color=RED, sub=False)
            T(s, x, 178, nm, 18)
            T(s, x, 198, f"1st IE = {ie} kJ/mol", 14, color=GRN if k else INK, bold=False)
            # outer electron leaving
            ex, ey = x + 62, 90
            dot(s, ex, ey, 4.2, INK)
            s.arrow((ex + 4, ey), (ex + 4 + 34 * big, ey), 2.0 + 1.0 * k)
            T(s, x - 62, 28, "3 shells", 12, "start", bold=False)
        T(s, 90, 232, "3p⁴", 15); T(s, 360, 232, "3p⁵", 15)
        T(s, 225, 255, "same shells → similar shielding;  Cl has one MORE proton", 14, color=RED)
        T(s, 225, 277, "→ greater nuclear charge → stronger pull on the outer e⁻ → higher IE", 14, color=GRN)
    return scn(scene_s("scl", f))


# ----------------------------------------------------------------- Q1(c)(i) SCl2 shape
def fig_scl2_shape():
    def f(s):
        # tetrahedral base arrangement of 4 electron pairs (2 bp + 2 lp)
        sx, sy = 140, 100
        clL, clR = (60, 168), (220, 168)
        T(s, sx, sy + 7, "S", 22)
        for (x, y) in (clL, clR):
            s.line((sx + (x - sx) * .2, sy + (y - sy) * .2 + 6), (x - (x - sx) * .2, y - (y - sy) * .2 - 12), 2.4)
        T(s, clL[0], clL[1] + 8, "Cl", 20); T(s, clR[0], clR[1] + 8, "Cl", 20)
        # lone pairs as dot pairs / lobes
        for ang in (-135, -45):
            x, y = pol(sx, sy, 32, ang)
            soft(s, x, y, 15, 9, "#e0a030", .45)
            dot(s, x - 4, y, 2.8); dot(s, x + 4, y, 2.8)
        # angle arc
        arc = [pol(sx, sy, 48, a) for a in range(52, 129, 8)]
        dpath(s, arc, RED, 2.2)
        T(s, sx, sy + 64, "104.5°", 16, color=RED, sub=False)
        T(s, 285, 40, "4 electron pairs round S", 15, "start")
        T(s, 285, 64, "→ tetrahedral arrangement", 15, "start", bold=False)
        T(s, 285, 94, "2 bonding pairs + 2 lone pairs", 15, "start", GRN)
        T(s, 285, 124, "lone pair repel MORE than", 14, "start", RED)
        T(s, 285, 144, "bonding pairs, so squeeze", 14, "start", RED)
        T(s, 285, 164, "the angle below 109.5°", 14, "start", RED)
        T(s, 285, 194, "shape: bent (V-shaped)", 15, "start", GRN)
        T(s, 70, 14, "repulsion:  lp–lp > lp–bp > bp–bp", 14, "start", bold=False)
    return scn(scene_s("scl2s", f))


# ----------------------------------------------------------------- Q1(c)(ii) dipoles
def fig_scl2_dip():
    def f(s):
        sx, sy = 140, 150
        clL, clR = (62, 52), (218, 52)
        T(s, sx, sy + 8, "S", 22)
        T(s, clL[0], clL[1], "Cl", 20); T(s, clR[0], clR[1], "Cl", 20)
        s.line((sx - 9, sy - 12), (clL[0] + 12, clL[1] + 14), 2.4)
        s.line((sx + 9, sy - 12), (clR[0] - 12, clR[1] + 14), 2.4)
        dip(s, (sx - 26, sy - 42), (clL[0] + 30, clL[1] + 28), RED, 3.0)
        dip(s, (sx + 26, sy - 42), (clR[0] - 30, clR[1] + 28), RED, 3.0)
        T(s, sx, sy + 34, "δ+", 15, color=RED, sub=False)
        T(s, clL[0], clL[1] - 24, "δ−", 15, color=RED, sub=False)
        T(s, clR[0], clR[1] - 24, "δ−", 15, color=RED, sub=False)
        s.arrow((sx, sy - 40), (sx, sy - 100), 3.6)
        T(s, sx + 14, sy - 78, "overall", 13, "start", GRN)
        T(s, 290, 70, "Cl is more electronegative than S", 14, "start", bold=False)
        T(s, 290, 92, "→ arrows point to Cl, cross at S", 14, "start", bold=False)
        T(s, 290, 124, "bent shape: dipoles do NOT cancel", 14, "start", GRN)
    return scn(scene_s("scl2d", f))


# ----------------------------------------------------------------- Q1(d) electrons + id-id
def fig_electrons():
    def f(s):
        T(s, 10, 22, "SCl2 :  S = 16 e⁻   +   2 × Cl (17) = 34 e⁻", 16, "start")
        s.line((10, 32), (370, 32), 1.8)
        T(s, 10, 58, "                                            = 50 e⁻", 18, "start", GRN)
        T(s, 10, 92, "H2O :  2 × H (1) = 2   +   O = 8   =   10 e⁻", 16, "start")
        ell(s, 120, 190, 70, 40, RED, 2.2, "none"); soft(s, 120, 190, 70, 40, "#e05a47", .18)
        T(s, 120, 196, "SCl2", 18); T(s, 120, 244, "50 e⁻: big cloud", 14, color=RED)
        ell(s, 290, 190, 30, 20, INK, 2.2, "none"); soft(s, 290, 190, 30, 20, "#5b8fd9", .22)
        T(s, 290, 196, "H2O", 16); T(s, 290, 244, "10 e⁻: small cloud", 14)
        T(s, 10, 285, "more e⁻ → more easily distorted → bigger instantaneous dipole", 14, "start", RED, bold=False)
        T(s, 10, 308, "→ STRONGER id–id attractions in SCl2", 16, "start", GRN)
    return scn(scene_s("elec", f))


def fig_dipmoment():
    def f(s):
        # H2O
        ox, oy = 90, 70
        T(s, ox, oy + 7, "O", 22)
        T(s, ox - 62, oy + 70, "H", 20); T(s, ox + 62, oy + 70, "H", 20)
        s.line((ox - 8, oy + 14), (ox - 52, oy + 56), 2.4); s.line((ox + 8, oy + 14), (ox + 52, oy + 56), 2.4)
        dip(s, (ox - 46, oy + 50), (ox - 14, oy + 18), RED, 4.0); dip(s, (ox + 46, oy + 50), (ox + 14, oy + 18), RED, 4.0)
        s.arrow((ox, oy + 80), (ox, oy + 28), 4.2)
        T(s, ox, 168, "H2O", 17); T(s, ox, 188, "O–H: Δ EN = 3.5 − 2.1 = 1.4", 13, bold=False)
        T(s, ox, 206, "big bond dipoles → BIG overall", 13, color=GRN)
        # SCl2
        sx, sy = 340, 70
        T(s, sx, sy + 7, "S", 22)
        T(s, sx - 62, sy + 70, "Cl", 20); T(s, sx + 62, sy + 70, "Cl", 20)
        s.line((sx - 8, sy + 14), (sx - 50, sy + 54), 2.4); s.line((sx + 8, sy + 14), (sx + 50, sy + 54), 2.4)
        dip(s, (sx - 42, sy + 46), (sx - 16, sy + 22), RED, 1.8); dip(s, (sx + 42, sy + 46), (sx + 16, sy + 22), RED, 1.8)
        s.arrow((sx, sy + 70), (sx, sy + 40), 2.0)
        T(s, sx, 168, "SCl2", 17); T(s, sx, 188, "S–Cl: Δ EN = 3.0 − 2.5 = 0.5", 13, bold=False)
        T(s, sx, 206, "small bond dipoles → small overall", 13, color=RED)
        T(s, 215, 20, "", 1)
    return scn(scene_s("dmom", f))


# ----------------------------------------------------------------- Q1(e)
def fig_empform():
    def f(s):
        rows = [["", "S", "Cl"], ["mass in 100 g", "47.49 g", "100 − 47.49 = 52.51 g"], ["÷ Ar", "47.49 ÷ 32.1", "52.51 ÷ 35.5"],
                ["moles", "1.48", "1.48"], ["simplest ratio", "1", "1"]]
        table(s, 0, 0, [150, 130, 230], 34, rows, 16, colors={(3, 1): RED, (3, 2): RED, (4, 1): GRN, (4, 2): GRN})
        T(s, 0, 205, "empirical formula = SCl      (mass 32.1 + 35.5 = 67.6)", 17, "start", GRN)
        T(s, 0, 240, "Mr(X) = 135.2   →   135.2 ÷ 67.6 = 2", 17, "start")
        T(s, 0, 275, "molecular formula  =  2 × SCl  =  S2Cl2", 22, "start", RED)
        # molecule Cl-S-S-Cl
        ys = 330
        for i, (t, x) in enumerate((("Cl", 40), ("S", 110), ("S", 180), ("Cl", 250))):
            T(s, x, ys, t, 22)
        for x in (62, 132, 202):
            s.line((x - 8, ys - 8), (x + 22, ys - 8), 2.4)
        T(s, 150, ys + 28, "(S2Cl2: Cl–S–S–Cl)", 14, bold=False)
    return scn(scene_s("empf", f))


# ----------------------------------------------------------------- Q5 overview
def fig_pvc():
    def f(s):
        names = [("ethene", "CH2=CH2"), ("1,2-dichloroethane", "ClCH2CH2Cl"), ("chloroethene", "CH2=CHCl"), ("poly(chloroethene)", "PVC")]
        xs = [55, 255, 455, 665]
        for (nm, fm), x in zip(names, xs):
            box(s, x - 56, 30, 112, 54, INK, 2.0)
            T(s, x, 54, nm, 13)
            T(s, x, 74, fm, 14, bold=False)
        for i, lab in enumerate(("1", "2", "3")):
            x0 = xs[i] + 58; x1 = xs[i + 1] - 58
            s.arrow((x0, 57), (x1, 57), 2.4)
            T(s, (x0 + x1) / 2, 44, "reaction " + lab, 11, color=RED)
        T(s, 155, 110, "+ Cl2, room temp.", 12, color=GRN, bold=False)
        T(s, 155, 128, "ELECTROPHILIC ADDITION", 12, color=GRN)
        T(s, 355, 110, "remove HCl", 12, color=GRN, bold=False)
        T(s, 355, 128, "ELIMINATION", 12, color=GRN)
        T(s, 565, 110, "many molecules join", 12, color=GRN, bold=False)
        T(s, 565, 128, "ADDITION POLYMERISATION", 12, color=GRN)
    return scn(scene_s("pvc", f))


def fig_hybrid():
    def f(s):
        # 1,2-dichloroethane  (sp3)
        G_ = 46
        base = [(0, 0, "C"), (G_, 0, "C"), (0, -G_, "H"), (-.87 * G_, .5 * G_, "H"), (G_, -G_, "H"), (G_ + .87 * G_, .5 * G_, "H"),
                (0, G_, "Cl"), (G_, G_, "Cl")]
        # use displayed layout
        atoms = [[0, 0, "C"], [G_, 0, "C"], [0, -G_, "H"], [-G_, 0, "H"], [G_, -G_, "H"], [2 * G_, 0, "H"], [0, G_, "Cl"], [G_, G_, "Cl"]]
        bonds = [(0, 1, 1), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1), (0, 6, 1), (1, 7, 1)]
        s.mol(atoms, bonds, 60, 70)
        T(s, 83, 195, "1,2-dichloroethane", 14)
        T(s, 83, 216, "each C: 4 σ bonds, no π", 13, color=GRN, bold=False)
        T(s, 83, 236, "→ sp³ (tetrahedral, 109.5°)", 14, color=RED)
        atoms2 = [[0, 0, "C"], [G_, 0, "C"], [0, -G_, "H"], [-G_, 0, "H"], [G_, -G_, "H"], [2 * G_, 0, "Cl"]]
        bonds2 = [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)]
        s.mol(atoms2, bonds2, 360, 70)
        T(s, 383, 195, "chloroethene", 14)
        T(s, 383, 216, "each C: 3 σ bonds + 1 π (C=C)", 13, color=GRN, bold=False)
        T(s, 383, 236, "→ sp² (trigonal planar, 120°)", 14, color=RED)
    return scn(scene_s("hyb", f))


def fig_hetero():
    def f(s):
        # heterolytic
        T(s, 10, 22, "HETEROLYTIC fission", 16, "start", GRN)
        T(s, 40, 80, "X", 24); T(s, 130, 80, "Y", 24)
        s.line((56, 72), (114, 72), 2.4)
        s.curly((86, 66), (132, 52), bend=-26)
        T(s, 90, 120, "Y is more electronegative", 12, bold=False)
        s.arrow((165, 72), (215, 72), 2.4)
        T(s, 245, 80, "X", 24); T(s, 262, 62, "+", 15, "start", sub=False)
        T(s, 300, 80, "+", 20, "start", sub=False)
        T(s, 340, 80, ":Y", 24); T(s, 368, 62, "−", 16, "start", sub=False)
        T(s, 330, 120, "Y takes BOTH electrons → ions", 13, color=RED)
        # homolytic
        T(s, 10, 170, "(homolytic for comparison)", 14, "start", bold=False)
        T(s, 40, 220, "X", 24); T(s, 130, 220, "Y", 24)
        s.line((56, 212), (114, 212), 2.4)
        s.curly((86, 208), (62, 190), bend=14); s.curly((86, 208), (110, 190), bend=-14)
        s.arrow((165, 212), (215, 212), 2.4)
        T(s, 245, 220, "X•", 24); T(s, 300, 220, "+", 20, "start", sub=False); T(s, 340, 220, "•Y", 24)
        T(s, 290, 260, "one electron EACH → radicals", 13, color=GREY)
    return scn(scene_s("het", f))


def m_ethene_cl2():
    alk = ({"C1": (0, 0, "C"), "C2": (G, 0, "C"), "a": (0, -G, "H"), "b": (-G, 0, "H"), "c": (G, -G, "H"), "d": (2 * G, 0, "H")},
           [("C1", "C2", 2), ("C1", "a", 1), ("C1", "b", 1), ("C2", "c", 1), ("C2", "d", 1)])
    base = {"C1": (0, 0, "C"), "C2": (G, 0, "C"), "a": (0, -G, "H"), "b": (-G, 0, "H"), "c": (G, -G, "H"), "d": (2 * G, 0, "H")}
    bb = [("C1", "C2", 1), ("C1", "a", 1), ("C1", "b", 1), ("C2", "c", 1), ("C2", "d", 1)]
    cat = (dict(base, br=(0, G, "Cl")), bb + [("C1", "br", 1)])
    prod = (dict(base, br=(0, G, "Cl"), br2=(G, G, "Cl")), bb + [("C1", "br", 1), ("C2", "br2", 1)])
    s = disp_add("ethCl2", alk, ("C1", "C2"), cat, "C2", (15, -15), prod, Y="Cl", X="Cl", nuc=(14, 76))
    return scn(s)


# ----------------------------------------------------------------- MCQ 27 / 30 extras
def fig_enantiomers():
    def f(s):
        def cen(cx, cy, flip):
            T(s, cx, cy + 7, "C*", 20, color=RED)
            s.line((cx - 18, cy), (cx - 58, cy), 2.4); T(s, cx - 72, cy + 6, "CH3", 16)
            s.line((cx + 18, cy), (cx + 58, cy), 2.4); T(s, cx + 88, cy + 6, "C3H7", 16)
            (s.wedge if not flip else s.dash)((cx - 4, cy - 14), (cx - 4, cy - 52), 9); T(s, cx - 4, cy - 60, "OH", 17)
            (s.dash if not flip else s.wedge)((cx + 4, cy + 14), (cx + 4, cy + 52), 9); T(s, cx + 4, cy + 74, "H", 17)
        cen(100, 100, False); cen(330, 100, True)
        dline(s, (215, 20), (215, 190), color=RED, w=2.0, dash="6 5")
        T(s, 215, 14, "mirror", 14, color=RED, bold=False)
        T(s, 100, 205, "optical isomer 1", 14); T(s, 330, 205, "optical isomer 2", 14)
        T(s, 215, 232, "non-superimposable mirror images → a pair of optical isomers", 14, color=GRN)
    return scn(scene_s("enant", f))


def fig_carbocation():
    def f(s):
        angs = (-90, 30, 150)
        for k, (nm, n, col) in enumerate((("tertiary (3°)", 3, GRN), ("secondary (2°)", 2, INK), ("primary (1°)", 1, RED))):
            cx, cy = 80 + k * 190, 90
            T(s, cx, cy + 7, "C", 24)
            T(s, cx + 16, cy - 10, "+", 18, "start", RED, sub=False)
            for i, a in enumerate(angs):
                ex, ey = pol(cx, cy, 24, a)
                fx, fy = pol(cx, cy, 52, a)
                s.line((ex, ey), (fx, fy), 2.2)
                lab = "CH3" if i < n else "H"
                lx, ly = pol(cx, cy, 70, a)
                T(s, lx, ly + 6, lab, 16)
                if i < n:
                    mx, my = pol(cx, cy, 38, a)
                    px, py = pol(cx, cy, 26, a)
                    s.arrow((mx, my), (px, py), 2.0)
            T(s, cx, 190, nm, 15, color=col)
            T(s, cx, 210, f"{n} CH3 push e⁻ in (+I)" if n > 0 else "", 12, bold=False)
        s.arrow((20, 232), (560, 232), 2.4)
        T(s, 290, 256, "stability:  3°  >  2°  >  1°   → the major product forms via the most stable C⁺", 14, color=GRN)
    return scn(scene_s("carb", f))
