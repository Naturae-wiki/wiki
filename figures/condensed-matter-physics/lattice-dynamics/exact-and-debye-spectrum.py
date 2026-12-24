"""Vibration spectrum and heat capacity of a model fcc crystal compared with the Debye model.

The model has springs K = 30.42 N/m between nearest neighbours only, the mass and lattice constant of
copper, and all its 3N modes are found by diagonalizing the 3x3 dynamical matrix on a grid of wave
vectors in the Brillouin zone. Left: density of modes, and the Debye parabola with the same sound
speeds. Right: the Debye temperature that reproduces the heat capacity of the model at each T.
Used by content/condensed-matter-physics/lattice-dynamics/lattice-heat-capacity.md.

Run: python figures/condensed-matter-physics/lattice-dynamics/exact-and-debye-spectrum.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import atomic_mass, hbar, k as kB
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 320, 262, 34
KM = 30.418 / (63.546 * atomic_mass)     # K / m
THETA0, THETA_HOT = 384.6, 334.8         # K, limits for T -> 0 and T -> infinity, see the page
FD = kB * THETA0 / hbar / 2e12 / np.pi   # THz, Debye cut-off for the same sound speeds
R = np.array([(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)
              if abs(x) + abs(y) + abs(z) == 2]) / 2
P = 2 * np.einsum("ri,rj->rij", R, R)


def omega(q):
    """Three angular frequencies for each wave vector q, given in units of 2 pi / a."""
    d = KM * np.einsum("qr,rij->qij", 1 - np.cos(2 * np.pi * q @ R.T), P)
    return np.sqrt(np.clip(np.linalg.eigvalsh(d), 0, None))


n = 100
g = (np.arange(n) + 0.5) / n
q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ np.array(
    [[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
w = np.concatenate([omega(p) for p in np.array_split(q, 20)]).ravel()
hist, edges = np.histogram(w / 2e12 / np.pi, bins=68, range=(0, 8.16), density=True)


def heat(x):
    """Heat capacity of one oscillator over k_B, x = hbar omega / k_B T."""
    return (x / 2 / np.sinh(np.clip(x / 2, 1e-9, 300))) ** 2


u = (np.arange(4000) + 0.5) / 4000


def debye(t):
    return (3 * u * u * heat(u * t)).mean()


def theta(T):
    c = heat(hbar * w / kB / T).mean()
    return T * brentq(lambda t: debye(t) - c, 0.2, 60)


def px(f):
    return 48 + f / 9 * 268


def py(d):
    return Y0 - d / 0.45 * (Y0 - Y1)


def qx(T):
    return 410 + T / 200 * 270


def qy(t):
    return Y0 - (t - 310) / 90 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(xs, ys, color, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="2.2"' + (f' stroke-dasharray="{dash}"/>' if dash else "/>")


Ts = np.concatenate([np.arange(8, 60, 3), np.arange(60, 201, 10)])
ths = np.array([theta(T) for T in Ts])
low = np.arange(0, 8, 2)                 # below 8 K the grid is too coarse: join to THETA0 as T^2
fs = np.linspace(0, FD, 40)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">', '<g fill="none">',
       line(px((edges[1:] + edges[:-1]) / 2), py(hist), BLUE),
       line(list(px(fs)) + [px(FD)], list(py(3 * fs ** 2 / FD ** 3)) + [Y0], RED, "7 4"),
       f'<path d="M410 {qy(THETA0):.1f}H680M410 {qy(THETA_HOT):.1f}H680" stroke="{INK}" stroke-dasharray="2 3"/>',
       line(np.r_[qx(low), qx(Ts)], np.r_[qy(THETA0 - (THETA0 - ths[0]) * (low / Ts[0]) ** 2), qy(ths)], GREEN),
       f'<path d="M48 {Y1 - 6}V{Y0}H316M410 {Y1 - 6}V{Y0}H680' + "".join(f"M{px(f):.1f} {Y0}v4" for f in range(0, 9, 2))
       + "".join(f"M48 {py(d):.1f}h-4" for d in (0, 0.1, 0.2, 0.3, 0.4)) + "".join(f"M{qx(T):.1f} {Y0}v4" for T in range(0, 201, 50))
       + "".join(f"M410 {qy(t):.1f}h-4" for t in range(320, 401, 20)) + f'" stroke="{INK}"/>', "</g>"]
out += [text(px(f), Y0 + 18, f) for f in range(0, 9, 2)] + [text(40, py(d) + 4, f"{d:g}", anchor="end") for d in (0, 0.1, 0.2, 0.3, 0.4)]
out += [text(qx(T), Y0 + 18, T) for T in range(0, 201, 50)] + [text(402, qy(t) + 4, t, anchor="end") for t in range(320, 401, 20)]
out += [text(182, Y0 + 40, "frequency (THz)"), text(545, Y0 + 40, "temperature (K)"),
        text(0, 0, "fraction of modes per THz", extra=' transform="translate(12 148) rotate(-90)"'),
        text(0, 0, "effective Debye temperature (K)", extra=' transform="translate(366 148) rotate(-90)"'),
        text(182, 14, "spectrum of the modes"), text(545, 14, "heat capacity, read as a Debye temperature"),
        text(px(3.4), py(0.27), "springs", BLUE, "end"), text(px(4.0), py(0.045), "Debye", RED, "start"),
        text(676, qy(THETA0) - 6, "T → 0: 385 K, from sound", anchor="end"),
        text(676, qy(THETA_HOT) - 6, "hot: 335 K, from the mean of ω²", anchor="end"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print("peaks (THz):", edges[np.argsort(hist)[-4:]], "Debye cut-off", FD)
