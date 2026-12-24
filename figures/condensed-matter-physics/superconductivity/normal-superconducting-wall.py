"""Wall between a normal region at the critical field and a superconducting one, Ginzburg-Landau.

Solves f'' = k^2 f (f^2 - 1 + a^2), a'' = a f^2 (x in units of the penetration depth, k = kappa)
with f = 0, a' = -1/sqrt(2) far on the normal side and f = 1, a = 0 far on the other. Plots
f = |psi|/psi_0 (solid) and B/B_c = -sqrt(2) a' (dashed) for kappa = 0.3 and kappa = 3.
Used by content/condensed-matter-physics/superconductivity/ginzburg-landau-theory.md.

Needs numpy and scipy.
Run: python figures/condensed-matter-physics/superconductivity/normal-superconducting-wall.py
"""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1 = 700, 310, 250, 60


def wall(k):
    """Return (centre, profile): profile(x) gives f, f', a, a'; the centre is where f = 1/2."""
    size = max(14, 14 / k)
    x = np.linspace(-size, size, 2001)
    f = 0.5 * (1 + np.tanh(x * k / 2))
    a = np.where(x < 0, 0.7 - x / 2**0.5, 0.7 * np.exp(-np.clip(x, 0, None)))
    s = solve_bvp(lambda x, y: [y[1], k * k * y[0] * (y[0] ** 2 - 1 + y[2] ** 2), y[3], y[2] * y[0] ** 2],
                  lambda p, q: [p[0], p[3] + 2**-0.5, q[0] - 1, q[2]],
                  x, [f, np.gradient(f, x), a, np.gradient(a, x)], max_nodes=200000, tol=1e-6)
    assert s.status == 0
    return x[np.argmax(s.sol(x)[0] > 0.5)], s.sol


def py(v):
    return Y0 - v * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2.2"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for x0, k, title, step in ((55, 0.3, "κ = 0.3 (type I): wall costs energy", 4),
                           (400, 3, "κ = 3 (type II): wall gains energy", 2)):
    lo, hi = (-8, 8) if k < 1 else (-4, 4)
    centre, sol = wall(k)
    u = np.linspace(lo, hi, 81)
    f, _, _, da = sol(u + centre)
    col = x0 + (u - lo) / (hi - lo) * 270
    out.append('<g fill="none">' + line(zip(col, py(f)), BLUE) + line(zip(col, py(-(2**0.5) * da)), RED, "7 4"))
    ticks = [t for t in range(lo, hi + 1, step)]
    pos = [x0 + (t - lo) / (hi - lo) * 270 for t in ticks]
    out.append(f'<path d="M{x0} {Y1 - 14}V{Y0}H{x0 + 270}' + "".join(f"M{p:.1f} {Y0}v4" for p in pos)
               + "".join(f"M{x0} {py(v):.1f}h-4" for v in (0, 0.5, 1)) + f'" stroke="{INK}"/></g>')
    out += [text(p, Y0 + 18, str(t).replace("-", "−")) for p, t in zip(pos, ticks)]
    out += [text(x0 - 7, py(v) + 4, f"{v:g}", anchor="end") for v in (0, 0.5, 1)]
    out += [text(x0 + 135, 18, title), text(x0 + 135, Y0 + 40, "position x / λ"),
            text(x0 + 4, Y1 - 20, "normal", anchor="start"), text(x0 + 270, Y1 - 20, "superconducting", anchor="end"),
            text(x0 + 10, py(0.88), "B / Bc", RED, "start"), text(x0 + 264, py(0.80), "|ψ| / ψ₀", BLUE, "end")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
