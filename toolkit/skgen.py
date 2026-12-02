"""Generic handwritten skeletal-formula generator (zigzag main chain + branches) that also works out the
molecular formula from the drawing, so every formula written next to a drawing can be asserted.

    m = chain("pent2ene", 5, dbl={(1, 2)})
    m = chain("ket", 5, br={1: ["=O"]})                    # pentan-2-one  (branch on atom index 1)
    m = chain("acid", 4, labels={3: "OH"}, br={2: ["=O"]})  # butanoic acid
    m = chain("ald", 4, labels={3: "O"}, dbl={(2, 3)})      # butanal  (C=O drawn as end bond)
    m = chain("ester", 5, labels={2: "O"}, br={1: ["=O"]})  # ethyl ethanoate
    m.formula  -> 'C4H8O2'       str(m.html("name")) -> drawing (+ caption)
Branch kinds: "Me", "Et", "OH", "=O", "Br", "Cl", "OMe"?(no)  A branch is (kind) or (kind, 'u'|'d'|'uL'|'dL').
"""
import math, re
from ink import S, L, DX, DY, row

VAL = {"C": 4, "O": 2, "Br": 1, "Cl": 1, "N": 3}
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _elem(lab):
    return {"": "C", "OH": "O", "O": "O", "Br": "Br", "Cl": "Cl", "N": "N", "NH2": "N", "CH3": "C"}.get(lab, lab)


class Mol:
    def __init__(self, key, atoms, bonds):
        self.key, self.atoms, self.bonds = key, atoms, bonds

    # ---- formula from the drawing
    @property
    def counts(self):
        used = [0] * len(self.atoms)
        for i, j, o in self.bonds:
            used[i] += o
            used[j] += o
        cnt = {}
        for (x, y, lab), u in zip(self.atoms, used):
            e = _elem(lab)
            h = VAL[e] - u
            assert h >= 0, f"{self.key}: atom {e} over-valent"
            cnt[e] = cnt.get(e, 0) + 1
            cnt["H"] = cnt.get("H", 0) + h
        return cnt

    @property
    def formula(self):
        c = self.counts
        order = (["C"] if "C" in c else []) + ["H"] + sorted(k for k in c if k not in ("C", "H"))
        return "".join(k + (str(c[k]) if c[k] > 1 else "") for k in order if c.get(k))

    @property
    def mf(self):
        """molecular formula with unicode subscripts"""
        return self.formula.translate(SUB)

    def check(self, expect):
        assert self.formula == expect, f"{self.key}: drawing gives {self.formula}, expected {expect}"
        return self

    @property
    def nC(self):
        return self.counts.get("C", 0)

    @property
    def nH(self):
        return self.counts.get("H", 0)

    # ---- drawing
    def html(self, cap=None, scale=1.0, pad=16):
        s = S(self.key)
        s.mol([list(a) for a in self.atoms], self.bonds)
        c = f'<div class="cap">{cap}</div>' if cap else ""
        return f'<div class="mol">{s.svg(pad=pad, scale=scale)}{c}</div>'

    __call__ = html


def chain(key, n, dbl=(), labels=None, br=None, flip=False, tri=()):
    labels = labels or {}
    br = br or {}
    atoms, bonds = [], []
    for i in range(n):
        low = (i % 2 == 0) != flip
        atoms.append([i * DX, DY if low else 0.0, labels.get(i, "")])
    for i in range(n - 1):
        bonds.append((i, i + 1, 3 if (i, i + 1) in tri else 2 if (i, i + 1) in dbl else 1))
    for idx, lst in br.items():
        high = (idx % 2 == 1) != flip          # high atom: neighbours are below -> free side is up
        free = "u" if high else "d"
        for k, spec in enumerate(lst):
            kind, d = (spec, None) if isinstance(spec, str) else spec
            d = d or (free if k == 0 else ("d" if free == "u" else "u"))
            vert = d[0]
            sgn = -1 if d.endswith("L") else 1
            x, y = atoms[idx][0], atoms[idx][1]
            dy = -L if vert == "u" else L
            if kind in ("Me", "Et"):
                atoms.append([x, y + dy, ""]); bonds.append((idx, len(atoms) - 1, 1))
                if kind == "Et":
                    atoms.append([x + sgn * DX, y + dy + (-DY if vert == "u" else DY), ""]); bonds.append((len(atoms) - 2, len(atoms) - 1, 1))
            elif kind == "=O":
                atoms.append([x, y + dy, "O"]); bonds.append((idx, len(atoms) - 1, 2))
            else:                                   # OH, Br, Cl ...
                atoms.append([x, y + dy, kind]); bonds.append((idx, len(atoms) - 1, 1))
    return Mol(key, atoms, bonds)


def free(key, pts, bonds, labels=None):
    """arbitrary skeleton: pts in units of L as (x, y) with y down; bonds [(i,j[,order])]; labels {i:'OH'}"""
    labels = labels or {}
    atoms = [[x * L, y * L, labels.get(i, "")] for i, (x, y) in enumerate(pts)]
    return Mol(key, atoms, [(b[0], b[1], b[2] if len(b) > 2 else 1) for b in bonds])


def hexpts(*dirs, start=(0.0, 0.0)):
    """walk a path with directions given in degrees (screen: 0=right, 90=down, -90=up) -> points in units of L"""
    x, y = start
    pts = [(x, y)]
    for d in dirs:
        x += math.cos(math.radians(d)); y += math.sin(math.radians(d))
        pts.append((x, y))
    return pts


def path(key, dirs, dbl=(), labels=None, extra=None):
    """molecule drawn as one connected path of unit bonds (angles in degrees) + optional extra branches
    extra = [(from_index, angle, label_or_'')]  e.g. (2, -90, 'OH')."""
    pts = hexpts(*dirs)
    bonds = [(i, i + 1, 2 if (i, i + 1) in dbl else 1) for i in range(len(pts) - 1)]
    labels = dict(labels or {})
    for frm, ang, lab in (extra or []):
        x, y = pts[frm]
        pts.append((x + math.cos(math.radians(ang)), y + math.sin(math.radians(ang))))
        bonds.append((frm, len(pts) - 1, 2 if lab == "=O" else 1))
        if lab:
            labels[len(pts) - 1] = "O" if lab == "=O" else lab
    return free(key, pts, bonds, labels)


def num(*mols):
    return row(*[m.html() if isinstance(m, Mol) else m for m in mols])


def Q(stem, opts=(), fig=""):
    """question html: stem, optional figure (drawings), lettered options"""
    o = "".join(f"<p style='margin:.6mm 0 .6mm 8mm'><b>{'ABCD'[i]}</b>&nbsp;&nbsp;{t}</p>" for i, t in enumerate(opts))
    return f"<p>{stem}</p>{fig}{o}"


def lines(n=1):
    return "".join("<div style='border-bottom:1px dotted #777;height:7mm'></div>" for _ in range(n))


def annotate(m, cap=None, scale=1.0, pad=22):
    """drawing with the carbon groups written beside each vertex (CH3, CH2, CH, C) in red, to show how to count H."""
    s = S(m.key)
    atoms = [list(a) for a in m.atoms]
    s.mol(atoms, m.bonds)
    used = [0] * len(atoms)
    nb = [[] for _ in atoms]
    for i, j, o in m.bonds:
        used[i] += o; used[j] += o
        nb[i].append(j); nb[j].append(i)
    for k, (x, y, lab) in enumerate(atoms):
        if lab:
            continue
        h = 4 - used[k]
        vx = vy = 0.0
        for j in nb[k]:
            dx, dy = atoms[j][0] - x, atoms[j][1] - y
            ln = math.hypot(dx, dy) or 1
            vx += dx / ln; vy += dy / ln
        ln = math.hypot(vx, vy)
        if ln < 0.2:
            vx, vy, ln = 0.0, -1.0, 1.0
        ox, oy = -vx / ln, -vy / ln
        txt = "C" + ("H" if h == 1 else f"H{h}" if h > 1 else "")
        s.text(x + ox * 21, y + oy * 17 + 6, txt, 15, color="#c0392b")
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return f'<div class="mol">{s.svg(pad=pad, scale=scale)}{c}</div>'
