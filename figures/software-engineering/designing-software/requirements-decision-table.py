"""Decision table of the three renewal rules, with the gap and the conflict computed.
Used by software-engineering/designing-software/software-requirements."""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

heads = ["reserved", "overdue", "limit reached", "rule 1", "rule 2", "rule 3", "verdict"]
ws = [84, 84, 108, 84, 84, 84, 150]
d = Diagram(sum(ws) + 40, 330)


def row(y, vals, fill="#ffffff", bold=False, last=None):
    x = 20
    for i, (v, w) in enumerate(zip(vals, ws)):
        hot = i == len(ws) - 1 and last
        d.box(x, y, w, 32, v, fill=last if hot else fill, bold=bold or bool(hot), lw=1.2, size=13)
        x += w


row(18, heads, PALE["grey"], True)
for k, (r, o, l) in enumerate(product([False, True], repeat=3)):
    rules = ["refuse" if r else "", "allow" if not o and not l else "", "refuse" if o else ""]
    v = {s for s in rules if s}
    verdict = v.copy().pop() if len(v) == 1 else ("CONFLICT" if v else "GAP: no rule")
    row(50 + 32 * k, ["yes" if c else "no" for c in (r, o, l)] + [s or "–" for s in rules] + [verdict],
        last=None if len(v) == 1 else PALE["red" if v else "ochre"])
d.save(__file__)
