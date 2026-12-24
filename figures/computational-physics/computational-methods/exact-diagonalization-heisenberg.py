"""Exact diagonalization of the spin-1/2 antiferromagnetic Heisenberg ring, H = J sum S_i . S_(i+1).

Left: size of the Hilbert space against the number of sites N, for the full space (2^N) and for
the block with zero total S^z (N choose N/2), on a logarithmic axis. Right: ground-state energy
per site E_0/(N J) for even N = 4 ... 20 (computed here by sparse Lanczos diagonalization in the
S^z = 0 block), plotted against 1/N^2, with a straight-line fit through N = 14 ... 20 and the
exact infinite-chain value 1/4 - ln 2.
Used by content/computational-physics/computational-methods/exact-diagonalization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/computational-physics/computational-methods/exact-diagonalization-heisenberg.py
"""
from itertools import combinations
from math import comb, log, log10
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 300
Y0, Y1 = 250, 30
SIZES = list(range(4, 21, 2))
E_INF = 0.25 - log(2)


def hamiltonian(n):
    """Sparse Heisenberg ring Hamiltonian (J = 1) in the S^z = 0 block of n spins."""
    states = [sum(1 << i for i in c) for c in combinations(range(n), n // 2)]
    index = {s: k for k, s in enumerate(states)}
    rows, cols, vals = [], [], []
    for k, s in enumerate(states):
        diag = 0.0
        for i in range(n):
            j = (i + 1) % n
            if ((s >> i) & 1) == ((s >> j) & 1):
                diag += 0.25
            else:
                diag -= 0.25
                rows.append(index[s ^ ((1 << i) | (1 << j))])
                cols.append(k)
                vals.append(0.5)
        rows.append(k)
        cols.append(k)
        vals.append(diag)
    return sp.csr_matrix((vals, (rows, cols)), shape=(len(states), len(states)))


def ground_energy(n):
    h = hamiltonian(n)
    if h.shape[0] < 200:
        return float(np.linalg.eigvalsh(h.toarray())[0])
    return float(sla.eigsh(h, k=1, which="SA")[0][0])


def lx(n):
    return 60 + (n - 2) / 22 * 240


def ly(d):
    return Y0 - log10(d) / 7 * (Y0 - Y1)


X_MAX = 1 / 16          # right plot: 1/N^2 from 0 to 1/16
E_LO, E_HI = -0.51, -0.435


def rx(x):
    return 400 + x / X_MAX * 250


def ry(e):
    return Y0 - (e - E_LO) / (E_HI - E_LO) * (Y0 - Y1)


def text(x, y, s, anchor="middle", size=12, color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def main():
    energies = {n: ground_energy(n) / n for n in SIZES}
    fit_n = np.array([14, 16, 18, 20])
    a = np.vstack([np.ones(4), 1.0 / fit_n**2]).T
    c0, c1 = np.linalg.lstsq(a, np.array([energies[n] for n in fit_n]), rcond=None)[0]

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'font-family="Helvetica, Arial, sans-serif">']
    # left axes
    out.append(f'<path d="M60 {Y1} V{Y0} H300" fill="none" stroke="{INK}"/>')
    for k in range(0, 8):
        y = ly(10**k)
        out.append(f'<path d="M56 {y:.0f} H60" stroke="{INK}"/>')
        out.append(text(52, y + 4, "1" if k == 0 else "10" + "⁰¹²³⁴⁵⁶⁷"[k], "end", 11))
    for n in range(4, 21, 4):
        out.append(f'<path d="M{lx(n):.0f} {Y0} V{Y0 + 4}" stroke="{INK}"/>')
        out.append(text(lx(n), Y0 + 17, str(n), size=11))
    out.append(text(180, Y0 + 38, "number of sites N"))
    out.append(text(180, 18, "dimension of the space"))
    full = " ".join(f"{lx(n):.0f},{ly(2**n):.0f}" for n in range(2, 23, 2))
    block = " ".join(f"{lx(n):.0f},{ly(comb(n, n // 2)):.0f}" for n in range(2, 23, 2))
    out.append(f'<polyline points="{full}" fill="none" stroke="{RED}" stroke-width="2"/>')
    out.append(f'<polyline points="{block}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
    for n in range(2, 23, 2):
        out.append(f'<circle cx="{lx(n):.0f}" cy="{ly(2**n):.0f}" r="3.5" fill="{RED}"/>')
        out.append(f'<rect x="{lx(n) - 3:.0f}" y="{ly(comb(n, n // 2)) - 3:.0f}" width="7" height="7" fill="{BLUE}"/>')
    out.append(text(190, 62, "full space 2ᴺ", "end", 12, RED))
    out.append(text(175, 210, "zero-magnetization", "start", 12, BLUE))
    out.append(text(175, 225, "block", "start", 12, BLUE))

    # right axes
    out.append(f'<path d="M400 {Y1} V{Y0} H660" fill="none" stroke="{INK}"/>')
    for e in (-0.50, -0.48, -0.46, -0.44):
        y = ry(e)
        out.append(f'<path d="M396 {y:.0f} H400" stroke="{INK}"/>')
        out.append(text(392, y + 4, f"−{abs(e):.2f}", "end", 11))
    for n in (4, 6, 8):
        x = rx(1 / n**2)
        out.append(f'<path d="M{x:.0f} {Y0} V{Y0 + 4}" stroke="{INK}"/>')
        out.append(text(x, Y0 + 17, f"1/{n}²", size=11))
    out.append(text(400, Y0 + 17, "0", size=11))
    out.append(text(530, Y0 + 38, "1/N² (N = 4, 6, …, 20)"))
    out.append(text(530, 18, "ground-state energy per site E₀/(NJ)"))
    y_inf = ry(E_INF)
    out.append(f'<path d="M400 {y_inf:.0f} H660" stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="2 4"/>')
    out.append(text(655, y_inf - 7, "exact chain: 1/4 − ln 2", "end", 11, GREEN))
    x_end = 1 / 64
    out.append(f'<path d="M{rx(0):.0f} {ry(c0):.0f} L{rx(x_end):.0f} {ry(c0 + c1 * x_end):.0f}" '
               f'stroke="{OCHRE}" stroke-width="2" stroke-dasharray="7 4"/>')
    for n in SIZES:
        out.append(f'<circle cx="{rx(1 / n**2):.0f}" cy="{ry(energies[n]):.0f}" r="4" fill="{RED}"/>')
    out.append(text(rx(1 / 16) - 4, ry(energies[4]) + 18, "N = 4", "end", 11, RED))
    out.append(text(470, 200, "straight-line fit, N = 14 … 20", "start", 11, OCHRE))
    out.append(text(470, 215, f"extrapolates to −{abs(c0):.4f}", "start", 11, OCHRE))
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
    print({n: round(e, 6) for n, e in energies.items()}, c0, c1)


if __name__ == "__main__":
    main()
