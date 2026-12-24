"""A pulse in a fibre with anomalous dispersion: dispersion alone, fundamental and second-order soliton.

Power against time for increasing distance (from bottom to top), found by solving the nonlinear
Schrodinger equation i u_z = -u_tt/2 - |u|^2 u by the split-step Fourier method, for the input
N sech(t); distances in dispersion lengths. Left: without nonlinearity. Centre: N = 1. Right:
N = 2 over one period, pi/2 dispersion lengths. Each panel is scaled to its own largest peak.
Used by content/optics/nonlinear-optics/optical-solitons.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/nonlinear-optics/soliton-propagation.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 370
out = []


def line(points, color=INK, width=1.5, dash="", fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def thin(points, tol=0.12):
    """Drop points closer than tol pixels to the chord of their neighbours (Douglas-Peucker)."""
    (x0, y0), (x1, y1) = points[0], points[-1]
    gaps = [abs(y - y0 - (y1 - y0) * (x - x0) / (x1 - x0)) for x, y in points]
    k = max(range(len(points)), key=gaps.__getitem__)
    if gaps[k] < tol:
        return [points[0], points[-1]]
    return thin(points[:k + 1], tol)[:-1] + thin(points[k:], tol)


GRID, SPAN = 2048, 100.0
t = (np.arange(GRID) - GRID / 2) * SPAN / GRID
omega = 2 * np.pi * np.fft.fftfreq(GRID, SPAN / GRID)


def evolve(order, nonlinear, z_max, frames, steps=400):
    """Power profiles at equally spaced distances from 0 to z_max."""
    u = order / np.cosh(t) + 0j
    dz = z_max / (frames - 1) / steps
    half = np.exp(-0.25j * omega ** 2 * dz)
    profiles = [abs(u) ** 2]
    for _ in range(frames - 1):
        for _ in range(steps):
            u = np.fft.ifft(np.fft.fft(u) * half)
            if nonlinear:
                u = u * np.exp(1j * abs(u) ** 2 * dz)
            u = np.fft.ifft(np.fft.fft(u) * half)
        profiles.append(abs(u) ** 2)
    return profiles


PANELS = [
    (58, "dispersion alone", RED, evolve(1, False, 4, 5), 6.0, 70, ("0", "2", "4")),
    (268, "soliton, N = 1", INK, evolve(1, True, 4, 5), 6.0, 70, ("0", "2", "4")),
    (478, "second order, N = 2", BLUE, evolve(2, True, np.pi / 2, 5), 6.0, 120, ("0", "π/4", "π/2")),
]
BASE, STEP, WIDTH = 300, 45, 170
for x0, title, color, profiles, half_window, height, labels in PANELS:
    peak = max(p.max() for p in profiles)
    keep = [i for i in range(GRID) if abs(t[i]) <= half_window]
    line([(x0, BASE - 4 * STEP - 8), (x0, BASE), (x0 + WIDTH, BASE)], width=1)
    for k in range(4, -1, -1):                       # far traces first, nearer ones hide them
        y = BASE - k * STEP
        line(thin([(x0 + WIDTH * (t[i] / half_window + 1) / 2, y - height * profiles[k][i] / peak)
                   for i in keep]), color, 1.6, fill="#fbf8f2")
    for k, s in zip((0, 2, 4), labels):
        text(x0 - 7, BASE - k * STEP + 4, s, anchor="end")
    for v in (-5, 0, 5):
        x = x0 + WIDTH * (v / half_window + 1) / 2
        line([(x, BASE), (x, BASE + 4)], width=1)
        text(x, BASE + 18, str(v).replace("-", "−"))
    text(x0 + WIDTH / 2, 24, title, color)
text(W / 2 + 10, 346, "time, moving with the pulse, in units of T₀")
text(0, 0, "distance / dispersion length", extra=' transform="translate(18 215) rotate(-90)"')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
