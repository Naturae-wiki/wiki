"""Two-pion exchange among three nucleons, and its energy as a function of the shape of the triangle.

Left: the Fujita-Miyazawa process: nucleon 2 absorbs a pion from nucleon 1, is a Delta for a short
time, and returns to a nucleon by sending a pion to nucleon 3. Right: expectation value of that
three-nucleon potential for an isosceles triangle with two sides of 1.5 fm, in the triton spin-isospin
state with all orbital motion in S waves, against the angle between the sides. Strength -0.0361 MeV
and cutoff 1 - exp(-2.1 r^2) (r in fm), as in the text.
Used by content/nuclear-physics/nuclear-force/three-nucleon-forces.md.

Writes a small hand-built SVG next to this script (needs numpy).
Run: python figures/nuclear-physics/nuclear-force/fujita-miyazawa-and-triangle-energy.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1, X0, X1 = 700, 330, 270, 40, 380, 680
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
M_PI, HBAR_C, F2, F2_DELTA, GAP = 138.04, 197.327, 0.075, 0.30, 293.0   # MeV, MeV fm, -, -, MeV
STRENGTH = -2 / 81 * F2 * F2_DELTA * M_PI**2 / GAP


def embed(matrix, slot):
    """Operator acting on one of six two-state slots: three spins, then three isospins."""
    result = np.eye(1)
    for i in range(6):
        result = np.kron(result, matrix if i == slot else np.eye(2))
    return result


SPIN = [[embed(p, i) for p in PAULI] for i in range(3)]
ISO = [[embed(p, i + 3) for p in PAULI] for i in range(3)]


def dot(a, b):
    return sum(x @ y for x, y in zip(a, b))


def exchange(d, i, j):
    """X_ij: spin and tensor operator of one-pion exchange, without the strength."""
    r = np.linalg.norm(d)
    x, cut = r * M_PI / HBAR_C, 1 - np.exp(-2.1 * r * r)
    y = np.exp(-x) / x * cut
    si, sj = (sum(n * s for n, s in zip(d / r, SPIN[k])) for k in (i, j))
    ss = dot(SPIN[i], SPIN[j])
    return y * ss + (1 + 3 / x + 3 / x**2) * y * cut * (3 * si @ sj - ss)


def energy(angle, side=1.5):
    pos = side * np.array([[1, 0, 0], [0, 0, 0], [np.cos(angle), np.sin(angle), 0]])
    total = 0
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        a, b = exchange(pos[i] - pos[j], i, j), exchange(pos[j] - pos[k], j, k)
        u, v = dot(ISO[i], ISO[j]), dot(ISO[j], ISO[k])
        total = total + (a @ b + b @ a) @ (u @ v + v @ u) + (a @ b - b @ a) @ (u @ v - v @ u) / 4
    return STRENGTH * (STATE.conj() @ total @ STATE).real


UP, DOWN = np.eye(2)
three = lambda a, b, c: np.kron(np.kron(a, b), c)
anti = (three(UP, DOWN, UP) - three(DOWN, UP, UP)) / 2**0.5
symm = (2 * three(UP, UP, DOWN) - three(UP, DOWN, UP) - three(DOWN, UP, UP)) / 6**0.5
STATE = (np.kron(symm, anti) - np.kron(anti, symm)) / 2**0.5    # total S = T = 1/2, antisymmetric

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


# --- Left: the diagram, time running upwards ---
text(160, 18, "two pions, one Δ", extra=' font-weight="bold"')
for x, name in ((50, "1"), (160, "2"), (270, "3")):
    out.append(f'<path d="M{x} 285V50" stroke="{INK}" stroke-width="2"/>')
    text(x, 304, f"nucleon {name}")
out.append(f'<path d="M160 205V130" stroke="{RED}" stroke-width="7"/>')
out.append(f'<path d="M50 225L160 205M160 130L270 110" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
for x, y in ((50, 225), (160, 205), (160, 130), (270, 110)):
    out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')
text(105, 204, "π", colour=BLUE)
text(215, 109, "π", colour=BLUE)
text(172, 172, "Δ, +293 MeV", "start", RED)
out.append(f'<path d="M20 200V100M16 108L20 100L24 108" fill="none" stroke="{INK}"/>')
text(20, 92, "time")

# --- Right: energy against angle ---
px = lambda deg: X0 + (deg - 50) / 130 * (X1 - X0)
py = lambda v: Y0 - (v + 5) / 13 * (Y0 - Y1)
text((X0 + X1) / 2, 18, "energy of the triangle", extra=' font-weight="bold"')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{X0} {py(v):.1f}h-4" for v in range(-4, 9, 2))
           + "".join(f"M{px(d):.1f} {Y0}v4" for d in range(60, 181, 30)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{INK}" stroke-dasharray="3 3"/>')
for v in range(-4, 9, 2):
    text(X0 - 8, py(v) + 4, str(v).replace("-", "−"), "end")
for d in range(60, 181, 30):
    text(px(d), Y0 + 18, f"{d}°")
text((X0 + X1) / 2, Y0 + 38, "angle between the two sides of 1.5 fm")
text(0, 0, "three-nucleon energy (MeV)", extra=f' transform="translate(343 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
points = " ".join(f"{px(d):.1f},{py(energy(np.radians(d))):.1f}" for d in range(50, 181, 5))
out.append(f'<polyline points="{points}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
for d, kind in ((60, "tri"), (180, "line")):
    x, y = px(d), py(energy(np.radians(d)))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{RED}"/>')
xa, ya = px(66), py(-3.4)
text(xa + 26, ya + 4, "equilateral: attraction", "start")
out.append(f'<path d="M{xa} {ya + 6:.1f}h16l-8 -14z" fill="none" stroke="{INK}" stroke-width="1.5"/>')
text(px(168), py(7.2), "in line: repulsion", "end")
xb, yb = px(168) - 112, py(7.2) - 4
out.append(f'<path d="M{xb - 26:.1f} {yb:.1f}h24" stroke="{INK}" stroke-width="1.5"/>')
for k in range(3):
    out.append(f'<circle cx="{xb - 26 + 12 * k:.1f}" cy="{yb:.1f}" r="3" fill="{INK}"/>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
