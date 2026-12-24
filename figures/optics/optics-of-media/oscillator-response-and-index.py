"""Lorentz oscillator: phase of the induced dipole, and index of a material with two resonances.

Top: driving field and induced dipole moment against time below, at and above resonance, each drawn to
its own height. Bottom: real index n and extinction index kappa of a model material resembling fused
silica, with one resonance in the infrared (ions) and one in the ultraviolet (electrons). The strengths
are close to those of silica; the damping rates are illustrative.
Used by content/optics/optics-of-media/lorentz-oscillator-model.md.
"""
from math import atan2, cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


W, H = 660, 490
C = 2.998e8

# --- Top: steady-state dipole p = Re[E0 e^(-i w t) / (w0^2 - w^2 - i G w)] with w0 = 1, G = 0.15 ---
G = 0.15
for k, (w, name) in enumerate(((0.4, "below resonance"), (1.0, "at resonance"), (2.2, "above resonance"))):
    x0, y0, L = 16 + 218 * k, 82, 192
    r = 1 / (1 - w * w - 1j * G * w)
    r /= abs(r)
    ph = [4 * pi * i / 60 for i in range(61)]
    line([(x0, y0), (x0 + L, y0)], w=0.8)
    line([(x0 + L * i / 60, y0 - 40 * cos(a)) for i, a in enumerate(ph)], BLUE, 1.6)
    line([(x0 + L * i / 60, y0 - 28 * (r.real * cos(a) + r.imag * sin(a))) for i, a in enumerate(ph)], RED, 2, "7 4")
    text(x0 + L / 2, 20, name)
    lag = atan2(r.imag, r.real) * 180 / pi
    text(x0 + L / 2, 146, f"lag {lag:.0f}°")
line([(150, 170), (184, 170)], BLUE, 1.6)
text(190, 174.5, "electric field", "start", BLUE)
line([(350, 170), (384, 170)], RED, 2, "7 4")
text(390, 174.5, "induced dipole", "start", RED)

# --- Bottom: (B, resonance wavelength in m, damping / resonance frequency) ---
RES = [(0.90, 9.9e-6, 0.10), (1.10, 93e-9, 0.25)]
OM = [(b, 2 * pi * C / lam, g) for b, lam, g in RES]


def index(w):
    eps = 1 + sum(b * w0 * w0 / (w0 * w0 - w * w - 1j * g * w0 * w) for b, w0, g in OM)
    return sqrt((abs(eps) + eps.real) / 2), sqrt((abs(eps) - eps.real) / 2)


X = lambda lg: 48 + (lg - 13) * 118
Y = lambda v: 436 - 76 * v
va, vb = (X(log10(2 * pi * C / lam)) for lam in (700e-9, 400e-9))
out.append(f'<rect x="{va:.1f}" y="212" width="{vb - va:.1f}" height="224" fill="{OCHRE}" fill-opacity=".3"/>')
text((va + vb) / 2, 206, "visible")
line([(X(13), 210), (X(13), Y(0)), (X(18), Y(0))])
line([(X(13), Y(1)), (X(18), Y(1))], INK, 0.8, "2 3")
for lg in range(13, 19):
    line([(X(lg), Y(0)), (X(lg), Y(0) + 4)])
    text(X(lg), Y(0) + 19, f'10<tspan font-size="10" dy="-5">{lg}</tspan>', "start" if lg < 18 else "middle", extra=' dx="-9"')
for v in (0, 1, 2):
    line([(X(13) - 4, Y(v)), (X(13), Y(v))])
    text(X(13) - 8, Y(v) + 4.5, str(v), "end")
pts = [(13 + 5 * i / 260, *index(10 ** (13 + 5 * i / 260))) for i in range(261)]
line([(X(l), Y(n)) for l, n, _ in pts], BLUE, 2)
line([(X(l), Y(k)) for l, _, k in pts], RED, 2, "7 4")
text(X(14.85), 268, "refractive index", "middle", BLUE)
text(X(14.85), 284, "n", "middle", BLUE, ' font-style="italic"')
text(X(14.45), 405, "extinction index κ", "start", RED)
text(X(13.95), 232, "ions", "middle")
text(X(16.33), 232, "electrons", "middle")
text(X(17.35), Y(1) - 10, "n slightly below 1")
text(X(15.5), 482, "angular frequency, rad/s")
save(W, H)
