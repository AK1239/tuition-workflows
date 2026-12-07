from common import *
import figs, figs2

P1 = "9701/11/MJ/26"
P2 = "9701/21/MJ/26"


def QI(name, w=150):
    return f'<img class="qi" src="crops/{name}.png" style="max-width:{w}mm">'


def fin(txt):
    return f"<div class='fin'>{txt}</div>"


def steps(*xs):
    return "<ol class='st'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"


def why(rows):
    """why the other options are wrong: [(letter, reason)]"""
    return tab(["option", "why it is wrong"], [(f"<b>{l}</b>", r) for l, r in rows])


def H(t):
    return f"<div class='al'><b>{t}</b></div>"


def Z(html, z=0.8):
    return f"<div style='zoom:{z}'>{html}</div>"
