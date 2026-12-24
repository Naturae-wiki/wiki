"""Quantized Hall conductance of a disordered lattice, and Landau levels near the edges of a strip.

Left: electrons on a 32 x 32 periodic square lattice (nearest-neighbour hopping t, 1/16 of a flux
quantum per cell, so 64 states per Landau level, random site energies between -0.5 t and 0.5 t).
The Chern number of the filled states is the Bott index of the projected position phases, averaged
over disorder. Dashed: |sigma| = nu e^2/h, the value without disorder.
Right: levels of a strip 14 magnetic lengths wide with hard walls against the orbit centre.
Used by content/condensed-matter-physics/topological-phases/integer-quantum-hall-effect.md.
Run (about a minute): python figures/condensed-matter-physics/topological-phases/hall-plateaus-and-edges.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 690, 310
Y0, Y1 = 250, 40
L, PHI, DIS, RUNS, LEVEL = 32, 1 / 16, 1.0, 40, 64
FILL = np.arange(8, 137, 8)


def hamiltonian():
    x, y = [a.ravel() for a in np.meshgrid(np.arange(L), np.arange(L), indexing="ij")]
    i = np.arange(L * L)
    h = np.zeros((L * L, L * L), complex)
    h[((x + 1) % L) * L + y, i] = -1
    h[x * L + (y + 1) % L, i] = -np.exp(-2j * np.pi * PHI * x)   # charge -e, B along +z
    return h + h.conj().T, np.exp(2j * np.pi * x / L), np.exp(2j * np.pi * y / L)


def bott(v, ux, uy):
    a, b = v.conj().T @ (ux[:, None] * v), v.conj().T @ (uy[:, None] * v)
    return np.angle(np.linalg.eigvals(b @ a @ b.conj().T @ a.conj().T)).sum() / (2 * np.pi)


def averages(seed=5):
    h, ux, uy = hamiltonian()
    rng = np.random.default_rng(seed)
    res = np.zeros((RUNS, len(FILL)))
    for r in range(RUNS):
        v = np.linalg.eigh(h + np.diag(DIS * (rng.random(L * L) - .5)))[1]
        res[r] = [bott(v[:, :f], ux, uy) for f in FILL]
    return res


def strip_levels(centre, width=14.0, n=400, nlev=3):
    """-1/2 f'' + (x - centre)^2 / 2 f in 0 < x < width, energies in hbar omega_c."""
    x = np.linspace(0, width, n + 2)[1:-1]
    d = x[1] - x[0]
    h = np.diag(1 / d**2 + (x - centre)**2 / 2) - (np.eye(n, k=1) + np.eye(n, k=-1)) / (2 * d**2)
    return np.linalg.eigvalsh(h)[:nlev]


def main():
    res = averages()
    mean = res.mean(0)
    for f, m, s in zip(FILL, mean, res.std(0)):
        print(f / LEVEL, m.round(3), s.round(3))
    px = lambda v: 60 + v / 2.3 * 260
    py = lambda c: Y0 - c / 2.4 * (Y0 - Y1)
    qx = lambda c: 410 + (c + 1.5) / 17 * 260
    qy = lambda e: Y0 - e / 4 * (Y0 - Y1)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">',
           f'<path d="M60 {Y1}V{Y0}h260M410 {Y1}V{Y0}h260" fill="none" stroke="{INK}"/>']
    for v in range(3):
        out.append(f'<path d="M{px(v):.1f} {Y0}v4M60 {py(v):.1f}h-4" stroke="{INK}"/><text x="{px(v):.1f}" y="{Y0 + 18}">{v}</text>'
                   f'<text x="52" y="{py(v) + 4:.1f}" text-anchor="end">{v}</text>')
    for v in (1, 2):
        out.append(f'<path d="M60 {py(v):.1f}H320" stroke="{INK}" stroke-dasharray="1 4"/>')
    out.append(f'<path d="M{px(0)} {py(0)}L{px(2.3):.1f} {py(2.3):.1f}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    pts = [(px(0), py(0))] + [(px(f / LEVEL), py(m)) for f, m in zip(FILL, mean)]
    out.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    out += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.2" fill="{RED}"/>' for a, b in pts[1:]]
    out.append(f'<path d="M200 205h24" stroke="{RED}" stroke-width="1.6"/><circle cx="212" cy="205" r="3.2" fill="{RED}"/>'
               f'<text x="229" y="209" text-anchor="start">with disorder</text>'
               f'<path d="M200 224h24" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>'
               f'<text x="229" y="228" text-anchor="start">without</text>')
    out.append(f'<text x="{px(1.15):.1f}" y="{Y0 + 40}">filling factor ν</text>'
               f'<text transform="translate(26 {(Y0 + Y1) / 2}) rotate(-90)">Hall conductance / (e²/h)</text>')
    # right panel
    cs = np.linspace(-1.2, 15.2, 83)
    lev = np.array([strip_levels(c) for c in cs])
    ef = 2.0
    out.append(f'<path d="M{qx(0):.1f} {Y1}V{Y0}M{qx(14):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-width="3" opacity=".35"/>')
    for n in range(3):
        for occ in (True, False):
            sel = (lev[:, n] <= ef) == occ
            for part in np.split(np.arange(len(cs)), np.where(np.diff(sel.astype(int)))[0] + 1):
                if sel[part[0]]:
                    if occ:   # join the two pieces at the Fermi energy
                        part = np.arange(max(part[0] - 1, 0), min(part[-1] + 2, len(cs)))
                    p = " ".join(f"{qx(cs[i]):.1f},{qy(lev[i, n]):.1f}" for i in part if lev[i, n] < 4)
                    out.append(f'<polyline points="{p}" fill="none" stroke="{RED if occ else INK}" stroke-width="{2.6 if occ else 1.4}"/>')
        out.append(f'<text x="{qx(7):.1f}" y="{qy(n + .5) - 7:.1f}">n = {n}</text>')
        out.append(f'<path d="M410 {qy(n + .5):.1f}h-4" stroke="{INK}"/><text x="402" y="{qy(n + .5) + 4:.1f}" text-anchor="end">{n + .5}</text>')
    out.append(f'<path d="M410 {qy(ef):.1f}H670" stroke="{BLUE}" stroke-dasharray="6 4"/>'
               f'<text x="{qx(7):.1f}" y="{qy(ef) - 6:.1f}" fill="{BLUE}">Fermi energy</text>')
    for n in range(2):
        for side in (0, 1):
            half = slice(0, 41) if side == 0 else slice(41, None)
            i = np.abs(lev[half, n] - ef).argmin() + (0 if side == 0 else 41)
            out.append(f'<circle cx="{qx(cs[i]):.1f}" cy="{qy(ef):.1f}" r="4.5" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    for c, s in ((0, "0"), (7, "7"), (14, "14")):
        out.append(f'<path d="M{qx(c):.1f} {Y0}v4" stroke="{INK}"/><text x="{qx(c):.1f}" y="{Y0 + 18}">{s}</text>')
    out.append(f'<text x="{qx(7):.1f}" y="{Y0 + 40}">orbit centre / magnetic length</text>'
               f'<text x="{qx(0):.1f}" y="30">wall</text><text x="{qx(14):.1f}" y="30">wall</text>'
               f'<text transform="translate(368 {(Y0 + Y1) / 2}) rotate(-90)">energy / cyclotron quantum</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
