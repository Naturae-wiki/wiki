"""An asymmetric bond potential with its mean length, and normal and umklapp phonon collisions.

Left: Lennard-Jones pair energy (depth eps, minimum at r0) and its harmonic parabola; the thick line
is the thermal mean bond length at energy k_B T above the minimum, from the Boltzmann average.
Right: two phonons merging into one in a square Brillouin zone, without and with a reciprocal vector.
Used by content/condensed-matter-physics/lattice-dynamics/anharmonicity.md.

Run: python figures/condensed-matter-physics/lattice-dynamics/anharmonic-well-and-three-phonon-processes.py
"""
from math import atan2, cos, sin
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 320, 262, 40


def lj(x):
    """Pair energy over eps at bond length x = r / r0."""
    return x ** -12 - 2 * x ** -6


def mean(t):
    """Mean of x at k_B T = t eps, over bonds that are not broken (x < 1.7)."""
    x = np.linspace(0.8, 1.7, 9001)
    p = np.exp(-(lj(x) + 1) / t)
    return (x * p).sum() / p.sum()


def px(x):
    return 60 + (x - 0.88) / 0.52 * 262


def py(e):
    return Y0 - (e + 1.05) / 1.2 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def curve(xs, ys, color, dash="", width=2.2):
    pts = " ".join(f"{px(x):.1f},{py(y):.1f}" for x, y in zip(xs, ys))
    return (f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"'
            + (f' stroke-dasharray="{dash}"/>' if dash else "/>"))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
x = np.linspace(0.905, 1.4, 90)
x = x[lj(x) < 0.12]
out.append(curve(x, lj(x), BLUE))
s = np.linspace(-0.112, 0.176, 37)
out.append(curve(1 + s, 36 * s ** 2 - 1, RED, "7 4", 1.8))
ts = np.linspace(0.004, 0.12, 25)
out.append(curve([mean(t) for t in ts], ts - 1, GREEN, "", 4))
out.append(f'<path d="M{px(1):.1f} {py(-1):.1f}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>')
ticks = "".join(f"M{px(v):.1f} {Y0}v4" for v in (0.9, 1, 1.1, 1.2, 1.3, 1.4))
ticks += "".join(f"M60 {py(v):.1f}h-4" for v in (-1, -0.5, 0))
out.append(f'<path d="M60 {Y1}V{Y0}H{px(1.4):.0f}{ticks}" fill="none" stroke="{INK}"/>')
for v in (0.9, 1, 1.1, 1.2, 1.3, 1.4):
    out.append(text(px(v), Y0 + 17, f"{v:.1f}"))
for v, n in ((-1, "−1"), (-0.5, "−0.5"), (0, "0")):
    out.append(text(52, py(v) + 4, n, anchor="end"))
out.append(text(191, Y0 + 38, "bond length r / r₀"))
out.append(text(0, 0, "energy / ε", extra=f' transform="translate(12 {(Y0 + Y1) / 2:.0f}) rotate(-90)"'))
out.append(text(px(1.19), py(-0.13), "parabola", RED, "start"))
out.append(text(px(1.24), py(-0.62), "real bond", BLUE, "start"))
out.append(text(px(1.1), py(-0.93), "mean length", GREEN, "start"))
out.append(f'<path d="M{px(1.095):.1f} {py(-0.93) - 4:.1f}H{px(mean(0.09)) + 5:.1f}" stroke="{GREEN}"/>')


def arrow(p, q, color, dash="", width=2.2):
    """Arrow from pixel p to pixel q."""
    a = atan2(q[1] - p[1], q[0] - p[0])
    e = (q[0] - 7 * cos(a), q[1] - 7 * sin(a))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = " ".join(f"{q[0] - 10 * cos(a + b):.1f},{q[1] - 10 * sin(a + b):.1f}" for b in (0.38, -0.38))
    return (f'<path d="M{p[0]:.1f} {p[1]:.1f}L{e[0]:.1f} {e[1]:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{q[0]:.1f},{q[1]:.1f} {head}" fill="{color}"/>')


S = 124  # side of the zone in pixels
for cx, title, k1, k2 in ((422, "normal", (0.22, 0.05), (0.13, 0.27)), (568, "umklapp", (0.4, 0.06), (0.32, 0.22))):
    def at(k):
        return cx + k[0] * S, 150 - k[1] * S
    o, a = at((0, 0)), at(k1)
    tot = (k1[0] + k2[0], k1[1] + k2[1])
    out.append(f'<rect x="{cx - S / 2}" y="{150 - S / 2}" width="{S}" height="{S}" fill="#f1ece2" stroke="{INK}"/>')
    out.append(text(cx, 74, title, extra=' font-weight="bold"'))
    out.append(arrow(o, a, BLUE) + arrow(a, at(tot), BLUE))
    if title == "normal":
        out.append(arrow(o, at(tot), RED, "6 3"))
        out.append(text(cx + 16, 163, "k₁", BLUE) + text(cx + 51, 132, "k₂", BLUE) + text(cx + 12, 122, "k₃", RED))
    else:
        k3 = (tot[0] - 1, tot[1])
        out.append(arrow(at(tot), at(k3), INK, "2 3", 1.5))
        out.append(arrow(o, at(k3), RED, "6 3"))
        out.append(text(cx + 24, 163, "k₁", BLUE) + text(cx + 80, 141, "k₂", BLUE))
        out.append(text(cx - 26, 141, "k₃", RED) + text(cx + 24, 109, "−G"))
    out.append(f'<circle cx="{o[0]}" cy="{o[1]}" r="2.5" fill="{INK}"/>')
out.append(text(422, 234, "k₁ + k₂ = k₃") + text(568, 234, "k₁ + k₂ = k₃ + G"))
out.append(text(505, 262, "square: first Brillouin zone"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
