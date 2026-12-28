#!/usr/bin/env python3
"""Solved reaction scheme from propene (Akil's sheet). Run: python3 chemistry/schemes/propene/build.py"""
import os, random, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "toolkit"))
import build as B                                  # noqa
from render import CSS                             # noqa

INK, PENCIL = "#1b2a6b", "#555"
random.seed(7)
j = lambda a=1.6: random.uniform(-a, a)


def fmt(t):
    """digits after a letter or ')' are subscripts; ^x is a superscript. Each shift is undone explicitly."""
    toks = re.findall(r"\^.|(?<=[A-Za-z\)])\d+|[^\^]+?(?=\^|(?<=[A-Za-z\)])\d|$)", t)
    out, cur = "", 0
    for k in toks:
        if k.startswith("^"):
            tgt, txt, fs = -8, k[1], "72%"
        elif k.isdigit():
            tgt, txt, fs = 6, k, "72%"
        else:
            tgt, txt, fs = 0, k, "100%"
        out += f"<tspan dy='{tgt - cur}' font-size='{fs}'>{txt}</tspan>"
        cur = tgt
    return out + (f"<tspan dy='{-cur}'> </tspan>" if cur else "")


def box(cx, cy, w, h, formula, name, fs=26, nfs=17):
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    d = ""
    for i in range(4):
        (a, b), (c, e) = pts[i], pts[(i + 1) % 4]
        d += f"<path d='M{a+j():.1f},{b+j():.1f} L{c+j():.1f},{e+j():.1f}' stroke='{PENCIL}' stroke-width='2' fill='none' stroke-linecap='round'/>"
    lines = formula if isinstance(formula, list) else [formula]
    n = len(lines)
    y = cy - (6 if name else 0) - (n - 1) * fs * 0.45
    out = d
    for i, ln in enumerate(lines):
        out += f"<text x='{cx}' y='{y + i * fs * 0.95:.1f}' text-anchor='middle' class='ink' font-size='{fs}'>{fmt(ln)}</text>"
    if name:
        out += f"<text x='{cx}' y='{cy + h / 2 - 11}' text-anchor='middle' class='nm' font-size='{nfs}'>{name}</text>"
    return out


def arrow(x1, y1, x2, y2):
    import math
    mx, my = (x1 + x2) / 2 + j(2), (y1 + y2) / 2 + j(2)
    a = math.atan2(y2 - y1, x2 - x1)
    hx = [(x2 - 15 * math.cos(a - .42), y2 - 15 * math.sin(a - .42)), (x2 - 15 * math.cos(a + .42), y2 - 15 * math.sin(a + .42))]
    return (f"<path d='M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}' stroke='{PENCIL}' stroke-width='2.4' fill='none' stroke-linecap='round'/>"
            f"<path d='M{hx[0][0]:.1f},{hx[0][1]:.1f} L{x2:.1f},{y2:.1f} L{hx[1][0]:.1f},{hx[1][1]:.1f}' stroke='{PENCIL}' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")


def lab(x, y, lines, anchor="middle"):
    return "".join(f"<text x='{x}' y='{y + i * 21}' text-anchor='{anchor}' class='rg'>{fmt(t)}</text>" for i, t in enumerate(lines))


W = 190
s = ""
# ----- centre column: propene, 2-bromopropane, nitrile -----
s += box(500, 700, 200, 62, "CH3CH=CH2", "propene (start)", 27)
s += box(500, 520, W, 74, "CH3CHBrCH3", "2-bromopropane")
s += box(500, 330, W, 74, "(CH3)2CHCN", "2-methylpropanenitrile")
s += arrow(500, 669, 500, 559) + lab(540, 625, ["HBr"], "start")
s += arrow(500, 483, 500, 369) + lab(540, 425, ["KCN (alcoholic)"], "start")
# ----- nitrile -> acid (left), amine (right) -----
s += box(150, 330, W, 74, "(CH3)2CHCOOH", "2-methylpropanoic acid")
s += arrow(403, 330, 247, 330) + lab(325, 288, ["H2SO4 (dilute)", "heat"])
s += box(835, 330, 230, 74, "(CH3)2CHCH2NH2", "2-methylpropylamine", 24)
s += arrow(597, 330, 718, 330) + lab(658, 312, ["LiAlH4 (heat)"])
# ----- acid -> ester -> salt / acid -----
s += box(150, 545, 235, 74, "(CH3)2CHCOOCH2CH3", "ethyl 2-methylpropanoate", 22)
s += arrow(150, 369, 150, 506) + lab(165, 425, ["CH3CH2OH / H^+", "(heat)"], "start")
s += box(105, 780, 205, 74, "(CH3)2CHCOO^-Na^+", "sodium 2-methylpropanoate", 22, 15)
s += arrow(120, 584, 105, 741) + lab(100, 660, ["NaOH", "(heat)"], "end")
s += box(335, 780, 190, 74, "(CH3)2CHCOOH", "+ ethanol", 25)
s += arrow(190, 584, 300, 741) + lab(262, 650, ["H2SO4", "(heat)"], "start")
# ----- propene -> propan-1-ol -----
s += box(500, 920, W, 74, "CH3CH2CH2OH", "propan-1-ol (minor)")
s += arrow(500, 731, 500, 881) + lab(540, 800, ["H2O / H3PO4", "(minor product)"], "start")
# oxidation and DNPH (right)
s += box(850, 920, 190, 74, "CH3CH2CHO", "propanal")
s += arrow(597, 920, 753, 920) + lab(675, 868, ["K2Cr2O7 / H^+", "(heat + distil)"])
s += box(845, 1135, 230, 100, ["CH3CH2CH=N-NH-", "C6H3(NO2)2"], "orange ppt (2,4-DNPH derivative)", 22, 14)
s += arrow(850, 959, 850, 1083) + lab(870, 1015, ["2,4-DNPH"], "start")
# ester with ethanoic acid
s += box(595, 1130, 240, 74, "CH3COOCH2CH2CH3", "propyl ethanoate", 22)
s += arrow(540, 959, 570, 1091) + lab(580, 1010, ["CH3COOH / H^+", "(heat)"], "start")
# chloride, amine, back to alcohol
s += box(300, 1130, 190, 74, "CH3CH2CH2Cl", "1-chloropropane")
s += arrow(430, 953, 330, 1091) + lab(345, 1010, ["PCl5"], "end")
s += box(85, 1130, 160, 74, "CH3CH2CH2NH2", "propylamine", 20)
s += arrow(204, 1130, 168, 1130)
s += lab(186, 1050, ["NH3", "(alcoholic)"])
s += box(300, 1320, 190, 74, "CH3CH2CH2OH", "propan-1-ol")
s += arrow(300, 1169, 300, 1281) + lab(318, 1232, ["NaOH (aq)"], "start")

html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}
body{{margin:0}} h1{{font-size:17pt;margin:0 0 2mm;color:#1b2a6b}} .sub{{font-size:10pt;color:#444;margin-bottom:3mm}}
.ink{{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;fill:{INK}}}
.nm{{font-family:'Bradley Hand','Noteworthy',cursive;fill:#555}}
.rg{{font-family:'Gill Sans MT','Gill Sans',sans-serif;font-size:21px;fill:#111}}
svg{{width:100%;height:auto;display:block;margin:0 auto}}
</style></head><body><h1>Reaction scheme from propene: solution</h1>
<div class='sub'>Boxes completed in blue; reagents as given on the question sheet.</div>
<svg viewBox='0 250 1000 1130' xmlns='http://www.w3.org/2000/svg'>{s}</svg></body></html>"""
open(os.path.join(HERE, "_build.html"), "w").write(html)
pdf = os.path.join(HERE, "_build.pdf")
B.to_pdf(os.path.join(HERE, "_build.html"), pdf)
print(B.check(pdf, None)); print(B.preview(pdf, os.path.join(HERE, "_preview.png")))
out = os.path.join(B.ROOT, "output", "Chemistry", "Organic Chemistry", "Propene reaction scheme - Solution.pdf")
os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copy(pdf, out); print(out)
