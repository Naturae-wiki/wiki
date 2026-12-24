"""Temporal coherence: a wave with random phase jumps, three spectra and their fringe visibility.

Top: a wave whose phase jumps at random moments, and a copy delayed by tau; the shaded intervals are
those in which the two keep the regular phase relation set by the delay alone. Bottom left: rectangular,
Gaussian and Lorentzian spectra with the same full width at half maximum. Bottom right: the modulus of
their normalised Fourier transforms, which is the visibility of the fringes.
Used by content/optics/coherence/temporal-coherence.md.
"""
from math import atan2, cos, exp, log, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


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


W, H = 660, 470
JUMPS = [0, 5.3, 12.1, 16.4, 23.5, 30.2, 36]          # moments of the phase jumps, in periods
PHASE = [0.0, 2.4, 5.1, 1.3, 3.9, 0.7]                # phase after each jump, in radians
TAU = 2.0                                             # delay, in periods


def field(t):
    k = max(i for i in range(len(PHASE)) if t >= JUMPS[i])
    return cos(2 * pi * t + PHASE[k])


# --- Top: the wave and its delayed copy ---
T0, T1 = 2.0, 34.0
X = lambda t: 84 + (t - T0) * 17.7
for a, b in zip(JUMPS, JUMPS[1:]):
    lo, hi = max(a + TAU, T0), min(b, T1)
    if hi > lo:
        out.append(f'<rect x="{X(lo):.1f}" y="30" width="{X(hi) - X(lo):.1f}" height="122" fill="{OCHRE}" fill-opacity=".22"/>')
for y0, delay, c, name in ((62, 0.0, BLUE, "wave"),
                           (120, TAU, RED, "copy")):
    n = 288
    line([(X(t), y0 - 20 * field(t - delay)) for t in (T0 + (T1 - T0) * i / n for i in range(n + 1))], c, 1.3)
    text(76, y0 + 4, name, "end", c)
    for j in JUMPS[1:-1]:
        if T0 < j + delay < T1:
            line([(X(j + delay), y0 - 26), (X(j + delay), y0 + 26)], INK, 1.2, "3 3")
text(X((T0 + T1) / 2), 20, "shaded: both waves belong to the same uninterrupted train")
line([(560, 170), (650, 170)])
head((560, 170), (650, 170))
text(552, 174, "time", "end")

# --- Bottom: spectra and visibilities, all of full width 1 at half maximum ---
B, TOP = 415, 215
STYLE = [("rectangular", INK, "2 3"), ("Gaussian", BLUE, ""), ("Lorentzian", RED, "8 4")]
SPEC = [lambda v: 1.0 if abs(v) <= 0.5 else 0.0, lambda v: exp(-4 * log(2) * v * v), lambda v: 1 / (1 + 4 * v * v)]
VIS = [lambda u: abs(sin(pi * u) / (pi * u)) if u else 1.0, lambda u: exp(-(pi * u) ** 2 / (4 * log(2))),
       lambda u: exp(-pi * u)]
P = lambda v: 170 + 60 * v
Q = lambda u: 375 + 130 * u
Yb = lambda s: B - (B - TOP) * s
line([(P(-2), B), (P(2), B)])
line([(Q(0), TOP - 8), (Q(0), B), (Q(2) + 8, B)])
for v in (-2, -1, 0, 1, 2):
    line([(P(v), B), (P(v), B + 4)])
    text(P(v), B + 18, str(v).replace("-", "−"))
for u in (0, 0.5, 1, 1.5, 2):
    line([(Q(u), B), (Q(u), B + 4)])
    text(Q(u), B + 18, f"{u:g}")
for s in (0, 0.5, 1):
    line([(Q(0) - 4, Yb(s)), (Q(0), Yb(s))])
    text(Q(0) - 8, Yb(s) + 4.5, f"{s:g}", "end")
for (name, c, d), s, v in zip(STYLE, SPEC, VIS):
    if name == "rectangular":
        line([(P(-2), B), (P(-0.5), B), (P(-0.5), Yb(1)), (P(0.5), Yb(1)), (P(0.5), B), (P(2), B)], c, 2, d)
    else:
        line([(P(i / 15), Yb(s(i / 15))) for i in range(-30, 31)], c, 2, d)
    line([(Q(i / 25), Yb(v(i / 25))) for i in range(51)], c, 2, d)
for i, (name, c, d) in enumerate(STYLE):
    line([(520, 226 + 20 * i), (552, 226 + 20 * i)], c, 2, d)
    text(558, 230.5 + 20 * i, name, "start", c)
text(P(0), 200, "spectrum")
text(Q(1), 200, "visibility of the fringes")
text(P(0), 455, "frequency from the centre / width")
text(Q(1), 455, "delay × spectral width")
save(W, H)
