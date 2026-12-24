"""Kohn-Sham solution of the helium atom in the local density approximation (LDA).

A radial finite-difference solver iterates the Kohn-Sham equation to self-consistency with the
exchange of the uniform electron gas and the Perdew-Zunger fit (1981) of its correlation energy.
Left: radial density at the start (electrons that do not repel) and at convergence.
Right: the nuclear, Hartree and exchange-correlation potential energies and their sum.
Used by content/condensed-matter-physics/many-body-physics/density-functional-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script and prints the energies.
Run: python figures/condensed-matter-physics/many-body-physics/helium-kohn-sham.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import physical_constants
from scipy.linalg import eigh_tridiagonal

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
HARTREE = physical_constants["Hartree energy in eV"][0]
W, H, Y0, Y1 = 700, 320, 268, 34
STEP, R_MAX = 0.002, 16.0                      # radial grid, in Bohr radii
r = np.arange(1, int(R_MAX / STEP)) * STEP


def xc(n):
    """Exchange-correlation energy per electron and potential (hartree) of a density n."""
    ex = -0.75 * (3 * n / np.pi) ** (1 / 3)
    rs = (3 / (4 * np.pi * np.maximum(n, 1e-30))) ** (1 / 3)
    ln, sq = np.log(rs), np.sqrt(rs)
    a, b, c, d, g, b1, b2 = 0.0311, -0.048, 0.0020, -0.0116, -0.1423, 1.0529, 0.3334
    high = a * ln + b + c * rs * ln + d * rs
    v_high = a * ln + b - a / 3 + 2 / 3 * c * rs * ln + (2 * d - c) / 3 * rs
    den = 1 + b1 * sq + b2 * rs
    v_low = g * (1 + 7 / 6 * b1 * sq + 4 / 3 * b2 * rs) / den**2
    ec, vc = np.where(rs < 1, high, g / den), np.where(rs < 1, v_high, v_low)
    return ex + ec, 4 / 3 * ex + vc


def hartree(n):
    q = 4 * np.pi * r * r * n
    inner = np.cumsum(q) * STEP - q * STEP / 2
    outer = np.cumsum((q / r)[::-1])[::-1] * STEP - q / r * STEP / 2
    return inner / r + outer


def solve(v):
    """Lowest s state in the potential v; returns its energy and the density of two electrons."""
    off = np.full(len(r) - 1, -0.5 / STEP**2)
    e, w = eigh_tridiagonal(1 / STEP**2 + v, off, select="i", select_range=(0, 0))
    u2 = w[:, 0] ** 2 / (np.sum(w[:, 0] ** 2) * STEP)
    return e[0], 2 * u2 / (4 * np.pi * r * r)


_, start = solve(-2 / r)
n = start
for _ in range(40):
    eps, new = solve(-2 / r + hartree(n) + xc(n)[1])
    n = n + 0.7 * (new - n)
shell = 4 * np.pi * r * r * n * STEP
e_h, (e_xc, v_xc) = 0.5 * np.sum(shell * hartree(n)), xc(n)
total = 2 * eps - e_h + np.sum(shell * (e_xc - v_xc))
print(f"orbital {eps * HARTREE:.2f} eV, total {total * HARTREE:.2f} eV")


def lx(x):
    return 52 + x / 3 * 270


def rx(x):
    return 412 + x / 3 * 270


def ly(d):
    return Y0 - d / 2.5 * (Y0 - Y1)


def ry(v):
    return Y0 - (v + 100) / 200 * (Y0 - Y1)


def line(fx, fy, vals, color, dash="", lo=-1e9):
    pts = " ".join(f"{fx(a):.1f},{fy(b):.1f}" for a, b in zip(r[9:1500:20], vals[9:1500:20]) if b > lo)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{d}/>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


radial = 4 * np.pi * r * r
v_h, v_n = hartree(n) * HARTREE, -2 / r * HARTREE
v_x = v_xc * HARTREE
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}" stroke-linejoin="round">',
       f'<path d="M52 {Y1}V{Y0}H322M412 {Y1}V{Y0}H682"/>',
       f'<path d="M412 {ry(0):.1f}H682" stroke-width="0.7"/>',
       '<path d="' + "".join(f"M{f(i):.1f} {Y0}v4" for f in (lx, rx) for i in range(4))
       + "".join(f"M52 {ly(i):.1f}h-4" for i in range(3))
       + "".join(f"M412 {ry(i):.1f}h-4" for i in range(-100, 101, 50)) + '"/>',
       line(lx, ly, radial * start, BLUE, "6 4"), line(lx, ly, radial * n, RED),
       line(rx, ry, v_n, INK, "2 3", -100), line(rx, ry, v_h, BLUE, "6 4"),
       line(rx, ry, v_x, GREEN, "9 3 2 3"),
       line(rx, ry, v_n + v_h + v_x, RED, "", -100),
       f'<path d="M170 60h28" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>',
       f'<path d="M170 80h28" stroke="{RED}" stroke-width="2"/>', "</g>",
       '<g text-anchor="middle">']
for i in range(4):
    out += [f'<text x="{f(i):.1f}" y="{Y0 + 17}">{i}</text>' for f in (lx, rx)]
for x in (187, 547):
    out.append(f'<text x="{x}" y="{Y0 + 38}">distance from the nucleus / Bohr radius</text>')
out += [f'<text transform="translate(20 151) rotate(-90)">electrons per Bohr radius</text>',
        f'<text transform="translate(366 151) rotate(-90)">potential energy / eV</text>',
        '<text x="187" y="20" font-weight="bold">radial density</text>',
        '<text x="547" y="20" font-weight="bold">potentials at convergence</text>',
        '</g><g text-anchor="end">']
out += [f'<text x="44" y="{ly(i) + 4:.1f}">{i}</text>' for i in range(3)]
out += [f'<text x="404" y="{ry(i) + 4:.1f}">{str(i).replace("-", "−")}</text>' for i in range(-100, 101, 50)]
sub = '<tspan dy="3" font-size="9">{}</tspan>'
out += ["</g>", '<text x="204" y="64">start, no repulsion</text>',
        '<text x="204" y="84">self-consistent</text>',
        f'<text x="{rx(1.05):.0f}" y="{ry(53):.0f}" fill="{BLUE}">Hartree, {it("V")}{sub.format("H")}</text>',
        f'<text x="{rx(1.75):.0f}" y="{ry(-20):.0f}" fill="{GREEN}">{it("V")}{sub.format("xc")}</text>',
        f'<text x="{rx(0.98):.0f}" y="{ry(-68):.0f}">nucleus, {it("V")}{sub.format("ext")}</text>',
        f'<path d="M{rx(0.95):.0f} {ry(-66):.0f}L{rx(0.79):.0f} {ry(-68):.0f}" stroke="{INK}"/>',
        f'<text x="{rx(0.98):.0f}" y="{ry(-88):.0f}" fill="{RED}">sum, {it("V")}{sub.format("s")}</text>',
        f'<path d="M{rx(0.95):.0f} {ry(-86):.0f}L{rx(0.44):.0f} {ry(-88):.0f}" stroke="{RED}"/>',
        "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
