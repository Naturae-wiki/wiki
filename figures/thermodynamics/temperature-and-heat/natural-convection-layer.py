"""Natural convection on a hot vertical plate, 30 cm tall, at 60 C in still air at 20 C.

Laminar boundary-layer (similarity) solution for a Prandtl number of 0.71. Left: the layer of warm
air, with its width exaggerated about ten times, and the upward speed in it. Right: temperature and
speed against distance from the plate, half way up.
Used by content/thermodynamics/temperature-and-heat/convection.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/natural-convection-layer.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    a = atan2(y1 - y0, x1 - x0)
    head = "".join(f"M{x1:.1f} {y1:.1f}L{x1 - 7 * cos(a + s):.1f} {y1 - 7 * sin(a + s):.1f}" for s in (-0.45, 0.45))
    path(f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}{head}", color, width)


PR, NU, G_BETA, DT = 0.71, 1.70e-5, 9.81 / 313.15, 40.0  # Prandtl, viscosity, g/T_film, T_s - T_inf
SHEAR, SLOPE = 0.677455, -0.502086  # f''(0) and theta'(0), found by shooting so that f', theta -> 0
STEP = 0.02


def rhs(s):
    f, u, w, th, q = s
    return (u, w, -3 * f * w + 2 * u * u - th, q, -3 * PR * f * q)


def solve(eta_max=9.0):
    """RK4 for f''' + 3 f f'' - 2 f'^2 + theta = 0, theta'' + 3 Pr f theta' = 0: [(eta, f', theta)]."""
    s, table = (0.0, 0.0, SHEAR, 1.0, SLOPE), []
    for i in range(int(eta_max / STEP) + 1):
        table.append((i * STEP, s[1], s[3]))
        k1 = rhs(s)
        k2 = rhs([a + STEP / 2 * b for a, b in zip(s, k1)])
        k3 = rhs([a + STEP / 2 * b for a, b in zip(s, k2)])
        k4 = rhs([a + STEP * b for a, b in zip(s, k3)])
        s = [a + STEP / 6 * (p + 2 * q + 2 * r + t) for a, p, q, r, t in zip(s, k1, k2, k3, k4)]
    return table


def mm(x):
    """Distance from the plate, in mm, for eta = 1 at height x (m)."""
    return 1000 * x / (G_BETA * DT * x**3 / NU**2 / 4) ** 0.25


def speed(x, fp):
    return 2 * sqrt(G_BETA * DT * x) * fp


SOL = solve()

# --- Left: the layer on the plate ---
X0, BOT, SX, SY = 84, 262, 7.4, 222 / 0.30  # px per mm outwards, px per metre upwards
edge = next(e for e, _, th in SOL if th < 0.02)      # layer edge: 2 % of the temperature difference
pts = [(X0 + SX * edge * mm(x), BOT - SY * x) for x in [0.30 * (i / 24) ** 2 for i in range(1, 25)]]
out.append(f'<path d="M{X0} {BOT}L' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
           + f'V{BOT - SY * 0.3:.1f}H{X0}Z" fill="{RED}" fill-opacity="0.13"/>')
curve([(X0, BOT)] + pts, RED, 1.5, "6 4")
out.append(f'<rect x="{X0 - 12}" y="{BOT - SY * 0.3:.0f}" width="12" height="{SY * 0.3:.0f}" fill="{RED}"/>')
for x in (0.05, 0.15, 0.25):
    for eta in (0.35, 1.0, 2.0, 3.1):
        fp = SOL[round(eta / STEP)][1]
        px, py = X0 + SX * eta * mm(x), BOT - SY * (x - 0.03)
        arrow(px, py, px, py - 190 * speed(x, fp), BLUE)
for y in (85, 155, 225):
    arrow(268, y, 230, y)
text(249, 72, "cool air", "middle")
text(249, 242, "drawn in", "middle")
vtext(62, 151, "hot plate, 60 °C")
text(150, 24, "warm layer (width exaggerated)", "middle")
arrow(36, BOT, 36, BOT - 222)
vtext(28, 151, "height, 0 to 30 cm")
text(150, 284, "speed of the air: length of arrows", "middle", BLUE)

# --- Right: profiles at 15 cm ---
A, B, R, T = 340, 600, 250, 40


def qx(d):
    return A + d / 20 * (B - A)


def qt(temp):
    return R - (temp - 20) / 40 * (R - T)


def qv(v):
    return R - v / 0.3 * (R - T)


path(f"M{A} {T}V{R}H{B}V{T}" + "".join(f"M{qx(d):.1f} {R}v4" for d in (0, 5, 10, 15, 20))
     + "".join(f"M{A} {qt(t):.1f}h-4" for t in (20, 30, 40, 50, 60))
     + "".join(f"M{B} {qv(v):.1f}h4" for v in (0, 0.1, 0.2, 0.3)))
m = mm(0.15)
near = [r for r in SOL[::8] if r[0] * m <= 20]
curve([(qx(e * m), qt(20 + 40 * th)) for e, _, th in near], RED, 2)
curve([(qx(e * m), qv(speed(0.15, fp))) for e, fp, _ in near], BLUE, 2, "7 4")
d0 = -m / SLOPE                                       # thickness of the equivalent still layer
path(f"M{qx(0):.1f} {qt(60):.1f}L{qx(d0):.1f} {qt(20):.1f}", INK, 1.3, "2 3")
for d in (0, 5, 10, 15, 20):
    text(qx(d), R + 17, d, "middle")
for t in (20, 30, 40, 50, 60):
    text(A - 7, qt(t) + 4, t, "end")
for v in (0, 0.1, 0.2, 0.3):
    text(B + 7, qv(v) + 4, f"{v:g}")
text(470, R + 34, "distance from the plate (mm)", "middle")
vtext(310, 145, "temperature (°C)")
vtext(640, 145, "upward speed (m/s)")
text(qx(5.6), qt(50), "temperature", color=RED)
text(qx(8.5), qv(0.17), "speed", color=BLUE)
text(470, 24, "half way up, at 15 cm", "middle")
out.append(f'<circle cx="{qx(d0):.1f}" cy="{R}" r="3.5"/>')
text(qx(d0) - 12, R - 5, f"{it('δ')} = {d0:.1f} mm", "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
