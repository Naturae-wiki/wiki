"""The steps of a direct proof, a proof by contraposition and one by contradiction, side by side.
Used by content/discrete-mathematics/logic-and-proof/methods-of-proof.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

cols = [("Direct", "a, b odd  ⇒  ab odd", ["assume a and b odd", "a = 2j + 1\nb = 2k + 1", "ab = 2(2jk + j + k) + 1", "ab is odd"],
         "the claim itself", "green"),
        ("Contraposition", "n² even  ⇒  n even", ["assume n not even", "n is odd", "n · n is odd", "n² is not even"],
         "claim, read backwards", "green"),
        ("Contradiction", "√2 is not a fraction", ["assume √2 = p/q\nin lowest terms", "p² = 2q², so p = 2r", "q² = 2r², so q is even", "p, q share the factor 2"],
         "clash with lowest terms", "red")]
d = Diagram(690, 390)
W, HB = 200, 44
for k, (name, claim, steps, end, col) in enumerate(cols):
    x = 20 + k * 225
    m = x + W / 2
    d.text(m, 16, name, size=16, bold=True)
    d.text(m, 40, claim, size=14, color=BLUE)
    for i, s in enumerate(steps):
        y = 64 + i * 70
        fill = PALE["blue"] if i == 0 else PALE[col] if i == 3 else "#ffffff"
        d.box(x, y, W, HB, s, fill=fill, r=6, lw=2.5 if i in (0, 3) else 1.2)
        if i:
            d.line([(m, y - 70 + HB), (m, y - 1)], arrow=True)
    d.text(m, 340, end, size=14, italic=True, color=GREEN if col == "green" else RED)
d.line([(20 + 2 * 225 + W + 1, 64 + 3 * 70 + 22), (682, 64 + 3 * 70 + 22), (682, 86), (20 + 2 * 225 + W + 2, 86)], color=RED, dash="5 4", arrow=True)
d.text(345, 372, "blue: what is assumed;  last box: where the proof ends", size=13)
d.save(__file__)
