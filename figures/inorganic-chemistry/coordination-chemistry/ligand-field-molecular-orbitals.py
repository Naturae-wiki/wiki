"""Left: schematic molecular orbital diagram of an octahedral complex with sigma bonds only.
Right: the t2g and eg* levels computed with the two-level formula for three ligands with the same sigma bonding:
no pi orbitals, filled pi orbitals below the d level (donor), empty pi* orbitals above it (acceptor).
Used by content/inorganic-chemistry/coordination-chemistry/ligand-field-theory.md"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 440, font=13)


def levels(x, y, n, color, w=17, gap=4, dash=None):
    """n degenerate orbitals centred on x; returns left and right ends"""
    tot = n * w + (n - 1) * gap
    d = "".join(f"M{x - tot / 2 + i * (w + gap):g},{y:.1f}h{w}" for i in range(n))
    fig.raw(f'<path d="{d}" stroke="{color}" stroke-width="2.8"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    return x - tot / 2, x + tot / 2


XM, XO, XL = 52, 178, 306
fig.text(XM, 22, "metal", 14, weight="bold")
fig.text(XO, 22, "complex", 14, weight="bold")
fig.text(XL, 22, "ligands", 14, weight="bold")
metal = {"4p": (96, 3), "4s": (150, 1), "3d": (238, 5)}
ends = {}
for k, (y, n) in metal.items():
    ends[k] = levels(XM, y, n, INK, 14 if n == 5 else 17, 3)
    fig.text(XM, y - 8, k, 13)
yl = 330
lig = levels(XL, yl, 6, INK, 8, 3)
fig.text(XL, yl + 20, "6 σ pairs", 13)
mo = [("t_{1u}*", 58, 3, RED, "4p", 1), ("a_{1g}*", 92, 1, RED, "4s", 1), ("e_g*", 190, 2, RED, "3d", 1),
      ("t_{2g}", 238, 3, GREEN, "3d", 0), ("e_g", 338, 2, BLUE, "3d", 1), ("t_{1u}", 368, 3, BLUE, "4p", 1), ("a_{1g}", 398, 1, BLUE, "4s", 1)]
for name, y, n, c, src, both in mo:
    a, b = levels(XO, y, n, c, 15, 3, "5 4" if "*" in name else None)
    fig.line(ends[src][1] + 2, metal[src][0], a - 3, y, INK, 0.7, "2 3")
    if both:
        fig.line(b + 3, y, lig[0] - 2, yl, INK, 0.7, "2 3")
    fig.text(XO, y - 7, name, 13, c)
fig.arrow(134, 237, 134, 192, INK, 1.4, both=True)
fig.text(127, 197, "Δ_o", 14, anchor="end")
fig.text(XO, 432, "blue levels: 12 ligand electrons", 13, BLUE)

fig.line(346, 14, 346, 430, INK, 1)
# two-level model, energies in eV, metal d level at zero
upper = lambda g, V: -g / 2 + sqrt(g * g / 4 + V * V)
eg = upper(6.0, sqrt(3) * 1.8)
cases = [("π donor", upper(6.0, 2 * 0.5), "filled π"), ("σ only", 0.0, None), ("π acceptor", -upper(5.0, 2 * 0.8), "empty π*")]
Y = lambda e: 265 - 100 * e
fig.line(362, Y(0), 652, Y(0), INK, 1, "3 4")
for x, (name, t, side) in zip((406, 506, 606), cases):
    fig.text(x, 22, name, 14, weight="bold")
    levels(x, Y(eg), 2, RED, 18, 4, "5 4")
    levels(x, Y(t), 3, GREEN, 18, 4)
    fig.text(x, Y(eg) - 9, "e_g*", 13, RED)
    fig.text(x + 12, Y(t) - 8, "t_{2g}" + ("*" if t > 0 else ""), 13, GREEN, "start")
    fig.arrow(x + 4, Y(t) - 3, x + 4, Y(eg) + 3, INK, 1.4, both=True)
    fig.text(x - 3, (Y(t) + Y(eg)) / 2 + 5 - (12 if side == "empty π*" else 0), f"{(eg - t) * 96.485:.0f}", 14, anchor="end")
    if side == "filled π":
        levels(x, 376, 3, BLUE, 18, 4)
        fig.text(x, 396, "ligand π, full", 13, BLUE)
        fig.arrow(x, 366, x, Y(t) + 22, INK, 1.2, "4 3")
        fig.text(x + 8, 345, "pushed up", 13, anchor="start")
    if side == "empty π*":
        levels(x, 58, 3, INK, 18, 4, "5 4")
        fig.text(x, 48, "ligand π*, empty", 13)
        fig.arrow(x - 38, 66, x - 38, Y(t) - 8, INK, 1.2, "4 3")
        fig.text(x, 339, "pushed down", 13)
fig.text(506, 424, "splitting in kJ/mol, model values", 13)
fig.save(__file__)
print([round((eg - t) * 96.485, 1) for _, t, _ in cases], eg)
