"""What turbulence models keep of a flow, and a mean profile obtained from a mixing length.

Left: an artificial velocity signal made of waves with amplitudes following the five-thirds
spectrum and random phases; the same signal with the fast waves removed (as in large-eddy
simulation), and its mean (as in Reynolds averaging). Right: velocity across a channel divided by
its average: laminar parabola, and turbulent profile at u* h / nu = 1000 from the mixing length
0.41 y, shortened near the wall by the van Driest factor 1 - exp(-u* y / 26 nu).
Used by content/fluid-dynamics/instabilities-and-turbulence/turbulence-modeling.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
import random
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
YB, YT = 262, 78


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, w=2.2, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: signal, filtered signal and mean ---
random.seed(11)
WAVES = [(n, n ** (-5 / 6), random.uniform(0, 2 * pi)) for n in range(1, 61)]  # amplitude^2 ~ n^(-5/3)


def signal(t, n_max):
    return sum(a * cos(2 * pi * n * t + f) for n, a, f in WAVES if n <= n_max)


ts = [i / 360 for i in range(361)]
full = [signal(t, 60) for t in ts]
scale = (YB - YT) / 2 / max(map(abs, full))


def sx(t):
    return 30 + 280 * t


def sy(v):
    return (YB + YT) / 2 - v * scale * .95


out.append(text(170, 20, "Velocity at one point"))
out.append(f'<path d="M30 {YT - 8}V{YB}H310" stroke="{INK}"/>')
out.append(poly([(sx(t), sy(v)) for t, v in zip(ts, full)], BLUE, 1))
out.append(poly([(sx(t), sy(signal(t, 6))) for t in ts[::4]], RED, 3))
out.append(poly([(30, sy(0)), (310, sy(0))], INK, 2, "8 4"))
for x, s, col, w, d in ((34, "DNS: all", BLUE, 1.2, ""), (122, "LES: slow", RED, 3, ""), (218, "RANS: mean", INK, 2, ' stroke-dasharray="8 4"')):
    out.append(f'<path d="M{x} 44h18" stroke="{col}" stroke-width="{w}"{d}/>' + text(x + 22, 49, s, col, "start"))
out.append(text(170, YB + 20, "time"))

# --- Right: channel profiles ---
RT = 1000.0


def slope(y):
    """dV/dy in wall units from (1 - y/RT) = V' + (l V')^2."""
    length = .41 * y * (1 - exp(-y / 26))
    s = 1 - y / RT
    return 2 * s / (1 + sqrt(1 + 4 * length * length * s))


ys, v = [0.0], [0.0]
while ys[-1] < RT:
    step = min(.05 + ys[-1] * .01, RT - ys[-1])
    v.append(v[-1] + step * slope(ys[-1] + step / 2))
    ys.append(ys[-1] + step)
mean = sum((v[i] + v[i + 1]) / 2 * (ys[i + 1] - ys[i]) for i in range(len(ys) - 1)) / RT


def cx(u):
    return 385 + u / 1.6 * 240


def cy(y):
    return YB - y * (YB - YT)       # y from 0 (lower wall) to 1 (upper wall)


out.append(text(505, 20, "Mean flow between two walls"))
for y in (0, 1):
    out.append(f'<path d="M385 {cy(y):.0f}H625" stroke="{INK}" stroke-width="3"/>')
out.append(f'<path d="M385 {YT}V{YB}" stroke="{INK}"/>')
half = [(u / mean, y / RT / 2) for u, y in list(zip(v, ys))[::9] + [(v[-1], RT)]]
turb = half + [(u, 1 - y) for u, y in reversed(half)]
out.append(poly([(cx(6 * y * (1 - y)), cy(y)) for y in (i / 30 for i in range(31))], GREEN, 2.4, "7 4"))
out.append(poly([(cx(u), cy(y)) for u, y in turb], RED, 2.8))
for u in (0, .5, 1, 1.5):
    out.append(f'<path d="M{cx(u):.1f} {YB}v6" stroke="{INK}"/>' + text(cx(u), YB + 20, f"{u:g}"))
out.append(text(505, YB + 42, "velocity / average velocity"))
out.append(f'<path d="M400 44h24" stroke="{RED}" stroke-width="2.8"/>' + text(429, 49, "turbulent", RED, "start"))
out.append(f'<path d="M515 44h24" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="7 4"/>' + text(544, 49, "laminar", GREEN, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("mean speed in wall units", round(mean, 2))
