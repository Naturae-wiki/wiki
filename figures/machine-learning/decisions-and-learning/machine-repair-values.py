"""Left: the two-state machine of the example with its actions, probabilities and rewards, the optimal
actions drawn thick. Right: value iteration from zero towards the optimal values 40 and 30.
Used in machine-learning/decisions-and-learning/markov-decision-processes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, OCHRE, PALE

g = 0.8
hist = [(0.0, 0.0)]
for _ in range(24):
    G, W = hist[-1]
    hist.append((10 + g * (0.75 * G + 0.25 * W), max(4 + g * W, -2 + g * G)))

d = Diagram(800, 380)
A, B = (110, 200), (330, 200)
d.text(20, 24, "The decision process", size=15, bold=True, anchor="start")
d.node(*A, "good", r=34, fill=PALE["blue"], size=15)
d.node(*B, "worn", r=34, fill=PALE["ochre"], size=15)
d.loop(*A, r=34)
d.loop(*B, r=34)
d.text(110, 98, "run: reward 10", size=13, bold=True)
d.text(110, 80, "probability 0.75", size=13)
d.text(330, 98, "run: reward 4", size=13)
d.text(330, 80, "probability 1", size=13)
d.edge(A, B, r=34, arrow=True, bend=26, lw=3)
d.text(220, 158, "run: 0.25", size=13, bold=True)
d.edge(B, A, r=34, arrow=True, bend=26, lw=3)
d.text(220, 246, "repair: reward −2", size=13, bold=True)
d.text(220, 264, "probability 1", size=13)
d.text(220, 322, "bold: the actions of the optimal policy for γ = 0.8", size=13)

d.text(440, 24, "Value iteration from zero", size=15, bold=True, anchor="start")
ax = d.axes(480, 320, 270, 236, [(k / 24, k) for k in (0, 6, 12, 18, 24)],
            [(v / 45, v) for v in (0, 10, 20, 30, 40)], "iteration", "value")
for i, (col, goal, name) in enumerate(((BLUE, 40, "good"), (OCHRE, 30, "worn"))):
    d.line([ax(0, goal / 45), ax(1, goal / 45)], color=GREY, lw=1, dash="4 4")
    pts = [ax(k / 24, h[i] / 45) for k, h in enumerate(hist)]
    d.line(pts, color=col, lw=1.5)
    for x, y in pts:
        if i:
            d.box(x - 3, y - 3, 6, 6, fill=col, stroke=col, lw=0.5)
        else:
            d.node(x, y, r=3, fill=col, stroke=col, lw=0.5)
    d.text(ax(1, 0)[0], ax(0, goal / 45)[1] - 12, f"{name}: {goal}", size=13, color=col, anchor="end")
d.save(__file__)
print(hist[:6], hist[-1])
