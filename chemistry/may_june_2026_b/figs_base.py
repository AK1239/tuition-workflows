"""Handwritten figures for the May/June 2026 solved paper (blue ink, red annotations, green ticks)."""
import math
from ink import S, L, DX, DY, INK, scene, row
from graphs import (axes, dline, dpath, curve_fn, boltz_f, shade, boltzmann, dip, box, circle, note, RED, GRN, GREY)
from skgen import chain, path, free, Mol

ORG = "#d9822b"
GRNF = "#3a9a4a"


def T(s, x, y, t, size=17, anchor="middle", color=INK, bold=True, sub=True):
    s.text(x, y, t, size, anchor=anchor, bold=bold, color=color, sub=sub)
    w = len(t) * size * 0.62
    x0, x1 = {"start": (x, x + w), "end": (x - w, x)}.get(anchor, (x - w / 2, x + w / 2))
    s._bb(x0, y - size, 3); s._bb(x1, y + 4, 3)


def W(t, size):
    return len(t) * size * 0.5


def ion(s, x, y, sym, ch, size=20, color=INK):
    """symbol with a superscript charge, centred on x"""
    w = W(sym, size) + W(ch, size * .6)
    x0 = x - w / 2
    T(s, x0, y, sym, size, "start", color)
    T(s, x0 + W(sym, size) + 2, y - size * .45, ch, size * .62, "start", color, sub=False)


def sup(s, x, y, base, e, size=17, color=INK, anchor="start"):
    T(s, x, y, base, size, anchor, color)
    T(s, x + W(base, size) + 1, y - size * .45, e, size * .62, "start", color, sub=False)


def tick(s, x, y, c=GRN, k=1.0):
    s.p.append(f'<path d="M{x - 9 * k:.1f} {y:.1f} L{x - 3 * k:.1f} {y + 8 * k:.1f} L{x + 11 * k:.1f} {y - 12 * k:.1f}" stroke="{c}" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    s._bb(x - 12, y - 14); s._bb(x + 14, y + 10)


def cross(s, x, y, c=RED, k=1.0):
    s.p.append(f'<path d="M{x - 8 * k:.1f} {y - 8 * k:.1f} L{x + 8 * k:.1f} {y + 8 * k:.1f} M{x + 8 * k:.1f} {y - 8 * k:.1f} L{x - 8 * k:.1f} {y + 8 * k:.1f}" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    s._bb(x - 10, y - 10); s._bb(x + 10, y + 10)


def uarrow(s, x, y, h=26, up=True, color=INK, w=2.4):
    """electron spin arrow (half-arrow look): vertical line with head"""
    y1, y2 = (y + h / 2, y - h / 2) if up else (y - h / 2, y + h / 2)
    s.line((x, y1), (x, y2), w)
    s._head((x, y1), (x, y2), 7, color)


def obox(s, x, y, ups=0, downs=0, size=34, color=INK, both=False):
    """orbital box with top-left (x,y); ups/downs arrows"""
    box(s, x, y, size, size, color, 2.0)
    n = ups + downs
    if n == 2:
        uarrow(s, x + size * .32, y + size / 2, 24, True)
        uarrow(s, x + size * .68, y + size / 2, 24, False)
    elif ups:
        uarrow(s, x + size / 2, y + size / 2, 24, True)
    elif downs:
        uarrow(s, x + size / 2, y + size / 2, 24, False)


def dot(s, x, y, r=3.0, c=INK):
    s.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>')
    s._bb(x, y, 5)


def xmark(s, x, y, c=RED, k=3.4):
    s.p.append(f'<path d="M{x - k:.1f} {y - k:.1f} L{x + k:.1f} {y + k:.1f} M{x + k:.1f} {y - k:.1f} L{x - k:.1f} {y + k:.1f}" stroke="{c}" stroke-width="1.9" fill="none" stroke-linecap="round"/>')
    s._bb(x, y, 5)


def ell(s, cx, cy, rx, ry, color=INK, w=2.0, fill="none", op=None, dash=None):
    s.ell(cx, cy, rx, ry, color, w, fill)


def soft(s, cx, cy, rx, ry, color, op=.25):
    s.p.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{color}" fill-opacity="{op}" stroke="none"/>')
    s._bb(cx - rx, cy - ry); s._bb(cx + rx, cy + ry)


def block(s, x, y, w, h, color, op=.3):
    s.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{color}" fill-opacity="{op}" stroke="none"/>')
    s._bb(x, y); s._bb(x + w, y + h)


def table(s, x, y, colw, rowh, rows, size=15, head=True, colors=None):
    """hand-drawn table. rows = list of lists of str. returns (w,h)"""
    cw = list(colw)
    tw = sum(cw); th = rowh * len(rows)
    xs = [x]
    for c in cw:
        xs.append(xs[-1] + c)
    for i in range(len(rows) + 1):
        s.line((x, y + i * rowh), (x + tw, y + i * rowh), 2.0 if i in (0, 1, len(rows)) else 1.4)
    for xx in xs:
        s.line((xx, y), (xx, y + th), 1.8)
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            col = INK
            if colors and (i, j) in colors:
                col = colors[(i, j)]
            T(s, xs[j] + cw[j] / 2, y + i * rowh + rowh / 2 + size * .33, t, size, color=col, bold=(i == 0 and head))
    return tw, th


# ======================================================================== MCQ 1
def fig_radius():
    def f(s):
        data = [("O", "2−", 8, 36), ("F", "−", 9, 31), ("Ne", "", 10, 27), ("Na", "+", 11, 22), ("Mg", "2+", 12, 18)]
        for i, (sym, ch, z, r) in enumerate(data):
            cx = 55 + i * 112
            ell(s, cx, 70, r, r, INK, 2.3, "none")
            soft(s, cx, 70, r, r, "#7fa6e6", .22)
            dot(s, cx, 70, 3.4, RED)
            T(s, cx, 142, "", 1)
            ion(s, cx, 138, sym, ch, 22)
            T(s, cx, 162, f"{z} protons", 14, bold=False)
            T(s, cx, 180, "10 e", 14, bold=False, sub=False)
            T(s, cx + 20, 174, "−", 12, bold=False, sub=False)
        s.arrow((40, 205), (560, 205), 2.4)
        T(s, 300, 230, "same 10 electrons, more and more protons  →  nucleus pulls harder", 15, color=RED)
        T(s, 300, 252, "radius gets SMALLER from O to Mg  (graph A: a falling line)", 15, color=GRN)
    return scene("f_radius", f, pad=12)


def fig_radius_graph():
    def f(s):
        axes(s, 0, 150, 220, 130, "", "radius")
        names = [("O", "2−"), ("F", "−"), ("Ne", ""), ("Na", "+"), ("Mg", "2+")]
        pts = []
        for i in range(5):
            x = 25 + i * 44
            pts.append((x, 38 + i * 21))
            dline(s, (x, 150), (x, 146), color=INK, dash=None)
            ion(s, x, 172, names[i][0], names[i][1], 14)
        dpath(s, [(25, 35), (205, 125)], INK, 2.6)
        T(s, 120, 12, "graph A", 15, color=GRN)
    return scene("f_radius_graph", f, pad=10)


# ======================================================================== MCQ 2
def fig_ie_sp():
    def f(s):
        for k, (name, p3) in enumerate((("phosphorus  3p³", (1, 1, 1)), ("sulfur  3p⁴", (2, 1, 1)))):
            x0 = 20 + k * 300
            T(s, x0 + 90, 14, name, 17)
            obox(s, x0, 36, 1, 1)
            T(s, x0 + 17, 90, "3s", 13, bold=False)
            for j, n in enumerate(p3):
                obox(s, x0 + 56 + j * 38, 36, 1, 1) if n == 2 else obox(s, x0 + 56 + j * 38, 36, 1, 0)
            T(s, x0 + 111, 90, "3p", 13, bold=False)
        T(s, 500, 40, "this e⁻ is repelled", 14, "start", RED)
        T(s, 500, 60, "by its partner e⁻", 14, "start", RED)
        T(s, 500, 80, "→ easier to remove", 14, "start", RED)
        T(s, 20, 120, "all single: no e⁻–e⁻ repulsion", 14, "start", GRN, bold=False)
        T(s, 320, 120, "paired in ONE orbital: extra repulsion", 14, "start", RED, bold=False)
        T(s, 300, 160, "→ S has the LOWER first ionisation energy", 17, color=GRN)
    return scene("f_iesp", f, pad=14)


# ======================================================================== MCQ 3
def fig_mass():
    def f(s):
        T(s, 5, 20, "Ar(Mg) = 24.3     Ar(Cl) = 35.5", 17, "start")
        T(s, 5, 55, "MgCl2 :  1 × Mg  +  2 × Cl", 17, "start")
        T(s, 5, 90, "relative formula mass  =  24.3 + (2 × 35.5)", 17, "start")
        s.line((5, 100), (355, 100), 2.0)
        T(s, 5, 128, "                                   =  95.3", 19, "start", GRN)
        # ionic lattice sketch
        for i in range(4):
            for j in range(3):
                cx, cy = 430 + i * 34, 30 + j * 34
                plus = (i + j) % 2 == 0
                ell(s, cx, cy, 11 if plus else 14, 11 if plus else 14, RED if plus else INK, 2.0, "none")
                T(s, cx, cy + 5, "+" if plus else "−", 14, color=RED if plus else INK, sub=False)
        T(s, 480, 140, "ionic lattice → use “formula mass”", 13, bold=False)
    return scene("f_mass", f, pad=12)


# ======================================================================== MCQ 4
def fig_gas():
    def f(s):
        gases = [("A", "17 g NH3", "17 / 17", 1.0, 17, 17), ("B", "4 g He", "4 / 4", 1.0, 4, 4), ("C", "4 g H2", "4 / 2", 2.0, 4, 2), ("D", "35.5 g Cl2", "35.5 / 71", 0.5, 35.5, 71)]
        for i, (L_, nm, calc, n, m, mr) in enumerate(gases):
            x = 20 + i * 130
            h = 70 * n
            col = "#ffd2cc" if L_ == "D" else "#cfe0f7"
            block(s, x, 150 - h, 84, h, "#e05a47" if L_ == "D" else "#5b8fd9", .28)
            box(s, x, 150 - h, 84, h, RED if L_ == "D" else INK, 2.2)
            T(s, x + 42, 150 - h / 2 + 6, f"{n:g} mol", 18, color=RED if L_ == "D" else INK)
            T(s, x + 42, 176, nm, 15)
            T(s, x + 42, 196, "n = " + calc, 14, bold=False)
        T(s, 25, 0, "same T and pressure:  volume ∝ moles   (n = mass ÷ Mr)", 15, "start", RED)
        T(s, 270, 232, "D has the fewest moles  →  the smallest volume", 17, color=GRN)
    return scene("f_gas", f, pad=12)


# ======================================================================== MCQ 6
def _lat_metal(s, x, y):
    for i in range(4):
        for j in range(4):
            cx, cy = x + i * 26, y + j * 26
            ell(s, cx, cy, 8, 8, RED, 1.8, "none")
            T(s, cx, cy + 4, "+", 11, color=RED, sub=False)
    r = s.r
    for k in range(18):
        dot(s, x - 8 + r.uniform(0, 88), y - 8 + r.uniform(0, 88), 2.2, INK)


def _lat_simple(s, x, y):
    for i in range(3):
        for j in range(3):
            cx, cy = x + i * 36, y + j * 32
            ell(s, cx, cy, 7, 7, INK, 1.9, "none"); ell(s, cx + 15, cy, 7, 7, INK, 1.9, "none")
            s.line((cx + 7, cy), (cx + 8, cy), 2.2)
    for i in range(2):
        for j in range(3):
            dline(s, (x + 24 + i * 36, y + j * 32), (x + 29 + i * 36, y + j * 32), color=RED, w=1.6, dash="2 3")


def _lat_ionic(s, x, y):
    for i in range(4):
        for j in range(4):
            cx, cy = x + i * 26, y + j * 26
            plus = (i + j) % 2 == 0
            ell(s, cx, cy, 8 if plus else 10, 8 if plus else 10, RED if plus else INK, 1.9, "none")
            T(s, cx, cy + 4, "+" if plus else "−", 12, color=RED if plus else INK, sub=False)


def _lat_giant(s, x, y):
    pts = {}
    for i in range(4):
        for j in range(4):
            pts[(i, j)] = (x + i * 26 + (13 if j % 2 else 0), y + j * 24)
    for (i, j), p in pts.items():
        if (i + 1, j) in pts:
            s.line(p, pts[(i + 1, j)], 2.0)
        if (i, j + 1) in pts:
            s.line(p, pts[(i, j + 1)], 2.0)
        if j % 2 and (i + 1, j + 1) in pts:
            s.line(p, pts[(i + 1, j + 1)], 2.0)
        if j % 2 == 0 and (i - 1, j + 1) in pts:
            s.line(p, pts[(i - 1, j + 1)], 2.0)
    for p in pts.values():
        dot(s, p[0], p[1], 3.2)


def fig_structures():
    def f(s):
        items = [("A", "metallic", "64 °C · reacts · conducts solid", _lat_metal), ("B", "simple molecular", "113 °C · insoluble · poor", _lat_simple),
                 ("C", "ionic", "767 °C · soluble", _lat_ionic), ("D", "giant molecular", "1600 °C · insoluble · poor", _lat_giant)]
        for i, (L_, nm, info, fn) in enumerate(items):
            x = 30 + i * 190
            fn(s, x, 30)
            ok = L_ == "B"
            T(s, x + 40, 168, f"{L_}  {nm}", 17, color=GRN if ok else INK)
            T(s, x + 40, 188, info, 11, bold=False)
            if ok:
                box(s, x - 24, 4, 170, 212, GRN, 2.4)
                T(s, x + 40, 6, "", 1)
        T(s, 380, 240, "weak forces BETWEEN molecules → low mp; no charged particles → poor conductor", 14, color=GRN)
    return scene("f_struct", f, pad=14)


# ======================================================================== MCQ 8
def fig_endo():
    def f(s):
        axes(s, 0, 190, 330, 190, "", "enthalpy, H")
        s.line((40, 160), (160, 160), 2.6)
        s.line((200, 60), (320, 60), 2.6)
        T(s, 100, 182, "C(s) + CO2(g)", 15)
        T(s, 260, 50, "2CO(g)", 15)
        dline(s, (160, 160), (200, 60), color=GREY, dash="3 4")
        s.arrow((180, 150), (180, 70), 2.6)
        T(s, 212, 112, "ΔH = +172 kJ/mol", 16, "start", RED)
        T(s, 212, 132, "products are HIGHER in energy", 13, "start", bold=False)
        # heat in
        s.curly((60, 90), (110, 150), bend=-18, color=GRN) if False else None
        T(s, 120, 30, "heat flows IN from the surroundings", 15, color=GRN)
        T(s, 120, 12, "( ΔH positive = ENDOTHERMIC )", 14, bold=False)
    return scene("f_endo", f, pad=14)


# ======================================================================== MCQ 9
def fig_hess():
    def f(s):
        yE, y1, y2 = 30, 30 + 594 * 0.2, 30 + 790 * 0.2
        axes(s, 0, 225, 440, 215, "", "enthalpy, H")
        s.line((40, yE), (190, yE), 2.6); T(s, 115, yE - 8, "2S + 3O2", 16)
        s.line((280, y1), (420, y1), 2.6); T(s, 350, y1 - 8, "2SO2 + O2", 16)
        s.line((40, y2), (190, y2), 2.6); T(s, 115, y2 + 20, "2SO3", 16)
        s.arrow((80, yE + 4), (80, y2 - 4), 2.4)
        T(s, 92, (yE + y2) / 2, "2 × (−395)", 15, "start"); T(s, 92, (yE + y2) / 2 + 20, "= −790", 15, "start", GRN)
        s.arrow((330, yE + 4), (330, y1 - 4), 2.4)
        T(s, 342, (yE + y1) / 2, "2 × (−297)", 15, "start"); T(s, 342, (yE + y1) / 2 + 20, "= −594", 15, "start", GRN)
        dline(s, (190, y1), (280, y1), color=GREY, dash="3 4")
        s.arrow((250, y1 + 4), (250, y2 - 4), 2.6, ) if False else None
        s.arrow((220, y1 + 3), (150, y2 - 3), 2.6)
        T(s, 230, y1 + 40, "ΔH = −790 − (−594)", 16, "start", RED)
        T(s, 230, y1 + 62, "= −196 kJ/mol", 18, "start", RED)
        T(s, 260, 238, "2SO2 + O2 → 2SO3 :  products − reactants", 14, bold=False)
    return scene("f_hess", f, pad=14)


# ======================================================================== MCQ 10
def fig_dichromate():
    def f(s):
        T(s, 5, 15, "Cr2O7", 22, "start"); T(s, 82, 6, "2−", 14, "start", sub=False)
        T(s, 5, 50, "2 × Cr  =  2 × (+6) = +12", 16, "start")
        T(s, 5, 75, "7 × O   =  7 × (−2) = −14", 16, "start")
        s.line((5, 84), (220, 84), 2)
        T(s, 5, 108, "sum  =  −2  = charge on the ion", 16, "start", RED)
        T(s, 5, 130, "(not zero: zero only for a neutral species)", 13, "start", bold=False)
        # tubes
        for k, (col, nm) in enumerate(((ORG, "orange: Cr(+6)"), (GRNF, "green: Cr3+ (+3)"))):
            x = 290 + k * 120
            s.line((x, 10), (x, 90), 2.2); s.line((x + 44, 10), (x + 44, 90), 2.2)
            s.curly((x, 90), (x + 44, 90), bend=-26) if False else None
            dpath(s, [(x, 90), (x + 6, 104), (x + 22, 108), (x + 38, 104), (x + 44, 90)], INK, 2.2)
            block(s, x + 2, 45, 40, 50, col, .55)
            T(s, x + 22, 132, nm, 13, bold=False)
        s.arrow((345, 62), (395, 62), 2.4)
        T(s, 370, 40, "+ 6e⁻", 14, color=RED, sub=False)
        T(s, 5, 160, "Cr2O7²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H2O", 17, "start", GRN)
        T(s, 5, 184, "gains electrons  =  REDUCED  =  it is the OXIDISING AGENT", 16, "start", RED)
    return scene("f_dichromate", f, pad=14)


# ======================================================================== MCQ 11
def fig_redox11():
    def f(s):
        T(s, 5, 20, "N :", 19, "start")
        T(s, 40, 20, "+5", 19, "start", ORG); s.arrow((75, 14), (150, 14), 2.4); T(s, 112, 2, "gains 3e⁻", 13, color=RED, sub=False); T(s, 160, 20, "+2", 19, "start", ORG)
        T(s, 205, 20, "(HNO3 → NO)", 14, "start", bold=False)
        T(s, 5, 65, "As :", 19, "start")
        T(s, 48, 65, "+3", 19, "start", ORG); s.arrow((83, 59), (158, 59), 2.4); T(s, 120, 47, "loses 2e⁻", 13, color=RED, sub=False); T(s, 168, 65, "+5", 19, "start", ORG)
        T(s, 213, 65, "(H3AsO3 → H3AsO4)", 14, "start", bold=False)
        T(s, 5, 105, "electrons gained = electrons lost :   x × 3 = y × 2", 16, "start")
        T(s, 5, 130, "smallest whole numbers:  x = 2 , y = 3   (3 × 2 = 2 × 3 = 6e⁻)", 16, "start", RED)
        s.line((5, 145), (480, 145), 2)
        T(s, 5, 175, "2HNO3 + 3H3AsO3 → 2NO + 3H3AsO4 + H2O", 20, "start", GRN)
        T(s, 5, 232, "check H: 2 + 9 = 11 = 9 + 2 ✓      check O: 6 + 9 = 15 = 2 + 12 + 1 ✓", 13, "start", bold=False)
    return scene("f_redox11", f, pad=14)


# ======================================================================== MCQ 12
def fig_ice():
    def f(s):
        rows = [["", "2NO2", "2NO", "O2"], ["start (mol)", "0.75", "0", "0"], ["change", "−0.44", "+0.44", "+0.22"],
                ["equilibrium (mol)", "0.31", "0.44", "0.22"], ["conc (÷ 9.80 dm³)", "0.0316", "0.0449", "0.0225"]]
        table(s, 0, 0, [150, 100, 100, 100], 34, rows, 16, colors={(3, 1): RED, (3, 2): RED, (3, 3): RED, (2, 3): GRN})
        T(s, 5, 205, "O2 at equilibrium: 7.04 g ÷ 32.0 = 0.22 mol   →   NO formed = 2 × 0.22 = 0.44", 14, "start", GRN, bold=False)
        T(s, 5, 228, "NO2 used = 0.44  →  left = 0.75 − 0.44 = 0.31 mol", 14, "start", GRN, bold=False)
        T(s, 5, 262, "Kc = [NO]² [O2]", 20, "start")
        s.line((130, 272), (300, 272), 2)
        T(s, 5, 290, "", 1)
        T(s, 205, 292, "[NO2]²", 20)
        T(s, 5, 335, "   = (0.0449)² × 0.0225", 18, "start"); s.line((196, 345), (335, 345), 2); T(s, 264, 366, "(0.0316)²", 18)
        T(s, 5, 400, "   = 0.0452  mol/dm³", 22, "start", RED)
        T(s, 330, 400, "→  B", 22, "start", GRN)
    return scene("f_ice", f, pad=14)


# ======================================================================== MCQ 13
def fig_ph():
    def f(s):
        axes(s, 0, 230, 360, 230, "volume of acid added", "")
        T(s, -40, 120, "pH", 17, sub=False)
        for v in (14, 7, 0):
            y = 230 - v * 15
            s.line((-3, y), (5, y), 1.8)
            T(s, -14, y + 5, str(v), 13, "end", bold=False)
        dline(s, (0, 125), (352, 125), color=GREY)
        dpath(s, [(5, 22), (60, 25), (110, 30), (140, 38), (156, 60), (162, 95), (166, 125), (172, 140), (200, 148), (270, 152), (345, 154)], INK, 3.0)
        dpath(s, [(5, 22), (60, 25), (120, 30), (155, 38), (160, 100), (164, 190), (175, 214), (240, 222), (345, 224)], GREY, 2.0, "5 4")
        T(s, 250, 206, "strong acid curve (C)", 12, color=GREY, bold=False, anchor="start")
        T(s, 190, 14, "starts ≈ pH 13–14 (strong alkali)", 13, color=GRN, anchor="start")
        T(s, 190, 176, "ends ≈ pH 4–5: excess WEAK acid", 13, color=GRN, anchor="start")
        T(s, 180, 98, "steep drop through pH 7", 13, color=RED, anchor="start")
    return scene("f_ph", f, pad=16)


# ======================================================================== MCQ 14
def fig_vessels():
    def f(s):
        # small hot vessel
        box(s, 0, 20, 110, 90, INK, 2.4)
        r = s.r
        pts = [(r.uniform(8, 102), r.uniform(28, 102)) for _ in range(22)]
        for x, y in pts:
            dot(s, x, y, 3.2, RED)
        T(s, 55, 132, "small vessel, 500 K", 14)
        T(s, 55, 150, "particles crowded + fast", 12, bold=False)
        s.arrow((130, 65), (205, 65), 2.6)
        T(s, 168, 48, "move to", 13, bold=False)
        # large cold vessel
        box(s, 225, 0, 220, 150, INK, 2.4)
        pts = [(r.uniform(236, 436), r.uniform(10, 140)) for _ in range(22)]
        for x, y in pts:
            dot(s, x, y, 3.2, "#3a6fd0")
        T(s, 335, 172, "much larger vessel, 300 K", 14)
        T(s, 335, 190, "particles spread out + slower", 12, bold=False)
        T(s, 5, 226, "lower concentration  AND  lower temperature", 15, "start", RED)
        T(s, 5, 250, "→ fewer collisions, fewer with E ≥ Ea  → BOTH rates decrease", 15, "start", GRN)
        T(s, 5, 274, "(a sealed vessel: equilibrium re-establishes; its position can’t be predicted)", 13, "start", bold=False)
    return scene("f_vessels", f, pad=14)


# ======================================================================== MCQ 15
def fig_boltz():
    def f(s):
        x0, y0, w, h = 10, 200, 360, 170
        boltzmann(s, x0, y0, w, h, temps=(.16, .24), ea=(0.58,), colors=[INK, RED], ylab="number of molecules", xlab="energy", labels=[], ea_labels=[(0.58, "Ea", INK)])
        f1, f2 = boltz_f(.16, .16), boltz_f(.24, .16)
        shade(s, f1, lambda t: 0, .58, .97, x0, y0, w, h, GREY, .45)
        shade(s, f2, lambda t: 0, .58, .97, x0, y0, w, h, RED, .35)
        T(s, 70, 40, "lower T", 15, "start"); T(s, 190, 60, "higher T", 15, "start", RED)
        s.curly((95, 26), (62, 26), bend=0) if False else None
        note(s, 205, 112, "P : lower & moves right", 13, RED, "start")
        s.arrow((210, 130), (230, 100) , 2.0) if False else None
        note(s, 345, 150, "", 1)
        T(s, 400, 120, "more area", 14, "start", RED, bold=False)
        T(s, 400, 138, "beyond Ea:", 14, "start", RED, bold=False)
        T(s, 400, 156, "MORE molecules", 14, "start", RED, bold=False)
        T(s, 400, 174, "with E > Ea", 14, "start", RED, bold=False)
        T(s, 190, 258, "total area stays the same (same number of molecules)", 13, bold=False)
    return scene("f_boltz", f, pad=14)


# ======================================================================== MCQ 16
def fig_cards():
    def f(s):
        cards = [("1", "N2 + O2 → 2NO", "NO is neutral, not basic", False), ("2", "NaOH + NH4Cl → NaCl + H2O + NH3", "NH3 gas: basic and very soluble", True),
                 ("3", "NH3 + HNO3 → NH4NO3", "a salt: no gas is made", False), ("4", "2SO2 + O2 → 2SO3", "SO3 is acidic", False)]
        for i, (n, eq, res, ok) in enumerate(cards):
            x = (i % 2) * 300
            y = (i // 2) * 105
            box(s, x, y, 280, 90, GRN if ok else INK, 2.6 if ok else 1.8)
            T(s, x + 16, y + 24, n, 20, "start", RED)
            T(s, x + 140, y + 32, eq, 12 if i == 1 else 15)
            T(s, x + 140, y + 62, res, 14, color=GRN if ok else INK, bold=False)
            (tick if ok else cross)(s, x + 256, y + 70)
        T(s, 290, 232, "only reaction 2  →  answer D", 18, color=GRN)
    return scene("f_cards", f, pad=14)


# ======================================================================== MCQ 17 / 18
def fig_mp3():
    def f(s):
        data = [("Na", 98), ("Mg", 650), ("Al", 660), ("Si", 1410), ("P", 44), ("S", 115), ("Cl", -101), ("Ar", -189)]
        base, sc = 170, 0.1
        axes(s, 0, base, 410, 155, "", "mp / °C")
        for i, (nm, v) in enumerate(data):
            x = 25 + i * 48
            hh = v * sc
            col = {"Al": GRN, "Na": INK}.get(nm, "#5b8fd9")
            if hh >= 0:
                block(s, x, base - hh, 30, hh, "#5b8fd9" if nm not in ("Al", "Na") else (GRNF if nm == "Al" else "#e0a030"), .45)
                box(s, x, base - hh, 30, hh, INK, 1.8)
            else:
                block(s, x, base, 30, -hh, "#5b8fd9", .35)
                box(s, x, base, 30, -hh, INK, 1.8)
            T(s, x + 15, 214, nm, 16)
            T(s, x + 15, (base - hh - 6) if hh >= 0 else (base - hh + 14), str(v), 11, bold=False, sub=False)
        s.line((0, base), (410, base), 1.8)
        T(s, 300, 30, "Si highest: giant covalent", 14, "start", GRN)
        T(s, 5, 242, "Al (660) > Na (98): more delocalised e⁻ per atom + smaller, more highly charged ion", 13, "start", GRN, bold=False)
        T(s, 5, 262, "NaCl (801) ionic lattice  >  AlCl3 (sublimes ≈180): simple molecules", 13, "start", GRN, bold=False)
    return scene("f_mp3", f, pad=14)


def fig_giant_si():
    def f(s):
        pts = {}
        for i in range(5):
            for j in range(4):
                pts[(i, j)] = (i * 44 + (22 if j % 2 else 0), j * 38)
        for (i, j), p in pts.items():
            for q in ((i + 1, j),):
                if q in pts:
                    s.line(p, pts[q], 2.2)
            if j % 2 == 0:
                for q in ((i, j + 1), (i - 1, j + 1)):
                    if q in pts:
                        s.line(p, pts[q], 2.2)
            else:
                for q in ((i, j + 1), (i + 1, j + 1)):
                    if q in pts:
                        s.line(p, pts[q], 2.2)
        for p in pts.values():
            ell(s, p[0], p[1], 8, 8, INK, 1.8, "none"); T(s, p[0], p[1] + 4, "Si", 9, sub=False)
        T(s, 100, 150, "each Si joined to 4 others by strong covalent bonds", 14, color=GRN)
        T(s, 100, 172, "→ a huge network: melting means breaking MANY bonds", 14, color=RED)
        # centre atom
        T(s, 270, 55, "×4", 16, "start", RED)
    return scene("f_giant", f, pad=14)


# ======================================================================== MCQ 26
def _fmt(m):
    return m.html()


def fig_empirical():
    diol = chain("e_diol", 4, br={1: ["OH"], 2: ["OH"]}).check("C4H10O2")
    ethanol = chain("e_eth", 3, labels={2: "OH"}).check("C2H6O")
    metmeth = chain("e_mm", 3, labels={1: "O"}, br={0: ["=O"]}).check("C2H4O2")
    prop = chain("e_prop", 4, labels={3: "OH"}, br={2: ["=O"]}).check("C3H6O2")
    return diol, ethanol, metmeth, prop


# ======================================================================== MCQ 27
def fig_ethers():
    X = chain("x_x", 6, labels={3: "O"}).check("C5H12O")
    A = chain("x_a", 6, labels={5: "OH"}).check("C5H12O")
    B = chain("x_b", 5, br={3: ["OH"]}).check("C5H12O")
    C = chain("x_c", 5, br={2: ["OH"]}).check("C5H12O")
    D = chain("x_d", 5, labels={3: "O"}, br={2: ["Me"]}).check("C5H12O")
    return X, A, B, C, D


def fig_chiral():
    """B with chiral C and its four different groups"""
    def f(s):
        cx, cy = 150, 60
        ell(s, cx, cy, 20, 20, RED, 2.4, "none")
        T(s, cx, cy + 6, "C*", 20, color=RED)
        s.line((cx, cy - 20), (cx, cy - 55), 2.4); T(s, cx, cy - 62, "OH", 18)
        s.line((cx - 18, cy + 8), (cx - 60, cy + 30), 2.4); T(s, cx - 75, cy + 42, "H", 18)
        s.line((cx + 18, cy + 8), (cx + 60, cy + 30), 2.4); T(s, cx + 95, cy + 42, "CH3", 18)
        s.line((cx + 6, cy + 20), (cx + 6, cy + 60), 2.4); T(s, cx + 6, cy + 82, "CH2CH2CH3", 16)
        T(s, 10, 160, "4 DIFFERENT groups: OH, H, CH3, C3H7", 15, "start", GRN)
        T(s, 10, 182, "→ chiral centre → optical isomers (mirror images)", 15, "start", GRN)
    return scene("f_chiral", f, pad=12)


# ======================================================================== MCQ 30
def fig_z():
    Z = path("z_z", [-30, 30, -30, 30, -30, 30], dbl={(1, 2), (5, 6)}, extra=[(2, 90, "")]).check("C8H14")
    P = path("z_p", [-30, 30, -30, 30, -30, 30], extra=[(2, 90, ""), (2, -90, "Br"), (5, -90, "Br")]).check("C8H16Br2")
    return Z, P


def fig_markov():
    def f(s):
        T(s, 5, 15, "adding H–Br: H goes to the C with MORE H’s already", 15, "start", RED)
        T(s, 5, 40, "Br ends up on the MORE substituted carbon (more stable carbocation)", 15, "start", RED)
        T(s, 5, 80, "tertiary (3°)  >  secondary (2°)  >  primary (1°)", 17, "start", GRN)
        T(s, 5, 105, "3 alkyl groups push e⁻ in (+I) → most stable cation", 14, "start", bold=False)
        T(s, 5, 140, "C=C(CH3)… end → Br on the C that carries CH3  (tertiary)", 14, "start")
        T(s, 5, 162, "CH2=CH… end    → Br on CH  (secondary), CH3 on the other", 14, "start")
        T(s, 5, 192, "so: 2 × HBr → one tertiary C–Br AND one secondary C–Br  →  A", 17, "start", GRN)
    return scene("f_markov", f, pad=12)
