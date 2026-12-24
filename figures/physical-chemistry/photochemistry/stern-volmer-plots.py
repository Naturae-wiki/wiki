"""Stern-Volmer plots for dynamic (K_D = 50 L/mol), static (K_S = 30 L/mol) and combined quenching.
Left: ratio of intensities F0/F. Right: ratio of lifetimes tau0/tau. Constants chosen for illustration.

Used by content/physical-chemistry/photochemistry/excited-state-quenching.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

KD, KS, QMAX, YMAX = 50, 30, 40, 7  # L/mol, L/mol, mmol/L
fig = Svg(660, 330)


def axes(x0, yl, title):
    y0, w, h = 270, 240, 225

    def f(q, y):
        return x0 + w * q / QMAX, y0 - h * y / YMAX
    fig.line(x0, y0, x0 + w, y0)
    fig.line(x0, y0, x0, y0 - h)
    for q in range(0, QMAX + 1, 10):
        fig.line(f(q, 0)[0], y0, f(q, 0)[0], y0 + 5)
        fig.text(f(q, 0)[0], y0 + 20, str(q), 13)
    for y in range(YMAX + 1):
        fig.line(x0 - 5, f(0, y)[1], x0, f(0, y)[1])
        fig.text(x0 - 9, f(0, y)[1] + 5, str(y), 13, anchor="end")
    fig.text(x0 + w / 2, y0 + 42, "[Q] / (mmol/L)", 13)
    fig.text(x0 - 38, y0 - h / 2, yl, 15)
    fig.text(x0 + w / 2, 22, title, 15, weight="bold")
    return f


def curve(f, g, c, width, dash=None):
    fig.path([f(i / 2, g(i / 2000)) for i in range(81)], c, width, dash)


p = axes(66, "F_0/F", "Intensity")
curve(p, lambda q: (1 + KD * q) * (1 + KS * q), RED, 2.4)
curve(p, lambda q: 1 + KD * q, BLUE, 2.4, "9 4")
curve(p, lambda q: 1 + KS * q, GREEN, 2.4, "2 4")
fig.text(*p(24.5, 5.05), "both", 14, RED, "end")
fig.text(*p(31, 3.0), "dynamic", 14, BLUE, "end")
fig.text(*p(30, 1.25), "static", 14, GREEN, "start")
q = axes(400, "τ_0/τ", "Lifetime")
curve(q, lambda c: 1 + KD * c, BLUE, 2.2, "9 4")
curve(q, lambda c: 1, GREEN, 3, "2 4")
fig.text(*q(29, 3.0), "dynamic, and both", 14, INK, "end")
fig.text(*q(30, 1.25), "static", 14, GREEN, "start")
fig.save(__file__)
