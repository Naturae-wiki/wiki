"""Microcanonical ensemble of a one-dimensional harmonic oscillator.

Left: phase plane in scaled units, x/A against p/(m omega A), where A is the amplitude at energy E.
The energy surface H = E is the unit circle; the shell between E and E + dE is a thin ring. Points
of a microcanonical ensemble are spread evenly along it, which is also where one oscillator is
found at equally spaced times.
Right: the resulting distribution of position, P(x) = 1 / (pi sqrt(A^2 - x^2)), with bars giving
the share of the shell that falls in each of eight bins of x; it is largest near the turning points.
Used by content/statistical-mechanics/foundations/phase-space-statistics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/foundations/oscillator-energy-shell.py
"""
from math import asin, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 320
CX, CY, R = 170, 160, 110     # left panel: centre and radius (pixels) of the circle H = E
DR = 9                        # thickness of the drawn shell, pixels (exaggerated)
N_PTS = 48                    # ensemble points on the shell
N_BINS = 8                    # histogram bins over -A < x < A
# Right panel: plot box. x/A from -1 to 1; density in units of 1/A from 0 to P_MAX.
PX0, PX1, PY0, PY1 = 440, 690, 260, 40
P_MAX = 1.5


def text(x, y, s, colour=INK, size=13, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{st}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.4, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{extra}/>')


def px(u):
    return PX0 + (PX1 - PX0) * (u + 1) / 2


def py(d):
    return PY0 - (PY0 - PY1) * d / P_MAX


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
# Left panel: axes, shell, points.
parts += [seg(CX - R - 30, CY, CX + R + 30, CY), seg(CX, CY + R + 30, CX, CY - R - 30),
          text(CX + R + 34, CY + 18, "x / A", INK, 13, "end", True),
          text(CX + 8, CY - R - 22, "p / (mωA)", INK, 13, "start", True)]
parts.append(f'<circle cx="{CX}" cy="{CY}" r="{R + DR / 2}" fill="none" stroke="{BLUE}" stroke-width="1.2"/>')
parts.append(f'<circle cx="{CX}" cy="{CY}" r="{R - DR / 2}" fill="none" stroke="{BLUE}" stroke-width="1.2" '
             'stroke-dasharray="4 3"/>')
for k in range(N_PTS):
    th = 2 * pi * (k + 0.5) / N_PTS
    u, v = cos(th), sin(th)
    parts.append(f'<circle cx="{CX + R * u:.1f}" cy="{CY - R * v:.1f}" r="3" fill="{RED}"/>')
parts += [text(CX + 0.72 * R + 22, CY - 0.72 * R - 18, "H = E + dE", BLUE, 12, "start"),
          text(CX + 0.45 * R, CY - 0.30 * R, "H = E", BLUE, 12, "middle"),
          seg(CX + R * 0.5 + 18, CY - R * 0.36, CX + R * 0.74, CY - R * 0.62, BLUE, 1, "2 2"),
          text(CX, H - 12, "dots: equal phase-space weight on the shell", RED, 12)]
# Right panel: axes.
parts += [seg(PX0, PY0, PX1 + 6, PY0), seg(PX0, PY0, PX0, PY1 - 6)]
for u in (-1, 0, 1):
    parts += [seg(px(u), PY0, px(u), PY0 + 5), text(px(u), PY0 + 19, f"{u}", INK, 12)]
for d in (0, 0.5, 1.0):
    parts += [seg(PX0 - 5, py(d), PX0, py(d)), text(PX0 - 9, py(d) + 4, f"{d:g}", INK, 12, "end")]
parts += [text((PX0 + PX1) / 2, PY0 + 38, "x / A", INK, 13, italic=True),
          text(PX0 - 12, PY1 - 12, "A·P(x)", INK, 13, "start", True)]
# Share of the shell in each bin of x (exact, from the integral of P), as a density in units of 1/A.
width = 2 / N_BINS
for b in range(N_BINS):
    lo = -1 + b * width
    dens = (asin(min(lo + width, 1.0)) - asin(lo)) / pi / width
    parts.append(f'<rect x="{px(lo) + 1:.1f}" y="{py(dens):.1f}" width="{px(lo + width) - px(lo) - 2:.1f}" '
                 f'height="{PY0 - py(dens):.1f}" fill="{OCHRE}" fill-opacity="0.35" stroke="{OCHRE}"/>')
# Exact arcsine density.
pts = []
n = 80
for i in range(n + 1):
    u = -0.965 + 1.93 * i / n
    pts.append(f"{px(u):.1f},{py(1 / (pi * sqrt(1 - u * u))):.1f}")
parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="2"/>')
parts += [text(px(0) + 4, py(1 / pi) - 12, "1 / (π√(1 − x²/A²))", INK, 12),
          text(px(0), py(1.3), "bars: share of the shell per bin", OCHRE, 12)]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
