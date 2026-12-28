#!/usr/bin/env python3
"""Organic cheatcode (propene hub), single-page diagram + table: blank and answers PDFs.
(The two-page version is build_2page.py.)  Run: python3 chemistry/schemes/cheatcode/build.py"""
import math, os, random, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "toolkit"))
import build as B                                  # noqa
from render import CSS                             # noqa

INK, PENCIL = "#1b2a6b", "#555"
random.seed(11)
j = lambda a=1.5: random.uniform(-a, a)


def fmt(t):
    toks = re.findall(r"\^.|(?<=[A-Za-z\)])\d+|[^\^]+?(?=\^|(?<=[A-Za-z\)])\d|$)", t)
    out, cur = "", 0
    for k in toks:
        tgt, txt, fs = (-8, k[1], "72%") if k.startswith("^") else (6, k, "72%") if k.isdigit() else (0, k, "100%")
        out += f"<tspan dy='{tgt - cur}' font-size='{fs}'>{txt}</tspan>"
        cur = tgt
    return out + (f"<tspan dy='{-cur}'> </tspan>" if cur else "")


def hfmt(t):
    t = re.sub(r"(?<=[A-Za-z\)])(\d+)", r"<sub>\1</sub>", t)
    return re.sub(r"\^(.)", r"<sup>\1</sup>", t)


# id: (cx, cy, w, h, formula lines, name, letter, given?)   (x values are stretched by S below)
N = {
 "propene": (800, 400, 210, 66, ["CH3CH=CH2"], "propene (start)", None, True),
 "A": (800, 240, 210, 74, ["CH3CHBrCH3"], "2-bromopropane", "A", False),
 "cl2p": (1250, 90, 210, 74, ["CH3CHClCH3"], "2-chloropropane", None, True),
 "H": (880, 90, 190, 74, ["CH3CH(OH)CH3"], "propan-2-ol", "H", False),
 "ket": (520, 90, 190, 74, ["CH3COCH3"], "propanone", None, True),
 "I": (180, 90, 230, 74, ["(CH3)2C(OH)CN"], "2-hydroxy-2-methylpropanenitrile", "I", False),
 "p2ol": (1250, 400, 200, 74, ["CH3CH(OH)CH3"], "propan-2-ol", None, True),
 "ace": (190, 400, 190, 66, ["CH3COOH"], "ethanoic acid", None, True),
 "E": (190, 240, 220, 74, ["CH3COO^-Na^+"], "sodium ethanoate", "E", False),
 "diol": (330, 580, 220, 74, ["CH3CH(OH)CH2OH"], "propane-1,2-diol", None, True),
 "F": (330, 740, 170, 74, ["CH3COCOOH"], "2-oxopropanoic acid", "F", False),
 "G": (100, 740, 170, 80, ["CHI3 (yellow ppt)"], "+ HOCH2COO^-Na^+", "G", False),
 "K": (100, 900, 170, 74, ["CH3COCOO^-Na^+"], "sodium 2-oxopropanoate", "K", False),
 "propane": (800, 570, 190, 66, ["CH3CH2CH3"], "propane", None, True),
 "cl1": (800, 740, 170, 66, ["CH3CH2CH2Cl"], "1-chloropropane", None, True),
 "nit": (545, 740, 180, 66, ["CH3CH2CH2CN"], "butanenitrile", None, True),
 "pair": (800, 900, 600, 66, ["CH3CH2CH2COOH  +  CH3CH2CH2OH"], "butanoic acid + propan-1-ol", None, True),
 "J": (310, 900, 190, 74, ["CH3CH2CH2CH2OH"], "butan-1-ol", "J", False),
 "Bx": (700, 1050, 310, 74, ["CH3CH2CH2COOCH2CH2CH3"], "propyl butanoate", "B", False),
 "C": (1060, 1040, 270, 88, ["CH3CH2CH2COOH +", "CH3CH2CH2OH"], "butanoic acid + propan-1-ol", "C", False),
 "D": (1060, 1150, 270, 88, ["CH3CH2CH2COO^-Na^+ +", "CH3CH2CH2OH"], "sodium butanoate + propan-1-ol", "D", False),
 "cl2": (1250, 720, 190, 66, ["CH3CH2CH2Cl"], "1-chloropropane", None, True),
 "amine": (1250, 550, 190, 66, ["CH3CH2CH2NH2"], "propylamine", None, True),
 "pr2": (1250, 880, 190, 66, ["CH3CH=CH2"], "propene", None, True),
 "pr3": (1330, 1040, 170, 66, ["CH3CH=CH2"], "propene", None, True),
}
# num, (x1,y1,x2,y2), label offset (dx,dy), short label ("|" = new line), type, full reagents, from, to
R = [
 (1, (800, 367, 800, 277), (22, 0), "HBr(g)", "Electrophilic addition", "HBr(g), room temperature", "propene", "A"),
 (2, (905, 372, 1175, 122), (20, 14), "HCl(g)", "Electrophilic addition", "HCl(g), room temperature", "propene", "CH3CHClCH3"),
 (24, (905, 400, 1150, 400), (0, -30), "H2O(g) / H3PO4,|300 °C, 60 atm", "Electrophilic addition (hydration)", "H2O(g) with H3PO4 catalyst, 300 °C, 60 atm", "propene", "CH3CH(OH)CH3"),
 (12, (695, 400, 290, 400), (0, -30), "hot conc. acidified KMnO4", "Oxidative cleavage (oxidation)", "hot, concentrated acidified KMnO4 (also gives CO2)", "propene", "CH3COOH"),
 (13, (190, 367, 190, 277), (-22, 0), "Na2CO3(aq)", "Acid–carbonate (neutralisation)", "Na2CO3(aq), room temperature (CO2 fizzes)", "CH3COOH", "E"),
 (14, (730, 424, 440, 560), (-10, 42), "cold dil. acidified KMnO4", "Oxidation (to a diol)", "cold, dilute acidified KMnO4 (purple → colourless)", "propene", "CH3CH(OH)CH2OH"),
 (15, (330, 614, 330, 706), (22, -4), "K2Cr2O7 / H^+,|excess, reflux", "Oxidation (primary → acid, secondary → ketone)", "excess acidified K2Cr2O7 (orange → green), heat under reflux", "CH3CH(OH)CH2OH", "F"),
 (16, (250, 610, 140, 706), (-22, -4), "I2(aq), NaOH(aq)|warm", "Oxidation: tri-iodomethane (iodoform) reaction", "I2(aq) + NaOH(aq), warm (yellow ppt of CHI3)", "CH3CH(OH)CH2OH", "G"),
 (25, (275, 774, 120, 862), (-20, 0), "Na2CO3(aq)", "Acid–carbonate (neutralisation)", "Na2CO3(aq), room temperature (CO2 fizzes)", "F", "K"),
 (4, (800, 433, 800, 537), (22, 0), "H2 / Ni, heat", "Addition (hydrogenation) / reduction", "H2(g), Ni catalyst, about 150 °C", "propene", "CH3CH2CH3"),
 (5, (800, 603, 800, 707), (22, 0), "Cl2, UV light", "Free-radical substitution", "Cl2(g), UV light", "CH3CH2CH3", "CH3CH2CH2Cl"),
 (7, (715, 740, 635, 740), (0, -40), "KCN in ethanol,|reflux", "Nucleophilic substitution", "KCN dissolved in ethanol, heat under reflux", "CH3CH2CH2Cl", "CH3CH2CH2CN"),
 (6, (840, 774, 930, 866), (24, 0), "NaOH(aq), reflux", "Nucleophilic substitution (hydrolysis)", "NaOH(aq), heat under reflux", "CH3CH2CH2Cl", "CH3CH2CH2OH"),
 (8, (545, 774, 620, 866), (-24, 0), "dil. H2SO4, reflux", "Acid hydrolysis of a nitrile", "dilute H2SO4 (or HCl), heat under reflux", "CH3CH2CH2CN", "CH3CH2CH2COOH"),
 (22, (500, 900, 405, 900), (0, -44), "LiAlH4, dry ether", "Reduction", "LiAlH4 in dry ether", "CH3CH2CH2COOH", "J"),
 (9, (700, 932, 700, 1014), (22, 0), "conc. H2SO4, heat", "Esterification (condensation)", "conc. H2SO4 catalyst, heat", "CH3CH2CH2COOH + CH3CH2CH2OH", "B"),
 (10, (855, 1050, 925, 1045), (0, -34), "dil. acid,|reflux", "Acid hydrolysis of an ester", "dilute H2SO4 (or HCl), heat under reflux", "B", "C"),
 (11, (820, 1084, 925, 1128), (-24, 18), "NaOH(aq), reflux", "Alkaline hydrolysis of an ester", "NaOH(aq), heat under reflux", "B", "D"),
 (17, (1145, 90, 980, 90), (0, -34), "NaOH(aq), reflux", "Nucleophilic substitution (hydrolysis)", "NaOH(aq), heat under reflux", "CH3CHClCH3", "H"),
 (26, (785, 90, 620, 90), (0, -34), "K2Cr2O7 / H^+, reflux", "Oxidation (secondary alcohol → ketone)", "acidified K2Cr2O7, heat under reflux", "H", "CH3COCH3"),
 (18, (425, 90, 300, 90), (0, -34), "KCN / HCN", "Nucleophilic addition", "KCN with a little HCN, room temperature", "CH3COCH3", "I"),
 (19, (1010, 868, 1160, 758), (-18, -10), "PCl5", "Nucleophilic substitution (OH replaced by Cl)", "PCl5, room temperature (or SOCl2)", "CH3CH2CH2OH", "CH3CH2CH2Cl"),
 (23, (1250, 687, 1250, 587), (22, 0), "excess NH3 in|ethanol, sealed|tube, heat", "Nucleophilic substitution", "excess NH3 dissolved in ethanol, heat in a sealed tube", "CH3CH2CH2Cl", "CH3CH2CH2NH2"),
 (20, (1250, 754, 1250, 845), (22, 0), "NaOH in ethanol,|heat", "Elimination", "NaOH in ethanol, heat under reflux", "CH3CH2CH2Cl", "CH3CH=CH2"),
 (21, (1100, 925, 1255, 1005), (26, -24), "conc. H2SO4, 170 °C", "Elimination (dehydration)", "conc. H2SO4 (or H3PO4), heat to about 170 °C", "CH3CH2CH2OH", "CH3CH=CH2"),
]
# reagents already written on Akil's original sheet: they stay on the blank version (they are the clues)
GIVEN = {1: "HBr(g)", 4: "H2 / Ni", 10: "acid|hydrolysis", 11: "alkali hydrolysis", 13: "Na2CO3", 15: "[O]", 16: "I2(aq), alkaline",
         17: "NaOH(aq)", 18: "KCN / HCN", 22: "[H]", 26: "[O]"}
LET = {"A": "CH3CHBrCH3 (2-bromopropane)", "E": "CH3COO^-Na^+ (sodium ethanoate)", "F": "CH3COCOOH (2-oxopropanoic acid)",
       "G": "CHI3 (yellow ppt) + HOCH2COO^-Na^+", "K": "CH3COCOO^-Na^+ (sodium 2-oxopropanoate)",
       "B": "CH3CH2CH2COOCH2CH2CH3 (propyl butanoate)", "C": "CH3CH2CH2COOH + CH3CH2CH2OH",
       "D": "CH3CH2CH2COO^-Na^+ + CH3CH2CH2OH", "H": "CH3CH(OH)CH3 (propan-2-ol)", "I": "(CH3)2C(OH)CN (hydroxynitrile)",
       "J": "CH3CH2CH2CH2OH (butan-1-ol)"}
S = 1.28
N = {k: (v[0] * S, v[1], v[2] * S, *v[3:]) for k, v in N.items()}
R = [(r[0], (r[1][0] * S, r[1][1], r[1][2] * S, r[1][3]), *r[2:]) for r in R]
# close the gap left by the missing reaction 3
REN = lambda n: n - 1 if n >= 4 else n
R = [(REN(r[0]), *r[1:]) for r in R]
GIVEN = {REN(k): v for k, v in GIVEN.items()}
GIVEN[24] = "Na2CO3"  # helper hint added for F -> K


def box(cid, answers):
    cx, cy, w, h, lines, name, letter, given = N[cid]
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    o = ""
    for i in range(4):
        (a, b), (c, e) = pts[i], pts[(i + 1) % 4]
        o += f"<path d='M{a+j():.1f},{b+j():.1f} L{c+j():.1f},{e+j():.1f}' stroke='{PENCIL}' stroke-width='2' fill='none' stroke-linecap='round'/>"
    if letter:
        o += (f"<circle cx='{x0:.0f}' cy='{y0:.0f}' r='15' fill='#fff' stroke='{INK}' stroke-width='2'/>"
              f"<text x='{x0:.0f}' y='{y0 + 7:.0f}' text-anchor='middle' class='ltr'>{letter}</text>")
    if given or answers:
        vis = max(len(re.sub(r"[\^]", "", l)) for l in lines)
        fs = int(min(27, (w - 76) / (0.66 * vis)))
        n = len(lines)
        y = cy - 5 - (n - 1) * fs * 0.5 + (0 if answers else 9)
        for i, ln in enumerate(lines):
            o += f"<text x='{cx}' y='{y + i * fs:.1f}' text-anchor='middle' class='ink' font-size='{fs}'>{fmt(ln)}</text>"
        if answers:
            nfs = min(16.5, (w - 20) / (0.5 * len(re.sub(r"[\^]", "", name))))
            o += f"<text x='{cx}' y='{y1 - 9:.1f}' text-anchor='middle' class='nm' font-size='{nfs:.1f}'>{fmt(name)}</text>"
    return o


def arrow(num, p, off, lab, answers):
    if not answers:
        lab = GIVEN.get(num)
    x1, y1, x2, y2 = p
    a = math.atan2(y2 - y1, x2 - x1)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    hx = [(x2 - 16 * math.cos(a - .4), y2 - 16 * math.sin(a - .4)), (x2 - 16 * math.cos(a + .4), y2 - 16 * math.sin(a + .4))]
    o = (f"<path d='M{x1},{y1} L{x2},{y2}' stroke='{PENCIL}' stroke-width='2.4' fill='none' stroke-linecap='round'/>"
         f"<path d='M{hx[0][0]:.1f},{hx[0][1]:.1f} L{x2},{y2} L{hx[1][0]:.1f},{hx[1][1]:.1f}' stroke='{PENCIL}' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
         f"<circle cx='{mx:.0f}' cy='{my:.0f}' r='15' fill='#fff' stroke='{PENCIL}' stroke-width='2'/>"
         f"<text x='{mx:.0f}' y='{my + 6:.0f}' text-anchor='middle' class='num'>{num}</text>")
    if lab:
        anchor = "start" if off[0] > 0 else "end" if off[0] < 0 else "middle"
        ls = lab.split("|")
        for i, t in enumerate(ls):
            o_y = my + off[1] + 6 + i * 21 - (len(ls) - 1) * 21 * (1 if off[1] < 0 else 0)
            o += f"<text x='{mx + off[0]:.0f}' y='{o_y:.0f}' text-anchor='{anchor}' class='rg'>{fmt(t)}</text>"
    return o


def svg(answers):
    s = "".join(box(c, answers) for c in N)
    s += "".join(arrow(r[0], r[1], r[2], r[3], answers) for r in R)
    return f"<svg viewBox='0 20 1930 1210' xmlns='http://www.w3.org/2000/svg'>{s}</svg>"


def cell(x, answers):
    if x in LET:
        return f"<b>{x}</b>" + (f" = {hfmt(LET[x])}" if answers else "")
    return hfmt(x)


def table(answers):
    rows = "".join(
        f"<tr><td class='c'>{r[0]}</td><td>{cell(r[6], answers)}</td><td>{cell(r[7], answers)}</td>"
        f"<td>{r[4] if answers else ''}</td><td>{hfmt(r[5]) if answers else hfmt(GIVEN.get(r[0], '').replace('|', ' '))}</td></tr>"
        for r in sorted(R, key=lambda r: r[0]))
    return "<table class='t'><tr><th>No.</th><th>From</th><th>To</th><th>Type of reaction</th><th>Reagents and conditions</th></tr>" + rows + "</table>"


CSSX = f"""@page{{size:A4 landscape;margin:10mm 12mm 16mm 12mm}}
body{{margin:0}} h1{{font-size:16pt;margin:0 0 1mm;color:#1b2a6b}} .sub{{font-size:9.5pt;color:#444;margin-bottom:1mm}}
.ink{{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;fill:{INK};font-size:26px}}
.nm{{font-family:'Bradley Hand','Noteworthy',cursive;fill:#555}}
.ltr{{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;fill:{INK};font-size:20px}}
.rg{{font-family:'Gill Sans MT','Gill Sans',sans-serif;font-size:19px;fill:#111}}
.num{{font-family:'Gill Sans MT','Gill Sans',sans-serif;font-weight:bold;font-size:17px;fill:#c62828}}
svg{{display:block;height:165mm;width:auto;margin:0 auto}}
.pg{{break-after:page}} table.t{{border-collapse:collapse;width:100%;font-size:9.6pt}}
.t th{{background:#1b2a6b !important;color:#fff !important;text-align:left;padding:1.6mm 2mm}} .t td{{border:1px solid #bbb;padding:1.4mm 2mm;vertical-align:top;height:7.4mm}}
.t td.c{{text-align:center;font-weight:bold;color:#c62828;width:11mm}} .t tr{{break-inside:avoid}}
"""


def make(answers):
    tag = "Answers" if answers else "Blank"
    title = f"Organic cheatcode: {tag.lower()}"
    sub = ("Boxes completed in blue; each numbered arrow is explained in the table that follows." if answers else
           "For each numbered arrow give the type of reaction and the reagents and conditions; fill every empty box (A to K). Reagents already given are shown on the arrows.")
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}{CSSX}</style></head><body>"
            f"<div class='pg'><h1>{title}</h1><div class='sub'>{sub}</div>{svg(answers)}</div>"
            f"<h1>{title}: reactions 1 to 25</h1><div class='sub'>{'Type of reaction and reagents and conditions for every arrow.' if answers else 'Write the type of reaction and the reagents and conditions.'}</div>{table(answers)}</body></html>")
    h = os.path.join(HERE, f"_{tag}.html"); p = os.path.join(HERE, f"_{tag}.pdf")
    open(h, "w").write(html); B.to_pdf(h, p)
    ok, msgs, pages = B.check(p, None)
    print(tag, "OK" if ok else "FAIL", pages, "pages", msgs)
    out = os.path.join(B.ROOT, "output", "Chemistry", "Organic Chemistry", f"Organic cheatcode - {tag}.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copy(p, out); print(out)


make(False); make(True)
