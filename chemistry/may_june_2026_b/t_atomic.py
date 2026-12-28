from mjc import *

TITLE = "Atomic Structure"
SUB = "Sub-atomic particles in ions and first ionisation energy"
PAGE_PER_ITEM = True
ITEMS = []

ITEMS.append(item("mcq", "3", QI("q3", 120),
    ans(fin("Answer: D — 19 neutrons and 18 electrons")
        + steps("Nucleon number = 35, proton number = 16, so neutrons = 35 − 16 = <b>19</b>.",
                "The ion has charge 2−, so it has <b>2 extra electrons</b>: 16 + 2 = <b>18</b>.")
        + figs.fig_ion()
        + why([("A", "16 neutrons is the proton count, and 16 electrons ignores the 2− charge."),
               ("B", "16 neutrons would need nucleon number 32; electrons (18) are right."),
               ("C", "neutrons (19) right, but 16 electrons is the neutral atom, not the 2− ion.")])), P1 + " · Q3"))

ITEMS.append(item("mcq", "4", QI("q4", 125),
    ans(fin("Answer: D — X = oxygen, Y = sulfur")
        + steps("Test each pair against the statement: <b>exactly one</b> student must be right.",
                "Same-group elements: IE falls down the group because the outer electron is further away (bigger radius) and more shielded, <b>even though</b> the nuclear charge is larger. So student 2 (smaller radius) is right and student 1 (more protons) is wrong for O and S.")
        + figs.fig_ie()
        + why([("A", "carbon has more protons <i>and</i> a smaller radius than boron: both students are right."),
               ("B", "Mg has <i>fewer</i> protons and a <i>larger</i> radius than Al, so neither factor explains IE(Mg) &gt; IE(Al) (it is because Al's outer electron is in a higher-energy 3p subshell): both students are wrong."),
               ("C", "IE(O) &lt; IE(N) because of electron pairing in 2p, so X does not have the higher IE.")])), P1 + " · Q4"))
