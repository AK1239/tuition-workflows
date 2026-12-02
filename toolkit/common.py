import glob, os
from ink import *
from mech import elec_add, nuc_add
from disp import *

D = {
    'oc1': 'src/Organic_Chem___Worksheet_1__2_/',
    'oc2': 'src/Organic_Worksheet_2__1_/',
    'hy': 'src/Hydrocarbons___Worksheet/',
    'h1': 'src/Halogenoalkanes___Worksheet/',
    'h2': 'src/Halogenoalkanes_Worksheet_2/',
    'al': 'src/Alcohols__Acids_and_Esters_____Worksheet/',
    'cr': 'src/Organic_Complete_Revision___Worksheet/',
}
DXD = {
    'alx': 'dx/Alcohols__Acids_and_Worksheet_2/media/image%d.png',
    'cb': 'dx/Carbonyl_Compounds_Worksheet_2/media/image%d.png',
    'an': 'dx/Analytical_Chem_Worksheet/media/image%d.png',
}


def pdfimg(key, page, n=1, crop=None):
    f = glob.glob(f"{D[key]}doc-{page}_{n}.*")[0]
    return f


def im(path, crop=None, cls="qi"):
    """question image (optionally cropped top..bottom as fractions, cached file)."""
    if crop:
        from PIL import Image
        t, b = crop
        im_ = Image.open(path)
        w, h = im_.size
        out = "crops/" + os.path.basename(os.path.dirname(path)) + "_" + os.path.basename(path).split('.')[0] + f"_{int(t*1000)}_{int(b*1000)}.png"
        os.makedirs("crops", exist_ok=True)
        im_.crop((0, int(h * t), w, int(h * b))).convert("RGB").save(out)
        path = out
    return f'<img class="{cls}" src="{path}">'


def dxim(key, n, crop=None):
    return im(DXD[key] % n, crop)


def cr(page, n=2, crop=None):
    return im(pdfimg('cr', page, n), crop)


def ans(html):
    return f'<div class="ans">{html}</div>'


def sk(key, n, doubles=(), labels=None, subs=None, caption=None, scale=1.0, flip=False):
    return skel(key, n, doubles, labels, subs, caption, scale, flip)


def b(t):
    return f"<b>{t}</b>"


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def tab(head, rows, cls=""):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="t {cls}"><tr>{h}</tr>{r}</table>'


def item(kind, label, q, a, src=""):
    return dict(kind=kind, label=label, q=q, a=a, src=src)


# commonly reused drawings --------------------------------------------------
def cis_hept2ene(key="z2"):
    def f(s):
        C = L
        at = [[0, 0, ""], [C, 0, ""], [-.866 * C, .5 * C, ""], [1.866 * C, .5 * C, ""], [2.732 * C, 0, ""], [3.6 * C, .5 * C, ""], [4.46 * C, 0, ""]]
        bo = [(0, 1, 2), (0, 2, 1), (1, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1)]
        s.mol(at, bo)
    return custom(key, f, caption="Z-hept-2-ene (cis)")


def mcq_key(rows):
    """rows = [(qno, letter, reason)] -> answer table"""
    return tab(["Q", "Answer", "Working / reason"], [(q, f"<b>{l}</b>", r) for q, l, r in rows], "mk")
