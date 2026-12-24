"""Variational and diffusion Monte Carlo for the ground state of the helium atom.

Trial function exp(-2 r1 - 2 r2 + r12 / (2 (1 + b r12))), lengths in Bohr radii, energies in
hartree inside the code. Left: variational energy against b with statistical error bars.
Right: mean local energy of a population of walkers against imaginary time in diffusion Monte
Carlo, from a good (b = 0.15) and a poor (b = 0.8) trial function.
Used by content/computational-physics/computational-methods/quantum-monte-carlo.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Takes about a minute.
Run: python figures/computational-physics/computational-methods/helium-quantum-monte-carlo.py
With the argument --long it also prints diffusion Monte Carlo energies for three time steps.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.constants import physical_constants

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
HARTREE = physical_constants["Hartree energy in eV"][0]
EXACT, HARTREE_FOCK = -2.903724 * HARTREE, -77.87
rng = np.random.default_rng(3)


def distances(R):
    d = R[:, 0] - R[:, 1]
    return np.linalg.norm(R[:, 0], axis=1), np.linalg.norm(R[:, 1], axis=1), d, np.linalg.norm(d, axis=1)


def log_psi(R, b):
    r1, r2, _, r12 = distances(R)
    return -2 * (r1 + r2) + r12 / (2 * (1 + b * r12))


def drift_and_energy(R, b):
    """Gradient of log psi and local energy H psi / psi."""
    r1, r2, d, r12 = distances(R)
    u1, u2 = 1 / (2 * (1 + b * r12) ** 2), -b / (1 + b * r12) ** 3
    pair = (u1 / r12)[:, None] * d
    g = np.stack([-2 * R[:, 0] / r1[:, None] + pair, -2 * R[:, 1] / r2[:, None] - pair], 1)
    lap = -4 / r1 - 4 / r2 + 2 * (u2 + 2 * u1 / r12)
    return g, -0.5 * (lap + (g**2).sum((1, 2))) - 2 / r1 - 2 / r2 + 1 / r12


def vmc(b, walkers=4000, steps=2000, size=0.45):
    """Metropolis sampling of |psi|^2; returns energy, its error (eV) and the last walkers."""
    R = rng.normal(size=(walkers, 2, 3)) * 0.5
    lp, total, count = log_psi(R, b), np.zeros(walkers), 0
    for s in range(steps):
        Q = R + rng.uniform(-size, size, R.shape)
        lq = log_psi(Q, b)
        ok = rng.random(walkers) < np.exp(2 * (lq - lp))
        R[ok], lp[ok] = Q[ok], lq[ok]
        if s >= 200:
            total += drift_and_energy(R, b)[1]
            count += 1
    e = total / max(count, 1) * HARTREE
    return e.mean(), e.std() / np.sqrt(walkers), R


def dmc(b, tau, walkers, t_max):
    """Importance-sampled diffusion Monte Carlo; returns times and mean local energies."""
    R = vmc(b, walkers, 400)[2]
    g, el = drift_and_energy(R, b)
    es, e_t = [el.mean()], el.mean()
    for s in range(1, int(round(t_max / tau)) + 1):
        Q = R + tau * g + np.sqrt(tau) * rng.normal(size=R.shape)
        g2, el2 = drift_and_energy(Q, b)
        back, forth = ((R - Q - tau * g2) ** 2).sum((1, 2)), ((Q - R - tau * g) ** 2).sum((1, 2))
        ok = rng.random(len(R)) < np.exp(2 * (log_psi(Q, b) - log_psi(R, b)) - (back - forth) / (2 * tau))
        old = el.copy()
        R[ok], g[ok], el[ok] = Q[ok], g2[ok], el2[ok]
        w = np.exp(-tau * (0.5 * (old + el) - e_t))
        es.append((w * el).sum() / w.sum())
        copies = (w + rng.random(len(w))).astype(int)
        R, g, el = np.repeat(R, copies, 0), np.repeat(g, copies, 0), np.repeat(el, copies)
        recent = np.mean(es[-int(1 / tau):]) if s * tau > 3 else es[-1]
        e_t = recent - 0.5 * np.log(len(R) / walkers)
    return np.arange(len(es)) * tau, np.array(es) * HARTREE


if "--long" in sys.argv:
    for tau in (0.02, 0.01, 0.005):
        t, e = dmc(0.15, tau, 10000, 60)
        e = e[t > 5]
        blocks = e[: len(e) // 25 * 25].reshape(25, -1).mean(1)
        print(f"tau = {tau}: E = {blocks.mean():.3f} +- {blocks.std() / 5:.3f} eV")

W, H, Y0, Y1 = 720, 320, 268, 34
E_LO, E_HI = -79.3, -76.9


def lx(b):
    return 62 + b / 0.85 * 265


def rx(t):
    return 430 + t / 4 * 265


def y(e):
    return Y0 - (e - E_LO) / (E_HI - E_LO) * (Y0 - Y1)


def text(x, yy, s, extra=""):
    out.append(f'<text x="{x:.0f}" y="{yy:.0f}"{extra}>{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{lx(0):.0f} {Y1}V{Y0}H{lx(.85):.0f}M{rx(0):.0f} {Y1}V{Y0}H{rx(4):.0f}"/>',
       '<path d="' + "".join(f"M{lx(i / 5):.1f} {Y0}v4" for i in range(5))
       + "".join(f"M{rx(i):.1f} {Y0}v4" for i in range(5))
       + "".join(f"M{f(0):.1f} {y(e):.1f}h-4" for f in (lx, rx) for e in (-79, -78, -77)) + '"/>',
       f'<path d="M{lx(0):.0f} {y(EXACT):.1f}H{lx(.85):.0f}M{rx(0):.0f} {y(EXACT):.1f}H{rx(4):.0f}" '
       'stroke-dasharray="2 4" stroke-width="1.5"/>',
       f'<path d="M{lx(0):.0f} {y(HARTREE_FOCK):.1f}H{lx(.85):.0f}" stroke="{GREEN}" '
       'stroke-dasharray="8 4" stroke-width="1.5"/>', "</g>"]
for b in (0, .05, .1, .15, .2, .3, .4, .5, .6, .7, .8):
    e, err, _ = vmc(b)
    print(f"b = {b}: E = {e:.3f} +- {err:.3f} eV")
    out.append(f'<path d="M{lx(b):.1f} {y(e - err):.1f}V{y(e + err):.1f}" stroke="{BLUE}"/>'
               f'<circle cx="{lx(b):.1f}" cy="{y(e):.1f}" r="3.5" fill="{BLUE}"/>')
for b, col, dash in ((0.8, RED, ""), (0.15, BLUE, ' stroke-dasharray="7 4"')):
    t, e = dmc(b, 0.01, 40000, 4)
    print(f"DMC from b = {b}: " + ", ".join(f"{e[i]:.2f}" for i in range(0, 401, 50)))
    pts = " ".join(f"{rx(t[i]):.1f},{y(e[i]):.1f}" for i in (*range(0, 60, 3), *range(60, 401, 8)))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2"{dash}/>')
MID, END = ' text-anchor="middle"', ' text-anchor="end"'
text(195, 20, "variational Monte Carlo", MID + ' font-weight="bold"')
text(562, 20, "diffusion Monte Carlo", MID + ' font-weight="bold"')
for i in range(5):
    text(lx(i / 5), Y0 + 17, f"{i / 5:.1f}", MID)
    text(rx(i), Y0 + 17, i, MID)
for e in (-79, -78, -77):
    text(lx(0) - 7, y(e) + 4, f"−{-e}", END)
    text(rx(0) - 7, y(e) + 4, f"−{-e}", END)
text(195, Y0 + 38, "parameter b of the trial function", MID)
text(562, Y0 + 38, "imaginary time / (1/hartree)", MID)
for x in (20, 388):
    out.append(f'<text transform="translate({x} 151) rotate(-90)" text-anchor="middle">energy / eV</text>')
text(lx(.84), y(EXACT) + 16, "exact", END)
text(rx(3.95), y(EXACT) + 18, "exact", END)
text(lx(.03), y(HARTREE_FOCK) - 6, "Hartree-Fock", f' fill="{GREEN}"')
text(rx(.45), y(-77.75), "start from b = 0.8", f' fill="{RED}"')
text(rx(.12), y(-79.2), "start from b = 0.15", f' fill="{BLUE}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
