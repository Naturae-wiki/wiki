"""Excitations of a weakly interacting Bose gas and a tunable scattering length.

Left: Bogoliubov energy E = sqrt(e(e + 2 g n)), e = p^2/2m, in units of g n, against p xi / hbar,
with xi = hbar / sqrt(2 m g n); the sound line E = c p and the free-particle curve e are shown
for comparison. Right: scattering length of the two lowest spin states of lithium-6 near its broad
Feshbach resonance, a = a_bg (1 - D/(B - B_res)), with the fit values of G. Zuern et al.,
Phys. Rev. Lett. 110, 135301 (2013), arXiv:1211.1512: B_res = 832.18 G, D = -262.3 G,
a_bg = -1582 Bohr radii.
Used by content/condensed-matter-physics/superfluidity/superfluidity-in-atomic-gases.md.

Needs numpy.
Run: python figures/condensed-matter-physics/superfluidity/bogoliubov-spectrum-and-feshbach-resonance.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 320, 260, 46
B_RES, WIDTH, A_BG = 83.218, -26.23, -1582 * 0.0529177   # mT, mT, nm


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(xs, ys, color, dash="", width=2.2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: excitation spectrum ---
px = lambda p: 50 + p / 2.5 * 270
ey = lambda e: Y0 - e / 7 * (Y0 - Y1)
p = np.linspace(0, 2.5, 101)
for e, color, dash in ((2**0.5 * p, RED, "7 4"), (p * p, GREEN, "2 4"), (p * np.sqrt(p * p + 2), BLUE, "")):
    ok = e <= 7
    out.append(line(px(p[ok]), ey(e[ok]), color, dash))
ticks = "".join(f"M{px(v):.1f} {Y0}v4" for v in (0, 1, 2)) + "".join(f"M50 {ey(v):.1f}h-4" for v in (0, 2, 4, 6))
out.append(f'<path d="M50 {Y1}V{Y0}H{px(2.5):.1f}{ticks}" stroke="{INK}" fill="none"/>')
out += [text(px(v), Y0 + 18, str(v)) for v in (0, 1, 2)] + [text(42, ey(v) + 4, str(v), anchor="end") for v in (0, 2, 4, 6)]
out += [text(185, 18, "Energy of an excitation"), text(185, Y0 + 40, "momentum p ξ / ħ"),
        text(0, 0, "energy / g n", extra=' transform="translate(18 153) rotate(-90)"'),
        text(px(1.72), ey(5.3), "Bose gas", BLUE, "end"), text(px(1.95), ey(1.9), "sound, c p", RED, "start"),
        text(px(1.2), ey(0.65), "free atom, p²/2m", GREEN, "start")]

# --- Right: scattering length of lithium-6 ---
bx = lambda b: 410 + (b - 65) / 40 * 270
ay = lambda a: (Y0 + Y1) / 2 - a / 1000 * (Y0 - Y1) / 2
for lo, hi in ((65, B_RES - 0.01), (B_RES + 0.01, 105)):
    b = np.linspace(lo, hi, 400)
    a = A_BG * (1 - WIDTH / (b - B_RES))
    ok = np.abs(a) <= 1000
    out.append(line(bx(b[ok])[::3], ay(a[ok])[::3], BLUE))
out.append(f'<path d="M{bx(B_RES):.1f} {Y1}V{Y0}" stroke="{RED}" stroke-dasharray="7 4" fill="none"/>')
ticks = "".join(f"M{bx(v):.1f} {Y0}v4" for v in (70, 80, 90, 100)) + "".join(f"M410 {ay(v):.1f}h-4" for v in (-1000, -500, 0, 500, 1000))
out.append(f'<path d="M410 {Y1}V{Y0}H680{ticks}M410 {ay(0):.1f}H680" stroke="{INK}" fill="none"/>')
out += [text(bx(v), Y0 + 18, str(v)) for v in (70, 80, 90, 100)]
out += [text(402, ay(v) + 4, str(v).replace("-", "−"), anchor="end") for v in (-1000, -500, 0, 500, 1000)]
out += [text(545, 18, "Scattering length of lithium-6 (nm)"), text(545, Y0 + 40, "magnetic field (mT)"),
        *(text(bx(66), ay(760 - 140 * n), t, anchor="start") for n, t in enumerate(("a &gt; 0:", "molecules,", "BEC side"))),
        *(text(bx(92), ay(-480 - 140 * n), t, anchor="start") for n, t in enumerate(("a &lt; 0:", "loose pairs,", "BCS side"))),
        text(bx(84.2), ay(850), "resonance, 83.2 mT", RED, "start")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
