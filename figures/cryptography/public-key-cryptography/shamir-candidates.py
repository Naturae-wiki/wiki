"""Polynomials modulo 17 that agree with two given Shamir shares but have different secrets.
Used by content/cryptography/public-key-cryptography/secret-sharing.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

P, KNOWN = 17, {1: 6, 2: 15}


def poly(s):
    return next((s, a, b) for a in range(P) for b in range(P)
                if all((s + a * x + b * x * x) % P == y for x, y in KNOWN.items()))


d = Diagram(720, 440)
at = d.axes(60, 390, 440, 350, [(x / 5, x) for x in range(6)], [(y / 16, y) for y in range(0, 17, 2)], "x")
d.text(20, 18, "value modulo 17", size=13, anchor="start")
for i, (s, color, dash) in enumerate(((3, BLUE, "3 4"), (11, RED, None), (16, OCHRE, "9 4"))):
    s, a, b = poly(s)
    pts = [at(x / 5, ((s + a * x + b * x * x) % P) / 16) for x in range(6)]
    d.line(pts, color=color, dash=dash, lw=2)
    for x, y in pts:
        d.node(x, y, r=5, fill=color, stroke=color)
    y = 60 + 70 * i
    d.line([(530, y), (570, y)], color=color, dash=dash, lw=2)
    d.text(580, y, f"secret {s}", size=14, anchor="start", bold=True)
    d.text(580, y + 20, f"{s} + {a}x + {b}x²", size=13, anchor="start")
for x, y in KNOWN.items():
    X, Y = at(x / 5, y / 16)
    d.box(X - 9, Y - 9, 18, 18, stroke=INK, lw=2)
d.box(541, 261, 18, 18, stroke=INK, lw=2)
d.text(580, 270, "known share", size=13, anchor="start")
d.save(__file__)
