"""Structure of one isolated vortex carrying a single flux quantum, Ginzburg-Landau.

Solves the radial equations for kappa = 5 (lengths in units of the coherence length xi):
f'' + f'/r = v^2 f - f + f^3 and kappa^2 b' = -v f^2 with v = (1 - g)/r, g' = r b, where
f = |psi|/psi_0, b = B/Bc2 and g is the flux inside r divided by the flux quantum.
Left: f, B and the current density J. Right: the vortex seen along the field, with the phase
of psi drawn as arrows that turn once around the core.
Used by content/condensed-matter-physics/superconductivity/vortices.md.

Needs numpy and scipy.
Run: python figures/condensed-matter-physics/superconductivity/isolated-vortex.py
"""
from math import cos, pi, sin
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, X0, X1, Y0, Y1 = 700, 330, 50, 380, 270, 50
KAPPA, R_MAX = 5.0, 12.0


def vortex(k, size=140.0):
    """Radial solution: a function of r returning f, f', g and b."""
    r = np.concatenate([np.geomspace(1e-4, 0.1, 60), np.linspace(0.1, size, 3000)[1:]])

    def rhs(r, y):
        v = (1 - y[2]) / r
        return [y[1], -y[1] / r + v * v * y[0] - y[0] + y[0] ** 3, r * y[3], -v * y[0] ** 2 / k**2]

    f = np.tanh(r / 1.5)
    guess = [f, np.gradient(f, r), 1 - np.exp(-((r / (k + 1)) ** 2)), np.exp(-r / k) / k**2 * np.log(k + 2)]
    s = solve_bvp(rhs, lambda p, q: [p[0] - p[1] * r[0], p[2] - p[3] * r[0] ** 2 / 2, q[0] - 1, q[2] - 1],
                  r, guess, max_nodes=200000, tol=1e-6)
    assert s.status == 0
    return s.sol


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def boxed(x, y, s, color, width):
    return (f'<rect x="{x - 3:.1f}" y="{y - 12:.1f}" width="{width}" height="16" fill="white"/>'
            + text(x, y, s, color, "start"))


r = np.linspace(0.001, R_MAX, 97)
f, _, g, b = vortex(KAPPA)(r)
j = (1 - g) / r * f**2
curves = [(f, BLUE, ""), (b / b[0], RED, "8 4"), (j / j.max(), GREEN, "2 4")]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">', '<g fill="none">']
px = X0 + r / R_MAX * (X1 - X0)
for y, color, dash in curves:
    pts = " ".join(f"{a:.1f},{Y0 - v * (Y0 - Y1):.1f}" for a, v in zip(px, y))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2.2"{d}/>')
ticks = "".join(f"M{X0 + t / R_MAX * (X1 - X0):.1f} {Y0}v4" for t in range(0, 13, 2))
ticks += "".join(f"M{X0} {Y0 - v * (Y0 - Y1):.1f}h-4" for v in (0, 0.5, 1))
out.append(f'<path d="M{X0} {Y1 - 10}V{Y0}H{X1}{ticks}" stroke="{INK}"/></g>')
out += [text(X0 + t / R_MAX * (X1 - X0), Y0 + 18, str(t)) for t in range(0, 13, 2)]
out += [text(X0 - 8, Y0 - v * (Y0 - Y1) + 4, f"{v:g}", anchor="end") for v in (0, 0.5, 1)]
out += [text((X0 + X1) / 2, Y0 + 40, "distance from the axis r / ξ     (λ = 5 ξ)"),
        text((X0 + X1) / 2, 18, "Profile for κ = 5"),
        boxed(250, 72, "|ψ| / ψ₀", BLUE, 58), boxed(196, 158, "B / B(0)", RED, 58),
        text(152, 122, "J / J max", GREEN, "start")]

# --- Right: top view. Positive flux and q = -2e give a phase that falls by 2 pi counterclockwise. ---
cx, cy, core = 545, 160, 24
out.append(text(cx, 18, "Seen along the field"))
out.append(f'<circle cx="{cx}" cy="{cy}" r="{core}" fill="#e4ded4" stroke="{INK}" stroke-dasharray="3 3"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="white" stroke="{RED}" stroke-width="1.6"/>'
           f'<circle cx="{cx}" cy="{cy}" r="2" fill="{RED}"/>')
for rad, width in ((46, 2.4), (108, 1.2)):
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{GREEN}" stroke-width="{width}" stroke-dasharray="2 4"/>')
    for a in (pi / 4, 5 * pi / 4):
        x, y, d = cx + rad * cos(a), cy - rad * sin(a), a + pi / 2
        p = [(x + 8 * cos(d), y - 8 * sin(d))] + [(x + 6 * cos(d + s), y - 6 * sin(d + s)) for s in (2.2, -2.2)]
        out.append(f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="{GREEN}"/>')
for n in range(8):
    a = n * pi / 4
    t = -a
    x, y, ux, uy = cx + 77 * cos(a), cy - 77 * sin(a), cos(t), -sin(t)
    hx, hy = x + 12 * ux, y + 12 * uy
    out.append(f'<path d="M{x - 12 * ux:.1f} {y - 12 * uy:.1f}L{hx:.1f} {hy:.1f}M{hx - 7 * ux - 4 * uy:.1f} '
               f'{hy - 7 * uy + 4 * ux:.1f}L{hx:.1f} {hy:.1f}L{hx - 7 * ux + 4 * uy:.1f} {hy - 7 * uy - 4 * ux:.1f}" '
               f'fill="none" stroke="{BLUE}" stroke-width="2"/>')
out += [text(cx, 292, "solid arrows: phase θ of ψ", BLUE), text(cx, 308, "dotted circles: supercurrent J", GREEN),
        text(cx, 324, "centre: normal core, B towards the reader", RED)]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
