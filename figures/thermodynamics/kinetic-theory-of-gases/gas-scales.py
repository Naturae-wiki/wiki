"""Air at 20 degrees C and 1 atm drawn to scale, beside a liquid at the same scale.

Left: a slab of gas as thick as the mean spacing, with molecules of diameter 0.37 nm at random
positions and random (Maxwell) velocities. Right: liquid nitrogen at the same magnification, and
the three lengths of the model (diameter, spacing, mean free path) on a logarithmic ruler.
Used by content/thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/kinetic-theory-of-gases/gas-scales.py
"""
from math import atan2, cos, hypot, log10, pi, sin, sqrt
from pathlib import Path
from random import Random

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 296
SCALE = 18.0                                # pixels per nanometre
DIAM = 0.37                                 # molecular diameter, nm
N_GAS = 101325 / (1.380649e-23 * 293.15) * 1e-27    # molecules per nm^3
SPACING = N_GAS ** (-1 / 3)                 # mean spacing, nm
MFP = 1 / (sqrt(2) * N_GAS * pi * DIAM**2)  # mean free path, nm
N_LIQUID = 807 / 28.014e-3 * 6.02214e23 * 1e-27     # liquid nitrogen at 77 K, 807 kg/m^3
X0, Y0, BW, BH = 16, 34, 292, 208           # gas window
RX, DECADE = 372, 62                        # ruler: column of 0.1 nm, pixels per decade


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>'


def line(points, *style):
    """Polyline through pixel points, with the style arguments of path()."""
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style)


def arrow(x0, y0, x1, y1, color=INK, width=1.6, head=7):
    """Straight arrow from (x0, y0) to (x1, y1)."""
    a = atan2(y1 - y0, x1 - x0)
    p, q = ((x1 - head * cos(a + s), y1 - head * sin(a + s)) for s in (0.42, -0.42))
    xb, yb = x1 - 0.8 * head * cos(a), y1 - 0.8 * head * sin(a)
    return (line([(x0, y0), (xb, yb)], color, width)
            + f'<polygon points="{x1:.1f},{y1:.1f} {p[0]:.1f},{p[1]:.1f} {q[0]:.1f},{q[1]:.1f}" fill="{color}"/>')


out = []

def ruler(length):
    """Length in nm -> pixel column on the logarithmic ruler."""
    return RX + (log10(length) + 1) * DECADE


# --- Gas window ---
out.append(text(X0, 22, "gas: air at 20 °C and 1 atm"))
out.append(f'<rect x="{X0}" y="{Y0}" width="{BW}" height="{BH}" fill="none" stroke="{INK}"/>')
count = round(N_GAS * SPACING * BW * BH / SCALE**2)
rng, placed = Random(5), []
while len(placed) < count:
    x, y = rng.uniform(X0 + 30, X0 + BW - 30), rng.uniform(Y0 + 26, Y0 + BH - 26)
    if all(hypot(x - a, y - b) > 34 for a, b in placed):   # keep the arrows readable
        placed.append((x, y))
        vx, vy = rng.gauss(0, 15), rng.gauss(0, 15)        # 15 px per 290 m/s (one component)
        out.append(arrow(x, y, x + vx, y + vy, RED, 1.2, 5))
dots = "".join(f"M{x:.1f} {y:.1f}h.01" for x, y in placed)
out.append(path(dots, BLUE, round(DIAM * SCALE, 1), "", ' stroke-linecap="round"'))
out.append(path(f"M{X0} {Y0 + BH + 14}v6h{5 * SCALE:.0f}v-6"))
out.append(text(X0 + 5 * SCALE + 8, Y0 + BH + 22, "5 nm (arrows: velocities)"))

# --- Liquid at the same scale: a square lattice with the measured density ---
a = N_LIQUID ** (-1 / 3) * SCALE
rows = 11
out.append(text(348, 22, "liquid nitrogen, same scale"))
dots = "".join(f"M{352 + i * a:.1f} {Y0 + 5 + j * a:.1f}h.01" for i in range(rows) for j in range(rows))
out.append(path(dots, BLUE, round(DIAM * SCALE, 1), "", ' stroke-linecap="round"'))
out.append(text(446, 66, "In the liquid the molecules"))
out.append(text(446, 82, "touch; in the gas they are"))
out.append(text(446, 98, "about 9 diameters apart."))

# --- Ruler ---
y = 208
out.append(text(348, 146, "the three lengths of the model"))
out.append(path(f"M{RX} {y}H{ruler(1000):.0f}" + "".join(f"M{ruler(10.0**k):.0f} {y}v5" for k in range(-1, 4))))
for k, lab in zip(range(-1, 4), ("0.1", "1", "10", "100", "1000")):
    out.append(text(ruler(10.0**k), y + 19, lab, "middle"))
out.append(text(ruler(10), y + 38, "length (nm), logarithmic scale", "middle"))
for v, name, num, col, r in ((DIAM, "diameter", "0.37 nm", BLUE, 3.5), (SPACING, "spacing", "3.4 nm", GREEN, 4.5),
                             (MFP, "free path", "66 nm", RED, 5.5)):
    x = ruler(v)
    out.append(f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{col}"/>')
    out.append(text(x, y - 26, name, "middle", col))
    out.append(text(x, y - 11, num, "middle", col))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
