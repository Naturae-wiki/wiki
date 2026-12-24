"""Berkson's bias: two independent conditions become associated among people admitted to hospital.

Left: condition A and condition B each cause admission; the study sees only admitted people. Right: share of
people with condition B, by presence of A, in the whole invented population and among those admitted.

Used by content/epidemiology-and-public-health/bias-and-causation/selection-bias.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/bias-and-causation/berkson-bias.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 345
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, extra=""):
    o.append(f'<rect x="{round(x)}" y="{round(y)}" width="{round(w)}" height="{round(h)}" fill="{fill}" stroke="{c}" '
             f'stroke-width="{sw}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


N, FA, FB = 100000, 0.1, 0.1          # population, frequencies of A and B (independent)
PA, PB, P0 = 0.2, 0.3, 0.02           # admission because of A, because of B, for another reason


def admitted(a, b):
    """Probability of admission when the three reasons act independently."""
    return 1 - (1 - PA * a) * (1 - PB * b) * (1 - P0)


n = {(a, b): N * (FA if a else 1 - FA) * (FB if b else 1 - FB) for a in (0, 1) for b in (0, 1)}
s = {k: v * admitted(*k) for k, v in n.items()}


def share(t, a):
    return 100 * t[a, 1] / (t[a, 1] + t[a, 0])


title(20, 24, "How people enter the study")
for x, name, c in ((20, "condition A", OCHRE), (170, "condition B", BLUE)):
    rect(x, 50, 110, 40, "white", c, 2, ' rx="8"')
    text(x + 55, 75, name, "middle")
arrow(85, 92, 128, 146)
arrow(215, 92, 172, 146)
rect(80, 150, 140, 40, "white", INK, 2)
text(150, 175, "admission", "middle")
arrow(150, 192, 150, 226)
text(150, 246, "people studied", "middle", extra=' font-weight="bold"')
for i, t in enumerate(("No arrow joins A and B:", "in the population they", "are independent.")):
    text(150, 280 + 16 * i, t, "middle")

title(340, 24, "Percentage who have condition B")
Y0, K = 270, 3
for v in (0, 20, 40, 60):
    path(f"M370 {Y0 - v * K}H660", INK, 1.5 if v == 0 else 0.5, extra="" if v == 0 else ' stroke-dasharray="3 3"')
    text(362, Y0 - v * K + 4, v, "end")
for x, t, name in ((390, n, "whole population"), (540, s, "admitted people")):
    for i, a in enumerate((1, 0)):
        v = share(t, a)
        rect(x + 52 * i, Y0 - v * K, 44, v * K, OCHRE if a else "white", OCHRE if a else INK, 2)
        text(x + 52 * i + 22, Y0 - v * K - 6, f"{v:.0f} %" if t is n else f"{v:.1f} %", "middle", extra=' font-weight="bold"')
        text(x + 52 * i + 22, Y0 + 16, "with A" if a else "no A", "middle")
    text(x + 48, Y0 + 38, name, "middle")
    odds = t[1, 1] * t[0, 0] / t[1, 0] / t[0, 1]
    text(x + 48, Y0 + 56, f"odds ratio {odds:.2f}", "middle", RED, ' font-weight="bold"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
