"""Active and passive Brownian motion of a sphere of radius 1 micrometre in water at 298 K, in two
dimensions. The active sphere also swims at 10 micrometres per second along an axis that turns by
rotational diffusion.

Left: simulated paths over 40 s, one passive and one active, on the same scale.
Right: mean squared displacement; curves: exact formulas, symbols: average over 2000 simulated
particles; dotted: limits v^2 t^2 and 4 D_eff t of the active sphere.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/active-matter.md.

Writes a small hand-built SVG next to this script (a few seconds, fixed seed).
Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/active-particle-motion.py
"""
from math import log10, pi
from pathlib import Path

import numpy as np
from scipy.constants import k as KB

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
A, ETA, T, V = 1e-6, 0.89e-3, 298.0, 10.0              # SI, except V in micrometres per second
D = KB * T / (6 * pi * ETA * A) * 1e12                 # micrometres^2 per second
DR = KB * T / (8 * pi * ETA * A ** 3)                  # 1/s
TAU = 1 / DR
DEFF = D + V ** 2 * TAU / 2
print(f"D={D:.4f} um2/s  D_r={DR:.4f} /s  tau={TAU:.3f} s  v tau={V * TAU:.1f} um  D_eff={DEFF:.1f} "
      f"ratio={DEFF / D:.0f}  drag power={6 * pi * ETA * A * (V * 1e-6) ** 2:.3e} W "
      f"= {6 * pi * ETA * A * (V * 1e-6) ** 2 / KB / T:.0f} kT/s")


def msd(t, v):
    return 4 * D * t + 2 * v ** 2 * TAU ** 2 * (t / TAU - 1 + np.exp(-t / TAU))


rng = np.random.default_rng(21)
DT, STEPS, COUNT = 0.01, 10_000, 2000
theta = rng.uniform(0, 2 * pi, COUNT)
passive, active = np.zeros((2, COUNT)), np.zeros((2, COUNT))
marks_at = np.unique(np.geomspace(1, STEPS, 13).astype(int))
sampled, path_p, path_a = [], [(0, 0)], [(0, 0)]
for n in range(1, STEPS + 1):
    kick = rng.standard_normal((2, COUNT)) * (2 * D * DT) ** 0.5
    active += V * DT * np.array([np.cos(theta), np.sin(theta)]) + kick
    passive += kick
    theta += rng.standard_normal(COUNT) * (2 * DR * DT) ** 0.5
    if n in marks_at:
        sampled.append((n * DT, (passive ** 2).sum(0).mean(), (active ** 2).sum(0).mean()))
    if n % 20 == 0 and n <= 4000:
        path_p.append(tuple(passive[:, 3]))
        path_a.append(tuple(active[:, 3]))
for t, p, a in sampled:
    print(f"t={t:7.2f} passive {p:9.3f} ({msd(t, 0):9.3f}) active {a:10.3f} ({msd(t, V):10.3f})")

W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def line(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
               + f'" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


# --- Left: paths, centred in a box of 240 x 200 pixels ---
pa, pp = np.array(path_a), np.array(path_p)
low, high = pa.min(0), pa.max(0)
scale = min(240 / (high[0] - low[0]), 200 / (high[1] - low[1]))
ax, ay = 20 - low[0] * scale + (240 - (high[0] - low[0]) * scale) / 2, 40 + high[1] * scale
line([(ax + x * scale, ay - y * scale) for x, y in pa], RED, width=1.3)
out.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="#fff" stroke="{RED}" stroke-width="2"/>')
text(20, 16, "active, 40 s (circle: start)", RED)
line([(236 + x * scale, 286 - y * scale) for x, y in pp], BLUE, width=1.3)
text(20, 290, "passive, 40 s, same scale", BLUE)
bar = 50 * scale
out.append(f'<path d="M20 262h{bar:.1f}M20 258v8M{20 + bar:.1f} 258v8" stroke="{INK}" fill="none"/>')
text(28 + bar, 266, "50 μm")

# --- Right: mean squared displacement ---
XL, XR, YB, YT = 350, 645, 262, 20
fx = lambda t: XL + (log10(t) + 2) / 4 * (XR - XL)
fy = lambda s: YB - (log10(s) + 2.2) / 7.4 * (YB - YT)
out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" fill="none" stroke="{INK}"/>')
sup = str.maketrans("-012345", "⁻⁰¹²³⁴⁵")
for e in range(-2, 3):
    out.append(f'<path d="M{fx(10.0 ** e):.1f} {YB}v4" stroke="{INK}"/>')
    text(fx(10.0 ** e), YB + 18, "10" + str(e).translate(sup), anchor="middle")
for e in range(-2, 6):
    out.append(f'<path d="M{XL} {fy(10.0 ** e):.1f}h-4" stroke="{INK}"/>')
    text(XL - 7, fy(10.0 ** e) + 4, "10" + str(e).translate(sup), anchor="end")
text((XL + XR) / 2, YB + 38, "time (s)", anchor="middle")
out.append(f'<text transform="translate({XL - 44} {(YB + YT) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">mean squared displacement (μm²)</text>')
line([(fx(t), fy(V * V * t * t)) for t in (0.03, 16)], INK, "2 4", 1.3)
line([(fx(t), fy(4 * DEFF * t)) for t in (1.2, 100)], INK, "2 4", 1.3)
ts = np.geomspace(0.01, 100, 50)
line([(fx(t), fy(msd(t, V))) for t in ts], RED)
line([(fx(t), fy(msd(t, 0))) for t in ts], BLUE, "7 4")
for t, p, a in sampled:
    out.append(f'<rect x="{fx(t) - 3.5:.1f}" y="{fy(a) - 3.5:.1f}" width="7" height="7" fill="{RED}"/>')
    out.append(f'<circle cx="{fx(t):.1f}" cy="{fy(p):.1f}" r="3.5" fill="#fff" stroke="{BLUE}" '
               f'stroke-width="1.5"/>')
out.append(f'<path d="M{fx(TAU):.1f} {fy(msd(TAU, V)) + 8:.1f}V{YB}" stroke="{INK}" '
           f'stroke-dasharray="1 4"/>')
text(fx(TAU) + 5, YB - 8, "t = τ")
text(fx(0.9), fy(9), "active", RED)
text(fx(12), fy(2.2), "passive", BLUE)
text(fx(0.26), fy(3e3), '4D<tspan font-size="9" dy="3">eff</tspan><tspan dy="-3"> t</tspan>')
text(fx(0.11), fy(4), "v²t²", anchor="end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
