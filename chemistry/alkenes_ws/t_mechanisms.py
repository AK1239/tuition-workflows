from base import *

TITLE = "Electrophilic Addition Mechanisms"
SUB = "Curly arrows, dipoles, carbocation intermediates and lone pairs"
ITEMS = []

ITEMS.append(item("struct", "Q1", q(4),
    ans("<b>(c)(i)</b> Electrophilic addition.<br>"
        "<b>(c)(ii)</b>" + SC(m_ethene_br2())
        + "<i>The Br–Br dipole (δ+ / δ−) is induced by the C=C. Curly arrow from the C=C bond to Brᵟ⁺ and from the Br–Br bond to Brᵟ⁻; "
          "carbocation intermediate; curly arrow from a lone pair on Br⁻ to C⁺.</i>")))

ITEMS.append(item("struct", "Q2", q(3),
    ans("<b>(ii)</b>" + SC(m_mp2_hbr())
        + "<i>Dipole Hᵟ⁺–Brᵟ⁻; curly arrow from C=C to H; curly arrow from the H–Br bond to Br; tertiary carbocation; "
          "curly arrow from a lone pair on Br⁻ to C⁺.</i><br>Major product: 2-bromo-2-methylpropane.")))
