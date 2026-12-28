from common import *
import figs_b as figs

P1 = "9701/1x/MJ/26"


def QI(name, w=150):
    return f'<img class="qi" src="crops/{name}.png" style="max-width:{w}mm">'


def fin(txt):
    return f"<div class='fin'>{txt}</div>"


def steps(*xs):
    return "<ol class='st'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"


def why(rows):
    return tab(["option", "why it is wrong"], [(f"<b>{l}</b>", r) for l, r in rows])


def H(t):
    return f"<div class='al'><b>{t}</b></div>"


def Z(html, z=0.8):
    return f"<div style='zoom:{z}'>{html}</div>"
