from ink import *


def _w(atoms):
    return max(a[0] for a in atoms) - min(a[0] for a in atoms)


def elec_add(key, alk, recv, partner, cat, cation, product, nuc_side="u", X="Br", Y="H", dip_top=True, lone=True, plus_off=None):
    """Electrophilic addition mechanism: alkene + Y-X (HBr or Br-Br).
    alk/cation/product = (atoms,bonds). recv = alkene carbon that bonds to Y; partner = other alkene carbon;
    cat = index of carbocation carbon in `cation` and `product` (product atoms[cat] bears X)."""
    s = S(key)
    base = 0
    # stage 1: alkene + H-Br
    a1 = s.mol(alk[0], alk[1], 0, 0)
    xr, yr = a1[recv][0], a1[recv][1]
    xp, yp = a1[partner][0], a1[partner][1]
    hx, hy = xr - 2, max(a[1] for a in a1) + 66
    wide = 8 * (len(Y) - 1)          # room for a two-letter atom (Br-Br)
    clear = 6 * (len(X) - 1)
    bx, by = hx + 46 + wide + clear, hy
    s.text(hx, hy + 6, Y, 20)
    bond = (hx + 11 + wide, bx - 12 - clear)
    s.line((bond[0], hy), (bond[1], by))
    s.text(bx, by + 6, X, 20)
    s.text(hx - 19, hy - 14, "d+", 15)
    s.text(bx + 2, by - 20, "d-", 15)
    # arrow 1: C=C bond mid -> H
    mx, my = (xr + xp) / 2, (yr + yp) / 2 - 2
    s.curly((mx, my), (hx + 2, hy - 12), bend=-26 if xp > xr else 26)
    # arrow 2: H-X bond -> X
    s.curly((sum(bond) / 2, hy + 1), (bx - 2, by + 12), bend=17)
    # reaction arrow
    x_end1 = max(a1[i][0] for i in range(len(a1))) + 10
    x_end1 = max(x_end1, bx + 20)
    ax0 = x_end1 + 20
    s.arrow((ax0, yr - 6), (ax0 + 50, yr - 6))
    # stage 2: carbocation + X-
    ox2 = ax0 + 50 + 40
    a2 = s.mol(cation[0], cation[1], ox2, 0)
    cx, cy = a2[cat][0], a2[cat][1]
    s.text(cx + 12, cy - 12 if nuc_side == "d" else cy + 22, "^+", 22) if False else None
    po = plus_off or (16, -10 if nuc_side == "d" else 28)
    s.text(cx + po[0], cy + po[1], "+", 22)
    ny = cy + (66 if nuc_side == "d" else -70)
    s.text(cx - 2, ny + 6, X, 20)
    s.text(cx + 15, ny - 6, "−", 18)
    if lone:
        s.dots(cx - 2, ny - 20 if nuc_side == "d" else ny + 24, 2)
        s.dots(cx - 14, ny + 2, 2, horizontal=False)
        s.dots(cx + 12, ny + 2, 2, horizontal=False)
    start = (cx - 2, ny - 22) if nuc_side == "d" else (cx - 2, ny + 24)
    end = (cx - 2, cy + 8) if nuc_side == "d" else (cx - 2, cy - 8)
    s.curly(start, end, bend=-22)
    # stage 3
    ax1 = max(a[0] for a in a2) + 40
    s.arrow((ax1, yr - 6), (ax1 + 50, yr - 6))
    s.mol(product[0], product[1], ax1 + 50 + 40, 0)
    return s


def nuc_add(key, ald, cidx, inter, prod, R_label=""):
    """Nucleophilic addition of CN- to carbonyl: ald/inter/prod = (atoms,bonds); cidx = carbonyl carbon index.
    ald: C=O up; inter: C-O(-) up, CN down; prod: C-OH up, CN down."""
    s = S(key)
    a1 = s.mol(ald[0], ald[1], 0, 0)
    cx, cy = a1[cidx][0], a1[cidx][1]
    ox, oy = cx, cy - L
    s.text(ox + 38, oy - 6, "d-", 15)
    s.text(cx + 28, cy + 4, "d+", 15)
    # CN- below: one lone pair, on the carbon
    ny = cy + 80
    s.text(cx + 8, ny + 6, "C≡N", 20, sub=False)
    s.text(cx + 40, ny - 10, "−", 18)
    s.dots(cx - 6, ny - 14, 2, horizontal=True)
    # curlies: lone pair on C -> carbonyl C ; C=O bond -> O
    s.curly((cx - 6, ny - 22), (cx - 2, cy + 10), bend=-22)
    s.curly((cx + 8, cy - L * .3), (ox + 13, oy + 7), bend=34)
    xend = max(a[0] for a in a1) + 30
    ax0 = xend + 20
    s.arrow((ax0, cy - 10), (ax0 + 46, cy - 10))
    ox2 = ax0 + 46 + 40
    a2 = s.mol(inter[0], inter[1], ox2, 0)
    cx2, cy2 = a2[cidx][0], a2[cidx][1]
    s.dots(cx2, cy2 - L - 18, 2, horizontal=True)
    s.text(cx2 - 20, cy2 - L - 8, "−", 18)
    hx, hy = cx2 + 62, cy2 - L - 22
    s.text(hx, hy + 6, "H^+", 18)
    s.curly((cx2 + 4, cy2 - L - 22), (hx - 14, hy + 2), bend=-18)
    ax1 = max(a[0] for a in a2) + 70
    s.arrow((ax1, cy - 10), (ax1 + 46, cy - 10))
    s.mol(prod[0], prod[1], ax1 + 46 + 40, 0)
    return s


def alk(n, doubles=(), labels=None, subs=None, flip=False):
    return build(n, doubles, labels, subs, flip)


def ethene_disp():
    C = L * 1.0
    atoms = [[0, 0, "C"], [C, 0, "C"], [-C * .5, -C * .87, "H"], [-C * .5, C * .87, "H"], [C * 1.5, -C * .87, "H"], [C * 1.5, C * .87, "H"]]
    bonds = [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)]
    return atoms, bonds


def dibromoethane_disp():
    C = L * 1.0
    atoms = [[0, 0, "C"], [C, 0, "C"], [-C * .87, -C * .5, "H"], [-C * .87, C * .5, "H"], [C * 1.87, -C * .5, "H"], [C * 1.87, C * .5, "H"],
             [0, -C, "H"], [C, C, "Br"], [0, C, "Br"], [C, -C, "H"]]
    atoms = [[0, 0, "C"], [C, 0, "C"], [-C * .87, -C * .5, "H"], [-C * .87, C * .5, "H"], [C * 1.87, -C * .5, "H"], [C * 1.87, C * .5, "H"]]
    return atoms
