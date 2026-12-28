"""Drawing kit for the organic notes: molecules (labels + trimmed bonds), skeletal formulas, curly arrows, boxes."""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from svgkit import svg, line, arrow, rect, dot, NAVY, RED, GRN, GREY   # noqa: E402,F401

BLU, INK = "#1f5fbf", "#111"
MINT, SAND, ROSE, SKY, LEMON, LILAC = "#e8f6ec", "#fff4e0", "#fdeaea", "#eef2fa", "#fff3b0", "#f1eafb"
HAL = "#1e7a3a"          # halogens
NIT = "#1f5fbf"          # nitrogen


def text(x, y, t, color=INK, anchor="middle", size=14, bold=False, italic=False):
    # a digit that follows a letter/bracket is a subscript; others are plain (protected with \u2060)
    t = "".join(q if q.startswith(("^{", "_{")) else re.sub(r"(?<![A-Za-z\)\]\d])(\d+)", lambda m: "\ue000" + m.group(1) + "\ue001", q)
                for q in re.split(r"([\^_]\{[^}]*\})", t))
    parts = re.split(r"(\ue000\d+\ue001)", t)
    body, cur = "", 0
    for p in parts:
        if p.startswith("\ue000"):
            body += f'<tspan dy="{-cur}">{p[1:-1]}</tspan>' if cur else p[1:-1]
            cur = 0
            continue
        for k in re.findall(r"\^\{[^}]*\}|_\{[^}]*\}|(?<=[A-Za-z\)\]])\d+|[^\^_\d]+|.", p):
            tgt, q = (-6, k[2:-1]) if k.startswith("^{") else (4, k[2:-1]) if k.startswith("_{") else (4, k) if k.isdigit() else (0, k)
            if tgt or cur:
                body += f'<tspan dy="{tgt-cur}"' + (' font-size="72%"' if tgt else "") + f">{q}</tspan>"
            else:
                body += q
            cur = tgt
    w = ' font-weight="bold"' if bold else ""
    i = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{w}{i} xml:space="preserve">{body}</text>'


T = text


def B(x, y, t, **kw):
    kw.setdefault("bold", True)
    return text(x, y, t, **kw)


def box(x, y, w, h, lines, fill=SKY, stroke=NAVY, size=14, color=INK):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>']
    top = y + h / 2 - (len(lines) - 1) * (size * .62) + size * .35
    for i, t in enumerate(lines):
        o.append(text(x + w / 2, top + i * size * 1.24, t, color if i == 0 else "#333", size=size if i == 0 else size - 1.8, bold=i == 0))
    return "".join(o)


def panel(x, y, w, h, fill="#f7f9fd", stroke="#c9d3ea"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'


def curl(x1, y1, cx, cy, x2, y2, color=RED, w=2.1):
    a = math.atan2(y2 - cy, x2 - cx)
    h = 9
    p = [(x2, y2), (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)), (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))]
    ex, ey = x2 - 5 * math.cos(a), y2 - 5 * math.sin(a)
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {ex:.1f} {ey:.1f}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            + '<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in p) + f' Z" fill="{color}"/>')


def fish(x1, y1, cx, cy, x2, y2, color=RED, w=2.1, side=1):
    """half-headed (one-electron) arrow."""
    a = math.atan2(y2 - cy, x2 - cx)
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            + line(x2, y2, round(x2 - 10 * math.cos(a + side * .5), 1), round(y2 - 10 * math.sin(a + side * .5), 1), color, w))


def lp(x, y, horiz=True, color=INK):
    return dot(x - 3.5, y, 1.9, color) + dot(x + 3.5, y, 1.9, color) if horiz else dot(x, y - 3.5, 1.9, color) + dot(x, y + 3.5, 1.9, color)


def wedge(x1, y1, x2, y2, w=8, color=INK):
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
    return f'<path d="M{x1:.1f} {y1:.1f} L{x2+nx:.1f} {y2+ny:.1f} L{x2-nx:.1f} {y2-ny:.1f} Z" fill="{color}"/>'


def dashes(x1, y1, x2, y2, n=6, w=8):
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a), math.cos(a)
    o = []
    for i in range(1, n + 1):
        t = i / n
        x, y, h = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, w * t / 2
        o.append(line(round(x + nx * h, 1), round(y + ny * h, 1), round(x - nx * h, 1), round(y - ny * h, 1), INK, 1.6))
    return "".join(o)


def _width(lab, size):
    n = re.sub(r"\^\{([^}]*)\}|_\{([^}]*)\}", "", lab)
    return sum(size * (.42 if ch.isdigit() else .3 if ch in "Il=()" else .72) for ch in n)


COL = {"O": RED, "N": NIT, "Cl": HAL, "Br": HAL, "I": HAL, "X": HAL}


def mol(atoms, bonds, size=17, w=1.8, color=None):
    """atoms: {key: (x, y, label)}; label '' = skeletal corner. The bonded atom sits at (x, y):
    'CH3' puts the C there and runs right; '<H3C' ends there and runs left; '|OH' is centred.
    bonds: (a, b) or (a, b, 2|3|'w'|'d'|'part'|'in') -- 'in' = double bond with the second line on the inside (skeletal)."""
    o = []

    def trim(k, other):
        x, y, lab = atoms[k][:3]
        X, Y = atoms[other][:2]
        d = math.hypot(X - x, Y - y) or 1
        ux, uy = (X - x) / d, (Y - y) / d
        if not lab:
            r = 0
        else:
            r = size * .62
            body = lab.lstrip("<|")
            if (len(re.sub(r"\^\{.*?\}", "", body)) > 1) and ((ux > .3 and not lab.startswith("<")) or (ux < -.3 and lab.startswith("<"))) and abs(uy) < .75:
                r = _width(body, size) - size * .2      # leaving through the long side of the label
        return x + ux * r, y + uy * r
    for b in bonds:
        a, c, order = (*b, 1)[:3]
        (x1, y1), (x2, y2) = trim(a, c), trim(c, a)
        t = math.atan2(y2 - y1, x2 - x1)
        nx, ny = -math.sin(t), math.cos(t)
        ln = lambda k, s=0: line(round(x1 + nx * k + math.cos(t) * s, 1), round(y1 + ny * k + math.sin(t) * s, 1), round(x2 + nx * k - math.cos(t) * s, 1), round(y2 + ny * k - math.sin(t) * s, 1), INK, w)
        if order == 1:
            o.append(ln(0))
        elif order == 2:
            o.append(ln(3) + ln(-3))
        elif order == 3:
            o.append(ln(0) + ln(4.2) + ln(-4.2))
        elif order == "in":
            o.append(ln(0) + ln(5.5, 4))
        elif order == "in-":
            o.append(ln(0) + ln(-5.5, 4))
        elif order == "w":
            o.append(wedge(x1, y1, x2, y2))
        elif order == "d":
            o.append(dashes(x1, y1, x2, y2))
        elif order == "part":
            o.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), INK, w, "4 4"))
    for k, a in atoms.items():
        x, y, lab = a[:3]
        if not lab:
            continue
        first = re.match(r"[<|]?(Cl|Br|[A-Z])", lab)
        body = lab.lstrip("<|")
        el = first.group(1) if first else ""
        if lab.startswith("<"):
            m = re.findall(r"Cl|Br|[A-Z]", re.sub(r"\^\{.*?\}", "", body))
            el = m[-1] if m else ""
        col = a[3] if len(a) > 3 else COL.get(el, INK)
        if lab.startswith("|"):
            o.append(text(x, y + size * .35, body, col, size=size, bold=True))
        elif lab.startswith("<"):
            o.append(text(x + size * .36, y + size * .35, body, col, "end", size, True))
        elif len(body) == 1:
            o.append(text(x, y + size * .35, body, col, size=size, bold=True))
        else:
            o.append(text(x - size * .36, y + size * .35, body, col, "start", size, True))
    return "".join(o)


def skel(spec, x=0, y=0, dx=24, dy=14, size=15, up=False):
    """skeletal formula from a short spec: list of main-chain labels ('' = corner) plus branches/doubles.
    spec = dict(n=4, lab={3:'OH'}, dbl=[(0,1)], br={1:['=O', 'OH']}); returns (svg, width, height, points)."""
    n = spec["n"]
    pts = [(x + i * dx, y + (0 if (i % 2 == 1) ^ up else dy)) for i in range(n)]
    at = {i: (*pts[i], spec.get("lab", {}).get(i, "")) for i in range(n)}
    bd = []
    dbl = {tuple(d) for d in spec.get("dbl", [])}
    trp = {tuple(d) for d in spec.get("trp", [])}
    for i in range(n - 1):
        lab_end = at[i + 1][2] or at[i][2]
        if (i, i + 1) in trp:
            bd.append((i, i + 1, 3))
        elif (i, i + 1) in dbl:
            bd.append((i, i + 1, 2 if lab_end else ("in" if (pts[i + 1][1] < pts[i][1]) else "in-")))
        else:
            bd.append((i, i + 1))
    for i, bs in spec.get("br", {}).items():
        upw = pts[i][1] == min(p[1] for p in pts)
        s = -1 if upw else 1
        offs = [(0, s * 25)] if len(bs) == 1 else [(-13, s * 22), (13, s * 22)]
        for j, (b, (ox, oy)) in enumerate(zip(bs, offs)):
            k = f"b{i}{j}"
            o2 = b.startswith("=")
            at[k] = (pts[i][0] + ox, pts[i][1] + oy, b.lstrip("=").replace("Me", ""))
            bd.append((i, k, 2 if o2 else 1))
    return mol(at, bd, size, 1.7)


def isk(spec, w=None, h=58, y=None, **kw):
    """inline skeletal formula for tables."""
    n = spec["n"]
    last = spec.get("lab", {}).get(n - 1, "")
    W = w or 16 + (n - 1) * 24 + max(10, _width(last, 15))
    first = spec.get("lab", {}).get(0, "")
    yy = y if y is not None else (30 if spec.get("br") else 20)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="isk" viewBox="0 0 {W:.0f} {h}" width="{W:.0f}" height="{h}" font-family="Gill Sans">'
            + skel(spec, 9 + (8 if first else 0), yy, **kw) + "</svg>")


def ring(cx, cy, n=6, r=26, start=90):
    return [(cx + r * math.cos(math.radians(start + 360 * i / n)), cy - r * math.sin(math.radians(start + 360 * i / n))) for i in range(n)]


def poly(pts):
    return '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'


def tube(x, y, fill, lab, ppt=None, lab2="", h=82):
    o = [f'<path d="M{x} {y} L{x} {y+h} A17 17 0 0 0 {x+34} {y+h} L{x+34} {y}" fill="none" stroke="#111" stroke-width="1.8"/>',
         f'<path d="M{x+2} {y+34} L{x+2} {y+h} A15 15 0 0 0 {x+32} {y+h} L{x+32} {y+34} Z" fill="{fill}" opacity="0.85"/>']
    if ppt:
        o.append("".join(f'<circle cx="{x + 7 + (i*7) % 21}" cy="{y + h - 5 + (i*5) % 17}" r="3.4" fill="{ppt}" stroke="#777" stroke-width=".5"/>' for i in range(11)))
    o.append(text(x + 17, y + h + 34, lab, size=12.5, bold=bool(lab2)))
    if lab2:
        o.append(text(x + 17, y + h + 50, lab2, size=12))
    return "".join(o)


def spoke(x1, y1, x2, y2):
    return arrow(x1, y1, x2, y2, NAVY, 2)
