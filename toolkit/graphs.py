"""Handwritten-style graph / diagram helpers built on ink.S (blue ink, red annotations).

All helpers take an ink.S instance first.  SVG y grows downwards, so every helper that
takes an origin (x0, y0) draws UP from y0.
"""
import math
from ink import S, INK

RED = "#c0392b"
GRN = "#1e7a3a"
GREY = "#7d89b0"


def dpath(s, pts, color=INK, w=2.3, dash=None, fill="none", close=False, op=None):
    r = s.r
    P = [(x + r.uniform(-.5, .5), y + r.uniform(-.5, .5)) for x, y in pts]
    if len(P) < 3:
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in P)
    else:
        d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"
        for i in range(1, len(P) - 1):
            mx, my = (P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2
            d += f" Q{P[i][0]:.1f} {P[i][1]:.1f} {mx:.1f} {my:.1f}"
        d += f" L{P[-1][0]:.1f} {P[-1][1]:.1f}"
    if close:
        d += " Z"
    da = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' fill-opacity="{op}"' if op else ""
    s.p.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{o} stroke-linecap="round" stroke-linejoin="round"{da}/>')
    for x, y in pts:
        s._bb(x, y, 4)


def dline(s, p, q, color=INK, w=1.6, dash="5 4"):
    s.p.append(f'<path d="M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f}" stroke="{color}" stroke-width="{w}" fill="none" stroke-dasharray="{dash}" stroke-linecap="round"/>')
    s._bb(*p); s._bb(*q)


def axes(s, x0, y0, w, h, xl="", yl="", color=INK, xdy=24):
    s.arrow((x0, y0), (x0, y0 - h))
    s.arrow((x0, y0), (x0 + w, y0))
    if xl:
        s.text(x0 + w / 2, y0 + xdy, xl, 16, bold=False, sub=True)
    if yl:
        # rotated y label
        x, y = x0 - 14, y0 - h / 2
        s.p.append(f'<text transform="translate({x:.1f} {y:.1f}) rotate(-90)" text-anchor="middle" font-size="16" '
                   f'font-family="Bradley Hand, Noteworthy, cursive" fill="{color}">{yl}</text>')
        s._bb(x - 16, y - 50); s._bb(x + 4, y + 50)


def tag(s, x, y, t, size=15, color=INK, anchor="middle", bold=True):
    s.text(x, y, t, size, anchor=anchor, bold=bold, color=color)


def curve_fn(s, f, x0, y0, w, h, n=40, color=INK, wd=2.3, dash=None, t0=0.0, t1=1.0):
    """plot y=f(t), t in [t0,t1], f in [0,1] -> pixel box (x0,y0) bottom-left, width w, height h."""
    pts = []
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        pts.append((x0 + w * t, y0 - h * f(t)))
    dpath(s, pts, color, wd, dash)
    return pts


def boltz_f(p, ref=.18):
    """area-normalised Maxwell-Boltzmann-like curve, peak at t=p; scaled so the peak at t=ref is ~0.95."""
    k = 0.95 * math.e * ref
    return lambda t: (t / (p * p)) * math.exp(-t / p) * k


def shade(s, f_hi, f_lo, ta, tb, x0, y0, w, h, color=RED, op=.28, n=14):
    up = [(x0 + w * (ta + (tb - ta) * i / n), y0 - h * f_hi(ta + (tb - ta) * i / n)) for i in range(n + 1)]
    dn = [(x0 + w * (tb - (tb - ta) * i / n), y0 - h * f_lo(tb - (tb - ta) * i / n)) for i in range(n + 1)]
    pts = up + dn
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    s.p.append(f'<path d="{d}" fill="{color}" fill-opacity="{op}" stroke="none"/>')


def boltzmann(s, x0, y0, w=260, h=150, temps=(.18,), ea=(0.55,), labels=(), ea_labels=(), colors=None, shade_ea=None, ylab="number of molecules", xlab="energy", dashes=None):
    """Boltzmann plot. temps = peak positions (smaller = lower T). ea = list of t positions of activation energy lines."""
    axes(s, x0, y0, w, h, xlab, ylab, xdy=(42 if ea_labels else 24))
    colors = colors or [INK] * len(temps)
    dashes = dashes or [None] * len(temps)
    fs = []
    for p, c, d in zip(temps, colors, dashes):
        g = boltz_f(p, min(temps))
        fs.append(g)
        curve_fn(s, g, x0, y0, w, h, 50, c, 2.4, d, 0.0, 0.98)
    for k, e in enumerate(ea):
        top = max(g(e) for g in fs) * h + 14
        dline(s, (x0 + w * e, y0), (x0 + w * e, y0 - top), color=GREY)
    for (x, y, t, c) in labels:
        tag(s, x0 + x, y0 - y, t, 15, c)
    for (e, t, c) in ea_labels:
        tag(s, x0 + w * e, y0 + 17, t, 13, c)
    return fs


def pathway(s, x0, y0, w=260, h=150, r=0.35, p=0.70, e_top=0.80, steps=1, color=INK, dash=None, ylab="enthalpy", lab=True):
    """simple one-hump reaction profile.  r,p = reactant / product level (0..1 of h); e_top = peak height."""
    pts = [(x0 + 8, y0 - h * r), (x0 + w * .25, y0 - h * r), (x0 + w * .38, y0 - h * (r + (e_top - r) * .75)),
           (x0 + w * .5, y0 - h * e_top), (x0 + w * .62, y0 - h * (p + (e_top - p) * .75)),
           (x0 + w * .75, y0 - h * p), (x0 + w - 8, y0 - h * p)]
    dpath(s, pts, color, 2.4, dash)
    return pts


def mol_row(s, items, y, gap=70, x0=0):
    """items: list of (label, optional colour)"""
    for i, it in enumerate(items):
        s.text(x0 + i * gap, y, it, 20)


def dip(s, p, q, color=RED, w=2.4):
    """dipole-moment arrow with crossed tail (from delta+ at p to delta- at q)."""
    s.line(p, q, w)
    (x1, y1), (x2, y2) = p, q
    ang = math.atan2(y2 - y1, x2 - x1)
    s.p.append(f'<path d="M{x1 - 5 * math.sin(ang):.1f} {y1 + 5 * math.cos(ang):.1f} L{x1 + 5 * math.sin(ang):.1f} {y1 - 5 * math.cos(ang):.1f}" '
               f'stroke="{color}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    s._head(p, q, 9, color)


def box(s, x, y, w, h, color=INK, wd=2.0, fill="none"):
    if fill != "none":
        s.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="none"/>')
    for p, q in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)), ((x + w, y + h), (x, y + h)), ((x, y + h), (x, y))):
        s.line(p, q, wd)


def circle(s, cx, cy, r, color=INK, w=2.0, fill="none", op=None, dash=None):
    s.ell(cx, cy, r, r, color, w, fill)


def note(s, x, y, t, size=15, color=RED, anchor="middle"):
    s.text(x, y, t, size, anchor=anchor, bold=True, color=color)
    w = len(t) * size * .55
    if anchor == "start":
        s._bb(x + w, y, 4)
    elif anchor == "end":
        s._bb(x - w, y, 4)
