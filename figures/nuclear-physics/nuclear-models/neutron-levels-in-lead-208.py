"""Neutron levels in the mean field of lead-208: oscillator, Woods-Saxon, Woods-Saxon + spin-orbit.

The radial Schroedinger equation is solved by finite differences for V(r) = -V f(r) and a spin-orbit term
V_ls r0^2 (l.s) (1/r) df/dr, f = 1/(1 + exp((r-R)/a)), with r0 = 1.27 fm, a = 0.67 fm, and for neutrons
V = 51 - 33 (N-Z)/A MeV, V_ls = 22 - 14 (N-Z)/A MeV. The oscillator has hbar omega = 41 A^(-1/3) MeV, with
its lowest level aligned with the lowest one of the well. Numbers at the right count neutrons.
Used by content/nuclear-physics/nuclear-models/nuclear-shell-model.md.

Writes a small hand-built SVG next to this script (needs numpy and scipy).
Run: python figures/nuclear-physics/nuclear-models/neutron-levels-in-lead-208.py
"""
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
A, Z = 208, 82
ASYM = (A - 2 * Z) / A
R0, DIFF = 1.27, 0.67
V, VLS = 51 - 33 * ASYM, 22 - 14 * ASYM
HBAR2_M = 197.32698 ** 2 / 939.5654 * A / (A - 1)     # hbar^2 / reduced mass, MeV fm^2
r = np.linspace(0, 25, 5001)[1:-1]
h = r[1] - r[0]
f = 1 / (1 + np.exp((r - R0 * A ** (1 / 3)) / DIFF))
df = -f * (1 - f) / DIFF


def levels(l, ls):
    u = -V * f + VLS * R0 ** 2 * ls * df / r + HBAR2_M / 2 * l * (l + 1) / r ** 2
    return eigh_tridiagonal(HBAR2_M / h ** 2 + u, np.full(len(r) - 1, -HBAR2_M / 2 / h ** 2),
                            select="v", select_range=(-60, 0))[0]


plain, split = [], []
for l in range(9):
    letter = "spdfghijk"[l]
    plain += [(e, f"{n}{letter}", 4 * l + 2) for n, e in enumerate(levels(l, 0), 1)]
    for tj in ((2 * l + 1, 2 * l - 1) if l else (1,)):
        ls = l / 2 if tj > 2 * l else -(l + 1) / 2
        split += [(e, f"{n}{letter}{tj}/2", tj + 1) for n, e in enumerate(levels(l, ls), 1)]
plain.sort()
split.sort()
hw = 41 / A ** (1 / 3)
if __name__ == "__main__":
    total = 0
    for e, name, cap in split:
        total += cap
        print(f"{name:8s}{e:8.2f}{total:5d}")

LOW, HIGH = -41.0, -2.5
W, H, Y0, Y1 = 716, 548, 528, 46


def py(e):
    return Y0 - (e - LOW) / (HIGH - LOW) * (Y0 - Y1)


def spread(ys, gap):
    """Move label rows (sorted downwards to upwards) apart until neighbours are at least gap apart."""
    ys = list(ys)
    for _ in range(500):
        for i in range(len(ys) - 1):
            d = gap - (ys[i] - ys[i + 1])
            if d > 0:
                ys[i] += d / 2
                ys[i + 1] -= d / 2
    return ys


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">']


def text(x, y, s, anchor="start", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


def line(d, colour=INK, width=1, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{dash}/>')


line(f"M52 {Y1}V{Y0}" + "".join(f"M52 {py(e):.1f}h-4" for e in range(-40, 0, 5)))
for e in range(-40, 0, 5):
    text(44, py(e) + 4, str(e).replace("-", "−"), "end")
text(0, 0, "neutron energy, MeV", "middle", INK, f' transform="translate(13 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
for x, s1, s2 in ((110, "harmonic", "oscillator"), (290, "Woods-Saxon", "well"), (485, "Woods-Saxon well", "+ spin-orbit")):
    text(x, 16, s1, "middle")
    text(x, 30, s2, "middle")

total = 0
for n in range(6):                                    # oscillator shells
    y = py(plain[0][0] + n * hw)
    total += (n + 1) * (n + 2)
    line(f"M75 {y:.1f}h70", INK, 2, "2 2")
    text(150, y + 4, f"N={n}")
    text(110, y - 5, str(total), "middle")

ps = [p for p in plain if p[0] < HIGH]
for (e, name, cap), yl in zip(ps, spread([py(p[0]) for p in ps], 12)):
    line(f"M255 {py(e):.1f}h70l10 {yl - py(e):.1f}", BLUE, 1.6)
    text(338, yl + 4, name, "start", BLUE)

ss = [p for p in split if p[0] < HIGH]
total = 0
for i, ((e, name, cap), yl) in enumerate(zip(ss, spread([py(p[0]) for p in ss], 12))):
    total += cap
    line(f"M445 {py(e):.1f}h80l12 {yl - py(e):.1f}", RED, 1.6)
    text(541, yl + 4, name, "start", RED)
    text(622, yl + 4, str(total), "end")
    if total in (82, 126):
        ym = (py(e) + py(ss[i + 1][0])) / 2
        text(485, ym + 5, str(total), "middle", INK, ' font-size="15" font-weight="bold"')
text(622, 30, "total", "end")
ym = py(-7.19) - 10
line(f"M632 {ym:.1f}h12", GREEN, 2)
text(648, ym - 2, "last filled", "start", GREEN)
text(648, ym + 11, "level", "start", GREEN)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
