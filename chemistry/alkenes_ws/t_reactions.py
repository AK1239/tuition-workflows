from base import *

TITLE = "Hydrogenation and Hydration"
SUB = "Adding H₂ and steam across the C=C bond"
ITEMS = []


def cation(key, atoms, bonds, at, dx, dy, caption):
    def f(s):
        out = s.mol(atoms, bonds)
        s.text(out[at][0] + dx, out[at][1] + dy, "+", 22)
    return custom(key, f, caption=caption)


G = 56
sec = cation("sec", [[0, 0, "CH3"], [G, 0, "C"], [2 * G, 0, "CH3"], [G, G * .8, "H"]],
             [(0, 1, 1), (1, 2, 1), (1, 3, 1)], 1, 9, -14, "more stable: secondary")
pri = cation("pri", [[0, 0, "CH3"], [G, 0, "CH2"], [2 * G, 0, "C"], [2 * G + 40, -30, "H"], [2 * G + 40, 30, "H"]],
             [(0, 1, 1), (1, 2, 1), (2, 3, 1), (2, 4, 1)], 2, 2, -17, "less stable: primary")

ITEMS.append(item("struct", "Q1", q(2),
    ans("<b>(b)(i)</b> Nickel (heated). <i>Platinum or palladium are also accepted.</i>")))

ITEMS.append(item("struct", "Q2", q(10, w=78),
    ans("<b>(a)</b> Hydration (electrophilic addition).<br>"
        "<b>(b)</b> catalyst: phosphoric(V) acid, H₃PO₄<br>"
        "conditions: steam, about 300 °C and about 60 atm (high pressure).<br>"
        ),
    ))

ITEMS.append(item("struct", "Q3", q(1, w=72),
    ans("<b>(d)(i)</b>" + row(sec, pri)
        + "<b>explanation:</b> the secondary carbocation has <u>two</u> alkyl groups attached to C⁺ (the primary has only one). "
          "Alkyl groups have a <u>positive inductive effect</u> (electron-donating), so they reduce (spread out) the positive charge more, making the secondary carbocation more stable.<br>"
        "<b>(d)(ii)</b> Propan-2-ol.")))
