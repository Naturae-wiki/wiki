"""Field-cooled and zero-field-cooled response of a three-dimensional Ising spin glass.

Heat-bath Monte Carlo of the Edwards-Anderson model with independent Gaussian couplings of
mean 0 and standard deviation J on a cubic lattice with periodic boundaries, in a field h = 0.1 J. Vertical axis: magnetization per spin over
h, in units of 1/J. FC: cooled from high temperature in the field. ZFC: cooled without field to
the lowest temperature, then the field is switched on and the sample is heated. Dashed: Curie law
J/(k T) of independent spins. Dotted: T_c = 0.951 J/k, a literature value (arXiv:cond-mat/0602212).
Used by content/statistical-mechanics/disordered-and-complex-systems/spin-glasses.md.

Writes a small hand-built SVG next to this script (under a minute, fixed seed).
Run: python figures/statistical-mechanics/disordered-and-complex-systems/spin-glass-field-cooling.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
L, SAMPLES, FIELD, SWEEPS, TC = 16, 12, 0.1, 160, 0.951
TEMPS = np.arange(0.2, 2.61, 0.2)
rng = np.random.default_rng(5)
shape = (SAMPLES, L, L, L)
bonds = [rng.standard_normal(shape, np.float32) for _ in range(3)]
grid = np.indices((L, L, L)).sum(0) % 2 == 0


def half_sweep(s, t, h, mask):
    """Heat-bath update of one sublattice: the spin is up with probability 1/(1+exp(-2 f/t))."""
    f = np.full(shape, h, np.float32)
    for ax in range(3):
        f += bonds[ax] * np.roll(s, -1, ax + 1) + np.roll(bonds[ax] * s, 1, ax + 1)
    up = 1 / (1 + np.exp(np.clip(-2 * f / t, -60, 60)))
    new = np.where(rng.random(shape, np.float32) < up, 1, -1)
    return np.where(mask, new, s).astype(np.float32)


def run(s, temps, h):
    """Magnetization at each temperature in turn, averaged over the second half of the sweeps."""
    mags = []
    for t in temps:
        m = 0.0
        for k in range(SWEEPS):
            s = half_sweep(s, t, h, grid)
            s = half_sweep(s, t, h, ~grid)
            if k >= SWEEPS // 2:
                m += s.mean()
        mags.append(m / (SWEEPS - SWEEPS // 2))
    return s, np.array(mags)


start = rng.choice(np.array([-1, 1], np.float32), shape)
_, fc = run(start, TEMPS[::-1], FIELD)
fc = fc[::-1] / FIELD
cold, _ = run(start, TEMPS[::-1], 0.0)
offset = cold.mean()
_, zfc = run(cold, TEMPS, FIELD)
zfc = zfc / FIELD
print("residual magnetization after cooling without field:", offset)
for row in zip(TEMPS, fc, zfc, 1 / TEMPS):
    print("T=%.1f FC %.3f ZFC %.3f Curie %.3f" % row)

W, H, XL, XR, YB, YT = 660, 320, 62, 640, 268, 20
YM = 1.1
px = lambda t: XL + t / 2.7 * (XR - XL)
py = lambda c: YB - c / YM * (YB - YT)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M{XL} {YT}V{YB}H{XR}" fill="none" stroke="{INK}"/>']


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


for t in np.arange(0, 2.6, 0.5):
    out.append(f'<path d="M{px(t):.1f} {YB}v4" stroke="{INK}"/>')
    text(px(t), YB + 17, f"{t:.1f}", anchor="middle")
for c in np.arange(0, 1.01, 0.2):
    out.append(f'<path d="M{XL} {py(c):.1f}h-4" stroke="{INK}"/>')
    text(XL - 7, py(c) + 4, f"{c:.1f}", anchor="end")
text((XL + XR) / 2, YB + 40, "temperature, in units of J/k", anchor="middle")
out.append(f'<text transform="translate(18 {(YB + YT) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">magnetization / field, in units of 1/J</text>')
curie = " ".join(f"{px(t):.1f},{py(1 / t):.1f}" for t in np.arange(0.92, 2.65, 0.06))
out.append(f'<polyline points="{curie}" fill="none" stroke="{INK}" stroke-width="1.5" '
           f'stroke-dasharray="6 4"/>')
out.append(f'<path d="M{px(TC):.1f} {YT}V{YB}" stroke="{INK}" stroke-dasharray="1 4"/>')
for y, color, kind in ((fc, RED, "square"), (zfc, BLUE, "circle")):
    pts = " ".join(f"{px(t):.1f},{py(v):.1f}" for t, v in zip(TEMPS, y))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    for t, v in zip(TEMPS, y):
        x, q = px(t), py(v)
        out.append(f'<rect x="{x - 4:.1f}" y="{q - 4:.1f}" width="8" height="8" fill="{color}"/>'
                   if kind == "square" else f'<circle cx="{x:.1f}" cy="{q:.1f}" r="3.5" '
                   f'fill="#fff" stroke="{color}" stroke-width="1.5"/>')
text(px(0.2), py(fc[0]) - 14, "field-cooled (FC)", RED)
text(px(1.12), py(0.3), "zero-field-cooled (ZFC)", BLUE)
text(px(1.55), py(0.72), "Curie law, independent spins")
text(px(TC) + 7, YB - 10, "critical temperature")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
