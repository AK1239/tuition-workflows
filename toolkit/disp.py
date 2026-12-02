"""Displayed-formula electrophilic-addition mechanisms, drawn the way CAIE mark schemes show them.
 arrow 1: from the middle of C=C to the first atom (H or Br delta+) of the reagent
 arrow 2: from the middle of the H-X / X-X bond onto X (delta-)
 carbocation: '+' on the specific carbon; Br- with lone pairs; arrow from a lone pair to C+."""
from ink import *

U = 36.0


def stage(s, atoms, bonds, ox=0.0, oy=0.0):
    names = list(atoms)
    idx = {n: i for i, n in enumerate(names)}
    al = [[atoms[n][0], atoms[n][1], atoms[n][2]] for n in names]
    out = s.mol(al, [(idx[a], idx[b], o) for a, b, o in bonds], ox, oy)
    return {n: (out[i][0], out[i][1]) for n, i in idx.items()}


def _ext(pos):
    xs = [p[0] for p in pos.values()]
    return min(xs), max(xs)


def disp_add(key, alk, dbl, cat, cat_c, plus, prod, Y="H", X="Br", nuc=(12, 74), bend1=34, rbend=24, nbend=-26):
    """alk/cat/prod = (atoms{name:(x,y,label)}, bonds[(a,b,order)]);
    dbl=(a,b) the alkene carbons (a is the one that receives Y); cat_c = carbocation carbon name;
    plus=(dx,dy) position of the + relative to cat_c; nuc=(dx,dy) of Br- relative to cat_c."""
    s = S(key)
    p1 = stage(s, alk[0], alk[1])
    a, b = p1[dbl[0]], p1[dbl[1]]
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ylow = max(p[1] for p in p1.values())
    hx, hy = mx - 8, ylow + 66
    bx, by = hx + 50, hy
    stage(s, {"Y": (hx, hy, Y), "X": (bx, by, X)}, [("Y", "X", 1)])
    s.text(hx - 17, hy - 17, "d+", 15)
    s.text(bx + 17, by - 17, "d-", 15)
    s.curly((mx, my + 4), (hx + 3, hy - 14), bend=bend1)                      # C=C -> Y
    s.curly(((hx + bx) / 2 - 2, hy + 6), (bx + 2, by + 15), bend=rbend)        # Y-X bond -> X
    lo, hi = _ext(p1)
    x_arr = max(hi, bx) + 24
    s.arrow((x_arr, my), (x_arr + 46, my))
    ox2 = x_arr + 46 + 34 - _ext(cat[0])[0]
    p2 = stage(s, cat[0], cat[1], ox2, 0)
    cx, cy = p2[cat_c]
    s.text(cx + plus[0], cy + plus[1], "+", 22)
    nx, ny = cx + nuc[0], cy + nuc[1]
    s.text(nx, ny + 6.5, X, 20)
    s.text(nx + 17, ny - 8, "−", 18)
    s.dots(nx, ny - 19, 2)                                   # lone pair the arrow starts from
    s.curly((nx, ny - 21), (cx + (4 if nuc[0] > 0 else -4), cy + 11), bend=nbend)
    lo2, hi2 = _ext(p2)
    x_arr2 = max(hi2, nx + 22) + 22
    s.arrow((x_arr2, my), (x_arr2 + 46, my))
    ox3 = x_arr2 + 46 + 34 - _ext(prod[0])[0]
    stage(s, prod[0], prod[1], ox3, 0)
    return s


G = 46.0
c, h = .87 * G, .5 * G


def m_ethene_br2():
    alk = ({"C1": (0, 0, "C"), "C2": (G, 0, "C"), "a": (0, -G, "H"), "b": (-G, 0, "H"), "c": (G, -G, "H"), "d": (2 * G, 0, "H")},
           [("C1", "C2", 2), ("C1", "a", 1), ("C1", "b", 1), ("C2", "c", 1), ("C2", "d", 1)])
    base = {"C1": (0, 0, "C"), "C2": (G, 0, "C"), "a": (0, -G, "H"), "b": (-G, 0, "H"), "c": (G, -G, "H"), "d": (2 * G, 0, "H")}
    bb = [("C1", "C2", 1), ("C1", "a", 1), ("C1", "b", 1), ("C2", "c", 1), ("C2", "d", 1)]
    cat = (dict(base, br=(0, G, "Br")), bb + [("C1", "br", 1)])
    prod = (dict(base, br=(0, G, "Br"), br2=(G, G, "Br")), bb + [("C1", "br", 1), ("C2", "br2", 1)])
    return disp_add("ethBr2", alk, ("C1", "C2"), cat, "C2", (15, -15), prod, Y="Br", nuc=(14, 76))


def m_h_br2():
    d = 62
    alk = ({"Ca": (0, 0, "C"), "m1": (-c, -h, "CH3"), "m2": (-c, h, "CH3"), "Cb": (G, 0, "C"),
            "o": (G + .87 * d, -.5 * d, "CH2OH"), "m3": (G + c, h, "CH3")},
           [("Ca", "Cb", 2), ("Ca", "m1", 1), ("Ca", "m2", 1), ("Cb", "o", 1), ("Cb", "m3", 1)])
    base = {"Ca": (0, 0, "C"), "m1": (0, -G, "CH3"), "m2": (-G, 0, "CH3"), "Cb": (G, 0, "C"),
            "o": (G + .87 * d, -.5 * d, "CH2OH"), "m3": (2 * G, 0, "CH3")}
    bb = [("Ca", "Cb", 1), ("Ca", "m1", 1), ("Ca", "m2", 1), ("Cb", "o", 1), ("Cb", "m3", 1)]
    cat = (dict(base, br=(0, G, "Br")), bb + [("Ca", "br", 1)])
    prod = (dict(base, br=(0, G, "Br"), br2=(G, G, "Br")), bb + [("Ca", "br", 1), ("Cb", "br2", 1)])
    return disp_add("H_Br2", alk, ("Ca", "Cb"), cat, "Cb", (-6, -19), prod, Y="Br", nuc=(8, 76))


def m_propene_hbr():
    alk = ({"C2": (0, 0, "C"), "m": (-c, -h, "CH3"), "h2": (-c, h, "H"), "C1": (G, 0, "C"), "h1a": (G + c, -h, "H"), "h1b": (G + c, h, "H")},
           [("C1", "C2", 2), ("C2", "m", 1), ("C2", "h2", 1), ("C1", "h1a", 1), ("C1", "h1b", 1)])
    base = {"C": (0, 0, "C"), "h": (-G, 0, "H"), "m1": (0, -G, "CH3"), "m2": (G, 0, "CH3")}
    bb = [("C", "h", 1), ("C", "m1", 1), ("C", "m2", 1)]
    cat = (base, bb)
    prod = (dict(base, br=(0, G, "Br")), bb + [("C", "br", 1)])
    return disp_add("propHBr", alk, ("C1", "C2"), cat, "C", (14, -15), prod, Y="H", nuc=(18, 76))


def m_mp2_hbr():
    alk = ({"C1": (0, 0, "C"), "a": (-c, -h, "H"), "b": (-c, h, "H"), "C2": (G, 0, "C"), "m1": (G + c, -h, "CH3"), "m2": (G + c, h, "CH3")},
           [("C1", "C2", 2), ("C1", "a", 1), ("C1", "b", 1), ("C2", "m1", 1), ("C2", "m2", 1)])
    base = {"C": (0, 0, "C"), "m1": (0, -G, "CH3"), "m2": (-G, 0, "CH3"), "m3": (G, 0, "CH3")}
    bb = [("C", "m1", 1), ("C", "m2", 1), ("C", "m3", 1)]
    prod = (dict(base, br=(0, G, "Br")), bb + [("C", "br", 1)])
    return disp_add("mp2", alk, ("C1", "C2"), (base, bb), "C", (14, -15), prod, Y="H", nuc=(14, 76))


def m_c_hbr():
    alk = ({"Ca": (0, 0, "C"), "m1": (-c, -h, "CH3"), "m2": (-c, h, "CH3"), "Cb": (G, 0, "C"), "m3": (G + c, -h, "CH3"), "hh": (G + c, h, "H")},
           [("Ca", "Cb", 2), ("Ca", "m1", 1), ("Ca", "m2", 1), ("Cb", "m3", 1), ("Cb", "hh", 1)])
    base = {"Ca": (0, 0, "C"), "m1": (0, -G, "CH3"), "m2": (-G, 0, "CH3"), "Cb": (G, 0, "C"),
            "u": (G, -G, "H"), "d": (G, G, "H"), "m3": (2 * G, 0, "CH3")}
    bb = [("Ca", "Cb", 1), ("Ca", "m1", 1), ("Ca", "m2", 1), ("Cb", "u", 1), ("Cb", "d", 1), ("Cb", "m3", 1)]
    prod = (dict(base, br=(0, G, "Br")), bb + [("Ca", "br", 1)])
    return disp_add("crmech", alk, ("Cb", "Ca"), (base, bb), "Ca", (-14, -14), prod, Y="H", nuc=(-6, 76))

__all__ = ["disp_add", "m_ethene_br2", "m_h_br2", "m_propene_hbr", "m_mp2_hbr", "m_c_hbr"]
