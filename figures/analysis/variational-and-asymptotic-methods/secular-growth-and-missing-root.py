"""Two ways in which a naive expansion in a small parameter eps fails.

Left: sizes of the two roots of eps x^2 + x - 1 = 0 against eps; one tends to 1, the other
grows as 1/eps. Right: the oscillator y'' + 2 eps y' + y = 0, y(0) = 1, y'(0) = 0, eps = 0.05:
exact solution, two-term naive expansion with its secular term, two-scale approximation.
Used by content/analysis/variational-and-asymptotic-methods/singular-perturbation-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/secular-growth-and-missing-root.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


def scale(lo, hi, p_lo, p_hi):
    """Linear map from the data interval [lo, hi] to the pixels [p_lo, p_hi]."""
    return lambda v: p_lo + (v - lo) / (hi - lo) * (p_hi - p_lo)


def path(points, color=INK, width=2, dash=""):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def seg(d, color=INK, width=1, dash=""):
    """Stroked SVG path."""
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def text(x, y, s, anchor="middle", color=INK, size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>'


def side(x, y, s):
    """Vertical axis label."""
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def num(v):
    return f"{v:g}".replace("-", "−")


def frame(X, Y, xt, yt, x0, y0):
    """Left and bottom axes with ticks and numbers; x0 and y0 are the axis corner in pixels."""
    d = f"M{x0:.1f} {Y(yt[-1]):.1f}V{y0:.1f}H{X(xt[-1]):.1f}"
    d += "".join(f"M{X(v):.1f} {y0:.1f}v4" for v in xt)
    d += "".join(f"M{x0:.1f} {Y(v):.1f}h-4" for v in yt)
    return [seg(d)] + [text(X(v), y0 + 17, num(v)) for v in xt] + [
        text(x0 - 7, Y(v) + 4, num(v), "end") for v in yt]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

EPS = 0.05
TOP, BOT = 40, 246

# --- Left: roots on logarithmic scales ---
X, Y = scale(-3, 0, 52, 242), scale(-1, 3.3, BOT, TOP)
es = [-3 + 3 * i / 40 for i in range(41)]
out += [seg(f"M52 {TOP}V{BOT}H242" + "".join(f"M{X(k):.1f} {BOT}v4" for k in range(-3, 1))
            + "".join(f"M52 {Y(k):.1f}h-4" for k in range(-1, 4)))]
SUP = {-3: "10⁻³", -2: "10⁻²", -1: "10⁻¹", 0: "1", 1: "10", 2: "10²", 3: "10³"}
out += [text(X(k), BOT + 17, SUP[k]) for k in range(-3, 1)]
out += [text(45, Y(k) + 4, SUP[k], "end") for k in range(-1, 4)]
out.append(path([(X(e), Y(-e)) for e in es], INK, 1.2, "3 3"))
for sign, color, dash in ((1, BLUE, ""), (-1, RED, "8 4")):
    out.append(path([(X(e), Y(log10(abs((-1 + sign * sqrt(1 + 4 * 10**e)) / (2 * 10**e)))))
                     for e in es], color, 2.2, dash))
out += [text(147, Y(2.2) - 12, f"second root, |{it('x')}₂|", "start", RED),
        text(147, Y(0) + 24, f"regular root, {it('x')}₁", "middle", BLUE),
        text(118, Y(0.85) + 4, f"1/{it('ε')}", "start"),
        text(147, BOT + 38, f"small parameter {it('ε')}"), side(12, 143, "size of the root"),
        text(147, 18, f"Roots of {it('εx')}² + {it('x')} − 1 = 0")]
out.append(seg(f"M140 {Y(0.85):.1f}L{X(-1.35):.1f} {Y(1.27):.1f}", INK, 0.7))

# --- Right: damped oscillator ---
X, Y = scale(0, 60, 318, 646), scale(-2.5, 2.5, BOT, TOP)
w = sqrt(1 - EPS**2)
ts = [60 * i / 150 for i in range(151)]
exact = [exp(-EPS * t) * (cos(w * t) + EPS / w * sin(w * t)) for t in ts]
naive = [cos(t) + EPS * (sin(t) - t * cos(t)) for t in ts]
out += frame(X, Y, range(0, 61, 20), range(-2, 3), 318, BOT)
out.append(seg(f"M318 {Y(0):.1f}H646", INK, 0.6))
out.append(path([(X(t), Y(v)) for t, v in zip(ts, naive)], RED, 1.6, "6 3"))
out.append(path([(X(t), Y(v)) for t, v in zip(ts, exact)], INK, 1.6))
marks = [60 * i / 48 for i in range(49)]
out += [f'<circle cx="{X(t):.1f}" cy="{Y(exp(-EPS * t) * cos(t)):.1f}" r="2.4" fill="none" stroke="{BLUE}"/>'
        for t in marks]
out += [seg("M334 48h24", RED, 1.6, "6 3"), text(364, 52, "naive, two terms", "start"),
        seg("M334 228h24", INK, 1.6), text(364, 232, "exact", "start"),
        f'<circle cx="430" cy="228" r="2.4" fill="none" stroke="{BLUE}"/>',
        text(440, 232, "two scales", "start"),
        text(482, BOT + 38, f"time {it('t')}"), side(286, 143, f"displacement {it('y')}"),
        text(482, 18, f"Damped oscillator, {it('ε')} = 0.05")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
