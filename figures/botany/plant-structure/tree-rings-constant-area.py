"""Cross-section of a 12-year stem whose rings are computed: every year adds 6 cm^2 of wood around a core
of radius 1 cm, except year 8 (3 cm^2). Beside it, the widths of the same rings.
Used by botany/plant-structure/stems-and-secondary-growth."""
import sys
from math import cos, pi, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

AREA, R0, YEARS, DRY = 6.0, 1.0, 12, 8
r = [R0]
for n in range(1, YEARS + 1):
    r.append(sqrt(r[-1] ** 2 + AREA * (0.5 if n == DRY else 1) / pi))
fig = Svg(660, 390, 13)
CX, CY, S = 166, 214, 25              # centre and pixels per cm
fig.text(CX, 24, "Stem after 12 years", 14, weight="bold")
RC = S * r[-1]
fig.circle(CX, CY, RC + 21, "#8a6f55", INK, 1.2)     # cork and dead outer tissue
fig.circle(CX, CY, RC + 11, "#d9b48f", INK, 0.8)     # living phloem
for n in range(YEARS, 0, -1):
    fig.circle(CX, CY, S * r[n], "#f0dfbd" if n != DRY else "#d9a08f", OCHRE if n < YEARS else GREEN,
               1.8 if n < YEARS else 3.5)
fig.circle(CX, CY, S * R0, "#fbf8f2", INK, 1)
fig.text(CX, CY + 4, "core")
LX = 338


def label(angle, radius, ly, s):
    a = radians(angle)
    x, y = CX + radius * cos(a), CY - radius * sin(a)
    fig.line(x, y, LX - 6, ly - 4, INK, 1)
    fig.circle(x, y, 2, INK, INK, 1)
    fig.text(LX, ly, s, anchor="start")


label(52, RC + 16, 82, "cork")
label(38, RC + 6, 118, "phloem")
label(24, RC, 154, "cambium")
label(8, S * (r[10] + r[11]) / 2, 194, "wood")
label(-14, S * (r[DRY - 1] + r[DRY]) / 2, 262, "dry year 8")
fig.line(20, 374, 20 + 2 * S, 374, INK, 2.5)
fig.text(20 + 2 * S + 8, 379, "2 cm", anchor="start")
# widths
G0, G1, B, T = 462, 646, 330, 62
fig.text((G0 + G1) / 2, 24, "Ring width (mm)", 14, weight="bold")
sy = (B - T) / 8
for v in (0, 2, 4, 6, 8):
    fig.line(G0, B - v * sy, G1, B - v * sy, "#cfc6b8" if v else INK, 1)
    fig.text(G0 - 8, B - v * sy + 5, str(v), anchor="end")
step = (G1 - G0) / YEARS
for n in range(1, YEARS + 1):
    h = 10 * (r[n] - r[n - 1]) * sy
    fig.rect(G0 + (n - 1) * step + 2, B - h, step - 4, h, "#d9a08f" if n == DRY else "#f0dfbd", INK, 1)
    if n in (1, 4, 8, 12):
        fig.text(G0 + (n - 0.5) * step, B + 18, str(n))
even = [sqrt(R0 ** 2 + n * AREA / pi) for n in range(YEARS + 1)]
fig.path([(G0 + (n - 0.5) * step, B - 10 * (even[n] - even[n - 1]) * sy) for n in range(1, YEARS + 1)],
         BLUE, 2, "5 4")
fig.text(562, 162, "same area", color=BLUE, anchor="start")
fig.text(562, 179, "every year", color=BLUE, anchor="start")
fig.text((G0 + G1) / 2, B + 38, "year of growth")
fig.save(__file__)
