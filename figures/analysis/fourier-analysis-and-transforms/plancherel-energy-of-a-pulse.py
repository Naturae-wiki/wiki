"""Plancherel's theorem for the decaying pulse f(t) = exp(-t/tau), t > 0.

Left: energy per unit time, |f|^2. Right: energy per unit angular frequency, |f^|^2 / (2 pi).
Both areas are tau/2; the shaded band |omega| < 1/tau holds half of the energy.
Used by content/analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/plancherel-energy-of-a-pulse.py
"""
from math import exp, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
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


Y0 = 225


def tx(t):
    return 85 + t * 60


def ty(v):
    return Y0 - v * 170


def wx(w):
    return 485 + w * 25


def wy(v):
    """Vertical scale chosen so that equal areas look equal: 60 * 170 = 25 * 408 pixels."""
    return Y0 - v * 408


def spectrum(w):
    """|f^|^2 / (2 pi) for tau = 1."""
    return 1 / (2 * pi * (1 + w * w))


# --- Left: time ---
path(poly([(tx(t), ty(exp(-2 * t))) for t in frange(0, 3, 40)]) + f"V{Y0}H{tx(0)}Z", "none", 0, fill=BLUE, opacity="0.25")
path(f"M{tx(0) - 25} {Y0}H{tx(3.4):.1f}l-6 -3m6 3l-6 3M{tx(0)} {Y0}V40")
path(f"M{tx(0) - 25} {Y0}H{tx(0)}V{ty(1)}" + "L" + poly([(tx(t), ty(exp(-2 * t))) for t in frange(0, 3, 40)])[1:], BLUE, 2)
for t in range(4):
    path(f"M{tx(t)} {Y0}v4")
    text(tx(t), Y0 + 17, t)
for v in (0.5, 1):
    path(f"M{tx(0)} {ty(v)}h-4")
    text(tx(0) - 8, ty(v) + 4, f"{v:g}", "end")
text(tx(1.6), Y0 + 38, "time t / τ")
text(tx(1.6), 20, "energy per unit time")
text(tx(0.75), ty(0.52), f'|{it("f")}({it("t")})|²', "start", BLUE)
text(tx(1.25), ty(0.27), f'total area = {it("τ")}/2', "start")

# --- Right: frequency ---
band = frange(-1, 1, 20)
path(poly([(wx(w), wy(spectrum(w))) for w in band]) + f"V{Y0}H{wx(-1)}Z", "none", 0, fill=RED, opacity="0.35")
path(f"M{wx(-6)} {Y0}H{wx(6.6):.1f}l-6 -3m6 3l-6 3")
path(poly([(wx(w), wy(spectrum(w))) for w in frange(-6, 6, 72)]), RED, 2)
path(f"M{wx(-1)} {Y0}V{wy(spectrum(1)):.1f}M{wx(1)} {Y0}V{wy(spectrum(1)):.1f}", RED, 1, "4 3")
for w in (-6, -4, -2, 0, 2, 4, 6):
    path(f"M{wx(w)} {Y0}v4")
    text(wx(w), Y0 + 17, str(w).replace("-", "−"))
text(wx(0), Y0 + 38, "angular frequency ωτ")
text(wx(0), 20, "energy per unit angular frequency")
text(wx(1.2), wy(0.125), f'|{it("f̂")}({it("ω")})|² / 2π', "start", RED)
text(wx(2.3), wy(0.075), f'total area = {it("τ")}/2', "start")
text(wx(-1.6), wy(0.125), "shaded: half", "end")
text(wx(-1.6), wy(0.125) + 16, "of the energy", "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
