"""Metropolis sampling of a particle in a double well, U(x) = (x^2 - 1)^2 at kT = 0.25.

Left: the first 4000 steps of two chains started at x = -1, one with a tiny step
(uniform proposals of half-width 0.05) and one with a well-tuned step (half-width 1.0).
Right: a histogram of 200 000 steps of the tuned chain against the exact
Boltzmann density exp(-U/kT)/Z. Units are reduced: x in units of the well position,
energies in units of the barrier height. The random seed is fixed, so the SVG is reproducible.
Used by content/computational-physics/computational-methods/metropolis-algorithm.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/computational-physics/computational-methods/metropolis-double-well.py
"""
import math
import random
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
KT = 0.25
N_TRACE, N_HIST = 4000, 200000
W, H = 760, 330


def U(x):
    return (x * x - 1) ** 2


def chain(delta, n, seed=1):
    rng = random.Random(seed)
    x, out = -1.0, []
    for _ in range(n):
        y = x + rng.uniform(-delta, delta)
        if rng.random() < math.exp(-(U(y) - U(x)) / KT):
            x = y
        out.append(x)
    return out


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']

# Left panel: traces.
L0, L1, T0, T1 = 70, 400, 40, 270
X_LO, X_HI = -2.0, 2.0
ly = lambda x: T1 - (T1 - T0) * (x - X_LO) / (X_HI - X_LO)
lx = lambda i: L0 + (L1 - L0) * i / N_TRACE
parts += [seg(L0, T1, L1, T1), seg(L0, T1, L0, T0)]
for v in (-2, -1, 0, 1, 2):
    parts += [seg(L0 - 4, ly(v), L0, ly(v)), text(L0 - 8, ly(v) + 4, f"{v:g}", INK, 11, "end")]
for i in (0, 1000, 2000, 3000, 4000):
    parts += [seg(lx(i), T1, lx(i), T1 + 4), text(lx(i), T1 + 17, str(i), INK, 11)]
parts += [text((L0 + L1) / 2, T1 + 36, "step", INK, 12),
          text(L0 - 38, (T0 + T1) / 2, "position x", INK, 12, "middle",
               f' transform="rotate(-90 {L0 - 38} {(T0 + T1) / 2})"')]
for delta, colour, dash, width in ((1.0, RED, "", 0.8), (0.05, BLUE, "5 2", 1.6)):
    xs = chain(delta, N_TRACE)
    pts = " ".join(f"{lx(i):.0f},{ly(x):.0f}" for i, x in enumerate(xs) if i % 10 == 0)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    parts.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>')
parts += [seg(L0 + 10, T0 - 16, L0 + 34, T0 - 16, RED, 1.6),
          text(L0 + 40, T0 - 12, "step 1.0: 33% accepted, hops between wells", RED, 11, "start"),
          seg(L0 + 10, T0 - 2, L0 + 34, T0 - 2, BLUE, 1.6, "5 2"),
          text(L0 + 40, T0 + 2, "step 0.05: 95% accepted, stuck in one well", BLUE, 11, "start")]

# Right panel: histogram vs exact density.
R0, R1 = 480, 730
B_LO, B_HI, NB = -2.0, 2.0, 40
P_MAX = 1.25
rx = lambda x: R0 + (R1 - R0) * (x - B_LO) / (B_HI - B_LO)
ry = lambda p: T1 - (T1 - T0) * p / P_MAX
parts += [seg(R0, T1, R1, T1), seg(R0, T1, R0, T0)]
for v in (-2, -1, 0, 1, 2):
    parts += [seg(rx(v), T1, rx(v), T1 + 4), text(rx(v), T1 + 17, f"{v:g}", INK, 11)]
for p in (0, 0.5, 1.0):
    parts += [seg(R0 - 4, ry(p), R0, ry(p)), text(R0 - 8, ry(p) + 4, f"{p:g}", INK, 11, "end")]
parts += [text((R0 + R1) / 2, T1 + 36, "position x", INK, 12),
          text(R0 - 34, (T0 + T1) / 2, "probability density", INK, 12, "middle",
               f' transform="rotate(-90 {R0 - 34} {(T0 + T1) / 2})"')]
xs = chain(1.0, N_HIST)
width = (B_HI - B_LO) / NB
counts = [0] * NB
for x in xs:
    k = int((x - B_LO) / width)
    if 0 <= k < NB:
        counts[k] += 1
for k, c in enumerate(counts):
    p = c / (N_HIST * width)
    x0 = B_LO + k * width
    parts.append(f'<rect x="{rx(x0):.1f}" y="{ry(p):.1f}" width="{rx(x0 + width) - rx(x0):.1f}" '
                 f'height="{T1 - ry(p):.1f}" fill="{OCHRE}" fill-opacity="0.35" stroke="{OCHRE}" stroke-width="0.6"/>')
grid = [B_LO + i * 0.01 for i in range(401)]
Z = sum(math.exp(-U(x) / KT) for x in grid) * 0.01
pts = " ".join(f"{rx(x):.0f},{ry(math.exp(-U(x) / KT) / Z):.0f}" for x in grid[::4])
parts.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
parts += [f'<rect x="{R0 + 70}" y="{T0 - 22}" width="14" height="10" fill="{OCHRE}" fill-opacity="0.35" stroke="{OCHRE}"/>',
          text(R0 + 90, T0 - 12, "chain, 200 000 steps", INK, 11, "start"),
          seg(R0 + 70, T0 + 0, R0 + 84, T0 + 0, INK, 1.8),
          text(R0 + 90, T0 + 4, "exact exp(−U/kT)/Z", INK, 11, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
