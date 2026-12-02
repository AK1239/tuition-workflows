import math
from pc import *

TITLE = "Chemical Bonding"
SUB = "Metallic, ionic and covalent bonding, shapes of molecules, bond angles, σ and π bonds, intermolecular forces"

ITEMS = []
SRC = "Bonding Worksheet (paper code not shown)"


# ------------------------------------------------------------------ drawing helpers
def _pol(cx, cy, r, ang):
    a = math.radians(ang)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def cen(s, cx, cy, center, lig, lone=(), L=46, arc=None, size=22, shade=None):
    """central atom + ligands drawn at polar angles (0 = right, 90 = up).
    lig = [(angle, label, order)] ; lone = [angle] ; arc = (a1, a2, text, radius)."""
    s.text(cx, cy + 7, center, size)
    for ang, lab, o in lig:
        ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
        nx, ny = -uy, ux
        p = (cx + ux * 14, cy + uy * 14); q = (cx + ux * (L - 12), cy + uy * (L - 12))
        offs = {1: [0], 2: [-3.6, 3.6], 3: [-5, 0, 5]}[o]
        for d in offs:
            s.line((p[0] + nx * d, p[1] + ny * d), (q[0] + nx * d, q[1] + ny * d))
        s.text(cx + ux * L, cy + uy * L + 7, lab, 20)
    for ang in lone:
        x, y = _pol(cx, cy, 24, ang)
        nx, ny = -math.sin(math.radians(ang)) * -1, -math.cos(math.radians(ang)) * -1
        for d in (-4, 4):
            s.p.append(f'<circle cx="{x + math.sin(math.radians(ang)) * d:.1f}" cy="{y + math.cos(math.radians(ang)) * d:.1f}" r="2.2" fill="{INK}"/>')
        s._bb(x, y, 8)
    if arc:
        a1, a2, t, r = arc
        pts = [_pol(cx, cy, r, a1 + (a2 - a1) * i / 8) for i in range(9)]
        dpath(s, pts, RED, 1.8)
        mx, my = _pol(cx, cy, r + 30, (a1 + a2) / 2)
        note(s, mx, my + 5, t, 13)


def ruler(k, marks, hl=(), width=420):
    """bond-angle ruler 85..185 degrees; marks = [(angle, label, level)] level 0 above, 1 below."""
    def f(s):
        x = lambda a: (a - 85) / 100 * width
        s.arrow((0, 0), (width + 16, 0))
        for a in range(90, 190, 10):
            s.line((x(a), -4), (x(a), 4), 1.6)
            s.text(x(a), 24, str(a) + "°", 12, bold=False)
        for a, lab, lv in marks:
            c = RED if lab in hl else INK
            y = -26 - 18 * (lv % 3) if lv < 3 else 0
            s.line((x(a), -6), (x(a), -22 - 18 * (lv % 3)), 1.6)
            s.text(x(a), -26 - 18 * (lv % 3), lab, 15, color=c)
    return scn(k, f)


def p_lobes(s, cx, cy, vertical=False, size=20, color=INK, fills=(None, None)):
    """a p orbital: two touching lobes."""
    for sg, fl in zip((-1, 1), fills):
        if vertical:
            s.ell(cx, cy + sg * size * .85, size * .45, size * .85, color, 2.0, fl or "none")
        else:
            s.ell(cx + sg * size * .85, cy, size * .85, size * .45, color, 2.0, fl or "none")


# ------------------------------------------------------------------ MCQ
ITEMS.append(item("mcq", "Q1", bi(7, (0.0, 0.93)), ans(
    A("A", "bond angle depends on the number of bonding pairs AND lone pairs round the central atom (VSEPR).")
    + tab(["molecule", "bonding pairs", "lone pairs", "shape", "bond angle"], [
        ("H₂O", "2", "2", "bent", "104.5°"), ("NH₃", "3", "1", "pyramidal", "107°"), ("BF₃", "3", "0", "trigonal planar", "120°")])
    + steps("Lone pairs repel more strongly than bonding pairs, so more lone pairs → smaller angle",
            "H₂O (2 lone pairs) &lt; NH₃ (1 lone pair) &lt; BF₃ (no lone pair, no squeezing)")
    + fin("smallest → largest: H₂O, NH₃, BF₃  →  A")
    + row(
        custom("m_h2o2", lambda s: cen(s, 0, 0, "O", [(230, "H", 1), (310, "H", 1)], lone=[60, 120], L=44, arc=(230, 310, "104.5°", 28)), caption="H₂O  104.5°"),
        custom("m_nh3", lambda s: (cen(s, 0, 0, "N", [(235, "H", 1), (305, "H", 1), (0, "H", 1)], lone=[100], L=44, arc=(235, 305, "107°", 28))), caption="NH₃  107°"),
        custom("m_bf3", lambda s: cen(s, 0, 0, "B", [(90, "F", 1), (210, "F", 1), (330, "F", 1)], L=46, arc=(210, 330, "120°", 26)), caption="BF₃  120°"))),
    SRC))

ITEMS.append(item("mcq", "Q2", bi(8, (0.0, 0.65)), ans(
    A("B", "statements 1 and 4.")
    + steps("Every bond in the ring and its side groups is a single bond (C–C, C–O, C–H, O–H). Single bond = one σ bond, so there are <b>no π bonds</b> → statement <b>1</b> is true, statement 2 is false",
            "Each ring carbon has 4 bonding pairs, and the ring oxygen has 2 bonding pairs + 2 lone pairs. All are tetrahedral (≈109.5°)",
            "Tetrahedral atoms cannot all lie in one flat plane, so the six-membered ring is <b>puckered (chair shape), non-planar</b> → statement <b>4</b> is true, statement 3 is false")
    + fin("1 and 4  →  B")
    + custom("tetC", lambda s: (s.line((0, 0), (0, -42)), s.wedge((0, 0), (-38, 24)), s.dash((0, 0), (38, 24)), s.line((0, 0), (20, 40)),
                                 s.text(0, 8, "C", 22), s.text(0, -50, "H", 18), s.text(-46, 36, "O", 18), s.text(46, 34, "C", 18), s.text(26, 56, "C", 18),
                                 note(s, 0, 80, "all single bonds: 109.5°", 14)), caption="each ring atom is tetrahedral → ring not flat")),
    SRC))

ITEMS.append(item("mcq", "Q3", bi(8, (0.69, 1.0)), ans(
    A("A", "only a <u>giant covalent</u> (macromolecular) substance has to break covalent bonds to melt.")
    + tab(["substance", "type of structure", "what is broken on melting"], [
        ("<b>silicon(IV) oxide</b>", "giant covalent", "<b>strong covalent bonds (Si–O)</b> → very high m.p. (1610 °C)"),
        ("ice", "simple molecular", "hydrogen bonds between H₂O molecules"),
        ("iodine", "simple molecular", "instantaneous dipole–induced dipole forces"),
        ("ethanol", "simple molecular", "hydrogen bonds between molecules")])
    + fin("→  A")
    + '<div class="hwl">In simple molecular substances, the covalent bonds <u>inside</u> each molecule stay intact when it melts or boils.</div>'
    + custom("sio2", lambda s: (cen(s, 0, 0, "Si", [(45, "O", 1), (135, "O", 1), (225, "O", 1), (315, "O", 1)], L=44),
                                 note(s, 0, 68, "each Si bonded to 4 O in a giant network", 13)), caption="SiO₂")),
    SRC))

ITEMS.append(item("mcq", "Q4", bi(9, (0.0, 0.95)), ans(
    A("B", "compare the shape (and so the angle) of BF₃ and NH₃ before and after the dative bond forms.")
    + steps("<b>BF₃</b>: 3 bonding pairs, no lone pair → trigonal planar, F–B–F = <b>120°</b>. B has an empty orbital",
            "<b>NH₃</b>: 3 bonding pairs + 1 lone pair → pyramidal, H–N–H = <b>107°</b>",
            "N donates its lone pair to B, forming a <b>dative (coordinate) bond</b>: F₃B–NH₃",
            "Boron now has 4 bonding pairs, so it becomes tetrahedral: F–B–F falls from 120° to ≈109.5° → <b>decreases</b>",
            "Nitrogen now has 4 bonding pairs and <u>no lone pair</u>; the lone pair has become a bonding pair, so there is less repulsion: H–N–H rises from 107° to ≈109.5° → <b>increases</b>")
    + fin("F–B–F decreases, H–N–H increases  →  B")
    + row(
        custom("bf3b", lambda s: cen(s, 0, 0, "B", [(90, "F", 1), (210, "F", 1), (330, "F", 1)], L=46, arc=(210, 330, "120°", 26)), caption="BF₃ (planar)"),
        custom("nh3b", lambda s: cen(s, 0, 0, "N", [(235, "H", 1), (305, "H", 1), (0, "H", 1)], lone=[100], L=44, arc=(235, 305, "107°", 28)), caption="NH₃ (lone pair)"),
        custom("adduct", lambda s: (s.text(0, 7, "B", 22), s.line((0, -14), (0, -38)), s.text(0, -46, "N", 22), s.line((-9, 12), (-34, 30)), s.line((9, 12), (34, 30)),
                                     s.wedge((0, 12), (0, 40)), s.text(-42, 46, "F", 20), s.text(42, 46, "F", 20), s.text(0, 58, "F", 20),
                                     s.curly((6, -66), (4, -22), bend=-22), note(s, 62, -50, "dative N→B", 13), note(s, 0, 90, "≈109.5° both", 14)), caption="F₃B–NH₃"))),
    SRC))

ITEMS.append(item("mcq", "Q5", bi(10, (0.0, 0.40)), ans(
    A("C", "find which first species has an angle smaller than the SMALLEST angle in the second species.")
    + tab(["", "first species (angle)", "second species (smallest angle)", "first &lt; second?"], [
        ("A", "CH₄ 109.5°", "SF₆ 90° (octahedral)", "✗ 109.5 &gt; 90"),
        ("B", "CO₂ 180° (linear)", "BF₃ 120°", "✗ 180 &gt; 120"),
        ("<b>C</b>", "<b>H₂O 104.5°</b> (2 lone pairs)", "<b>H₃O⁺ 107°</b> (1 lone pair)", "<b>✓ 104.5 &lt; 107</b>"),
        ("D", "NH₄⁺ 109.5° (no lone pair)", "NH₃ 107°", "✗ 109.5 &gt; 107")])
    + fin("→  C")
    + ruler("ruler5", [(90, "SF₆", 0), (104.5, "H₂O", 0), (107, "H₃O⁺", 1), (109.5, "CH₄", 2), (120, "BF₃", 0), (180, "CO₂", 0)], hl=("H₂O", "H₃O⁺"))),
    SRC))

ITEMS.append(item("mcq", "Q6", bi(10, (0.45, 0.80)), ans(
    A("B", "draw the dot-and-cross / VSEPR picture of PF₅.")
    + steps("P has 5 outer electrons and forms 5 single bonds with F, using all of them: <b>5 bonding pairs, 0 lone pairs</b> → B is true",
            "5 bonding pairs → <b>trigonal bipyramidal</b> shape (so D, octahedral, is wrong)",
            "It has TWO different bond angles: 90° (axial–equatorial) and 120° (equatorial–equatorial) → A is wrong",
            "The 5 P–F dipoles are arranged symmetrically and cancel, so there is <b>no overall dipole moment</b> → C is wrong")
    + fin("→  B")
    + custom("pf5", lambda s: (s.line((0, 0), (0, -62)), s.line((0, 0), (0, 62)), s.line((0, 0), (-60, 24)), s.line((0, 0), (62, 24)), s.dash((0, 0), (18, 44)),
                                s.text(0, 8, "P", 22), s.text(0, -70, "F", 20), s.text(0, 84, "F", 20), s.text(-68, 36, "F", 20), s.text(72, 36, "F", 20), s.text(24, 62, "F", 20),
                                note(s, -72, -30, "90°", 14), note(s, 0, 112, "120° in the middle plane", 13)), caption="PF₅ trigonal bipyramid")),
    SRC))

ITEMS.append(item("mcq", "Q7", bi(10, (0.82, 1.0)), ans(
    A("B", "sodium ethanoate has ionic AND covalent bonds, and none of them is coordinate (dative).")
    + tab(["option", "bonding present", "ionic + covalent, no coordinate?"], [
        ("A  Al₂Cl₆", "all covalent, <u>including two coordinate bonds</u> (Cl lone pair → Al); no ions", "✗"),
        ("<b>B  CH₃COONa</b>", "<b>ionic: Na⁺ and CH₃COO⁻; covalent inside the ethanoate ion; no dative bond</b>", "<b>✓</b>"),
        ("C  MgCl₂", "ionic only (Mg²⁺, 2 Cl⁻)", "✗"),
        ("D  NH₄Cl", "ionic (NH₄⁺, Cl⁻), covalent N–H, <u>and one coordinate N→H⁺ bond</u>", "✗")])
    + fin("→  B")),
    SRC))

ITEMS.append(item("mcq", "Q8", bi(11), ans(
    A("A", "x &lt; y &lt; z. Identify the atom at the centre of each angle and count its electron pairs.")
    + tab(["angle", "central atom", "pairs of electrons", "angle"], [
        ("x  (H–N–H)", "N in –NH₂", "3 bonding + 1 lone pair → pyramidal", "≈107°"),
        ("y  (N–C–H)", "C in –CH₂–", "4 bonding pairs → tetrahedral", "109.5°"),
        ("z  (C–C=C)", "C in the ring (C=C)", "3 regions (2 single + 1 double) → trigonal planar", "≈120°")])
    + fin("x (107°) &lt; y (109.5°) &lt; z (120°)  →  A")
    + ruler("ruler8", [(107, "x", 0), (109.5, "y", 1), (120, "z", 0)])),
    SRC))

ITEMS.append(item("mcq", "Q9", bi(12), ans(
    A("A", "a π bond is formed for each extra bond beyond the first (double bond = 1σ + 1π; triple bond = 1σ + 2π).")
    + tab(["molecule", "structure", "bonds between heavy atoms", "number of π bonds"], [
        ("propene", "CH₂=CH–CH₃", "one C=C (double)", "1"),
        ("hydrogen cyanide", "H–C≡N", "one C≡N (triple)", "<b>2</b>"),
        ("carbon dioxide", "O=C=O", "two C=O (double) bonds", "<b>2</b>")])
    + fin("two π bonds: HCN and CO₂  →  A")
    + row(
        custom("pi1", lambda s: s.mol([[0, 0, "O"], [60, 0, "C"], [120, 0, "O"]], [(0, 1, 2), (1, 2, 2)]), caption="CO₂ : 2 π"),
        custom("pi2", lambda s: s.mol([[0, 0, "H"], [50, 0, "C"], [110, 0, "N"]], [(0, 1, 1), (1, 2, 3)]), caption="HCN : 2 π"),
        custom("pi3", lambda s: s.mol(*build(3, {(0, 1)}, labels={})), caption="propene : 1 π"))),
    SRC))


# ------------------------------------------------------------------ structured
def metal_lattice():
    def f(s):
        for j in range(3):
            for i in range(5):
                x, y = i * 44, j * 44
                s.ell(x, y, 13, 13, INK, 2)
                s.text(x, y + 6, "+", 17)
        for j in range(3):
            for i in range(4):
                for dx, dy in ((22, 22 - 22),):
                    pass
        import random
        r = random.Random(4)
        for j in range(2):
            for i in range(4):
                for _ in range(2):
                    s.p.append(f'<circle cx="{i * 44 + 22 + r.uniform(-8, 8):.1f}" cy="{j * 44 + 22 + r.uniform(-8, 8):.1f}" r="2.6" fill="{RED}"/>')
        s.arrow((-30, 118), (200, 118)); note(s, 85, 142, "delocalised electrons drift towards the + terminal", 14)
    return custom("metal", f, caption="Na: Na⁺ ions in a sea of delocalised electrons")


def ionic_pair():
    def f(s):
        for j in range(3):
            for i in range(4):
                x, y = i * 44, j * 44
                pos = (i + j) % 2 == 0
                s.ell(x, y, 14 if pos else 18, 14 if pos else 18, INK, 2)
                s.text(x, y + 5, "Na⁺".replace("⁺", "^+") if pos else "O^2-".replace("^2-", "²⁻"), 12)
        note(s, 66, 150, "SOLID: ions fixed — no conduction", 14)
        import random
        r = random.Random(7)
        k = 0
        for j in range(3):
            for i in range(4):
                pos = (i + j) % 2 == 0
                x, y = 250 + i * 52 + r.uniform(-9, 9), j * 52 + r.uniform(-9, 9)
                s.ell(x, y, 13 if pos else 17, 13 if pos else 17, INK, 2)
                s.text(x, y + 5, "Na^+" if pos else "O²⁻", 12)
                ang = r.uniform(0, 6.28)
                s.curly((x + 20 * math.cos(ang), y + 20 * math.sin(ang)), (x + 30 * math.cos(ang), y + 30 * math.sin(ang)), bend=5)
        note(s, 320, 150, "MOLTEN: ions free to move — conduct", 14, GRN)
    return custom("ionic", f, caption="Na₂O")


def graphite():
    def f(s):
        # one hexagon ring with delocalised circle, two layers
        for ly, yy in ((0, 0), (1, 56)):
            for k in range(2):
                cx = 40 + k * 70
                pts = [(_pol(cx, yy + 20, 28, 60 * j + 30)) for j in range(7)]
                dpath(s, pts, INK, 2.2)
            s.ell(40, yy + 20, 14, 14, RED, 1.8)
            s.ell(110, yy + 20, 14, 14, RED, 1.8)
        note(s, 200, 22, "layer 1", 14); note(s, 200, 76, "layer 2", 14)
        s.arrow((20, -30), (150, -30)); note(s, 90, -40, "electrons move along the layers", 14, GRN)
    return custom("graphite", f, caption="graphite: delocalised electron in each ring")


def diamond():
    def f(s):
        cen(s, 0, 0, "C", [(45, "C", 1), (135, "C", 1), (225, "C", 1), (315, "C", 1)], L=42)
        note(s, 0, 66, "4 bonds, no free electrons", 14)
    return custom("diamond", f, caption="diamond")


def boxes(k, occ):
    """orbital-in-a-box diagram. occ list of (up, down) per box."""
    def f(s):
        for i, (u, d) in enumerate(occ):
            x = i * 44
            box(s, x, 0, 36, 36, INK, 2)
            if u:
                s.arrow((x + 12, 30), (x + 12, 6), 2.2)
            if d:
                s.arrow((x + 26, 6), (x + 26, 30), 2.2)
        s.text(90, 64, "3d", 18)
    return custom(k, f, caption="")


def orbital2s():
    def f(s):
        s.arrow((0, 0), (110, 0)); s.arrow((0, 0), (0, -110)); s.arrow((0, 0), (-70, 60))
        note(s, 120, 4, "x", 14, INK); note(s, 8, -118, "y", 14, INK); note(s, -80, 70, "z", 14, INK)
        s.ell(0, 0, 56, 56, INK, 2.4, "#cfd8f3")
        s.p.append(f'<circle cx="0" cy="0" r="2.6" fill="{INK}"/>')
        note(s, 0, 84, "2s : spherical", 15)
    return custom("o2s", f, caption="", pad=14)


def bdip(s, cx, cy, angles, L, color=INK, w=2.6):
    """bond-dipole arrows drawn beside each bond (towards the outer atom), shifted outward."""
    for ang in angles:
        ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
        nx, ny = (-1 if ux < 0 else 1) * abs(uy), -abs(ux)
        nx, ny = (-0.82 if ux < 0 else 0.82), -0.57
        p = (cx + ux * 16 + nx * 13, cy + uy * 16 + ny * 13)
        q = (cx + ux * (L - 18) + nx * 13, cy + uy * (L - 18) + ny * 13)
        dip(s, p, q, RED, w)


def so2_mol():
    def f(s):
        cen(s, 0, 0, "S", [(235, "O", 2), (305, "O", 2)], lone=[90], L=58, arc=(235, 305, "≈119°", 22))
        bdip(s, 0, 0, (235, 305), 58)
        dip(s, (0, 78), (0, 118), RED, 3.2)
        note(s, 56, 104, "net dipole", 13, RED, "start")
        note(s, 0, 146, "ΔEN(S–O) = 0.9", 14)
    return custom("so2m", f, caption="SO₂ (bent)")


def h2o_mol():
    def f(s):
        cen(s, 0, 0, "O", [(235, "H", 1), (305, "H", 1)], lone=[60, 120], L=58, arc=(235, 305, "104.5°", 22))
        bdip(s, 0, 0, (235, 305), 58, w=3.6)
        dip(s, (0, 78), (0, 134), RED, 4.4)
        note(s, 56, 108, "bigger net dipole", 13, RED, "start")
        note(s, 0, 162, "ΔEN(O–H) = 1.4", 14)
    return custom("h2om", f, caption="H₂O (bent)")


def scl2():
    def f(s):
        cen(s, 0, 0, "S", [(235, "Cl", 1), (305, "Cl", 1)], lone=[60, 120], L=54, arc=(235, 305, "104.5°", 30))
        note(s, 0, 96, "2 bonding pairs + 2 lone pairs", 13)
    return custom("scl2", f, caption="SCl₂ — bent")


def ibr():
    def f(s):
        s.text(0, 7, "I", 22); s.line((14, 0), (42, 0)); s.text(56, 7, "Br", 22)
        note(s, 0, -20, "δ+", 14); note(s, 56, -20, "δ−", 14)
        s.text(0, 87, "Br", 22); s.line((14, 80), (42, 80)); s.text(56, 87, "I", 22)
        note(s, 0, 108, "δ−", 14); note(s, 56, 108, "δ+", 14)
        for x in (0, 56):
            s.p.append(f'<path d="M {x} 18 L {x} 60" stroke="{RED}" stroke-width="2" stroke-dasharray="4 4" fill="none"/>')
        note(s, 90, 36, "δ+ ··· δ− : permanent dipole – permanent dipole", 13, RED, "start")
        note(s, 90, 56, "+ instantaneous dipole – induced dipole", 13, GRN, "start")
    return custom("ibr", f, caption="two IBr molecules")


def p4n2():
    def f(s):
        pts = [(0, 40), (60, 40), (30, -10), (36, 20)]
        s.line(pts[0], pts[1]); s.line(pts[0], pts[2]); s.line(pts[1], pts[2]); s.line(pts[0], pts[3]); s.line(pts[1], pts[3]); s.line(pts[2], pts[3])
        for p in pts:
            s.ell(p[0], p[1], 9, 9, INK, 1.8, "#fff"); s.text(p[0], p[1] + 5, "P", 12)
    return custom("p4", f, caption="P₄ (simple molecular)")


def sigma_pi():
    def f(s):
        # sigma: head-on
        s.ell(-26, 0, 28, 14, INK, 2.2, "#cfd8f3"); s.ell(26, 0, 28, 14, INK, 2.2, "#cfd8f3")
        s.ell(-70, 0, 22, 14, INK, 2.2); s.ell(70, 0, 22, 14, INK, 2.2)
        s.text(-26, 5, "P", 12); s.text(26, 5, "P", 12)
        note(s, 0, 40, "σ bond: end-on (head-on) overlap of p orbitals", 14)
    def g(s):
        s.ell(-22, -26, 12, 26, INK, 2.2, "#f7d4d1"); s.ell(-22, 26, 12, 26, INK, 2.2)
        s.ell(22, -26, 12, 26, INK, 2.2, "#f7d4d1"); s.ell(22, 26, 12, 26, INK, 2.2)
        s.dash((-10, -26), (10, -26), 3) if False else None
        s.text(-22, 5, "P", 12); s.text(22, 5, "P", 12)
        note(s, 0, 74, "π bond: sideways overlap above and below the axis", 14)
    return custom("sig", f, caption=""), custom("pib", g, caption="")


# --- Q1
ITEMS.append(item("struct", "Sodium and sodium oxide conduct electricity", bi(1, (0.125, 0.515)), ans(
    '<div class="hwl">(a)(i)</div>'
    + steps("Sodium is a metal: <b>metallic bonding</b> (attraction between Na⁺ ions and delocalised electrons)",
            "Sodium oxide is a metal + non-metal compound: <b>ionic bonding</b> (Na⁺ and O²⁻ ions)")
    + '<div class="hwl">(a)(ii)</div>'
    + steps("Each Na atom releases its outer electron into a sea of <b>delocalised (mobile) electrons</b>",
            "When a voltage is applied these electrons <b>move through the lattice</b> and carry the charge")
    + '<div class="hwl">(a)(iii)</div>'
    + steps("In the solid, Na⁺ and O²⁻ ions are held in fixed positions by strong electrostatic attraction → no mobile charge carriers",
            "When molten, the lattice breaks down. The <b>ions are free to move</b> and carry charge")
    + fin("metallic ; ionic — delocalised electrons carry current — mobile ions carry current when molten")
    + row(metal_lattice(), ionic_pair())),
    "9702/21/MJ/25 Q1(a)"))

# --- Q2
ITEMS.append(item("struct", "Diamond and graphite", bi(1, (0.617, 0.955)), ans(
    '<div class="hwl">(a)(i)</div>' + fin("giant covalent (macromolecular) lattice")
    + '<div class="hwl">(a)(ii)</div>'
    + steps("Each carbon in graphite uses 3 of its 4 outer electrons for σ bonds in flat hexagonal layers",
            "The 4th electron is <b>delocalised</b> between the layers. These electrons are free to move along the layers when a voltage is applied")
    + '<div class="hwl">(a)(iii)</div>'
    + steps("In diamond all 4 outer electrons of every carbon are used in covalent bonds",
            "There are <b>no delocalised (mobile) electrons</b> and no ions, so nothing can carry charge")
    + row(graphite(), diamond())),
    "9702/22/MJ/25 Q1(a)"))

# --- Q3 oxides table
ITEMS.append(item("struct", "Melting points of oxides", bi(2, (0.02, 0.80)), ans(
    '<div class="hwl">(d)(i) Decide what must be overcome when each oxide melts.</div>'
    + tab(["oxide", "melting point / °C", "structure", "force broken", "reason"], [
        ("SO₂", "−73", "simple molecular", "<b>p.d.</b>", "polar bent molecule: permanent dipoles attract (+ weaker i.d.)"),
        ("H₂O", "0", "simple molecular", "<b>H</b>", "O–H···O hydrogen bonds between molecules"),
        ("SiO₂", "1610", "giant covalent", "<b>C</b>", "covalent Si–O bonds throughout the lattice must break"),
        ("Na₂O", "1132", "giant ionic", "<b>I</b>", "strong ionic bonds Na⁺···O²⁻"),
        ("MgO", "2852", "giant ionic", "<b>I</b>", "stronger ionic bonds: Mg²⁺ and O²⁻ have bigger charges than Na⁺")])
    + '<div class="hwl">(d)(ii)</div>'
    + steps("Non-metal oxides in the table: SO₂, H₂O and SiO₂",
            "SO₂ and H₂O melt by overcoming <b>intermolecular forces</b>. Their covalent bonds are <u>not</u> broken, so covalent bond strength does not control their melting point",
            "Only SiO₂ (giant covalent) breaks covalent bonds when it melts, so only one of the three oxides can be tested against the hypothesis",
            "The table gives melting points but no bond-strength data for the covalent bonds, so the hypothesis can be neither confirmed nor rejected")
    + fin("There is NOT ENOUGH INFORMATION to decide. SO₂ and H₂O melt by breaking intermolecular forces (their covalent bonds are not broken); only SiO₂ breaks covalent bonds.")
    + '<div class="hwl">Checked against the 9701/22/MJ/25 mark scheme: (d)(i) SO₂ pd, H₂O H, SiO₂ C, Na₂O I, MgO I; (d)(ii) M1 not enough information, M2 SO₂/H₂O break intermolecular forces / only SiO₂ breaks covalent bonds.</div>'),
    "9702/22/MJ/25 Q1(d)"))

# --- Q4 Fe2+ and 2s
ITEMS.append(item("struct", "Iron(II) 3d electrons and the n = 2 orbital", bi(2, (0.835, 1.0)), ans(
    '<div class="hwl">(b)</div>'
    + steps("Fe: 1s² 2s² 2p⁶ 3s² 3p⁶ <b>3d⁶ 4s²</b>",
            "Fe²⁺ forms when the two <b>4s</b> electrons are lost first: Fe²⁺ = [Ar] <b>3d⁶</b>",
            "Fill the five 3d orbitals singly first (Hund's rule), then pair up the 6th electron: ↑↓ ↑ ↑ ↑ ↑")
    + boxes("fe2", [(1, 1), (1, 0), (1, 0), (1, 0), (1, 0)])
    + fin("number of pairs of electrons in the 3d sub-shell = 1")
    + '<div class="hwl">(c) The lowest-energy orbital in shell n = 2 is the <b>2s</b> orbital (2s &lt; 2p), which is spherical.</div>'
    + orbital2s() + own("(b) and (c) are standard syllabus answers but were not checked against a mark scheme")),
    "9702/22/MJ/25 (parts b, c)"))

# --- Q5 SO2
ITEMS.append(item("struct", "Shape and polarity of SO₂", bi(3, (0.09, 0.96)), ans(
    '<div class="hwl">(b)(i)</div>'
    + steps("From Fig. 4.2: S forms <b>two double bonds</b> (one to each O) and has <b>one lone pair</b>",
            "A double bond counts as ONE region of electron density: 2 bonding regions + 1 lone pair = 3 regions → trigonal planar arrangement (120°)",
            "One of the three is a lone pair, so the atoms form a <b>bent (V-shaped)</b> molecule",
            "The lone pair repels slightly more than a bonding region, squeezing the angle a little below 120°")
    + fin("shape: bent (V-shaped) ; bond angle ≈ 119°")
    + '<div class="hwl">(b)(ii)</div>'
    + steps("ΔEN(S–O) = 3.5 − 2.6 = <b>0.9</b>. ΔEN(O–H) = 3.5 − 2.1 = <b>1.4</b>",
            "Both molecules are bent, so their bond dipoles do not cancel: SO₂ <u>does</u> have an overall dipole moment",
            "The S–O bonds are less polar than the O–H bonds, so each bond dipole is smaller")
    + fin("SO₂ has a dipole moment, but it is smaller than that of H₂O (smaller electronegativity difference, 0.9 compared with 1.4)")
    + row(so2_mol(), h2o_mol()) + '<div class="hwl">Checked against the 9701/23/MJ/25 mark scheme: non-linear; bond angle 116° to below 120°; weaker dipole moment because the electronegativity difference is larger for H–O (1.4) than for S–O (0.9).</div>'),
    "9702/23/MJ/25 Q4(b)"))

# --- Q6 SCl2
ITEMS.append(item("struct", "Shape of SCl₂", bi(4, (0.15, 1.0)), ans(
    '<div class="hwl">(a)(i)</div>'
    + steps("From Fig. 2.1: S has <b>2 bonding pairs</b> (to the two Cl atoms) and <b>2 lone pairs</b>",
            "4 pairs of electrons repel to the corners of a tetrahedron, but only 2 corners are atoms, so the molecule is <b>bent (V-shaped)</b>")
    + fin("bent / V-shaped")
    + '<div class="hwl">(a)(ii)</div>'
    + steps("A perfect tetrahedron has 109.5°", "Two lone pairs repel more strongly than bonding pairs and squash the Cl–S–Cl angle")
    + fin("Cl–S–Cl = 104.5°")
    + scl2() + '<div class="hwl">Checked against the 9701/24/MJ/25 mark scheme: non-linear; 104.5°.</div>'),
    "9702/24/MJ/25 Q2(a)"))

# --- Q7 IBr
ITEMS.append(item("struct", "Intermolecular forces in IBr", bi(5, (0.15, 1.0)), ans(
    steps("I and Br have different electronegativities (Br is more electronegative), so the I–Br bond is <b>polar</b>: I<sup>δ+</sup>–Br<sup>δ−</sup>",
          "IBr is a linear (diatomic) molecule, so it is polar: it has a <b>permanent dipole</b> → permanent dipole–permanent dipole attractions",
          "<u>All</u> molecules (polar or not) also have electrons that move: <b>instantaneous dipole–induced dipole</b> (London) forces")
    + fin("permanent dipole–permanent dipole AND instantaneous dipole–induced dipole forces")
    + ibr()),
    "9701/22/FM/25 Q(d)(i)"))

# --- Q8 N and P
ITEMS.append(item("struct", "Nitrogen, phosphorus and the P≡P bond", bi(6, (0.072, 0.92)), ans(
    '<div class="hwl">(d) Complete Table 3.1</div>'
    + tab(["", "nitrogen", "phosphorus"], [
        ("state and appearance", "colourless gas", "white solid"),
        ("electrical conductivity", "<b>poor (non-conductor)</b>", "poor"),
        ("type of bonding", "<b>covalent</b>", "<b>covalent</b>"),
        ("type of structure", "simple", "<b>simple (molecular, P₄)</b>")])
    + steps("N₂ and P₄ are non-metal molecules. All the electrons are held in covalent bonds, so there are no mobile charge carriers → poor conductors",
            "Atoms in each molecule are joined by <b>covalent</b> bonds; molecules are held together only by weak forces → simple molecular")
    + '<div class="hwl">(e)</div>'
    + fin("simple molecular (simple molecular lattice) — N₂ molecules held by instantaneous dipole–induced dipole forces")
    + '<div class="hwl">(f)(i) P≡P = one σ bond + two π bonds</div>'
    + steps("<b>σ bond</b>: <b>head-on (end-on) overlap</b> of a p orbital from each P atom, along the line joining the nuclei; electron density between the nuclei",
            "<b>π bonds (two)</b>: <b>sideways overlap</b> of the other two pairs of p orbitals; electron density above and below (and in front of and behind) the bond axis",
            "Each bond is a shared pair of electrons: 3 pairs in total")
    + row(*sigma_pi()) + row(p4n2()) + '<div class="hwl">Checked against the 9701/22/ON/24 mark scheme: Table 3.1 (poor / covalent / covalent / simple), (e) simple molecular, (f)(i) one σ bond by head-on overlap of p orbitals and two π bonds by side-on overlap of p orbitals.</div>'),
    "9701/22/ON/24 Q3(d)(e)(f)"))
