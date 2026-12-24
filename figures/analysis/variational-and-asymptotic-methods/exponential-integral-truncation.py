"""Relative error of the truncated asymptotic series of the exponential integral E1(x).

For each x the error falls until the smallest term, near n = x, and then grows without limit.
Used by content/analysis/variational-and-asymptotic-methods/asymptotic-expansions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/exponential-integral-truncation.py
"""
from math import exp, factorial, floor, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def marker(kind, x, y, color):
    """Circle, square or triangle, so that colour is never the only cue."""
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - 3.8:.1f}" y="{y - 3.8:.1f}" width="7.6" height="7.6" fill="{color}"/>')
    else:
        path(f"M{x:.1f} {y - 5:.1f}l4.8 8.4h-9.6z", color, 1, "", color)


def e1(x):
    """Exponential integral E1(x) by its continued fraction, evaluated backwards."""
    c = 0.0
    for k in range(400, 0, -1):
        c = k / (1 + k / (x + c))
    return exp(-x) / (x + c)


def error(x, n_max):
    """Relative error of the series kept up to n = N, for N = 0 ... n_max."""
    total, errors = 0.0, []
    for n in range(n_max + 1):
        total += (-1) ** n * factorial(n) / x ** n
        errors.append(abs(exp(-x) / x * total / e1(x) - 1))
    return errors


N_MAX, TOP, BOTTOM = 20, 2, -4
def px(n): return 78 + 24 * n
def py(e): return 28 + (TOP - log10(e)) / (TOP - BOTTOM) * 250

path(f"M{px(0) - 8} 20V278H{px(N_MAX) + 10}")
for n in range(0, N_MAX + 1, 5):
    path(f"M{px(n)} 278v4"); text(px(n), 295, n, "middle")
for k in range(BOTTOM, TOP + 1):
    y = py(10 ** k)
    path(f"M{px(0) - 8} {y:.1f}h-4")
    label = {2: "100", 1: "10", 0: "1", -1: "0.1", -2: "0.01", -3: "0.001", -4: "0.0001"}[k]
    text(px(0) - 16, y + 4, label, "end")
path(f"M{px(0) - 8} {py(1):.1f}H{px(N_MAX) + 10}", INK, 0.8, "2 4")
text(px(N_MAX) + 14, py(1) + 4, "useless above", "start", INK, ' font-size="11"')
for x, color, kind, dash in ((3, RED, "square", "7 4"), (6, BLUE, "triangle", "2 4"), (10, GREEN, "circle", "")):
    pts = [(n, e) for n, e in enumerate(error(x, N_MAX)) if e < 100]
    line([(px(n), py(e)) for n, e in pts], color, 1.6, dash)
    for n, e in pts:
        marker(kind, px(n), py(e), color)
    n, e = min(pts, key=lambda p: p[1])
    path(f"M{px(n)} {py(e) - 23:.1f}v13m-3.5 -6l3.5 6l3.5 -6", color, 1.5)
    n, e = pts[-1]
    text(px(n) + 9, py(e) + (4 if x != 10 else -8), f'{it("x")} = {x}', "start", color)
text(px(10), 316, f'last term kept, {it("N")}', "middle")
out.append(f'<text transform="translate(16 153) rotate(-90)" text-anchor="middle">relative error</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
