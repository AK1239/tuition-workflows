"""Handwritten-style chemistry drawing toolkit (SVG). INK blue pen, wobbly lines."""
import math, random, hashlib, re

L = 36.0
DX, DY = 0.866 * L, 0.5 * L
INK = "#1b2a6b"
FONT = "Bradley Hand, Noteworthy, cursive"


def _rng(key):
    return random.Random(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))


class S:
    def __init__(self, key):
        self.r = _rng(key)
        self.p = []
        self.minx = self.miny = 1e9
        self.maxx = self.maxy = -1e9

    def _bb(self, x, y, m=6):
        self.minx = min(self.minx, x - m); self.maxx = max(self.maxx, x + m)
        self.miny = min(self.miny, y - m); self.maxy = max(self.maxy, y + m)

    # ---- primitives
    def line(self, p, q, w=2.3):
        r = self.r
        (x1, y1), (x2, y2) = p, q
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        ux, uy = dx / ln, dy / ln
        nx, ny = -uy, ux
        a = r.uniform(-1.0, 1.6); b = r.uniform(-1.0, 1.6)
        sx, sy = x1 - ux * a + r.uniform(-.7, .7), y1 - uy * a + r.uniform(-.7, .7)
        ex, ey = x2 + ux * b + r.uniform(-.7, .7), y2 + uy * b + r.uniform(-.7, .7)
        c1, c2 = r.uniform(-1.3, 1.3), r.uniform(-1.3, 1.3)
        m1 = (sx + (ex - sx) * .33 + nx * c1, sy + (ey - sy) * .33 + ny * c1)
        m2 = (sx + (ex - sx) * .66 + nx * c2, sy + (ey - sy) * .66 + ny * c2)
        self.p.append(f'<path d="M{sx:.1f} {sy:.1f} C{m1[0]:.1f} {m1[1]:.1f} {m2[0]:.1f} {m2[1]:.1f} {ex:.1f} {ey:.1f}" '
                      f'stroke="{INK}" stroke-width="{w + r.uniform(-.3, .3):.2f}" fill="none" stroke-linecap="round"/>')
        self._bb(x1, y1); self._bb(x2, y2)

    def text(self, x, y, s, size=20, anchor="middle", bold=True, color=INK, sub=True):
        t = s
        if sub:
            t = re.sub(r"(?<=[A-Za-z\)])(\d)", r"<tspan font-size='%d' dy='4'>\1</tspan><tspan dy='-4'></tspan>" % int(size * .6), s)
        t = t.replace("^+", "<tspan font-size='%d' dy='-8'>+</tspan>" % int(size * .7)).replace("^-", "<tspan font-size='%d' dy='-8'>−</tspan>" % int(size * .8))
        t = t.replace("d+", "δ+").replace("d-", "δ−") if s in ("d+", "d-") else t
        self.p.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
                      f'font-family="{FONT}" font-weight="{"bold" if bold else "normal"}" fill="{color}">{t}</text>')
        w = len(s) * size * .5
        self._bb(x - w / 2, y - size, 4); self._bb(x + w / 2, y + 4, 4)

    def arrow(self, p, q, w=2.4):
        self.line(p, q, w)
        self._head(p, q)

    def _head(self, p, q, size=9, color=INK):
        (x1, y1), (x2, y2) = p, q
        ang = math.atan2(y2 - y1, x2 - x1)
        a1, a2 = ang + math.radians(150), ang - math.radians(150)
        pts = [(x2 + size * math.cos(a1), y2 + size * math.sin(a1)), (x2, y2), (x2 + size * math.cos(a2), y2 + size * math.sin(a2))]
        self.p.append(f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} L{pts[1][0]:.1f} {pts[1][1]:.1f} L{pts[2][0]:.1f} {pts[2][1]:.1f}" '
                      f'stroke="{color}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

    def curly(self, p, q, bend=28, color="#c0392b"):
        """curved (curly) arrow from p to q; bend = sideways offset of control point (+/-)."""
        (x1, y1), (x2, y2) = p, q
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        cx, cy = mx - dy / ln * bend, my + dx / ln * bend
        r = self.r
        self.p.append(f'<path d="M{x1:.1f} {y1:.1f} Q{cx + r.uniform(-1, 1):.1f} {cy + r.uniform(-1, 1):.1f} {x2:.1f} {y2:.1f}" '
                      f'stroke="{color}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
        t = (x2 - cx, y2 - cy)
        self._head((x2 - t[0] * .2, y2 - t[1] * .2), (x2, y2), 8, color)
        self._bb(cx, cy, 4); self._bb(x1, y1, 4); self._bb(x2, y2, 4)

    def dots(self, x, y, n=2, horizontal=True, gap=6, color=INK):
        for i in range(n):
            off = (i - (n - 1) / 2) * gap
            cx, cy = (x + off, y) if horizontal else (x, y + off)
            self.p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.9" fill="{color}"/>')
        self._bb(x, y, 8)

    def mol(self, atoms, bonds, ox=0, oy=0):
        """draw skeletal/displayed molecule; atoms [x,y,label]; returns translated atom list."""
        out = [[a[0] + ox, a[1] + oy, a[2]] for a in atoms]
        for i, j, o in bonds:
            (x1, y1, l1), (x2, y2, l2) = out[i], out[j]
            dx, dy = x2 - x1, y2 - y1
            ln = math.hypot(dx, dy)
            ux, uy = dx / ln, dy / ln
            sh = lambda lab: (0.0 if not lab else (9.0 + 6.5 * (len(lab) - 1) if lab not in ("C",) else 9.0))
            a = (x1 + ux * sh(l1), y1 + uy * sh(l1))
            b = (x2 - ux * sh(l2), y2 - uy * sh(l2))
            if o == 1:
                self.line(a, b)
            elif o == 3:
                nx, ny = -uy, ux
                for s in (-4, 0, 4):
                    self.line((a[0] + nx * s, a[1] + ny * s), (b[0] + nx * s, b[1] + ny * s))
            else:
                nx, ny = -uy, ux
                if abs(dx) < 1e-6:
                    for s in (-3.8, 3.8):
                        self.line((a[0] + s, a[1]), (b[0] + s, b[1]))
                elif abs(dy) < 1e-6 and (l1 or l2):
                    for s in (-3.8, 3.8):
                        self.line((a[0], a[1] + s), (b[0], b[1] + s))
                else:
                    if ny < 0: nx, ny = -nx, -ny
                    self.line(a, b)
                    off = 7.8
                    self.line((a[0] + nx * off + ux * 5, a[1] + ny * off + uy * 5), (b[0] + nx * off - ux * 5, b[1] + ny * off - uy * 5))
        for x, y, lab in out:
            if lab:
                self.text(x, y + 6.5, lab, 20)
        return out

    def svg(self, pad=14, scale=1.0, minw=0):
        w = self.maxx - self.minx + 2 * pad
        h = self.maxy - self.miny + 2 * pad
        vx, vy = self.minx - pad, self.miny - pad
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{max(w, minw) * scale:.0f}" height="{h * scale:.0f}" '
                f'viewBox="{vx:.0f} {vy:.0f} {max(w, minw):.0f} {h:.0f}">' + "".join(self.p) + '</svg>')


def build(n, doubles=(), labels=None, subs=None, flip=False):
    """zigzag skeletal chain; atoms [x,y,label], bonds (i,j,order). subs {idx:[(dir,kind,order)]} dir u/d."""
    labels = labels or {}
    subs = subs or {}
    atoms, bonds = [], []
    for i in range(n):
        low = (i % 2 == 0) != flip
        atoms.append([i * DX, DY if low else 0.0, labels.get(i, "")])
    for i in range(n - 1):
        bonds.append((i, i + 1, 2 if (i, i + 1) in doubles else 1))
    for idx, lst in subs.items():
        for d, kind, order in lst:
            x, y = atoms[idx][0], atoms[idx][1]
            atoms.append([x, y + (-L if d == "u" else L), "" if kind == "C" else kind])
            bonds.append((idx, len(atoms) - 1, order))
    return atoms, bonds


def skel(key, n, doubles=(), labels=None, subs=None, caption=None, scale=1.0, flip=False, pad=22):
    s = S(key)
    a, b = build(n, doubles, labels, subs, flip)
    s.mol(a, b)
    cap = f'<div class="cap">{caption}</div>' if caption else ''
    return f'<div class="mol">{s.svg(pad=pad, scale=scale)}{cap}</div>'


def custom(key, fn, caption=None, scale=1.0, pad=14):
    s = S(key)
    fn(s)
    cap = f'<div class="cap">{caption}</div>' if caption else ''
    return f'<div class="mol">{s.svg(pad=pad, scale=scale)}{cap}</div>'


def row(*mols):
    return '<div class="molrow">' + "".join(mols) + '</div>'


def scene(key, fn, scale=1.0, pad=14, cls="scene"):
    s = S(key)
    fn(s)
    return f'<div class="{cls}">{s.svg(pad=pad, scale=scale)}</div>'


# ---- extra primitives
def _wedge(self, p, q, w=7):
    (x1, y1), (x2, y2) = p, q
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy) or 1
    nx, ny = -dy / ln, dx / ln
    self.p.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2 + nx * w / 2:.1f} {y2 + ny * w / 2:.1f} L{x2 - nx * w / 2:.1f} {y2 - ny * w / 2:.1f} Z" fill="{INK}" stroke="{INK}" stroke-width="1" stroke-linejoin="round"/>')
    self._bb(x1, y1); self._bb(x2, y2)


def _dash(self, p, q, n=6):
    (x1, y1), (x2, y2) = p, q
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy) or 1
    nx, ny = -dy / ln, dx / ln
    for i in range(1, n + 1):
        t = i / (n + 1)
        w = 1 + 5 * t
        cx, cy = x1 + dx * t, y1 + dy * t
        self.line((cx - nx * w / 2, cy - ny * w / 2), (cx + nx * w / 2, cy + ny * w / 2), 1.8)
    self._bb(x1, y1); self._bb(x2, y2)


def _ell(self, cx, cy, rx, ry, color=INK, w=2.0, fill="none", rot=0):
    r = self.r
    pts = []
    for k in range(0, 37):
        a = 2 * math.pi * k / 36 + r.uniform(-.03, .03)
        x, y = rx * math.cos(a), ry * math.sin(a)
        xr = x * math.cos(rot) - y * math.sin(rot)
        yr = x * math.sin(rot) + y * math.cos(rot)
        pts.append((cx + xr + r.uniform(-.8, .8), cy + yr + r.uniform(-.8, .8)))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    self.p.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round"/>')
    self._bb(cx - rx, cy - ry); self._bb(cx + rx, cy + ry)


S.wedge = _wedge
S.dash = _dash
S.ell = _ell
