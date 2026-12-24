"""Top: protonation of propene at either end of the double bond, secondary against primary carbocation.
Bottom: anti addition of bromine to (E)- and (Z)-but-2-ene through a bromonium ion: meso and racemic products.
Used by organic-chemistry/reaction-mechanisms/electrophilic-addition-to-alkenes."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 580)
fig.text(330, 24, "HBr and propene: the proton chooses the end that gives the better cation", 15, weight="bold")
Y = 112
p = fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0)], [(0, 1, 1), (1, 2, 2)], 62, Y, scale=36)
h = fig.molecule([("H", 0, 0), ("Br", 1.1, 0)], [(0, 1, 1)], 152, Y - 32, scale=38)
mx, my = (p[1][0] + p[2][0]) / 2, (p[1][1] + p[2][1]) / 2
fig.curved(mx + 4, my - 7, mx + 12, my - 38, h[0][0] - 7, h[0][1] - 4)
hx = (h[0][0] + h[1][0]) / 2
fig.curved(hx, h[0][1] + 5, hx + 12, h[0][1] + 32, h[1][0], h[1][1] + 13)
for a, y in (("1", p[2][1] + 17), ):
    fig.text(p[2][0], y, a, 13, BLUE)
fig.text(p[1][0], p[1][1] - 9, "2", 13, BLUE)
fig.arrow(200, 102, 262, 76)
fig.arrow(200, 126, 262, 156, dash="4 4")
fig.text(226, 74, "H to C1", 13, BLUE)
fig.text(222, 164, "H to C2", 13, BLUE)
q = fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0)], [(0, 1, 1), (1, 2, 1)], 318, 72, scale=36)
fig.text(q[1][0], q[1][1] - 8, "+", 17, RED, weight="bold")
fig.text(318, 104, "secondary", 13)
q = fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0)], [(0, 1, 1), (1, 2, 1)], 318, 158, scale=36)
fig.text(q[2][0] + 10, q[2][1] + 2, "+", 17, RED, weight="bold")
fig.text(318, 192, "primary: too high in energy", 13)
fig.arrow(378, 72, 440, 72)
fig.text(409, 62, "+ Br^−", 13)
fig.arrow(378, 156, 440, 156, dash="4 4")
fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("Br", 0.87, 1.4)], [(0, 1, 1), (1, 2, 1), (1, 3, 1)], 494, 66, scale=32)
fig.text(538, 66, "2-bromopropane", 13, anchor="start")
fig.text(538, 84, "main product", 13, anchor="start")
fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("Br", 2.6, 0.5)], [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 500, 152, scale=32)
fig.text(556, 160, "1-bromopropane", 13, anchor="start")
fig.text(556, 177, "traces at most", 13, anchor="start")

fig.line(14, 212, 646, 212, "#d0c7ba", 1)
fig.text(330, 236, "Bromine and but-2-ene: the second Br arrives from the opposite face", 15, weight="bold")


def bond(k):
    return "wedge" if k > 0 else "hash"


def row(y, right, alkene, name, label):
    """right = -1: CH3 groups on opposite faces of the drawing (E alkene); 1: same (Z alkene)."""
    fig.molecule(alkene, [(0, 1, 1), (1, 2, 2), (2, 3, 1)], 64, y, scale=34)
    fig.text(64, y + 42, name, 13)
    fig.arrow(118, y, 172, y)
    fig.text(145, y - 10, "+ Br_2", 13)
    fig.text(145, y + 20, "− Br^−", 13)
    S = 46
    b = fig.molecule([("", 0, 0), ("", 1.1, 0), ("Br", 0.55, 0.95), ("<H_3C", -0.85, -0.5), ("H", -0.95, 0.05), ("CH_3", 1.95, -0.5) if right > 0 else ("H", 1.95, -0.5),
                      ("H", 2.05, 0.05) if right > 0 else ("CH_3", 2.05, 0.05)],
                     [(0, 1, 1), (0, 2, 1), (1, 2, 1), (0, 3, "wedge"), (0, 4, "hash"), (1, 5, "wedge"), (1, 6, "hash")], 268, y - 4, scale=S)
    fig.text(b[2][0] + 17, b[2][1] - 3, "+", 16, RED, weight="bold")
    fig.text(330, y + 66, "Br^−", 15, BLUE)
    fig.curved(318, y + 52, 308, y + 34, b[1][0] + 3, b[1][1] + 8, BLUE)
    fig.curved((b[1][0] + b[2][0]) / 2 + 3, (b[1][1] + b[2][1]) / 2 - 3, b[1][0] + 16, b[2][1] + 6, b[2][0] + 13, b[2][1] + 3, RED)
    fig.arrow(362, y, 408, y)
    # Br stays above the left carbon, the new Br is below the right carbon
    fig.molecule([("", 0, 0), ("", 1.1, 0), ("Br", -0.35, 1.05), ("Br", 1.45, -1.05), ("<H_3C", -0.85, -0.5), ("H", -0.95, 0.05),
                  ("CH_3", 1.95, 0.5) if right > 0 else ("H", 1.95, 0.5), ("H", 2.05, -0.05) if right > 0 else ("CH_3", 2.05, -0.05)],
                 [(0, 1, 1), (0, 2, 1), (1, 3, 1), (0, 4, "wedge"), (0, 5, "hash"), (1, 6, "wedge"), (1, 7, "hash")], 522, y - 6, scale=S)
    fig.text(522, y + 72, label, 13, weight="bold")


row(306, -1, [("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.6, 0.5)], "(E)-but-2-ene", "(2R,3S), meso: one compound")
fig.line(60, 392, 600, 392, "#e3dbcd", 1)
row(464, 1, [("", 0, 0), ("", 0.5, 0.87), ("", 1.5, 0.87), ("", 2, 0)], "(Z)-but-2-ene", "(2R,3R) and as much (2S,3S)")
fig.text(330, 566, "Attack at the other carbon of the ring gives the same meso compound (top) or the (2S,3S) form (bottom).", 13, italic=True)
# keep the file small: the six strokes of each hashed bond become one path
parts, run = [], []
for part in fig.parts + [""]:
    m = re.fullmatch(r'<line x1="(\S+)" y1="(\S+)" x2="(\S+)" y2="(\S+)" stroke="\S+" stroke-width="1.4" stroke-linecap="round"/>', part)
    if m:
        run.append("M{},{}L{},{}".format(*m.groups()))
        continue
    if run:
        parts.append(f'<path d="{"".join(run)}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>')
        run = []
    parts.append(part)
fig.parts = parts[:-1]
fig.save(__file__)
