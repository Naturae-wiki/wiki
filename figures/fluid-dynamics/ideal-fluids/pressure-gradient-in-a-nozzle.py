"""The Euler equation at work.

Left: the forces on a small box of fluid: pressure on two opposite faces and weight. Right: steady
flow of water in a horizontal nozzle where the speed grows linearly from 2 to 8 m/s over 0.30 m.
Top, the nozzle to scale along its length (its radius follows from continuity) with one parcel at
equal time intervals; bottom, the pressure from the Euler equation, dp/dx = -rho v dv/dx,
integrated numerically.
Used by content/fluid-dynamics/ideal-fluids/euler-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/ideal-fluids/pressure-gradient-in-a-nozzle.py
"""
from math import exp, hypot, log, sqrt
from pathlib import Path

W, H = 660, 380
RHO = 1000.0                # density of water, kg/m^3
V0, V1, LEN = 2.0, 8.0, 0.30
K = (V1 - V0) / LEN         # dv/dx, 1/s

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")




def v(x):
    return V0 + K * x


out = [text(125, 22, "Forces on a box of fluid")]
# --- Left: the box, drawn as a rectangle with an arrow for each force ---
L, R, T, B = 85, 165, 120, 190
out.append(area([(L, T), (R, T), (R, B), (L, B)], BLUE, 0.2, INK))
out.append(arrow(L - 62, 155, L, 155, INK, 2.4) + arrow(R + 36, 155, R, 155, INK, 2.4))
out.append(text(L - 32, 143, "p(x)") + text(R + 34, 143, "p(x + dx)"))
out.append(arrow(125, 155, 125, 238, OCHRE, 2.4) + text(134, 232, "weight", OCHRE, "start"))
out.append(line([(L, T - 8), (L, T - 18)], INK, 1) + line([(R, T - 8), (R, T - 18)], INK, 1))
out.append(line([(L, T - 13), (R, T - 13)], INK, 1) + text(125, T - 20, "dx"))
out.append(arrow(95, 278, 155, 278, RED, 2.6, "7 3") + text(125, 300, "acceleration due to pressure:", RED))
out.append(text(125, 318, "from high to low pressure", RED))

# --- Right: nozzle and pressure ---
X0, X1 = 325, 635


def px(x):
    return X0 + (X1 - X0) * x / LEN


YC, R0 = 90, 44             # axis of the nozzle and inlet radius, pixels
out.append(text(480, 22, "Nozzle: speed from 2 to 8 m/s"))
xs = [LEN * i / 30 for i in range(31)]
wall = [(px(x), R0 * sqrt(V0 / v(x))) for x in xs]
up, down = [(a, YC - r) for a, r in wall], [(a, YC + r) for a, r in wall]
out.append(area(up + down[::-1], BLUE, 0.15) + line(up, INK, 2) + line(down, INK, 2))
total = log(V1 / V0) / K    # transit time
for i in range(6):          # x(t) solves dx/dt = V0 + K x
    x = V0 * (exp(K * total * i / 5) - 1) / K
    out.append(dot(px(x), YC, RED, 4.5))
out.append(text(480, 156, f"red: one parcel every {1000 * total / 5:.0f} ms", RED))

PT, PB = 185, 318           # pressure plot, 0 to -32 kPa


def py(p):
    return PT + (PB - PT) * (-p / 32)


n = 600
ps, p = [0.0], 0.0
for i in range(n):          # midpoint rule for dp = -rho v dv
    p -= RHO * v(LEN * (i + 0.5) / n) * K * LEN / n
    ps.append(p)
out.append(line([(X0, PT - 8), (X0, PB), (X1, PB)], INK, 1.2))
out.append(line([(px(LEN * i / n), py(ps[i] / 1000)) for i in range(0, n + 1, 20)], BLUE, 2.4))
for q in (0, -10, -20, -30):
    out.append(line([(X0 - 4, py(q)), (X0, py(q))], INK, 1.2) + text(X0 - 8, py(q) + 5, str(q).replace("-", "−"), anchor="end"))
for q in (0, 0.1, 0.2, 0.3):
    out.append(line([(px(q), PB), (px(q), PB + 4)], INK, 1.2) + text(px(q), PB + 19, f"{q:g}"))
out.append(text(480, PB + 39, "position x along the nozzle (m)"))
out.append(f'<text transform="translate(282 {(PT + PB) / 2:.0f}) rotate(-90)" text-anchor="middle" font-size="13">p − p(0) (kPa)</text>')
write(out)
