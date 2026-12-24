"""Kramers-Kronig relations for the driven damped oscillator.

chi(omega) = 1 / (omega0^2 - omega^2 - i gamma omega), with omega0 = 10 per second and
gamma = 2 per second, in s^2 (response per unit force per unit mass, e^{-i omega t} convention).
Curves: real part chi' (solid) and imaginary part chi'' (dashed). Markers: chi' rebuilt from
chi'' alone with the folded relation chi'(w) = (2/pi) P int_0^inf w' chi''(w') / (w'^2 - w^2) dw',
evaluated numerically (scipy quad with a Cauchy weight for the principal value).
Used by content/analysis/complex-analysis/kramers-kronig-relations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/kramers-kronig-oscillator.py
"""
from math import pi
from pathlib import Path

from scipy.integrate import quad

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W0, G = 10.0, 2.0          # natural frequency and damping rate, in 1/s
W_MAX = 20.0               # frequency range of the plot, 0 .. W_MAX (1/s)
Y_MIN, Y_MAX = -0.03, 0.055  # range of chi in s^2


def chi(w):
    return 1 / (W0 ** 2 - w ** 2 - 1j * G * w)


def kk_real(w):
    """chi'(w) from chi'' alone, folded Kramers-Kronig relation (principal value)."""
    cut = 10 * W0 + w
    near = quad(lambda x: x * chi(x).imag / (x + w), 0, cut, weight="cauchy", wvar=w, limit=400)[0]
    far = quad(lambda x: x * chi(x).imag / (x * x - w * w), cut, float("inf"), limit=400)[0]
    return 2 / pi * (near + far)


PX0, PX1, PY0, PY1 = 70, 500, 270, 30     # plot box in pixels (left, right, bottom, top)


def X(w):
    return round(PX0 + w / W_MAX * (PX1 - PX0))


def Y(c):
    return round(PY0 - (c - Y_MIN) / (Y_MAX - Y_MIN) * (PY0 - PY1))


def polyline(f, color, dash):
    pts = " ".join(f"{X(w)},{Y(f(w))}" for w in [i * W_MAX / 200 for i in range(201)])
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" width="640" height="320" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# axes, zero line, ticks
out.append(f'<path d="M{PX0} {PY1}V{PY0}H{PX1}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{PX0} {Y(0)}H{PX1}" fill="none" stroke="{INK}" stroke-dasharray="2 3"/>')
for w in range(0, 21, 5):
    out.append(f'<path d="M{X(w)} {PY0}v5" stroke="{INK}"/>')
    out.append(f'<text x="{X(w)}" y="{PY0 + 20}" text-anchor="middle">{w}</text>')
for c in (-0.02, 0.0, 0.02, 0.04):
    out.append(f'<path d="M{PX0} {Y(c)}h-5" stroke="{INK}"/>')
    out.append(f'<text x="{PX0 - 8}" y="{Y(c) + 4}" text-anchor="end">{c:.2f}</text>')
out.append(f'<text x="{(PX0 + PX1) // 2}" y="{PY0 + 42}" text-anchor="middle">ω (1/s)</text>')
out.append(f'<text x="{PX0 - 8}" y="{PY1 - 12}" text-anchor="middle">χ (s²)</text>')
# resonance marker
out.append(f'<path d="M{X(W0)} {PY1}V{PY0}" stroke="{OCHRE}" stroke-dasharray="4 4"/>')
out.append(f'<text x="{X(W0) + 6}" y="{PY1 + 10}" fill="{OCHRE}">ω₀</text>')
# curves
out.append(polyline(lambda w: chi(w).real, BLUE, ""))
out.append(polyline(lambda w: chi(w).imag, RED, "8 5"))
# Kramers-Kronig reconstruction of chi' from chi''
worst = 0.0
for w in [0.5 + i for i in range(20)]:
    k = kk_real(w)
    worst = max(worst, abs(k - chi(w).real))
    out.append(f'<circle cx="{X(w)}" cy="{Y(k)}" r="4.5" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
# legend
lx, ly = 520, 60
out.append(f'<path d="M{lx} {ly}h30" stroke="{BLUE}" stroke-width="2.5"/>')
out.append(f'<text x="{lx + 36}" y="{ly + 4}">χ′</text>')
out.append(f'<path d="M{lx} {ly + 26}h30" stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 5"/>')
out.append(f'<text x="{lx + 36}" y="{ly + 30}">χ″</text>')
out.append(f'<circle cx="{lx + 15}" cy="{ly + 52}" r="4.5" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="{lx + 36}" y="{ly + 56}">χ′ from χ″</text>')
out.append(f'<text x="{lx}" y="{ly + 74}">by Kramers-</text>')
out.append(f'<text x="{lx}" y="{ly + 90}">Kronig</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"largest difference between chi' and its reconstruction: {worst:.2e} s^2")
