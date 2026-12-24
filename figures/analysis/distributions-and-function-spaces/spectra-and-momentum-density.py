"""Discrete, mixed and continuous spectra, and the probability of a continuous outcome.

Left: energy spectra of a harmonic oscillator (level spacing 5 eV), of hydrogen and of a free
particle. Right: density of the wavenumber k for a Gaussian state of width a; the shaded band
|k| a < 1 holds a probability erf(1).
Used by content/analysis/distributions-and-function-spaces/continuous-spectrum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/spectra-and-momentum-density.py
"""
from math import erf, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none", opacity=""):
    """Stroked path; dash and opacity are optional."""
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    opacity = f' fill-opacity="{opacity}"' if opacity else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{opacity}/>')


def poly(points):
    """Pixel points -> path data."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def num(v):
    """Number as a label, with a real minus sign."""
    return f"{v:g}".replace("-", "−")


def ey(e):
    return 160 - 7.2 * e


# --- Left: three spectra ---
path("M52 262V28")
for e in (-10, -5, 0, 5, 10, 15):
    path(f"M52 {ey(e):.1f}h-4")
    text(44, ey(e) + 4, num(e), "end")
path(f"M52 {ey(0)}H335", INK, 1, "2 3")
text(0, 0, "energy (eV)", extra=' transform="translate(14 150) rotate(-90)"')
X_OSC, X_H, X_FREE = 75, 165, 255      # left edge of each column, 65 px wide
path("".join(f"M{X_OSC} {ey(5 * (n + 0.5)):.1f}h65" for n in range(4)), BLUE, 2)
path("".join(f"M{X_H} {ey(-13.6 / n ** 2):.1f}h65" for n in range(1, 7)), BLUE, 2)
for x in (X_H, X_FREE):
    path(f"M{x} {ey(0)}V{ey(16.5):.1f}h65V{ey(0)}Z", "none", 0, fill=OCHRE, opacity="0.4")
    path(f"M{x} {ey(0)}h65", OCHRE, 2)
    text(x + 32, ey(8), "every")
    text(x + 32, ey(8) + 14, "energy")
for x, a in ((X_OSC, "oscillator"), (X_H, "hydrogen"), (X_FREE, "free particle")):
    text(x + 32, 284, a)
text(X_H + 71, ey(-13.6) + 4, f"{it('n')} = 1", "start")
text(X_H + 71, ey(-3.4) + 4, f"{it('n')} = 2", "start")
text(195, 20, "lines: eigenvalues; bands: continuous")


# --- Right: density in k ---
def rx(u):
    return 515 + 48 * u


def ry(d):
    return 240 - 300 * d


def density(u):
    return exp(-u * u) / sqrt(pi)


band = poly([(rx(u), ry(density(u))) for u in frange(-1, 1, 24)])
path(band + f"V240H{rx(-1)}Z", RED, 1, fill=RED, opacity="0.25")
path(poly([(rx(u), ry(density(u))) for u in frange(-2.6, 2.6, 60)]), RED, 2)
path(f"M{rx(-2.7):.1f} 240H{rx(2.8):.1f}l-6 -3m6 3l-6 3")
for u in (-2, -1, 0, 1, 2):
    path(f"M{rx(u)} 240v4")
    text(rx(u), 257, num(u))
text(rx(0), 284, "wavenumber times width, ka")
text(rx(0), 20, "probability density of the wavenumber")
text(rx(0), 175, "probability")
text(rx(0), 192, f"{erf(1):.3f}", extra=' font-size="14"')
text(rx(0), 58, f"peak 1/√π = {density(0):.3f}")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
