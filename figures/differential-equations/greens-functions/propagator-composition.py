"""Left: the composition rule for diffusion. After 10 s a point release has the lower profile; each
slice of it spreads for 30 s more (dashed), and the slices add up to the 40 s profile.
Right: diffusion kernel and free Schroedinger kernel at the same D t, with D = hbar/2m.
Used by content/differential-equations/greens-functions/propagators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/greens-functions/propagator-composition.py
"""
from math import cos, exp, hypot, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


def text(x, y, s, color=INK, anchor="start", size=12):
    """A label; *x* in the string is set in italics."""
    parts = s.replace("-", "−").split("*")
    s = "".join(f'<tspan font-style="italic">{p}</tspan>' if i % 2 else p
                for i, p in enumerate(parts))
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.0, dash=""):
    """A polyline through pixel points."""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def dot(x, y, color=INK, hollow=False):
    fill = "white" if hollow else color
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """A straight arrow from (x0, y0) to (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    tip = f"{x1:.1f},{y1:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} {bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}"
    return line([(x0, y0), (bx, by)], color, width) + f'<polygon points="{tip}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

D, T1, T2 = 2.4e-5, 10.0, 30.0              # m^2/s, s, s


def K(x, t):
    """Diffusion kernel, in 1/m."""
    return exp(-x * x / (4 * D * t)) / sqrt(4 * pi * D * t)


# --- Left: x in cm from -12 to 12 ---
px = lambda x: 160 + 12 * x
SCALE = 4.6                                 # pixels per 1/m
XS = [i / 2 for i in range(-24, 25)]
ROW1, ROW2 = 248, 124
out.append(text(160, 16, "Evolving in two steps", anchor="middle", size=13))
for row in (ROW1, ROW2):
    out.append(line([(px(-12), row), (px(12), row)]))
out.append(line([(px(x), ROW1 - SCALE * K(x / 100, T1)) for x in XS], RED, 2))
out.append(text(px(-11.8), ROW1 - 26, "*t*″ = 10 s", RED))
DX = 3.0                                    # width of a slice, cm
total = {x: 0.0 for x in XS}
for n in range(-4, 5):
    c = n * DX
    weight = K(c / 100, T1) * DX / 100      # amount in the slice
    for x in XS:
        total[x] += weight * K((x - c) / 100, T2)
    if abs(n) <= 2:
        out.append(line([(px(c), ROW1), (px(c), ROW1 - SCALE * K(c / 100, T1))], RED, 1))
        pts = [(px(x), ROW2 - SCALE * weight * K((x - c) / 100, T2)) for x in XS if abs(x - c) <= 9]
        out.append(line(pts, OCHRE, 1.2, "3 3"))
assert max(abs(total[x] - K(x / 100, T1 + T2)) for x in XS) < 0.05
out.append(line([(px(x), ROW2 - SCALE * K(x / 100, T1 + T2)) for x in XS], BLUE, 2))
out.append(text(px(-11.8), ROW2 - 40, "*t* = 40 s", BLUE))
out.append(text(px(5.2), ROW2 - 38, "sum of slices", BLUE))
out.append(text(px(4.4), ROW2 + 28, "30 s later", OCHRE))
out.append(arrow(px(3.6), ROW2 + 42, px(3.6), ROW2 + 8, OCHRE))
for x in (-10, -5, 0, 5, 10):
    out.append(line([(px(x), ROW1), (px(x), ROW1 + 4)]))
    out.append(text(px(x), ROW1 + 17, f"{x}", anchor="middle"))
out.append(text(160, ROW1 + 38, "position *x* - *x*′ (cm)", anchor="middle"))

# --- Right: s = (x - x') / sqrt(4 D t), heights in units of 1/sqrt(4 pi D t) ---
px = lambda s: 500 + 32 * s
py = lambda v: 160 - 78 * v
out.append(text(500, 16, "Real and imaginary diffusion", anchor="middle", size=13))
out.append(line([(px(-4.5), py(0)), (px(4.5), py(0))]))
out.append(line([(px(-4.5), 60), (px(-4.5), ROW1), (px(4.5), ROW1)]))
S = [i / 20 for i in range(-88, 89)]
out.append(line([(px(s), py(cos(s * s - pi / 4))) for s in S], BLUE, 1.4))
out.append(line([(px(-4.4), py(1)), (px(4.4), py(1))], BLUE, 1.4, "7 4"))
G = [i / 8 for i in range(-24, 25)]
out.append(line([(px(s), py(exp(-s * s))) for s in G], RED, 2.4))
for s in (-4, -2, 0, 2, 4):
    out.append(line([(px(s), ROW1), (px(s), ROW1 + 4)]))
    out.append(text(px(s), ROW1 + 17, f"{s}", anchor="middle"))
for v in (-1, 0, 1):
    out.append(line([(px(-4.5) - 4, py(v)), (px(-4.5), py(v))]))
    out.append(text(px(-4.5) - 7, py(v) + 4, f"{v}", anchor="end"))
out.append(text(500, ROW1 + 38, "(*x* - *x*′) / √(4*Dt*)", anchor="middle"))
out.append('<text transform="translate(322 154) rotate(-90)" text-anchor="middle">kernel × √(4πDt)</text>')
out.append(line([(366, 38), (388, 38)], RED, 2.4) + text(393, 42, "diffusion", size=11))
out.append(line([(458, 38), (480, 38)], BLUE, 1.4) + text(485, 42, "quantum, Re *K*", size=11))
out.append(line([(366, 56), (388, 56)], BLUE, 1.4, "7 4") + text(393, 60, "quantum, |*K*|: the same at every distance", size=11))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
