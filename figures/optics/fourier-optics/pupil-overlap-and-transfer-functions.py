"""Transfer functions of a diffraction-limited lens with a circular pupil.

Left: the optical transfer function as the overlap of the pupil with a displaced copy, and the image
of a grating in a frequency band where a defocused lens reverses the contrast. Right: transfer
functions for coherent light and for incoherent light, in focus and with one wavelength of defocus.
Used by content/optics/fourier-optics/optical-transfer-functions.md.
"""
import re
from math import atan2, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, after=""):
    """Subscript, followed by text back on the baseline."""
    return f'<tspan dy="4" font-size="10">{s}</tspan>' + (f'<tspan dy="-4">{after}</tspan>' if after else "")


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    if "<tspan" in s and anchor != "start":     # place by estimated width: some renderers misplace tspans
        width = 7.7 * len(re.sub("<[^>]*>", "", s))
        x, anchor = x - width / (2 if anchor == "middle" else 1), "start"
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


W, H = 660, 370


def otf(q, w=0.0, steps=400):
    """Incoherent transfer function at q = f/f_max, with w wavelengths of defocus at the pupil edge."""
    if q >= 1:
        return 0.0
    b = 1 - q
    total = 0.0
    for i in range(steps):                # midpoint rule over the overlap of the two pupils
        x = -b + (i + 0.5) * 2 * b / steps
        total += 2 * sqrt(1 - (abs(x) + q) ** 2) * cos(8 * pi * w * q * x)
    return total * 2 * b / steps / pi


# --- Left, top: overlap of two pupils ---
R, D, CX, CY = 52, 58, 148, 100
xl, xr = CX - D / 2, CX + D / 2
half = sqrt(R * R - D * D / 4)
out.append(f'<path d="M{CX} {CY - half:.1f}A{R} {R} 0 0 1 {CX} {CY + half:.1f}A{R} {R} 0 0 1 {CX} {CY - half:.1f}Z" '
           f'fill="{BLUE}" fill-opacity=".3"/>')
for x, d in ((xl, ""), (xr, ' stroke-dasharray="6 4"')):
    out.append(f'<circle cx="{x}" cy="{CY}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="2"{d}/>')
line([(xl, CY), (xr, CY)], RED, 2)
head((xl, CY), (xr, CY), RED)
text(12, 22, "OTF = shaded area / area of the pupil", "start")
text(12, 175, f'shift = λ{it("s")}′ × spatial frequency', "start", RED)

# --- Left, bottom: grating and its defocused image ---
Q = 0.3
X0, X1, Y0 = 30, 290, 270
m = otf(Q, 1.0)
for amp, col, dash in ((1.0, INK, ""), (m, RED, "7 4")):
    pts = [(x, Y0 - 34 * amp * cos(2 * pi * (x - X0) / 65)) for x in range(X0, X1 + 1, 3)]
    line(pts, col, 2, dash)
text(12, 222, "bright", "start")
text(12, 322, "dark", "start")
text(12, 346, "object (solid) and its defocused image", "start")
text(12, 363, f"at frequency {Q}: contrast {m:.2f}".replace("-", "−"), "start", RED)

# --- Right: transfer functions ---
X = lambda q: 390 + 250 * q
Y = lambda f: 230 - 185 * f
line([(X(0), Y(1.06)), (X(0), Y(-0.3))])
line([(X(0), Y(0)), (X(1.02), Y(0))])
for i in range(1, 6):
    line([(X(i / 5), Y(0)), (X(i / 5), Y(0) + 4)])
    text(X(i / 5), Y(-0.3) + 16, f"{i / 5:g}")
for f, s in ((1, "1"), (0.5, "0.5"), (0, "0"), (-0.2, "−0.2")):
    line([(X(0) - 4, Y(f)), (X(0), Y(f))])
    text(X(0) - 8, Y(f) + 4.5, s, "end")
qs = [i / 50 for i in range(51)]
line([(X(0), Y(1)), (X(0.5), Y(1)), (X(0.5), Y(0))], GREEN, 2.2, "2 3")
line([(X(q), Y(otf(q))) for q in qs], BLUE, 2.4)
line([(X(q), Y(otf(q, 1.0))) for q in qs], RED, 2.2, "7 4")
out.append(f'<circle cx="{X(Q):.1f}" cy="{Y(m):.1f}" r="4" fill="{RED}"/>')
text(X(0), 24, "transfer function", "middle")
text(X(0.53), Y(0.9), "coherent (field)", "start", GREEN)
text(X(0.53), Y(0.48), "incoherent, in focus", "start", BLUE)
text(X(0.29), Y(-0.17), "defocused by 1 wavelength", "start", RED)
text(X(0.5), 332, f'spatial frequency, {it("f")} / {it("f")}{sub("max")}')
save(W, H)
