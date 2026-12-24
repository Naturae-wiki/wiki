"""One transformer block in the form with normalisation before each part: attention mixes positions,
the feedforward network works on each position. Used in
machine-learning/neural-networks/attention-and-transformers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, PALE, RED

d = Diagram(800, 210)
Y = 120
d.text(12, Y, "X", size=16, bold=True, anchor="start")
d.line([(30, Y), (88, Y)], arrow=True)
d.box(88, Y - 24, 84, 48, "layer\nnorm", size=13)
d.line([(172, Y), (200, Y)], arrow=True)
d.box(200, Y - 34, 130, 68, "multi-head\nself-attention", fill=PALE["blue"], size=14)
d.line([(330, Y), (366, Y)], arrow=True)
d.node(380, Y, "+", r=14, size=18)
d.line([(394, Y), (452, Y)], arrow=True)
d.box(452, Y - 24, 84, 48, "layer\nnorm", size=13)
d.line([(536, Y), (564, Y)], arrow=True)
d.box(564, Y - 34, 120, 68, "feedforward\nnetwork", fill=PALE["ochre"], size=14)
d.line([(684, Y), (712, Y)], arrow=True)
d.node(726, Y, "+", r=14, size=18)
d.line([(740, Y), (776, Y)], arrow=True)
d.text(788, Y, "X′", size=16, bold=True)
for a, b in ((56, 380), (420, 726)):
    d.line([(a, Y), (a, 50), (b, 50), (b, Y - 14)], arrow=True, dash="6 4")
    d.text((a + b) / 2, 36, "residual connection", size=13)
d.text(265, 176, "mixes the positions (rows)", size=13, color=BLUE)
d.text(624, 176, "same map at each position", size=13, color=RED)
d.save(__file__)
