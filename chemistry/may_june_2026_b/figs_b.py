"""Handwritten figures for the May/June 2026 Paper 1 Set 2 solved paper."""
from figs_base import *


def _sc(name, f):
    return scene(name, f, pad=14)


def fig_al():
    def f(s):
        T(s, 0, 20, "Al2Cl6", 20, "start"); T(s, 90, 20, "contains 2 Al", 16, "start", RED)
        s.arrow((0, 36), (0, 66), 2.4)
        T(s, 14, 56, "0.10 mol Al2Cl6  →  2 × 0.10 = 0.20 mol Al", 17, "start")
        s.arrow((0, 80), (0, 110), 2.4)
        T(s, 14, 102, "mass = n × Ar = 0.20 × 27.0 = 5.4 g", 18, "start", GRN)
    return _sc("b_al", f)


def fig_emp():
    def f(s):
        rows = [["", "C", "H", "O"],
                ["mass / g", "4.00 × 12/44 = 1.091", "1.63 × 2/18 = 0.181", "2.00 − 1.091 − 0.181 = 0.728"],
                ["moles", "1.091 ÷ 12 = 0.0909", "0.181 ÷ 1 = 0.181", "0.728 ÷ 16 = 0.0455"],
                ["÷ smallest", "2", "4", "1"]]
        table(s, 0, 0, [110, 220, 190, 270], 36, rows, 15, colors={(3, 1): RED, (3, 2): RED, (3, 3): RED})
        T(s, 0, 190, "empirical formula = C2H4O", 22, "start", GRN)
    return _sc("b_emp", f)


def fig_ion():
    def f(s):
        T(s, 0, 24, "35S2−  :  nucleon number 35, proton number 16", 17, "start")
        rows = [["", "how", "number"],
                ["protons", "proton number", "16"],
                ["neutrons", "35 − 16", "19"],
                ["electrons", "16 + 2 (charge 2−)", "18"]]
        table(s, 0, 44, [130, 230, 100], 34, rows, 16, colors={(2, 2): RED, (3, 2): RED})
        T(s, 0, 205, "19 neutrons, 18 electrons  →  D", 19, "start", GRN)
    return _sc("b_ion", f)


def fig_ie():
    def f(s):
        rows = [["option", "X", "Y", "X has more protons?", "X smaller radius?", "students correct"],
                ["A", "C", "B", "yes", "yes", "both ✗"],
                ["B", "Mg", "Al", "no", "no", "neither ✗"],
                ["C", "O", "N", "yes", "yes", "but IE(O) < IE(N) ✗"],
                ["D", "O", "S", "no", "yes", "only student 2 ✓"]]
        table(s, 0, 0, [70, 60, 60, 190, 170, 220], 34, rows, 14, colors={(4, i): GRN for i in range(6)})
    return _sc("b_ie", f)


def fig_hcn():
    def f(s):
        y = 60
        for t, x in (("H", 40), ("C", 140), ("N", 240)):
            T(s, x, y, t, 26)
        s.line((58, y - 9), (122, y - 9), 2.4)
        for dy in (-14, -9, -4):
            pass
        for dy in (-15, -9, -3):
            s.line((158, y + dy), (222, y + dy), 2.4)
        T(s, 90, y - 30, "σ  s–sp", 15, color=RED)
        T(s, 190, y - 40, "σ sp–sp", 15, color=RED)
        T(s, 190, y + 28, "+ 2 π  (p–p)", 15, color=GRN)
        T(s, 0, 130, "1 p–p overlap ✓ (the two π bonds)", 16, "start", GRN)
        T(s, 0, 156, "2 sp–sp overlap ✓ (the C–N σ bond)", 16, "start", GRN)
        T(s, 0, 182, "3 s–s overlap ✗ (H uses s with an sp of carbon)", 16, "start", RED)
    return _sc("b_hcn", f)


def fig_key():
    def f(s):
        T(s, 0, 20, "more than one element?", 17, "start")
        T(s, 40, 62, "YES → melt conducts?", 16, "start")
        T(s, 70, 92, "yes → ions present → IONIC  (1)", 16, "start", GRN)
        T(s, 70, 120, "no → no free ions → COVALENT  (2)", 16, "start", GRN)
        T(s, 40, 160, "NO (one element) → contains ions?", 16, "start")
        T(s, 70, 190, "no → shared electrons → COVALENT  (2)", 16, "start", GRN)
        T(s, 70, 218, "yes → cations + delocalised e⁻ → METALLIC  (3)", 16, "start", GRN)
        T(s, 0, 256, "structure 1 ionic, 2 covalent, 3 metallic  →  B", 19, "start", RED)
    return _sc("b_key", f)


def fig_gas():
    def f(s):
        T(s, 0, 20, "pV = nRT      n = 15.0 ÷ 28.0 = 0.536 mol   (N2)", 17, "start")
        T(s, 0, 52, "T = 70.0 + 273 = 343 K       p = 192 kPa = 192 000 Pa", 17, "start")
        T(s, 0, 88, "V = nRT / p = 0.536 × 8.31 × 343 ÷ 192 000", 17, "start")
        T(s, 0, 124, "= 7.95 × 10⁻³ m3  =  7.95 dm3", 20, "start", GRN)
    return _sc("b_gas", f)


def fig_cycle():
    def f(s):
        T(s, 40, 30, "NO + ½O2", 17); T(s, 360, 30, "NO2", 17)
        s.arrow((100, 24), (320, 24), 2.4); T(s, 210, 14, "ΔH1", 16, color=RED)
        T(s, 200, 150, "½N2 + O2", 17)
        s.arrow((170, 135), (60, 42), 2.4); T(s, 90, 100, "ΔH2 = ΔHf(NO)", 15, "end", RED)
        s.arrow((240, 135), (350, 42), 2.4); T(s, 320, 100, "ΔH3", 16, "start", RED)
        T(s, 0, 200, "same start and end: ΔH3 = ΔH2 + ΔH1", 17, "start")
        T(s, 0, 232, "ΔH2 = ΔH3 − ΔH1", 21, "start", GRN)
    return _sc("b_cycle", f)


def fig_neut():
    def f(s):
        T(s, 0, 20, "volume of solution = 50 + 50 = 100 cm3  →  mass = 100 g", 17, "start")
        T(s, 0, 52, "q = m c ΔT = 100 × 4.2 × 17 J", 17, "start")
        T(s, 0, 84, "n(HCl) = 0.050 dm3 × 2.50 = 0.050 × 2.5 mol  (= n(H2O))", 17, "start")
        T(s, 0, 120, "ΔH = −q ÷ n = −(100 × 4.2 × 17) ÷ (0.050 × 2.5)  J mol⁻¹", 18, "start", GRN)
    return _sc("b_neut", f)


def fig_ti():
    def f(s):
        T(s, 0, 20, "FeTiO3 :  Fe = +2,  O3 = −6,  so Ti = +4", 18, "start")
        T(s, 0, 54, "TiO2 :  O2 = −4,  so Ti = +4", 18, "start")
        T(s, 0, 92, "+4 → +4 : no change  →  D", 20, "start", GRN)
    return _sc("b_ti", f)


def fig_cu():
    def f(s):
        T(s, 0, 20, "2CuSO4 + 4KI → 2CuI + I2 + 2K2SO4", 18, "start")
        rows = [["species", "before", "after", "change"],
                ["Cu", "+2", "+1", "reduced (all Cu) → oxidising agent"],
                ["I  (2 of the 4 I⁻)", "−1", "0 (in I2)", "oxidised → reducing agent"],
                ["I  (other 2 of the 4)", "−1", "−1 (in CuI)", "no change"]]
        table(s, 0, 40, [200, 90, 130, 340], 34, rows, 15, colors={(1, 3): GRN, (3, 3): RED})
        T(s, 0, 210, "all Cu2+ are reduced  →  C", 20, "start", GRN)
    return _sc("b_cu", f)
