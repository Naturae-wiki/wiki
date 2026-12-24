"""Balances after each step for two serial orders and one bad interleaving of a transfer and an
interest payment, computed step by step. Used by databases/database-systems/transactions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

STEPS = {"T1": [("A", "A − 20", lambda x: x - 20), ("B", "B + 20", lambda x: x + 20)],
         "T2": [("A", "A + 10%", lambda x: x * 110 // 100), ("B", "B + 10%", lambda x: x * 110 // 100)]}
COL = {"T1": BLUE, "T2": OCHRE}
ROWS = [("T1, then T2", "T1 T1 T2 T2"), ("T2, then T1", "T2 T2 T1 T1"), ("interleaved", "T1 T2 T2 T1")]

d = Diagram(800, 340)
W, GAP, X = 62, 60, 110
for r, (name, order) in enumerate(ROWS):
    y = 40 + r * 100
    bal = {"A": 100, "B": 100}
    todo = {t: iter(s) for t, s in STEPS.items()}
    d.text(8, y + 26, name, size=14, bold=True, anchor="start")
    for i, t in enumerate([None] + order.split()):
        x = X + i * (W + GAP)
        if t:
            acc, label, f = next(todo[t])
            bal[acc] = f(bal[acc])
            d.line([(x - GAP + 3, y + 26), (x - 3, y + 26)], color=COL[t], lw=2, arrow=True, dash="5 3" if t == "T2" else None)
            d.text(x - GAP / 2, y + 10, t, size=13, bold=True, color=COL[t])
            d.text(x - GAP / 2, y + 43, label, size=12, color=COL[t])
        d.box(x, y, W, 52, f"A {bal['A']}\nB {bal['B']}", size=14, fill=PALE["grey"] if i in (0, 4) else "#ffffff")
    total = sum(bal.values())
    d.text(X + 5 * W + 4 * GAP + 14, y + 26, f"total {total}", size=15, bold=True, anchor="start",
           color=GREEN if total == 220 else RED)
d.text(400, 325, "T1 (solid arrows) moves 20 from A to B; T2 (dashed arrows) pays 10% interest on both.", size=13)
d.save(__file__)
