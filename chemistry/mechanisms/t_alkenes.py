import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "organic"))
from common import *
import t_hydro as H, t_halo as HA, t_cr as CR

TITLE = "Alkenes: Electrophilic Addition"
SUB = "Br₂, HBr and IBr additions, curly arrows and carbocation stability"
ITEMS = []
SC = lambda s: '<div class="scene">' + s.svg() + '</div>'

ITEMS.append(item("struct", "Q1", im(pdfimg('hy', 2, 1)),
    ans("<b>(c)(i)</b> Electrophilic addition.<br>"
        "<b>(c)(ii)</b> Mechanism (the dipole on Br–Br is induced by the C=C):" + H.ethene_br2
        + "<i>Arrow 1: from the C=C π bond to Brᵟ⁺; arrow 2: from the Br–Br bond to Brᵟ⁻. A carbocation intermediate forms, then a lone pair on Br⁻ attacks C⁺ giving 1,2-dibromoethane.</i>"),
    "Hydrocarbons Worksheet — Q1(c)"))
ITEMS.append(item("struct", "Q2", im(pdfimg('hy', 4, 2)) + im(pdfimg('hy', 5, 1), crop=(0, 0.3)),
    ans("<b>(b)(i)</b> Electrophilic addition of Br₂ to H:" + SC(H.mech_H())
        + "<i>M1: two curly arrows (C=C → Brᵟ⁺ and Br–Br → Brᵟ⁻); M2: correct intermediate (carbocation); M3: lone pair on Br⁻ → C⁺.</i><br>"
        "<b>(b)(ii)</b> The dipole is <u>induced</u>: the electron-rich C=C π bond repels the electrons of the Br–Br bond, making the nearer Br δ+ and the further Br δ−."),
    "Hydrocarbons Worksheet — Q3(b)"))
ITEMS.append(item("struct", "Q3", im(pdfimg('h2', 3, 1), crop=(0.0, 1.0)),
    ans("<b>(a)(i)</b> An addition reaction is one in which two (or more) reactants react to form (only) one product.<br>"
        "<b>(a)(ii)</b> Electrophilic addition of HBr to propene:" + SC(HA.hbr_mech)
        + "<i>M1: arrow from C=C to H (of HBr); M2: arrow from the H–Br bond to Br, with the dipole Hᵟ⁺–Brᵟ⁻ shown; M3: correct (secondary) carbocation; M4: arrow from a lone pair on Br⁻ to C⁺.</i><br>"
        "<b>(a)(iii)</b> 2-bromopropane comes from the <u>more stable carbocation</u> (secondary, CH₃C⁺HCH₃): the positive inductive effect of <u>two</u> methyl groups stabilises it more than the single ethyl group of the primary carbocation that would give 1-bromopropane."),
    "9701/22/MJ/25"))
ITEMS.append(item("struct", "Q4", im(pdfimg('h2', 6, 1), crop=(0.53, 1.0)),
    ans("<b>(c)(i)</b> The electrons in the π bond are further from the two nuclei (and more exposed) than the σ-bond electrons, so the π bond is weaker and is the one that breaks.<br>"
        "<b>(c)(ii)</b> Electrophilic addition of HBr to 2-methylpropene (major product 2-bromo-2-methylpropane, via the tertiary carbocation):" + SC(HA.mp2)),
    "9701/21/MJ/24"))
ITEMS.append(item("struct", "Q5", im(pdfimg('cr', 16, 2), crop=(0.30, 0.67)) + im(pdfimg('cr', 17, 2), crop=(0.0, 0.31)),
    ans("<b>(c)(i)</b> Electrophilic addition of HBr to C (Markovnikov, tertiary carbocation):" + SC(CR.mechC)
        + "<i>Dipole Hᵟ⁺–Brᵟ⁻; arrow from C=C to H; arrow from H–Br bond to Br; tertiary carbocation intermediate; lone pair on Br⁻ → C⁺.</i><br>"
        "<b>(c)(iii)</b> C gives a <b>tertiary</b> carbocation (the most stable), whereas D gives a <b>secondary</b> carbocation (more stable than primary). Alkyl groups have a positive inductive effect (+I), so more alkyl groups stabilise the carbocation more; the more stable carbocation gives the major product, so C and D give different major products (E and F)."),
    "9701/21/ON/23 — Q4(c)"))
