"""Magneto-optical trap in one dimension.

Left: Zeeman-shifted upper levels of a J = 0 to J = 1 atom in the field B = bz, with the photon
energy of red-detuned light. Right: motion of sodium atoms that enter the light at z = -10 mm
with different velocities (b = 0.10 T/m, detuning -2 Gamma, s0 = 1 per beam), from the
scattering force of two beams. Used by
content/atomic-molecular-optical-physics/cold-atoms-and-precision/magneto-optical-trap.md.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/mot-levels-and-capture.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import atomic_mass, c, hbar, physical_constants

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
OUT = []


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = x - {"start": 0, "middle": box / 2, "end": box}[anchor] - 2
        OUT.append(f'<rect x="{x0:.1f}" y="{y - size:.1f}" width="{box + 4}" height="{size + 4}" fill="#fff"/>')
    OUT.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(d, color=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    OUT.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


class Axes:
    """A plot frame: maps data to pixels and draws the axes with their ticks."""

    def __init__(self, box, xlim, ylim, xticks, yticks, xlabel, ylabel):
        self.box, self.xlim, self.ylim = box, xlim, ylim
        left, top, right, bottom = box
        line(f"M{left} {top}V{bottom}H{right}")
        for v, s in xticks:
            line(f"M{self.x(v):.1f} {bottom}v4")
            text(self.x(v), bottom + 17, s, "middle")
        for v, s in yticks:
            line(f"M{left} {self.y(v):.1f}h-4")
            text(left - 7, self.y(v) + 4, s, "end")
        text((left + right) / 2, bottom + 36, xlabel, "middle")
        OUT.append(f'<text transform="translate({left - 42} {(top + bottom) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylabel}</text>')

    def x(self, v):
        return self.box[0] + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.box[2] - self.box[0])

    def y(self, v):
        return self.box[3] - (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.box[3] - self.box[1])

    def curve(self, xs, ys, color, dash="", width=2):
        line("M" + "L".join(f"{self.x(a):.1f} {self.y(b):.1f}" for a, b in zip(xs, ys)), color, width, dash)


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *OUT, "</svg>"]) + "\n", encoding="utf-8")

# --- Left: level scheme (schematic scale) ---
line("M40 262H320M314 259l6 3l-6 3M180 262v4")
text(180, 281, "z = 0", "middle")
text(320, 281, "z", "end")
line("M50 238H310", INK, 2)
text(54, 232, "lower level a, m = 0")
line("M50 90H310", INK, 2)
line("M50 130L310 50", RED, 2)
line("M50 50L310 130", BLUE, 2, "7 4")
text(306, 43, "m = +1", "end", RED)
text(54, 43, "m = −1", color=BLUE)
text(54, 85, "m = 0")
line("M50 120H310", GREEN, 1.6, "2 3")
text(180, 137, "ħω of the light", "middle", GREEN)
# an atom at z > 0: distance from resonance for the two polarizations
xa = 268
line(f"M{xa} 238V123M{xa - 3} 129L{xa} 122L{xa + 3} 129", GREEN, 1.4)
line("M318 170H278M284 167L277 170L284 173", BLUE, 1.6)
text(300, 162, "σ−", "middle", BLUE)
line("M218 170H258M252 167L259 170L252 173", RED, 1.6)
text(236, 162, "σ+", "middle", RED)
text(xa - 8, 194, "atom at z &gt; 0:", "end")
text(xa - 8, 209, "nearer resonance with σ−", "end")

# --- Right: trajectories in the (z, v) plane ---
GAMMA, K, MASS = 6.18e7, 3.197e15 / c, 22.98977 * atomic_mass
B_GRAD, DET, S0, EDGE = 0.10, -2 * 6.18e7, 1.0, 0.010
ZEEMAN = physical_constants["Bohr magneton"][0] * B_GRAD / hbar


def acceleration(z, v):
    """Two-beam scattering force over mass; both beams saturate the atom."""
    if abs(z) > EDGE * 1.0001:
        return 0.0
    shift = K * v + ZEEMAN * z
    return hbar * K * GAMMA / (2 * MASS) * S0 * (
        1 / (1 + 2 * S0 + 4 * (DET - shift)**2 / GAMMA**2)
        - 1 / (1 + 2 * S0 + 4 * (DET + shift)**2 / GAMMA**2))


def path(v, dt=1e-6, steps=12000):
    z = -EDGE
    out = [(z, v)]
    for _ in range(steps):
        zm, vm = z + v * dt / 2, v + acceleration(z, v) * dt / 2
        z, v = z + vm * dt, v + acceleration(zm, vm) * dt
        out.append((z, v))
        if z > EDGE:
            break
    return np.array(out)


ax = Axes((410, 40, 660, 262), (-10, 10), (-10, 60),
          [(v, str(v).replace("-", "−")) for v in (-10, -5, 0, 5, 10)],
          [(v, str(v).replace("-", "−")) for v in (-10, 0, 10, 20, 30, 40, 50, 60)],
          "position z (mm)", "velocity (m/s)")
line(f"M410 {ax.y(0):.1f}H660", INK, 0.6)
for v0 in (10, 20, 30, 34, 36, 50):
    color, dash = (RED, "") if v0 < 35 else (BLUE, "7 4")
    p = path(v0)
    keep = [0]
    for i in range(1, len(p)):  # drop points closer than 3 pixels
        q = p[keep[-1]]
        if np.hypot((p[i, 0] - q[0]) * 12500, (p[i, 1] - q[1]) * 3.2) > 3:
            keep.append(i)
    p = p[keep]
    ax.curve(p[:, 0] * 1e3, p[:, 1], color, dash, 1.7)
OUT.append(f'<circle cx="{ax.x(0):.1f}" cy="{ax.y(0):.1f}" r="4" fill="{INK}"/>')
line("M418 18h24", RED, 1.7)
text(447, 22, "captured", color=RED)
line("M528 18h24", BLUE, 1.7, "7 4")
text(557, 22, "too fast", color=BLUE)
save(680, 306)
