"""Sodium in the central field approximation: effective charge, outer orbitals and levels.

The ten core electrons are treated with Hartree's scheme: each shell moves in the field of the
nucleus and of the spherically averaged charge of all the other electrons, iterated until nothing
changes. The outer electron then moves in the field of the frozen core.
Left, top: effective charge Z_eff(r), with V(r) = -Z_eff(r)/r in atomic units. Left, bottom:
radial probability densities of 3s, 3p and 3d in this field. Right: computed levels, measured
levels (NIST Atomic Spectra Database) and hydrogen levels, below the ionization limit.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/central-field-approximation.md.

Writes a small hand-built SVG (no matplotlib) next to this script and prints the numbers.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/sodium-central-field.py
"""
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
HARTREE = 27.211386  # eV
Z = 11
CORE = {(1, 0): 2, (2, 0): 2, (2, 1): 6}  # (n, l): number of electrons in Na+
STEP, RMAX = 0.0025, 80.0                 # radial grid in Bohr radii
r = np.arange(1, int(RMAX / STEP)) * STEP


def orbital(n, ell, repulsion):
    """Energy (hartree) and u(r) = r R(r) of level (n, ell) for V = -Z/r + repulsion."""
    k = n - ell - 1
    diag = 1 / STEP**2 + ell * (ell + 1) / (2 * r**2) - Z / r + repulsion
    w, v = eigh_tridiagonal(diag, np.full(len(r) - 1, -0.5 / STEP**2), select="i",
                            select_range=(k, k))
    return w[0], v[:, 0] / np.sqrt(STEP)


def shell_field(u):
    """Potential energy (hartree) in the averaged field of one electron with radial function u."""
    d = u**2 * STEP
    inside = np.cumsum(d)
    outside = np.cumsum((d / r)[::-1])[::-1] - d / r
    return inside / r + outside


# Self-consistent core.
field = {s: shell_field(orbital(*s, 0 * r)[1]) for s in CORE}
for _ in range(60):
    new = {}
    for s in CORE:
        others = sum((q - (t == s)) * field[t] for t, q in CORE.items())
        new[s] = shell_field(orbital(*s, others)[1])
    change = max(np.abs(new[s] - field[s]).max() for s in CORE)
    field = {s: 0.5 * (new[s] + field[s]) for s in CORE}
    if change < 1e-7:
        break
core = sum(q * field[s] for s, q in CORE.items())
zeff = Z - r * core
print("core iteration converged to", change)
for x in (0.1, 0.5, 1, 2, 3):
    print(f"  Z_eff({x}) = {np.interp(x, r, zeff):.3f}")

STATES = [(3, 0), (4, 0), (5, 0), (3, 1), (4, 1), (3, 2)]
MEASURED = {(3, 0): 5.1391, (4, 0): 1.9477, (5, 0): 1.0227, (3, 1): 3.0354, (4, 1): 1.3860,
            (3, 2): 1.5221}  # binding energies in eV, averaged over fine structure
MODEL, U = {}, {}
for n, ell in STATES:
    e, u = orbital(n, ell, core)
    MODEL[n, ell], U[n, ell] = -e * HARTREE, u
    p = u**2 * STEP
    print(f"{n}{'spd'[ell]}: model {-e * HARTREE:.3f} eV, n* = {1 / np.sqrt(-2 * e):.3f}; measured "
          f"{MEASURED[n, ell]} eV, n* = {np.sqrt(HARTREE / 2 / MEASURED[n, ell]):.3f}; <r> = "
          f"{np.sum(p * r):.2f}; P(r<2) = {p[r < 2].sum():.4f}; P(r<0.5) = {p[r < 0.5].sum():.4f}; "
          f"<(Zeff-1)/r> = {np.sum(p * (zeff - 1) / r) * HARTREE:.3f} eV")

W, H = 680, 350
X0, X1, RM = 50, 330, 12.0
TOPA, BOTA, TOPB, BOTB = 24, 150, 180, 300


def px(x):
    return X0 + x / RM * (X1 - X0)


def ya(z):
    return BOTA - z / 12 * (BOTA - TOPA)


def yb(d):
    return BOTB - d / 0.26 * (BOTB - TOPB)


def ey(b):
    return 40 + b / 5.6 * 260


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {TOPA}V{BOTA}H{X1}M{X0} {TOPB}V{BOTB}H{X1}M410 32V312"/>']
ticks = "".join(f"M{px(x):.1f} {BOTA}v4M{px(x):.1f} {BOTB}v4" for x in range(0, 13, 2))
ticks += "".join(f"M{X0} {ya(z):.1f}h-4" for z in (0, 1, 5, 11))
ticks += "".join(f"M{X0} {yb(d):.1f}h-4" for d in (0, 0.1, 0.2))
ticks += "".join(f"M410 {ey(b):.1f}h-4" for b in range(6))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{X0} {ya(1):.1f}H{X1}M{X0} {ya(11):.1f}H{X1}" stroke-dasharray="2 4"/>')
grid = np.concatenate([np.linspace(0.0025, 2.5, 50), np.linspace(2.7, RM, 32)])
pts = " ".join(f"{px(x):.1f},{ya(np.interp(x, r, zeff)):.1f}" for x in grid)
out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2"/>')
STYLE = {0: (INK, ""), 1: (BLUE, "7 4"), 2: (GREEN, "2 3")}
fine = np.concatenate([np.linspace(0.0025, 3, 55), np.linspace(3.15, RM, 50)])
for ell, (color, dash) in STYLE.items():
    pts = " ".join(f"{px(x):.1f},{yb(np.interp(x, r, U[3, ell]**2)):.1f}" for x in fine)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="1.8"{style}/>')
for n in (3, 4, 5):
    y = ey(HARTREE / 2 / n**2)
    out.append(f'<path d="M410 {y:.1f}H624" stroke-dasharray="2 4"/>')
out.append(f'<path d="M410 {ey(0):.1f}H624"/>')
XC = {0: 422, 1: 492, 2: 562}
for (n, ell) in STATES:
    x = XC[ell]
    out.append(f'<path d="M{x} {ey(MODEL[n, ell]):.1f}h24" stroke="{RED}" stroke-width="2.2" '
               f'stroke-dasharray="5 2"/>')
    out.append(f'<path d="M{x + 28} {ey(MEASURED[n, ell]):.1f}h24" stroke="{BLUE}" '
               f'stroke-width="2.6"/>')
out.append("</g>")
out.append('<g text-anchor="middle">')
for x in range(0, 13, 2):
    out.append(f'<text x="{px(x):.1f}" y="{BOTB + 17}">{x}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{BOTB + 36}">distance r (Bohr radii)</text>')
for ell in range(3):
    out.append(f'<text x="{XC[ell] + 26}" y="22">{it("spd"[ell])}</text>')
out.append(f'<text transform="translate(376 172) rotate(-90)">energy (eV)</text>')
out.append(f'<text transform="translate(12 {(TOPA + BOTA) / 2}) rotate(-90)">{it("Z")}'
           f'<tspan font-size="9">eff</tspan></text>')
out.append(f'<text transform="translate(12 {(TOPB + BOTB) / 2}) rotate(-90)">density '
           f'(1/Bohr radius)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for z in (1, 5, 11):
    out.append(f'<text x="{X0 - 7}" y="{ya(z) + 4:.1f}">{z}</text>')
for d in (0, 0.1, 0.2):
    out.append(f'<text x="{X0 - 7}" y="{yb(d) + 4:.1f}">{d:g}</text>')
for b in range(6):
    out.append(f'<text x="403" y="{ey(b) + 4:.1f}">{"−" if b else ""}{b}</text>')
out.append("</g>")
out.append(f'<text x="120" y="{ya(5):.1f}" fill="{RED}">effective charge</text>')
out.append(f'<text x="196" y="{ya(11) - 5:.1f}">bare nucleus</text>')
out.append(f'<text x="196" y="{ya(1) - 5:.1f}">net charge of core</text>')
out.append(f'<text x="{px(3.7):.0f}" y="{TOPB + 4}">3{it("s")}</text>')
out.append(f'<text x="{px(6.9):.0f}" y="{TOPB + 40}" fill="{BLUE}">3{it("p")}</text>')
out.append(f'<text x="{px(10.4):.0f}" y="{TOPB + 64}" fill="{GREEN}">3{it("d")}</text>')
for n, dy in ((3, 4), (4, 4), (5, 2)):
    out.append(f'<text x="628" y="{ey(HARTREE / 2 / n**2) + dy:.1f}">H {it("n")}={n}</text>')
for (n, ell) in ((3, 0), (4, 0), (3, 1)):
    out.append(f'<text x="{XC[ell] + 27}" y="{ey(MEASURED[n, ell]) + 15:.1f}" '
               f'fill="{BLUE}">{n}{it("spd"[ell])}</text>')
out.append(f'<path d="M500 250h24" stroke="{RED}" stroke-width="2.2" stroke-dasharray="5 2"/>'
           f'<text x="530" y="254">central field</text>'
           f'<path d="M500 270h24" stroke="{BLUE}" stroke-width="2.6"/>'
           f'<text x="530" y="274">measured</text>'
           f'<path d="M500 290h24" stroke="{INK}" stroke-dasharray="2 4"/>'
           f'<text x="530" y="294">hydrogen</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
