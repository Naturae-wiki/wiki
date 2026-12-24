"""Unit squares for two draws from a bag of 3 red and 2 blue balls, without and with
replacement. Used by probability-and-statistics/probability/conditional-probability-and-independence."""
import sys
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

S = 230
d = Diagram(660, 335)
for x0, title, back in ((60, "Without replacement", 0), (395, "With replacement", 1)):
    d.text(x0 + S / 2, 18, title, bold=True)
    x = x0
    for name, n in (("red", 3), ("blue", 2)):
        w = float(Fr(n, 5)) * S
        reds = 3 - (name == "red" and not back)
        total = 5 if back else 4
        q = Fr(reds, total)
        y0, h = 40, float(q) * S
        for lab, y, hh, pr, f in (("blue", y0, S - h, 1 - q, "blue"), ("red", y0 + S - h, h, q, "red")):
            d.box(x, y, w, hh, f"{name}, {lab}\n{Fr(n, 5) * pr}", fill=PALE[f], size=13)
        d.text(x + w / 2, y0 + S + 16, f"first {name}", size=13)
        d.text(x + w / 2, y0 + S + 34, f"width {Fr(n, 5)}", size=12)
        side = x0 - 8 if name == "red" else x0 + S + 8
        d.text(side, y0 + S - h / 2, str(q), size=14, anchor="end" if name == "red" else "start")
        x += w
d.text(330, 324, "Number beside a square: probability of red on the second draw, given that column", size=12)
d.save(__file__)
