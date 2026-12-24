"""Big-step derivation of the loop W = while r >= b do (r := r - b; q := q + 1) from (q, r) = (0, 7)
with b = 3. The states come from running the rules.
Used by programming-languages/compilers/operational-semantics-and-program-verification."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, RED, PALE

b, q, r = 3, 0, 7
states = [(q, r)]
while r >= b:
    r, q = r - b, q + 1
    states.append((q, r))
end = states[-1]
show = lambda s: f"({s[0]}, {s[1]})"

d = Diagram(800, 276)
n = len(states)
Y0, DY = 246, 84
for k, s in enumerate(states):
    y, cx = Y0 - k * DY, 600 - 145 * (n - 1 - k)     # conclusion of this level, in a box
    d.box(cx - 105, y - 15, 210, 30, f"W, {show(s)}  ends in  {show(end)}", fill=PALE["ochre"], lw=1, size=13)
    bar = y - 27
    if k == n - 1:
        left, right = cx - 105, cx + 105
        d.text(cx, bar - 17, f"{s[1]} ≥ {b} is false", color=RED, size=13)
        d.text(right + 10, bar, "first rule", size=12, anchor="start")
    else:
        left, right = cx - 250, cx + 250
        d.text(left + 50, y - DY, f"{s[1]} ≥ {b} is true", color=BLUE, size=13)
        d.text(left + 195, y - DY, f"body, {show(s)}  ends in  {show(states[k + 1])}", size=13)
        d.text(right + 10, bar, "second rule", size=12, anchor="start")
    d.line([(left, bar), (right, bar)], lw=2)
d.save(__file__)
