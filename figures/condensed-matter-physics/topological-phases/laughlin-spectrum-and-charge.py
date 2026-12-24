"""Exact spectrum of seven electrons at filling 1/3, and the charge missing around a quasihole.

Left: Coulomb interaction in the lowest Landau level on a sphere crossed by 18 flux quanta
(Haldane geometry), energies against total angular momentum, in units of e^2/(4 pi eps l_B).
Right: Monte Carlo sampling of |psi|^2 for 30 electrons, psi = prod (zi - zj)^q exp(-sum|z|^2/4)
with and without the factor prod zi; mean number of electrons missing within a distance r.
Used by content/condensed-matter-physics/topological-phases/fractional-quantum-hall-effect.md.
Run (a few minutes): python figures/condensed-matter-physics/topological-phases/laughlin-spectrum-and-charge.py
"""
from itertools import combinations
from math import comb, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 690, 310
Y0, Y1 = 250, 40


def pair_vectors(s2):
    """Two-body states |J, M> in the basis |a>|b>, from diagonalizing J^2 of two spins s2/2."""
    n, s = s2 + 1, s2 / 2
    m = np.arange(n) - s
    up = np.diag([sqrt(s * (s + 1) - v * (v + 1)) for v in m[:-1]], -1)
    one = np.eye(n)
    dot = np.kron(np.diag(m), np.diag(m)) + (np.kron(up, up.T) + np.kron(up.T, up)) / 2
    e, v = np.linalg.eigh(dot + 1e-7 * (np.kron(np.diag(m), one) + np.kron(one, np.diag(m))))
    jj = np.round((-1 + np.sqrt(1 + 4 * (2 * s * (s + 1) + 2 * e))) / 2).astype(int)
    return jj, v


def spectrum(num, s2):
    """Energies above the ground state and angular momenta L, sector Lz = 0."""
    n = s2 + 1
    pot = [2 * comb(2 * s2 - 2 * j, s2 - j) * comb(2 * s2 + 2 * j + 2, s2 + j + 1)
           / comb(2 * s2 + 2, s2 + 1)**2 / sqrt(s2 / 2) for j in range(s2 + 1)]
    jj, v = pair_vectors(s2)
    v2 = (v * np.array(pot)[jj]) @ v.T
    basis = [c for c in combinations(range(n), num) if 2 * sum(c) == num * s2]
    index = {c: i for i, c in enumerate(basis)}
    h, l2 = np.zeros((len(basis),) * 2), np.zeros((len(basis),) * 2)
    lift = [sqrt((s2 - k) * (k + 1)) for k in range(n)]
    for i, st in enumerate(basis):
        for p, q in combinations(range(num), 2):
            a, b = st[p], st[q]
            rest = st[:p] + st[p + 1:q] + st[q + 1:]
            for c in range(n):
                d = a + b - c
                if c < d < n and c not in rest and d not in rest:
                    t = tuple(sorted(rest + (c, d)))
                    x = v2[a * n + b, c * n + d] - v2[a * n + b, d * n + c]
                    h[index[t], i] += x * (-1)**(p + q + t.index(c) + t.index(d))
        for p, k in enumerate(st):
            if k + 1 < n and k + 1 not in st:
                t = st[:p] + (k + 1,) + st[p + 1:]
                for q, j in enumerate(t):
                    if j and j - 1 not in t:
                        l2[index[t[:q] + (j - 1,) + t[q + 1:]], i] += lift[k] * lift[j - 1]
    e, u = np.linalg.eigh(h + 1e-6 * l2)
    ll = np.einsum("ij,ij->j", u, l2 @ u)
    e = e - 1e-6 * ll
    return e - e[0], np.round((np.sqrt(1 + 4 * abs(ll)) - 1) / 2).astype(int)


def count(num, q, hole, radii, walkers=500, therm=600, sweeps=2500, seed=0):
    rng = np.random.default_rng(seed)
    z = np.sqrt(rng.random((walkers, num)) * 2 * q * num) * np.exp(2j * np.pi * rng.random((walkers, num)))
    total, samples = np.zeros(len(radii)), 0
    for t in range(therm + sweeps):
        for i in range(num):
            new = z[:, i] + 1.2 * (rng.normal(size=walkers) + 1j * rng.normal(size=walkers))
            d0, d1 = abs(z - z[:, i:i + 1]), abs(z - new[:, None])
            d0[:, i] = d1[:, i] = 1
            lr = 2 * q * np.log(d1 / d0).sum(1) - (abs(new)**2 - abs(z[:, i])**2) / 2
            lr += 2 * hole * np.log(abs(new) / abs(z[:, i]))
            ok = np.log(rng.random(walkers)) < lr
            z[ok, i] = new[ok]
        if t >= therm and t % 4 == 0:
            total += (abs(z)[:, :, None] < radii).sum((0, 1)) / walkers
            samples += 1
    return total / samples


def main():
    e, ll = spectrum(7, 18)
    print("lowest levels", [(int(b), round(float(a), 4)) for a, b in zip(e[:12], ll)])
    radii = np.arange(0, 8.01, .5)
    miss = {q: count(30, q, 0, radii) - count(30, q, 1, radii, seed=1) for q in (3, 1)}
    print({q: m.round(3) for q, m in miss.items()})
    px = lambda v: 60 + (v + .7) / 11.4 * 260
    py = lambda v: Y0 - 10 - v / .2 * (Y0 - Y1 - 10)
    qx = lambda r: 420 + r / 8 * 250
    qy = lambda d: Y0 - d / 1.15 * (Y0 - Y1)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">',
           f'<path d="M60 {Y1}V{Y0}h260M420 {Y1}V{Y0}h250" fill="none" stroke="{INK}"/>']
    marks = {(int(b), round(py(a))) for a, b in zip(e, ll) if a < .2 and b <= 10}
    out.append(f'<path d="{"".join(f"M{px(b) - 8:.0f} {y}h16" for b, y in sorted(marks) if y != round(py(0)))}" stroke="{BLUE}" stroke-width="1.6"/>')
    out.append(f'<path d="M{px(0) - 8:.0f} {py(0):.0f}h16" stroke="{RED}" stroke-width="3.5"/>'
               f'<text x="{px(0) + 14:.0f}" y="{py(0) - 5:.0f}" text-anchor="start" fill="{RED}">ground state, L = 0</text>')
    gap = e[1]
    out.append(f'<path d="M{px(7.5):.0f} {py(0):.0f}V{py(gap):.0f}m-4 7l4 -7l4 7M{px(7.5) - 4:.0f} {py(0) - 7:.0f}l4 7l4 -7" fill="none" stroke="{INK}"/>'
               f'<text x="{px(7.5) + 8:.0f}" y="{py(gap / 2) + 4:.0f}" text-anchor="start">{gap:.3f}</text>')
    for b in range(0, 11, 2):
        out.append(f'<path d="M{px(b):.1f} {Y0}v4" stroke="{INK}"/><text x="{px(b):.1f}" y="{Y0 + 18}">{b}</text>')
    for v in (0, .05, .1, .15, .2):
        out.append(f'<path d="M60 {py(v):.1f}h-4" stroke="{INK}"/><text x="52" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}</text>')
    out.append(f'<text x="190" y="{Y0 + 40}">total angular momentum L</text>'
               f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)">energy / (e²/4πεℓ)</text>')
    for q, col, dash, lab in ((3, RED, "", "ν = 1/3"), (1, BLUE, ' stroke-dasharray="6 4"', "ν = 1")):
        rr = radii[radii <= (8 if q == 3 else 5)]
        pts = " ".join(f"{qx(r):.1f},{qy(m):.1f}" for r, m in zip(rr, miss[q]))
        out.append(f'<path d="M420 {qy(1 / q):.1f}h250" stroke="{INK}" stroke-dasharray="1 4"/>'
                   f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"{dash}/>')
        out += [f'<circle cx="{qx(r):.1f}" cy="{qy(m):.1f}" r="3" fill="{col if q == 3 else "#fff"}" stroke="{col}"/>'
                for r, m in zip(rr, miss[q])]
        out.append(f'<text x="{qx(6.4):.1f}" y="{qy(1 / q) + 20:.1f}" fill="{col}">{lab}</text>')
    for r in range(0, 9, 2):
        out.append(f'<path d="M{qx(r):.1f} {Y0}v4" stroke="{INK}"/><text x="{qx(r):.1f}" y="{Y0 + 18}">{r}</text>')
    for v, s in ((0, "0"), (1 / 3, "1/3"), (1, "1")):
        out.append(f'<path d="M420 {qy(v):.1f}h-4" stroke="{INK}"/><text x="412" y="{qy(v) + 4:.1f}" text-anchor="end">{s}</text>')
    out.append(f'<text x="545" y="{Y0 + 40}">distance from the quasihole / ℓ</text>'
               f'<text transform="translate(376 {(Y0 + Y1) / 2}) rotate(-90)">missing electrons within it</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
