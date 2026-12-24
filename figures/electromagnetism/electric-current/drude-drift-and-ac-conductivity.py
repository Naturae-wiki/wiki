"""Drude model: approach to the drift velocity, and conductivity against frequency.

Left: velocity along the force in units of the drift velocity qE tau / m. The thin saw-tooth is one
simulated electron, with its random thermal part left out: it accelerates uniformly and restarts
from zero at random collisions (probability dt / tau in dt). The dots are the average of 4000 such
electrons, the thick line is the solution 1 - exp(-t / tau) of the equation for the mean momentum.
Right: real and imaginary parts of sigma(omega) / sigma_0 = 1 / (1 - i omega tau).
Used by content/electromagnetism/electric-current/drude-model.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electric-current/drude-drift-and-ac-conductivity.py
"""
import random
from math import exp, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 325
Y0, Y1 = 265, 35
XL, XR = 50, 330            # left plot, times from 0 to 8 tau, velocities from 0 to 4
XA, XB = 430, 680           # right plot, omega tau from 0.01 to 100
T_MAX, V_MAX, N = 8.0, 4.0, 4000


def collisions(rng):
    """Times of the collisions of one electron up to T_MAX, in units of tau."""
    t, times = rng.expovariate(1), []
    while t < T_MAX:
        times.append(t)
        t += rng.expovariate(1)
    return times


def velocity(times, t):
    """Velocity at time t: the time elapsed since the last collision, in units of the drift."""
    return t - max([0.0] + [s for s in times if s <= t])


def px(t):
    return XL + t / T_MAX * (XR - XL)


def py(v):
    return Y0 - v / V_MAX * (Y0 - Y1)


def lx(w):
    return XA + (log10(w) + 2) / 4 * (XB - XA)


def ly(s):
    return Y0 - s / 1.1 * (Y0 - Y1)


def poly(pts, extra):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {extra}/>'


rng = random.Random(3)
electrons = [collisions(rng) for _ in range(N)]
samples = [0.5 * i for i in range(1, 17)]
means = [sum(velocity(c, t) for c in electrons) / N for t in samples]
one = next(c for c in electrons if 7 <= len(c) <= 9 and 2 < max(
    b - a for a, b in zip([0.0] + c, c + [T_MAX])) < 2.8)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{XL} {Y1}V{Y0}H{XR}M{XA} {Y1}V{Y0}H{XB}'
       + "".join(f"M{px(t):.1f} {Y0}v5" for t in range(0, 9, 2))
       + "".join(f"M{XL} {py(v):.1f}h-5" for v in range(5))
       + "".join(f"M{lx(10.0 ** d):.1f} {Y0}v5" for d in range(-2, 3))
       + "".join(f"M{XA} {ly(s):.1f}h-5" for s in (0, 0.5, 1)) + '"/>']
saw, last = [(px(0), py(0))], 0.0
for t in one:
    saw += [(px(t), py(t - last)), (px(t), py(0))]
    last = t
saw.append((px(T_MAX), py(T_MAX - last)))
out.append(poly(saw, 'stroke-width="1.3"'))
out.append(poly([(px(t / 10), py(1 - exp(-t / 10))) for t in range(0, 81, 2)],
                f'stroke="{RED}" stroke-width="2.8"'))
ws = [10 ** (-2 + i / 15) for i in range(61)]
sig = [1 / (1 - 1j * w) for w in ws]
out.append(poly([(lx(w), ly(s.real)) for w, s in zip(ws, sig)], f'stroke="{BLUE}" stroke-width="2.5"'))
out.append(poly([(lx(w), ly(s.imag)) for w, s in zip(ws, sig)],
                f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 4"'))
out.append("</g>")
for t, v in zip(samples, means):
    out.append(f'<circle cx="{px(t):.1f}" cy="{py(v):.1f}" r="3.5" fill="#fff" stroke="{INK}" '
               'stroke-width="1.5"/>')

out.append('<g text-anchor="middle">')
for t in range(0, 9, 2):
    out.append(f'<text x="{px(t):.1f}" y="{Y0 + 19}">{t}</text>')
for d, s in zip(range(-2, 3), ("0.01", "0.1", "1", "10", "100")):
    out.append(f'<text x="{lx(10.0 ** d):.1f}" y="{Y0 + 19}">{s}</text>')
out.append(f'<text x="{(XL + XR) / 2}" y="{Y0 + 42}">time / τ</text>')
out.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 42}">ωτ</text>')
mid = (Y0 + Y1) / 2
out.append(f'<text transform="translate(16 {mid}) rotate(-90)">velocity / drift velocity</text>')
out.append(f'<text transform="translate(384 {mid}) rotate(-90)">conductivity / σ₀</text>')
out.append('</g><g text-anchor="end">')
for v in range(5):
    out.append(f'<text x="{XL - 9}" y="{py(v) + 4.5:.1f}">{v}</text>')
for s in ("0", "0.5", "1"):
    out.append(f'<text x="{XA - 9}" y="{ly(float(s)) + 4.5:.1f}">{s}</text>')
out.append("</g>")
for i, s in enumerate(("one electron", "mean of 4000 electrons", "1 − exp(−t/τ)")):
    y = Y1 + 4 + 20 * i
    x = XL + 90
    if i == 1:
        out.append(f'<circle cx="{x + 13}" cy="{y}" r="3.5" fill="#fff" stroke="{INK}" '
                   'stroke-width="1.5"/>')
    else:
        style = f'stroke="{RED}" stroke-width="2.8"' if i else f'stroke="{INK}" stroke-width="1.3"'
        out.append(f'<path d="M{x} {y}h26" {style}/>')
    out.append(f'<text x="{x + 34}" y="{y + 4.5}">{s}</text>')
out.append(f'<text x="{lx(0.013):.1f}" y="{ly(0.91):.1f}" fill="{BLUE}">real part</text>')
out.append(f'<text x="{lx(1.9):.1f}" y="{ly(0.53):.1f}" fill="{RED}">imaginary part</text>')
out.append("</svg>")

if __name__ == "__main__":
    print("collisions of the electron shown:", len(one), " late mean:", round(sum(means[8:]) / 8, 3))
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
