"""Ring of the 16 four-bit patterns with unsigned and two's complement values, and the
walk 5 + 4 across the signed boundary. Used by integer-representation."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

N = 4
M = 2 ** N
CX, CY, R = 310, 235, 165
d = Diagram(620, 470)


def at(k, r):
    t = -math.pi / 2 + 2 * math.pi * k / M
    return CX + r * math.cos(t), CY + r * math.sin(t)


for u in range(M):
    s = u - M if u >> (N - 1) else u
    x, y = at(u, R)
    d.box(x - 25, y - 13, 50, 26, f"{u:04b}", fill=PALE["red"] if s < 0 else PALE["blue"], r=5, mono=True)
    t = -math.pi / 2 + 2 * math.pi * u / M
    x, y = CX + (R + 66) * math.cos(t), CY + (R + 36) * math.sin(t)
    d.text(x, y, f"{u} ({s})".replace("-", "−"), size=14)

start, step = 5, 4
pts = [at(start + step * i / 40, R - 36) for i in range(41)]
d.line(pts, color=RED, lw=2.5, arrow=True)
res = (start + step) % M
sres = res - M if res >> (N - 1) else res
d.line([at(M / 2 - .5, R - 60), at(M / 2 - .5, R + 62)], color=INK, dash="5 4")
d.line([at(-.5, R - 60), at(-.5, R + 62)], color=BLUE, dash="2 3")
d.text(CX, CY - 40, f"{start} + {step} in {N} bits", bold=True)
d.text(CX, CY - 16, f"unsigned: {res}, correct")
d.text(CX, CY + 8, f"signed: {sres}, overflow".replace("-", "−"), color=RED)
d.text(CX, CY + 40, "outside: unsigned (signed)", size=13)
x, y = at(M / 2 - .5, R + 62)
d.text(x + 8, y + 4, "signed boundary", size=13, anchor="start")
x, y = at(-.5, R + 62)
d.text(x - 8, y - 2, "unsigned boundary", size=13, anchor="end", color=BLUE)
d.save(__file__)
