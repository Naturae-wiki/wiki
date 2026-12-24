"""Aliasing seen in time and in frequency.

Top: a 5 kHz cosine and a 3 kHz cosine take the same values at every sample taken at 8 kHz.
Bottom: the spectrum of a sampled signal is the original repeated at every multiple of f_s; the
copies are separate for f_s > 2B and overlap for f_s < 2B.
Used by content/analysis/fourier-analysis-and-transforms/sampling-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/sampling-aliasing-and-spectral-copies.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 360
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


FS = 8.0  # kHz
F_S = it("f") + '<tspan dy="3" font-size="11">s</tspan><tspan dy="-3">​</tspan>'


def tx(t):
    """Time in ms -> pixel column."""
    return 45 + t * 580


def ty(v):
    return 95 - 48 * v


path(f"M{tx(0)} 95H{tx(1) + 18:.1f}M{tx(0)} 42V150")
ts = frange(0, 1, 120)
path(poly([(tx(t), ty(cos(2 * pi * 5 * t))) for t in ts]), BLUE, 1.6)
path(poly([(tx(t), ty(cos(2 * pi * 3 * t))) for t in ts]), RED, 1.8, "6 4")
for n in range(9):
    t = n / FS
    y5, y3 = ty(cos(2 * pi * 5 * t)), ty(cos(2 * pi * 3 * t))
    assert abs(y5 - y3) < 1e-9
    out.append(f'<circle cx="{tx(t):.1f}" cy="{y5:.1f}" r="5" fill="{INK}"/>')
path("M60 16h26", BLUE, 1.6)
text(92, 20, "5 kHz tone", "start")
path("M200 16h26", RED, 1.8, "6 4")
text(232, 20, "3 kHz alias", "start")
out.append(f'<circle cx="350" cy="16" r="5" fill="{INK}"/>')
text(361, 20, "samples at 8 kHz (every 0.125 ms)", "start")
text(tx(0), 166, "0")
text(tx(1), 166, "1 ms")


def panel(x0, spacing, title, note):
    """Copies of a triangular spectrum of half-width B = 46 px, centred spacing px apart."""
    y0, half, height = 312, 46, 70
    text(x0 - 85, 200, title, "start")
    for m in (-2, -1, 1, 2, 0):
        c = x0 + m * spacing
        if abs(m * spacing) + half > 150:
            continue
        d = f"M{c - half:.1f} {y0}L{c:.1f} {y0 - height}L{c + half:.1f} {y0}Z"
        if m:
            path(d, RED, 1.5, "5 3", fill=RED, opacity="0.15")
        else:
            path(d, BLUE, 2, fill=BLUE, opacity="0.25")
    path(f"M{x0 - 150} {y0}H{x0 + 150}l-6 -3m6 3l-6 3")
    path(f"M{x0 - spacing / 2:.1f} {y0 + 5}V222H{x0 + spacing / 2:.1f}V{y0 + 5}", INK, 1.2, "2 3")
    for v, s in ((0, "0"), (spacing, F_S), (-spacing, "−" + F_S)):
        path(f"M{x0 + v:.1f} {y0}v5")
        text(x0 + v, y0 + 19, s)
    text(x0, y0 + 40, note)


panel(170, 104, f'{F_S} &gt; 2{it("B")}: copies apart', "the filter (dotted) isolates the original")
panel(495, 70, f'{F_S} &lt; 2{it("B")}: copies overlap', "the filter lets in tails of the neighbours")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
