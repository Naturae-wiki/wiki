"""The ring of six programs in the proof that three generals cannot tolerate one traitor.
Used by computer-networks/distributed-systems/byzantine-fault-tolerance."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

d = Diagram(760, 400)
CX, CY, R = 380, 205, 105
names = ["C", "L1", "L2", "C'", "L1'", "L2'"]
angle = [-120 + 60 * i for i in range(6)]  # C, L1 on top; L2 right; C', L1' below; L2' left
P = [(CX + R * math.cos(math.radians(a)), CY + R * math.sin(math.radians(a))) for a in angle]
for i in range(6):
    d.edge(P[i], P[(i + 1) % 6], r=22, color=INK if i < 3 else GREY, lw=2.5 if i < 3 else 1.5)
for i, (x, y) in enumerate(P):
    used = i < 4
    d.node(x, y, names[i], r=22, fill=PALE["blue"] if i in (0, 3) else "#ffffff",
           stroke=INK if used else GREY, color=INK if used else GREY, bold=used)
d.text(P[0][0] - 32, P[0][1], "order 1", size=13, anchor="end")
d.text(P[3][0] + 32, P[3][1] + 6, "order 0", size=13, anchor="start")
d.text(CX, 34, "1. as if L2 were the traitor:", size=14, color=GREEN)
d.text(CX, 53, "L1 decides 1", size=14, color=GREEN, bold=True)
d.line([(CX, 64), (CX, P[0][1] - 6)], color=GREEN, dash="3 4")
mx, my = (P[1][0] + P[2][0]) / 2, (P[1][1] + P[2][1]) / 2
d.text(mx + 58, my - 26, "3. as if C were the traitor:", size=14, color=RED, anchor="start")
d.text(mx + 58, my - 7, "L1 and L2 agree", size=14, color=RED, bold=True, anchor="start")
d.line([(mx + 5, my - 3), (mx + 52, my - 16)], color=RED, dash="3 4")
nx, ny = (P[2][0] + P[3][0]) / 2, (P[2][1] + P[3][1]) / 2
d.text(nx + 58, ny - 10, "2. as if L1 were the traitor:", size=14, color=BLUE, anchor="start")
d.text(nx + 58, ny + 9, "L2 decides 0", size=14, color=BLUE, bold=True, anchor="start")
d.line([(nx + 5, ny), (nx + 52, ny)], color=BLUE, dash="3 4")
d.text(CX, 350, "The three claims concern one and the same run, and they contradict each other.", size=13)
d.text(CX, 370, "Grey programs only complete the ring.", size=13)
d.save(__file__)
