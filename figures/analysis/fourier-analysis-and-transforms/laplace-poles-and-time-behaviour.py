"""Where the poles of F(s) lie and what f(t) does.

Left: four sets of poles in the complex s-plane. Right: the function of time for each set.
Used by content/analysis/fourier-analysis-and-transforms/laplace-transform.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/fourier-analysis-and-transforms/laplace-poles-and-time-behaviour.py
"""
from math import cos, exp, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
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


def sx(re):
    """Left plot: real part of s -> pixel column."""
    return 150 + re * 125


def sy(im):
    """Left plot: imaginary part of s -> pixel row."""
    return 160 - im * 45


# label, colour, poles (re, |im|), curve
CASES = [("A", BLUE, (-0.8, 0)), ("B", GREEN, (-0.3, 2)), ("C", OCHRE, (0, 1.2)), ("D", RED, (0.25, 0))]

# --- Left: the s-plane, stable half shaded ---
path(f"M{sx(-1):.1f} 40H{sx(0):.1f}V280H{sx(-1):.1f}Z", "none", 0, fill=BLUE, opacity="0.08")
path(f"M{sx(-1):.1f} {sy(0):.1f}H{sx(0.9):.1f}l-7 -4m7 4l-7 4M{sx(0):.1f} 280V36l-4 7m4 -7l4 7")
text(sx(0.9), sy(0) + 17, "Re s", "end")
text(sx(0) + 9, 44, "Im " + it("s"), "start")
text(sx(-0.5), 296, "decay")
text(sx(0.45), 296, "growth")
text(sx(0), 18, "poles of F(s)")
for name, color, (re, im) in CASES:
    for sign in ((1, -1) if im else (1,)):
        x, y = sx(re), sy(sign * im)
        path(f"M{x - 5:.1f} {y - 5:.1f}l10 10m0 -10l-10 10", color, 2.5)
        text(x + 10, y - 7, name, "start", color, ' font-weight="bold"')

# --- Right: f(t) for each case, t from 0 to 12 ---
text(478, 18, "f(t)")
for row, (name, color, (re, im)) in enumerate(CASES):
    y0 = [84, 134, 206, 278][row]
    scale = 28 if name != "D" else 2.4
    path(f"M330 {y0}H636l-6 -3m6 3l-6 3M330 {y0 + (4 if name in 'AD' else 28)}V{y0 - 34}")
    ts = frange(0, 12, 72 if im else 30)
    path(poly([(330 + t * 24.5, y0 - scale * exp(re * t) * cos(im * t)) for t in ts]), color, 2)
    text(318, y0 + 4, name, "end", color, ' font-weight="bold"')
text(636, 297, "time t", "end")
text(470, 66, "real, negative: pure decay", "start")
text(425, 114, "pair, Re &lt; 0: damped oscillation", "start")
text(400, 172, "pair on the axis: steady oscillation", "start")
text(400, 252, "real, positive: growth", "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
