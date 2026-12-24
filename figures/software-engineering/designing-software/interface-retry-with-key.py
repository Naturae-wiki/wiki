"""Message sequence of a transfer whose first reply is lost and which is retried with the same key.
Used by software-engineering/designing-software/interface-design-for-programs."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

d = Diagram(760, 390)
CL, SV = 150, 500
d.box(CL - 50, 12, 100, 32, "client", fill=PALE["grey"], bold=True)
d.box(SV - 50, 12, 100, 32, "server", fill=PALE["grey"], bold=True)
for x in (CL, SV):
    d.line([(x, 44), (x, 375)], lw=1)

balance, replies = 2000, {}
y = 75
for attempt in (1, 2):
    key = "k-81f3"
    d.line([(CL, y), (SV, y + 35)], arrow=True, color=BLUE)
    d.text((CL + SV) / 2, y - 6, f"attempt {attempt}: 500 cents, key {key}")
    new = key not in replies
    if new:
        balance -= 500
        replies[key] = "201, transfer 1"
    d.box(SV + 14, y + 24, 236, 46, ("key is new: move 500 cents" if new else "key is known: change nothing")
          + f"\nbalance of account 17: {balance}", fill=PALE["green" if new else "ochre"], size=13)
    if attempt == 1:
        d.line([(SV, y + 65), (330, y + 83)], arrow=True, color=RED, dash="5 3")
        d.text(316, y + 85, "×", size=24, color=RED, bold=True)
        d.text(330, y + 107, f"reply {replies[key]}: lost", color=RED)
        d.text(CL - 10, y + 120, "no reply:", anchor="end", size=13)
        d.text(CL - 10, y + 137, "wait, then retry", anchor="end", size=13)
    else:
        d.line([(SV, y + 65), (CL, y + 100)], arrow=True, color=BLUE)
        d.text(330, y + 108, f"stored reply {replies[key]}")
    y += 170
d.save(__file__)
