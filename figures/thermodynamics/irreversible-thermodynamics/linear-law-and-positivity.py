"""Two limits on the linear laws.

Left: net rate of an elementary reaction against its affinity, 1 - exp(-A/RT) in units of the
forward rate, with its linear approximation. Right: entropy production for two unit forces mixed
at an angle, sigma = 1 + r sin(2 theta), for three strengths r of the coupling.
Used by content/thermodynamics/irreversible-thermodynamics/fluxes-and-forces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/irreversible-thermodynamics/linear-law-and-positivity.py
"""
from math import exp, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="start", color=INK, size=12, rot=None):
    """Text at a pixel position; rot turns it about that point."""
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def head(x, y, dx, dy, color=INK, s=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<polygon points="{x:.1f},{y:.1f} {x - a - b * .45:.1f},{y - b + a * .45:.1f} '
               f'{x - a + b * .45:.1f},{y - b - a * .45:.1f}" fill="{color}"/>')


def write(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
           f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

Y0, Y1 = 262, 40
# Left plot: affinity from -1 to 3 (units of RT), rate from -2 to 3.
L0, L1 = 52, 305


def lx(a):
    return L0 + (a + 1) / 4 * (L1 - L0)


def ly(v):
    return Y0 - (v + 2) / 5 * (Y0 - Y1)


path(f"M{L0} {ly(0):.1f}H{L1}M{lx(0):.1f} {Y0}V{Y1}")
curve([(lx(-1 + i / 10), ly(1 - exp(1 - i / 10))) for i in range(41)], RED, 2.4)
curve([(lx(-1), ly(-1)), (lx(3), ly(3))], BLUE, 2, "7 4")
for a in (-1, 1, 2, 3):
    path(f"M{lx(a):.1f} {ly(0):.1f}v5")
    text(lx(a), ly(0) + 18, str(a).replace("-", "−"), "middle")
for v in (-2, -1, 1, 2, 3):
    path(f"M{lx(0):.1f} {ly(v):.1f}h-5")
    text(lx(0) - 8, ly(v) + 4, str(v).replace("-", "−"), "end")
text(lx(1.5), ly(2.25), "linear law", "end", BLUE)
text(lx(3), ly(0.93) - 12, "actual rate", "end", RED)
text(lx(1.55), ly(-0.75), "affinity / RT", "middle")
text(lx(0) + 8, Y0 - 4, "net rate / forward rate")
text((L0 + L1) / 2, 20, "a reaction leaves the linear regime", "middle")

# Right plot: angle 0 to 180 degrees, sigma from -0.5 to 2.5.
R0, R1 = 392, 640


def rx(t):
    return R0 + t / 180 * (R1 - R0)


def ry(s):
    return Y0 - (s + 0.5) / 3 * (Y0 - Y1)


def sigma(t, r):
    return 1 + r * sin(2 * t * pi / 180)


STEP = 5
neg = [t for t in range(91, 181) if sigma(t, 1.3) < 0]
area = "M" + "L".join(f"{rx(t):.1f} {ry(sigma(t, 1.3)):.1f}" for t in neg[::4] + neg[-1:]) + "Z"
out.append(f'<path d="{area}" fill="{RED}" fill-opacity="0.3"/>')
path(f"M{R0} {Y1}V{Y0}M{R0} {ry(0):.1f}H{R1}")
for r, c, w, d in ((0, INK, 1.6, "2 4"), (0.6, BLUE, 2.2, "8 4"), (1.3, RED, 2.4, "")):
    curve([(rx(t), ry(sigma(t, r))) for t in range(0, 181, STEP)], c, w, d)
for t in (45, 90, 135, 180):
    path(f"M{rx(t):.1f} {ry(0):.1f}v5")
for t in (45, 90):
    text(rx(t), ry(0) + 18, f"{t}°", "middle")
text(rx(180), ry(0) + 18, "180°", "middle")
for v in (0, 1, 2):
    path(f"M{R0} {ry(v):.1f}h-5")
    text(R0 - 8, ry(v) + 4, str(v), "end")
text(rx(45), ry(2.3) - 9, "r = 1.3, impossible", "middle", RED)
text(rx(45), ry(1.2), "r = 0.6", "middle", BLUE)
text(rx(135), ry(1) - 7, "r = 0", "middle")
text(rx(135), ry(-0.3) + 18, "σ &lt; 0", "middle", RED)
text((R0 + R1) / 2, Y0 + 32, "direction of the pair of forces, θ", "middle")
text(R0 - 30, (Y0 + Y1) / 2, "entropy production σ", "middle", rot=-90)
text((R0 + R1) / 2, 20, "too strong a coupling breaks the second law", "middle")
write(660, 308)
