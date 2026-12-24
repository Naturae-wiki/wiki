"""Magnetization and phase diagram of a type-II superconductor with kappa = 2, Ginzburg-Landau.

Left: magnetization against applied field for a long sample parallel to the field. Type II: the
Ginzburg-Landau equations are solved in a circular cell of area Phi_0/B around each vortex, which
gives the energy e(B) and the applied field B0 = de/dB; type I (same Bc) drops to zero at Bc.
The two shaded areas are equal. Right: the three critical fields against temperature, with
Bc = Bc(0)(1 - t^2) and the ratios Bc1/Bc and Bc2/Bc held at their values near Tc.
Used by content/condensed-matter-physics/superconductivity/type-ii-superconductors.md.

Needs numpy and scipy.
Run: python figures/condensed-matter-physics/superconductivity/mixed-state-magnetization.py
"""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicSpline

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 330, 270, 50
KAPPA = 2.0


def cell_energy(k, size):
    """Mean energy density (units Bc^2/mu0, above the uniform state) of a cell of radius size*xi."""
    r = np.concatenate([np.geomspace(1e-4, 0.1, 60), np.linspace(0.1, size, 3000)[1:]])

    def rhs(r, y):
        v = (1 - y[2]) / r
        return [y[1], -y[1] / r + v * v * y[0] - y[0] + y[0] ** 3, r * y[3], -v * y[0] ** 2 / k**2]

    f = np.tanh(r / 1.5)
    s = solve_bvp(rhs, lambda p, q: [p[0] - p[1] * r[0], p[2] - p[3] * r[0] ** 2 / 2, q[1], q[2] - 1],
                  r, [f, np.gradient(f, r), (r / size) ** 2, 2 / size**2 + 0 * r], max_nodes=200000, tol=1e-6)
    assert s.status == 0
    x = np.linspace(1e-4, size, 100001)
    f, df, g, b = s.sol(x)
    d = (1 - f**2) ** 2 / 2 + df**2 + ((1 - g) / x * f) ** 2 + (k * b) ** 2
    return 2 * np.trapezoid(d * x, x) / size**2


BC2 = 2**0.5 * KAPPA                                    # in units of Bc
b = np.concatenate([[1e-3, 2e-3, 4e-3, 7e-3], np.linspace(0.01, 0.99, 50)])   # mean B / Bc2
energy = np.array([cell_energy(KAPPA, (2 / v) ** 0.5) for v in b])
field = CubicSpline(b * BC2, energy)(b * BC2, 1)        # applied field B0 / Bc
mag = field - b * BC2                                   # -mu0 M / Bc
BC1 = energy[0] / (b[0] * BC2)
xs = np.concatenate([[0, BC1], field[2:], [BC2, 3.2]])
ys = np.concatenate([[0, BC1], mag[2:], [0, 0]])
area = np.trapezoid(ys, xs)
print(f"Bc1/Bc = {BC1:.3f}, Bc2/Bc = {BC2:.3f}, area = {area:.4f} (exact 0.5)")


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def path(pts, color, dash="", fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="M{p}" stroke="{color}" stroke-width="2.2" fill="{fill}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: magnetization ---
ax = lambda v: 50 + v / 3.2 * 290
ay = lambda v: Y0 - v / 1.1 * (Y0 - Y1)
shade = "L".join(f"{ax(x):.1f} {ay(y):.1f}" for x, y in zip(xs, ys))
out.append(f'<path d="M{shade}Z" fill="{BLUE}" fill-opacity="0.13"/>')
out.append(f'<path d="M{ax(0):.1f} {ay(0):.1f}L{ax(1):.1f} {ay(1):.1f}V{Y0}Z" fill="{RED}" fill-opacity="0.10"/>')
out.append(path([(ax(0), ay(0)), (ax(1), ay(1)), (ax(1), ay(0))], RED, "7 4"))
out.append(path([(ax(x), ay(y)) for x, y in zip(xs, ys)], BLUE))
ticks = "".join(f"M{ax(t):.1f} {Y0}v4" for t in range(4)) + "".join(f"M50 {ay(v):.1f}h-4" for v in (0, 0.5, 1))
out.append(f'<path d="M50 {Y1 - 6}V{Y0}H{ax(3.2):.1f}{ticks}" stroke="{INK}" fill="none"/>')
out += [text(ax(t), Y0 + 18, str(t)) for t in range(4)]
out += [text(42, ay(v) + 4, f"{v:g}", anchor="end") for v in (0, 0.5, 1)]
out += [text(195, 18, "Magnetization, equal condensation energy"),
        text(195, Y0 + 40, "applied field B₀ / Bc"),
        text(0, 0, "−μ₀M / Bc", extra=' transform="translate(13 160) rotate(-90)"'),
        text(ax(1) + 8, ay(0.82), "type I", RED, "start"), text(ax(1.45), ay(0.27), "type II, κ = 2", BLUE, "start"),
        text(ax(BC1) - 8, ay(BC1) - 6, "Bc1", BLUE, "end"), text(ax(BC2), ay(0.05), "Bc2", BLUE)]

# --- Right: phase diagram ---
bx = lambda t: 405 + t * 270
by = lambda v: Y0 - v / 3.0 * (Y0 - Y1)
t = np.linspace(0, 1, 41)
for ratio, color, dash in ((BC2, BLUE, ""), (1, RED, "7 4"), (BC1, GREEN, "2 4")):
    out.append(path([(bx(x), by(ratio * (1 - x * x))) for x in t], color, dash))
ticks = "".join(f"M{bx(v):.1f} {Y0}v4" for v in (0, 0.5, 1)) + "".join(f"M405 {by(v):.1f}h-4" for v in range(4))
out.append(f'<path d="M405 {Y1 - 6}V{Y0}H{bx(1.05):.1f}{ticks}" stroke="{INK}" fill="none"/>')
out += [text(bx(v), Y0 + 18, f"{v:g}") for v in (0, 0.5, 1)] + [text(397, by(v) + 4, str(v), anchor="end") for v in range(4)]
out += [text(540, 18, "Phase diagram, κ = 2"), text(540, Y0 + 40, "temperature T / Tc"),
        text(0, 0, "applied field / Bc(0)", extra=' transform="translate(376 160) rotate(-90)"'),
        text(bx(0.27), by(1.72), "mixed state"), text(bx(0.27), by(1.45), "(vortices)"),
        text(bx(0.84), by(2.1), "normal"), text(bx(0.24), by(0.17), "Meissner state"),
        text(bx(0.40), by(2.55), "Bc2", BLUE, "start"), text(bx(0.62), by(0.74), "Bc", RED, "start"),
        text(bx(0.02), by(0.62), "Bc1", GREEN, "start")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
