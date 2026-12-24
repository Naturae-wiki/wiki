"""Left: x squared and its interpolant by a hidden layer of 2 ReLU units. Right: the tent map composed once,
twice and three times. Used by machine-learning/neural-networks/multilayer-neural-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

relu = lambda z: max(z, 0)
tent = lambda x: 2 * relu(x) - 4 * relu(x - .5)
net = lambda x: .5 * relu(x) + relu(x - .5)
half = [(0, "0"), (.25, "¼"), (.5, "½"), (.75, "¾"), (1, "1")]
d = Diagram(700, 300)
m = d.axes(50, 245, 250, 190, half, half, "x", "")
d.line([m(i / 60, (i / 60) ** 2) for i in range(61)], color=BLUE, lw=4)
d.line([m(i / 2, net(i / 2)) for i in range(3)], color=RED, lw=1.8)
for i in range(3):
    d.node(*m(i / 2, net(i / 2)), r=4, fill=RED, stroke=RED)
d.text(50, 20, "Width: 2 hidden units, 2 pieces", bold=True, anchor="start")
d.line([(70, 60), (100, 60)], color=BLUE, lw=4)
d.text(108, 60, "x²", anchor="start")
d.line([(70, 84), (100, 84)], color=RED, lw=1.8)
d.node(85, 84, r=4, fill=RED, stroke=RED)
d.text(108, 84, "network", anchor="start")
m = d.axes(400, 245, 270, 170, half, [(0, 0), (1, 1)], "x", "")
d.text(400, 20, "Depth: tent map composed k times", bold=True, anchor="start")
for k, c, dash, lw, x in ((1, GREY, "7 4", 2, 400), (2, OCHRE, None, 1.6, 490), (3, BLUE, None, 3, 580)):
    pts = []
    for i in range(9):
        y = i / 8
        for _ in range(k):
            y = tent(y)
        pts.append(m(i / 8, y))
    d.line(pts, color=c, lw=lw, dash=dash)
    d.line([(x, 50), (x + 28, 50)], color=c, lw=lw, dash=dash)
    d.text(x + 35, 50, f"k = {k}", size=13, anchor="start")
d.save(__file__)
