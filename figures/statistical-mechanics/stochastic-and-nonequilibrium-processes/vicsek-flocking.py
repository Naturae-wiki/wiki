"""Vicsek model of flocking in two dimensions, simulated by this script (fixed seed).

N = 800 particles in a periodic square of side 20 (density 2) move at speed 0.3 per step. At each
step every particle takes the mean direction of all particles within distance 1, itself included,
plus a random angle uniform between -eta*pi and eta*pi.
Left and centre: positions and directions after 1000 steps at weak and strong noise.
Right: order parameter |mean unit velocity|, averaged over 500 steps after 500 steps of
relaxation from a random start.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/active-matter.md.

Writes a small hand-built SVG next to this script (under a minute).
Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/vicsek-flocking.py
"""
from math import pi
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
N, L, SPEED = 800, 20.0, 0.3
NOISES = np.array([0.02, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
rng = np.random.default_rng(4)


def simulate(eta, relax=500, measure=500):
    pos = rng.uniform(0, L, (N, 2))
    e = np.exp(1j * rng.uniform(-pi, pi, N))
    total = 0.0
    for step in range(relax + measure):
        pairs = cKDTree(pos, boxsize=L).query_pairs(1.0, output_type="ndarray")
        i, j = pairs[:, 0], pairs[:, 1]
        near = e.copy()
        near += np.bincount(i, e.real[j], N) + 1j * np.bincount(i, e.imag[j], N)
        near += np.bincount(j, e.real[i], N) + 1j * np.bincount(j, e.imag[i], N)
        e = np.exp(1j * (np.angle(near) + eta * rng.uniform(-pi, pi, N)))
        pos = (pos + SPEED * np.stack([e.real, e.imag], 1)) % L
        if step >= relax:
            total += abs(e.mean())
    return total / measure, pos, e


order, shots = [], {}
for eta in NOISES:
    phi, pos, e = simulate(eta)
    order.append(phi)
    print(f"eta={eta:.2f} order={phi:.3f}  final {abs(e.mean()):.3f}")
    shots[round(float(eta), 2)] = (pos, e)
print("random directions:", (pi / 4 / N) ** 0.5)

W, H, SIDE = 660, 270, 190
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


for x0, eta, color, title in ((8, 0.1, RED, "weak noise, η = 0.1"),
                              (210, 0.8, BLUE, "strong noise, η = 0.8")):
    pos, e = shots[eta]
    d = "".join(f"M{x * 9.5:.0f} {190 - y * 9.5:.0f}l{7 * u.real:.0f} {-7 * u.imag:.0f}"
                for (x, y), u in zip(pos[::3], e[::3]))
    dots = "".join(f"M{x * 9.5:.0f} {190 - y * 9.5:.0f}h0" for x, y in pos[::3])
    out.append(f'<g transform="translate({x0} 26)" stroke="{color}" fill="none">'
               f'<rect width="{SIDE}" height="{SIDE}" stroke="{INK}"/><path d="{d}"/>'
               f'<path d="{dots}" stroke-width="3" stroke-linecap="round"/></g>')
    text(x0 + SIDE / 2, 16, title, color, "middle")
text(204, 236, "dot: particle; line: its direction (every third particle)", anchor="middle")

XL, XR, YB, YT = 460, 648, 216, 26
fx = lambda v: XL + v * (XR - XL) / 1.04
fy = lambda v: YB - v * (YB - YT) / 1.04
out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" fill="none" stroke="{INK}"/>')
for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
    out.append(f'<path d="M{fx(v):.1f} {YB}v4M{XL} {fy(v):.1f}h-4" stroke="{INK}"/>')
    text(fx(v), YB + 17, f"{v:.1f}", anchor="middle")
    text(XL - 6, fy(v) + 4, f"{v:.1f}", anchor="end")
text((XL + XR) / 2, YB + 36, "noise strength η", anchor="middle")
out.append(f'<text transform="translate({XL - 34} {(YB + YT) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">order parameter</text>')
pts = " ".join(f"{fx(a):.1f},{fy(b):.1f}" for a, b in zip(NOISES, order))
out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for a, b in zip(NOISES, order):
    out.append(f'<rect x="{fx(a) - 3.5:.1f}" y="{fy(b) - 3.5:.1f}" width="7" height="7" fill="{INK}"/>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
