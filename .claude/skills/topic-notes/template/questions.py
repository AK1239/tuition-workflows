"""Past-paper questions per set. Letters are checked against the mark scheme when building."""
from ink import scene                      # noqa: F401  (handwritten drawings for answers)
from topicnotes import A, OWN, label       # noqa: F401

MCQ = {
    "a": [
        ("s25_13:13", "D", "Density is mass per unit volume."),
    ],
}

# (image name, source label, [(paper, page or phrase on it, start-at phrase, stop-before phrase)], answer)
ST = {
    "a": [
        ("a1", "9702/21/O/N/24 Q1(a), (b)(i)",
         [("w24_21", 4, None, None), ("w24_21", 5, None, "Calculate the percentage")],
         A("<b>(a)</b> Mass per unit volume. <b>(B1)</b>",
           "<b>(b)(i)</b> ρ = 0.243 / (0.0541 × 0.1109 × 0.0162) <b>(C1)</b> = <b>2500 kg m⁻³</b> <b>(A1)</b>")),
    ],
}
