"""Hermite functions as the stationary states of the quantum harmonic oscillator.

Left: the first four states psi_n(xi), each drawn on its energy level n + 1/2 (in units of
hbar omega) inside the potential xi^2/2; dots mark the nodes, the zeros of H_n.
Right: probability density for n = 10 (solid) with the classical one (dashed),
1 / (pi sqrt(A^2 - xi^2)) with A = sqrt(21).
Used by content/differential-equations/special-functions/hermite-polynomials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/hermite-oscillator-states.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
TOP, BOT = 28, 280


def psi(n, x):
    """Normalized Hermite function, from the recurrence for H_n written for psi_n."""
    a, b = 0.0, pi ** -0.25 * exp(-x * x / 2)
    for k in range(n):
        a, b = b, sqrt(2 / (k + 1)) * x * b - sqrt(k / (k + 1)) * a
    return b


def px(x):
    return 172 + x * 33


def py(e):
    return BOT - e / 4.4 * (BOT - TOP)


def qx(x):
    return 516 + x * 21


def qy(p):
    return BOT - p / 0.4 * (BOT - TOP)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" text-anchor="middle">',
       f'<g fill="none" stroke="{INK}">']
ticks = "".join(f"M{px(x):.1f} {BOT}v4" for x in range(-4, 5, 2))
out.append(f'<path d="M{px(-4.2):.1f} {BOT}H{px(4.2):.1f}{ticks}"/>')
xm = sqrt(2 * 4.4)
pts = " ".join(f"{px(xm * i / 20):.1f},{py((xm * i / 20) ** 2 / 2):.1f}" for i in range(-20, 21))
out.append(f'<polyline points="{pts}" stroke-dasharray="6 4"/>')
NODES = {0: [], 1: [0.0], 2: [-sqrt(0.5), sqrt(0.5)], 3: [-sqrt(1.5), 0.0, sqrt(1.5)]}
for n in range(4):
    e = n + 0.5
    out.append(f'<path d="M{px(-4.2):.1f} {py(e):.1f}H{px(4.2):.1f}" opacity="0.4"/>')
    pts = " ".join(f"{px(i / 8):.1f},{py(e + 0.55 * psi(n, i / 8)):.1f}" for i in range(-33, 34))
    out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2"/>')
ticks = "".join(f"M{qx(x):.1f} {BOT}v4" for x in range(-6, 7, 2))
ticks += "".join(f"M{qx(-6):.1f} {qy(p):.1f}h-4" for p in (0, 0.1, 0.2, 0.3, 0.4))
out.append(f'<path d="M{qx(-6):.1f} {TOP}V{BOT}H{qx(6):.1f}{ticks}"/>')
pts = " ".join(f"{qx(i / 20):.1f},{qy(psi(10, i / 20) ** 2):.1f}" for i in range(-120, 121))
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="1.8"/>')
A = sqrt(21)
edge = sqrt(A * A - (1 / (pi * 0.4)) ** 2)  # where the classical density reaches the top
grid = [edge * (1 - (1 - abs(i) / 20) ** 2) * (1 if i > 0 else -1) for i in range(-20, 21)]
pts = " ".join(f"{qx(x):.1f},{qy(1 / (pi * sqrt(A * A - x * x))):.1f}" for x in grid)
out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')
out.append(f'<path d="M448 44h28" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(f'<path d="M448 62h28" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')
out.append("</g>")


def text(x, y, s, anchor="middle"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{s}</text>')


for n, zs in NODES.items():
    for z in zs:
        out.append(f'<circle cx="{px(z):.1f}" cy="{py(n + 0.5):.1f}" r="3.5" fill="{RED}"/>')
    text(px(4.2) + 4, py(n + 0.5) + 4, f"{it('n')} = {n}", "start")
for x in range(-4, 5, 2):
    text(px(x), BOT + 17, str(x).replace("-", "−"))
for x in range(-6, 7, 2):
    text(qx(x), BOT + 17, str(x).replace("-", "−"))
for p in (0, 0.1, 0.2, 0.3, 0.4):
    text(qx(-6) - 8, qy(p) + 4, f"{p:g}", "end")
text(px(0), BOT + 36, "ξ = x/ℓ")
text(qx(0), BOT + 36, "ξ = x/ℓ")
text(qx(0), 22, "probability density, n = 10")
text(482, 48, "quantum", "start")
text(482, 66, "classical", "start")
text(px(0), 22, "states at height E/ħω")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
