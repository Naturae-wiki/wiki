"""The four paths through the shipping function, with the fee computed after each decision.
Used by software-engineering/building-software/software-testing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, GREEN, PALE

tested = {(20, False), (20, True), (80, False)}
d = Diagram(720, 330)
d.text(110, 22, "start", bold=True)
d.text(290, 22, "total at least 50?", bold=True)
d.text(470, 22, "member?", bold=True)
d.text(625, 22, "result", bold=True)
d.box(70, 150, 80, 36, "fee = 5", fill=PALE["grey"], r=5)
for i, total in enumerate((20, 80)):
    y = 98 + 140 * i
    fee = 0 if total >= 50 else 5
    d.line([(150, 168), (250, y)], arrow=True)
    d.box(250, y - 18, 80, 36, f"fee = {fee}", fill=PALE["blue"], r=5)
    d.text(190, y + (8 if i == 0 else -4), "yes" if i else "no", size=13)
    for j, member in enumerate((False, True)):
        yy = y - 35 + 70 * j
        f = fee - 2 if member else fee
        ok = (total, member) in tested
        d.line([(330, y), (430, yy)], arrow=True)
        d.text(378, yy + (4 if j == 0 else -4), "yes" if member else "no", size=13)
        d.box(430, yy - 18, 80, 36, f"fee = {f}", fill=PALE["green" if ok else "red"], r=5,
              lw=1.5 if ok else 3, stroke=GREEN if ok else RED)
        d.text(525, yy - 9, f"total {total}, " + ("member" if member else "not a member"), size=13, anchor="start")
        d.text(525, yy + 9, "tested, passes" if ok else "not tested, wrong", size=13, anchor="start",
               color=GREEN if ok else RED, bold=not ok)
d.save(__file__)
