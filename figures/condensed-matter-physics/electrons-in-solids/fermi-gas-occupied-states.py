"""Occupied states of a free electron gas: density of states times Fermi-Dirac occupation.

The density of states g(E) grows as sqrt(E). At T = 0 every state below the Fermi energy
E_F is filled (shaded region, solid edge). At kT = 0.05 E_F (dashed curve, exaggerated
compared with a metal at room temperature, where kT is about 0.004 E_F) only states within
a few kT of E_F change: a sliver just below E_F empties and a sliver just above fills.
Energies are in units of E_F; the chemical potential shift at this temperature is below
0.1 per cent and is neglected.
Used by content/condensed-matter-physics/electrons-in-solids/free-fermi-gas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/electrons-in-solids/fermi-gas-occupied-states.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 330
X0, X1, Y0, Y1 = 70, 600, 280, 40
E_MAX, G_MAX = 1.5, 1.35
KT = 0.05

gx = lambda E: X0 + (X1 - X0) * E / E_MAX
gy = lambda g: Y0 - (Y0 - Y1) * g / G_MAX


def fd(E):
    return 1 / (math.exp((E - 1) / KT) + 1)


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


Es = [i * 0.01 for i in range(151)]
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
# T = 0: filled region under sqrt(E) up to E_F.
fill = " ".join(f"{gx(E):.0f},{gy(math.sqrt(E)):.0f}" for E in Es if E <= 1.0)
parts.append(f'<polygon points="{gx(0):.0f},{gy(0):.0f} {fill} {gx(1):.0f},{gy(0):.0f}" '
             f'fill="{OCHRE}" fill-opacity="0.3" stroke="none"/>')
# Density of states (full curve).
pts = " ".join(f"{gx(E):.0f},{gy(math.sqrt(E)):.0f}" for E in Es)
parts.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="2 3"/>')
# T = 0 occupied edge.
parts.append(seg(gx(1), gy(0), gx(1), gy(1), OCHRE, 2.2))
# Finite T occupied density.
pts = " ".join(f"{gx(E):.0f},{gy(math.sqrt(E) * fd(E)):.0f}" for E in Es)
parts.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 3"/>')
# Axes.
parts += [seg(X0, Y0, X1 + 8, Y0), seg(X0, Y0, X0, Y1 - 8)]
for E in (0, 0.5, 1.0, 1.5):
    parts += [seg(gx(E), Y0, gx(E), Y0 + 4), text(gx(E), Y0 + 17, f"{E:g}", INK, 11)]
parts += [text((X0 + X1) / 2, Y0 + 38, "energy E / E_F", INK, 12),
          text(X0 - 30, (Y0 + Y1) / 2, "number of electrons per unit energy", INK, 12, "middle",
               f' transform="rotate(-90 {X0 - 30} {(Y0 + Y1) / 2})"')]
# Window of +-2 kT around E_F.
for E in (1 - 2 * KT, 1 + 2 * KT):
    parts.append(seg(gx(E), gy(0), gx(E), gy(1.28), RED, 1, "2 2"))
parts += [text(gx(1), gy(1.30) - 4, "≈ 4kT", RED, 12),
          text(gx(0.42), gy(0.25), "filled at T = 0", INK, 12),
          text(gx(1.14), gy(1.32), "g(E) grows as √E", INK, 12, "start")]
# Legend.
lx, ly = X0 + 20, Y1 + 4
parts += [f'<rect x="{lx}" y="{ly - 9}" width="22" height="11" fill="{OCHRE}" fill-opacity="0.3" stroke="{OCHRE}" stroke-width="1.5"/>',
          text(lx + 30, ly, "occupied states, T = 0", INK, 12, "start"),
          seg(lx, ly + 18, lx + 22, ly + 18, BLUE, 2, "6 3"),
          text(lx + 30, ly + 22, "occupied states, kT = 0.05 E_F", BLUE, 12, "start"),
          seg(lx, ly + 40, lx + 22, ly + 40, INK, 1.4, "2 3"),
          text(lx + 30, ly + 44, "all available states g(E)", INK, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
