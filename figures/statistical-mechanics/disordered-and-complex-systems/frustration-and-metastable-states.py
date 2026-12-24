"""Frustration on a square of four spins, and the number of metastable states of a spin glass.

Left: two squares of Ising spins with bonds +J (solid) or -J (dashed, minus sign). With an even
number of negative bonds every bond can be satisfied; with an odd number at least one is violated.
Right: mean number of configurations of the Sherrington-Kirkpatrick model in which no single spin
flip lowers the energy. Squares: average over random couplings, by enumeration of all 2^N
configurations (fixed seed). Solid line: exact mean,
2^N * integral of Dy [Phi(y / sqrt(N - 2))]^N, with Dy the standard Gaussian weight and Phi its
cumulative distribution. Dotted line: the two metastable states of a fully connected ferromagnet.
Used by content/statistical-mechanics/disordered-and-complex-systems/spin-glasses.md.

Writes a small hand-built SVG next to this script (a few seconds).
Run: python figures/statistical-mechanics/disordered-and-complex-systems/frustration-and-metastable-states.py
"""
from math import log10
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
SAMPLES = {6: 4000, 8: 4000, 10: 3000, 12: 1500, 14: 600, 16: 200, 18: 40, 20: 12}
rng = np.random.default_rng(8)


def exact_mean(n):
    f = lambda y: np.exp(-y * y / 2) / np.sqrt(2 * np.pi) * ndtr(y / np.sqrt(n - 2)) ** n
    return 2.0 ** n * quad(f, -12, 12, epsabs=0, epsrel=1e-10)[0]


def count(n):
    """Number of one-flip-stable configurations for one set of couplings (last spin fixed, x 2)."""
    j = np.triu(rng.standard_normal((n, n)), 1).astype(np.float32)
    j += j.T
    bits = (np.arange(2 ** (n - 1))[:, None] >> np.arange(n)) & 1
    s = (2 * bits - 1).astype(np.float32)
    return 2 * int(np.all((s @ j) * s > 0, axis=1).sum())


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="start", size=12):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}">{s}</text>')


# --- Left: the two squares. Corners in order: top left, top right, bottom right, bottom left ---
def square(x, y, signs, spins, a=84):
    c = [(x, y), (x + a, y), (x + a, y + a), (x, y + a)]
    for k in range(4):
        (xa, ya), (xb, yb) = c[k], c[(k + 1) % 4]
        bad = spins[k] and spins[(k + 1) % 4] and spins[k] * spins[(k + 1) % 4] * signs[k] < 0
        color = RED if bad else INK
        dash = "" if signs[k] > 0 else ' stroke-dasharray="6 4"'
        out.append(f'<path d="M{xa} {ya}L{xb} {yb}" stroke="{color}" '
                   f'stroke-width="{4 if bad else 2}"{dash}/>')
        xm, ym = (xa + xb) / 2, (ya + yb) / 2
        out.append(f'<rect x="{xm - 8}" y="{ym - 8}" width="16" height="16" fill="#fff"/>')
        text(xm, ym + 5, "+" if signs[k] > 0 else "−", color, "middle", 15)
    for (xc, yc), s in zip(c, spins):
        out.append(f'<circle cx="{xc}" cy="{yc}" r="13" fill="#fff" stroke="{BLUE}" '
                   f'stroke-width="1.5"/>')
        text(xc, yc + 6, "↑" if s > 0 else "↓", BLUE, "middle", 17)


text(20, 18, "two negative bonds")
square(40, 42, (1, -1, 1, -1), (1, 1, -1, -1))
text(82, 168, "all satisfied", INK, "middle")
text(180, 18, "one negative bond")
square(196, 42, (1, 1, 1, -1), (1, 1, 1, 1))
text(238, 168, "one violated", RED, "middle")
out.append(f'<path d="M20 206h34" stroke="{INK}" stroke-width="2"/>')
text(62, 210, "bond +J, prefers parallel spins")
out.append(f'<path d="M20 230h34" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
text(62, 234, "bond −J, prefers opposite spins")
out.append(f'<path d="M20 254h34" stroke="{RED}" stroke-width="4"  stroke-dasharray="6 4"/>')
text(62, 258, "violated bond (thick)", RED)

# --- Right: number of metastable states ---
XL, XR, YB, YT = 380, 645, 256, 28
px = lambda n: XL + (n - 5) / 16 * (XR - XL)
py = lambda v: YB - log10(v) / 2.2 * (YB - YT)
out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" fill="none" stroke="{INK}"/>')
for n in range(6, 21, 2):
    out.append(f'<path d="M{px(n):.1f} {YB}v4" stroke="{INK}"/>')
    text(px(n), YB + 17, n, anchor="middle")
for v in (1, 2, 5, 10, 20, 50, 100):
    out.append(f'<path d="M{XL} {py(v):.1f}h-4" stroke="{INK}"/>')
    text(XL - 7, py(v) + 4, v, anchor="end")
text((XL + XR) / 2, YB + 38, "number of spins N", anchor="middle")
out.append(f'<text transform="translate({XL - 42} {(YB + YT) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">mean number of metastable states</text>')
pts = " ".join(f"{px(n):.1f},{py(exact_mean(n)):.1f}" for n in range(5, 22))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{XL} {py(2):.1f}H{XR}" stroke="{BLUE}" stroke-width="2" '
           f'stroke-dasharray="2 4"/>')
for n, runs in SAMPLES.items():
    c = np.array([count(n) for _ in range(runs)])
    m, err = c.mean(), c.std() / runs ** 0.5
    print(f"N={n:2d} sampled {m:7.2f} +- {err:.2f}  exact {exact_mean(n):7.2f}")
    out.append(f'<path d="M{px(n):.1f} {py(m - err):.1f}V{py(m + err):.1f}" stroke="{INK}"/>')
    out.append(f'<rect x="{px(n) - 4:.1f}" y="{py(m) - 4:.1f}" width="8" height="8" fill="{INK}"/>')
text(px(13.4), py(9.3), "spin glass: exact", RED)
text(px(13.4), py(9.3) + 16, "(line), sampled", RED)
text(px(13.4), py(9.3) + 32, "(squares)", RED)
text(px(13.4), py(2) + 16, "ferromagnet: 2", BLUE)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
