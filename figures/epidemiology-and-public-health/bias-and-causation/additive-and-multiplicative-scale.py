"""The same four risks on an ordinary and on a logarithmic scale.

Invented risks: 0.02 and 0.20 without treatment in low-risk and high-risk people, halved by the
treatment in both. The risk ratio is constant, the risk difference is not.

Used by content/epidemiology-and-public-health/bias-and-causation/effect-modification.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/bias-and-causation/additive-and-multiplicative-scale.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 360
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r=6, fill="white", c=INK):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')


def square(x, y, fill, r=6):
    o.append(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')


RISK = (("untreated", 0.02, 0.20, RED), ("treated", 0.01, 0.10, BLUE))
Y0, Y1 = 300, 60
lin = lambda r: round(Y0 - (Y0 - Y1) * r / 0.22)
lg = lambda r: round(Y0 - (Y0 - Y1) * log(r / 0.005) / log(0.3 / 0.005))


def panel(x0, head, f, ticks):
    a, b = x0 + 64, x0 + 180                              # low-risk and high-risk columns
    title(x0 + 115, 26, head)
    path(f"M{x0} {Y1 - 10}V{Y0}H{x0 + 230}")
    for t in ticks:
        path(f"M{x0 - 5} {f(t)}h5", INK, 1.2)
        text(x0 - 9, f(t) + 4, f"{t:g}", "end")
    text(a, Y0 + 20, "low-risk people", "middle")
    text(b, Y0 + 20, "high-risk people", "middle")
    for name, lo, hi, c in RISK:
        path(f"M{a} {f(lo)}L{b} {f(hi)}", c, 2.4, "none", "" if c == RED else ' stroke-dasharray="7 4"')
        for x, r in ((a, lo), (b, hi)):
            (circle(x, f(r), 6, c) if c == RED else square(x, f(r), c))
    for x, i, d in ((a, 1, -1), (b, 2, 1)):
        path(f"M{x + 12 * d} {f(RISK[0][i])}h{6 * d}V{f(RISK[1][i])}h{-6 * d}", INK, 1.2)
    return a, b


a, b = panel(60, "Ordinary scale: gaps differ", lin, (0, 0.05, 0.1, 0.15, 0.2))
text(b + 22, lin(0.15) + 4, "0.10")
text(a - 22, lin(0.015) + 3, "0.01", "end")
text(a + 30, lin(0.14), "untreated", "middle", RED)
text(b - 20, lin(0.045), "treated", "middle", BLUE)
a, b = panel(400, "Logarithmic scale: gaps are equal", lg, (0.01, 0.02, 0.05, 0.1, 0.2))
text(b + 22, lg(0.1414) + 4, "half")
text(a - 22, lg(0.01414) + 4, "half", "end")
text(a + 26, lg(0.12), "untreated", "middle", RED)
text(b - 14, lg(0.028), "treated", "middle", BLUE)
o.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">risk</text>')
text(340, 348, "brackets: effect of the treatment, as a difference (left) and as a ratio (right)", "middle")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
