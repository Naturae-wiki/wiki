"""Hartree-Fock ground state of beryllium, 1s^2 2s^2: radial densities and convergence.

Both orbitals are s states, so they are expanded in 24 s-type Gaussians exp(-a r^2) centred on the
nucleus, for which all integrals are known in closed form. The equations are iterated from the
orbitals of the bare nucleus.
Left: radial density of the two 1s electrons, of the two 2s electrons, and their sum.
Right: distance of the energy from the converged value after each round, on a logarithmic scale;
the horizontal line is the distance of the measured total energy (sum of the four ionization
energies, NIST) from the Hartree-Fock value, which iteration cannot remove.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/hartree-fock-method.md.

Writes a small hand-built SVG (no matplotlib) next to this script and prints the numbers.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/beryllium-hartree-fock.py
"""
from math import log10, pi
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
HARTREE = 27.211386  # eV
Z = 4
MEASURED = -399.149  # eV, minus the sum of the four ionization energies of Be
a = 0.02 * 1.9 ** np.arange(24)
norm = (2 * a / pi) ** 0.75
p = a[:, None] + a[None, :]
nn = norm[:, None] * norm[None, :]
S = nn * (pi / p) ** 1.5
h = nn * (3 * a[:, None] * a[None, :] / p * (pi / p) ** 1.5 - 2 * pi * Z / p)
pq = p[:, :, None, None] * p[None, None]
eri = 2 * pi**2.5 / (pq * np.sqrt(p[:, :, None, None] + p[None, None]))
eri *= nn[:, :, None, None] * nn[None, None]

c = eigh(h, S)[1]
energies = []
for _ in range(60):
    D = 2 * c[:, :2] @ c[:, :2].T
    fock = h + np.einsum("ijkl,kl", eri, D) - 0.5 * np.einsum("ikjl,kl", eri, D)
    energies.append(0.5 * np.sum(D * (h + fock)) * HARTREE)
    eps, c = eigh(fock, S)
final = energies[-1]


def pair(i, j, k, m):
    return np.einsum("ijkl,i,j,k,l", eri, c[:, i], c[:, j], c[:, k], c[:, m]) * HARTREE


print("rounds:", np.round(energies[:8], 3), "final", final, "orbital energies", eps[:2] * HARTREE)
print("I1, I2:", [c[:, i] @ h @ c[:, i] * HARTREE for i in (0, 1)])
print("J11, J22, J12, K12:", pair(0, 0, 0, 0), pair(1, 1, 1, 1), pair(0, 0, 1, 1), pair(0, 1, 0, 1))


def density(i, x):
    """Radial probability density 4 pi x^2 |phi_i|^2 of one electron."""
    return 4 * pi * x**2 * ((norm * np.exp(-a * x[:, None] ** 2)) @ c[:, i]) ** 2


W, H, TOP, BOT = 660, 310, 24, 250
X0, X1, RM, DM = 54, 324, 7.0, 4.6
U0, U1, NR = 426, 640, 5
LO, HI = -5.0, 2.0


def px(x):
    return X0 + x / RM * (X1 - X0)


def py(d):
    return BOT - d / DM * (BOT - TOP)


def ux(k):
    return U0 + 20 + (k - 1) / (NR - 1) * (U1 - U0 - 40)


def uy(e):
    return BOT - (log10(e) - LO) / (HI - LO) * (BOT - TOP)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {TOP}V{BOT}H{X1}M{U0} {TOP}V{BOT}H{U1}"/>']
ticks = "".join(f"M{px(x):.1f} {BOT}v4" for x in range(8))
ticks += "".join(f"M{X0} {py(d):.1f}h-4" for d in range(5))
ticks += "".join(f"M{ux(k):.1f} {BOT}v4" for k in range(1, NR + 1))
ticks += "".join(f"M{U0} {uy(10.0**e):.1f}h-4" for e in range(-5, 3))
out.append(f'<path d="{ticks}"/>')
x = np.concatenate([np.linspace(0, 1.2, 45), np.linspace(1.3, RM, 55)])
d1, d2 = 2 * density(0, x), 2 * density(1, x)
for d, color, dash, w in ((d1 + d2, INK, "", 1), (d1, RED, "7 4", 2), (d2, BLUE, "2 3", 2.2)):
    pts = " ".join(f"{px(s):.1f},{py(t):.1f}" for s, t in zip(x, d))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="{w}"{style}/>')
gaps = [e - final for e in energies[:NR]]
print("distance from the converged energy (eV):", np.round(gaps, 5))
pts = " ".join(f"{ux(k + 1):.1f},{uy(g):.1f}" for k, g in enumerate(gaps))
out.append(f'<polyline points="{pts}" stroke="{RED}"/>')
ym = uy(final - MEASURED)
out.append(f'<path d="M{U0} {ym:.1f}H{U1}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append("</g>")
for k, g in enumerate(gaps):
    out.append(f'<circle cx="{ux(k + 1):.1f}" cy="{uy(g):.1f}" r="4" fill="{RED}"/>')
out.append('<g text-anchor="middle">')
for v in range(8):
    out.append(f'<text x="{px(v):.1f}" y="{BOT + 17}">{v}</text>')
for k in range(1, NR + 1):
    out.append(f'<text x="{ux(k):.1f}" y="{BOT + 17}">{k}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{BOT + 38}">distance r (Bohr radii)</text>')
out.append(f'<text x="{(U0 + U1) / 2}" y="{BOT + 38}">round</text>')
mid = (TOP + BOT) / 2
out.append(f'<text transform="translate(20 {mid}) rotate(-90)">electrons per Bohr radius</text>')
out.append(f'<text transform="translate(358 {mid}) rotate(-90)">energy above converged value '
           f'(eV)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in range(5):
    out.append(f'<text x="{X0 - 7}" y="{py(v) + 4:.1f}">{v}</text>')
for e, lab in zip(range(-5, 3), ("0.00001", "0.0001", "0.001", "0.01", "0.1", "1", "10", "100")):
    out.append(f'<text x="{U0 - 7}" y="{uy(10.0**e) + 4:.1f}">{lab}</text>')
out.append("</g>")
out.append(f'<text x="{px(0.75):.0f}" y="{py(3.2):.0f}" fill="{RED}">1{it("s")}² (dashed)</text>')
out.append(f'<text x="{px(2.9):.0f}" y="{py(0.95):.0f}" fill="{BLUE}">2{it("s")}² (dotted)</text>')
out.append(f'<text x="{px(0.95):.0f}" y="{py(1.9):.0f}">total (thin line)</text>')
out.append(f'<text x="{U1}" y="{ym - 20:.1f}" text-anchor="end" fill="{BLUE}">Hartree-Fock minus'
           f'</text><text x="{U1}" y="{ym - 6:.1f}" text-anchor="end" fill="{BLUE}">measured: '
           f'{final - MEASURED:.1f} eV</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
