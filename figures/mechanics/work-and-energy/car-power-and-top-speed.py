"""A vehicle with 60 kW at the wheels and a resisting force of 200 N + 0.48 v^2. Left: the largest
driving force, P/v, against the resisting force; they meet at the top speed. Right: the power
needed to hold each speed, split into rolling resistance and air drag.
Used by content/mechanics/work-and-energy/power.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/car-power-and-top-speed.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
P = 60e3                    # power at the wheels, W
ROLL, DRAG = 200.0, 0.48    # rolling resistance (N) and drag coefficient (N s^2/m^2)
Y0, Y1 = 250, 35            # pixel rows of the bottom and the top of both plots
SX = 4.4                    # pixels per m/s

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points):
    """SVG path data through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')



def resist(v):
    """Total resisting force in newtons at speed v in m/s."""
    return ROLL + DRAG * v * v


lo, hi = 1.0, 200.0
for _ in range(60):         # bisection for the top speed: resist(v) * v = P
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if resist(mid) * mid < P else (lo, mid)
VMAX = lo


def axes(x0, ys, labels, title):
    path(f"M{x0} {Y1}V{Y0}H{x0 + 56 * SX:.1f}")
    path("".join(f"M{x0 + SX * v:.1f} {Y0}v4" for v in range(0, 51, 10)) + "".join(f"M{x0} {y:.1f}h-4" for y in ys))
    for v in range(0, 51, 10):
        text(x0 + SX * v, Y0 + 17, str(v))
    for y, s in zip(ys, labels):
        text(x0 - 8, y + 4, s, INK, "end")
    text(x0 + 27 * SX, Y0 + 37, f"speed {it('v')} (m/s)")
    text(0, 0, title, INK, "middle", f' transform="translate({x0 - 40} {(Y0 + Y1) / 2}) rotate(-90)"')


# --- Left: forces ---
XA = 60


def fy(f):
    return Y0 - f / 6500 * (Y0 - Y1)


axes(XA, [fy(1000 * i) for i in range(7)], [str(i) for i in range(7)], "force (kN)")
path(curve([(XA + SX * v, fy(P / v)) for v in [9.3 + 0.7 * i for i in range(66)]]), BLUE, 2.2)
path(curve([(XA + SX * v, fy(resist(v))) for v in range(0, 56, 5)]), RED, 2.2, ' stroke-dasharray="7 4"')
text(XA + SX * 16, fy(P / 15) - 4, f"largest driving force, {it('P')}/{it('v')}", BLUE, "start")
text(XA + SX * 4, fy(560), "resisting force", RED, "start")
dot(XA + SX * VMAX, fy(resist(VMAX)))
path(f"M{XA + SX * VMAX:.1f} {fy(resist(VMAX)) - 6:.1f}V{fy(2300):.1f}", INK, 0.8)
text(XA + SX * VMAX, fy(2650), "top speed", INK)
text(XA + SX * VMAX, fy(2650) - 15, f"{VMAX:.0f} m/s", INK)

# --- Right: powers ---
XB = 400


def py(p):
    return Y0 - p / 70e3 * (Y0 - Y1)


base = [(XB + SX * v, py(ROLL * v)) for v in (0, 25, 49)]
top = [(XB + SX * v, py(resist(v) * v)) for v in [2.45 * i for i in range(21)]]
out.append(f'<path d="{curve(base)}V{Y0}H{XB}Z" fill="{OCHRE}" fill-opacity="0.35"/>')
out.append(f'<path d="{curve(top)}L{"L".join(f"{x:.1f} {y:.1f}" for x, y in reversed(base))}Z" '
           f'fill="{RED}" fill-opacity="0.15"/>')
axes(XB, [py(1e4 * i) for i in range(8)], [str(10 * i) for i in range(8)], "power (kW)")
path(curve(base), OCHRE, 1.8, ' stroke-dasharray="3 3"')
path(curve(top), RED, 2.2)
path(f"M{XB} {py(P):.1f}H{XB + 54 * SX:.1f}", BLUE, 1.8, ' stroke-dasharray="8 4"')
text(XB + 6, py(P) - 7, "available at the wheels", BLUE, "start")
for v in (25, 35):
    y = py(resist(v) * v)
    dot(XB + SX * v, y)
    text(XB + SX * v - 8, y - 6, f"{resist(v) * v / 1e3:.1f}", INK, "end")
dot(XB + SX * VMAX, py(P))
text(XB + SX * 34, py(13500), "air drag", RED, "start")
text(XB + SX * 34, py(3000), "rolling", INK, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
