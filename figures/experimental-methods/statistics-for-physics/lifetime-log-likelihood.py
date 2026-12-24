"""Log-likelihood of a mean lifetime from ten measured decay times.

For exponentially distributed times t_i with mean tau, ln L(tau) = -N ln tau - S / tau,
with N = 10 and S = sum of the times = 18.0 microseconds (the illustrative data set of the
page). The curve is drawn relative to its maximum at tau = S / N = 1.80 microseconds.
The dashed parabola is the Gaussian approximation -(tau - 1.80)^2 / (2 sigma^2) with
sigma = 1.80 / sqrt(10) = 0.57 microseconds. Where the curve falls by 1/2 gives the
interval 1.33 to 2.51 microseconds, which is asymmetric about the maximum.
Used by content/experimental-methods/statistics-for-physics/maximum-likelihood-estimation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/statistics-for-physics/lifetime-log-likelihood.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
N, S = 10, 18.0
TAU_HAT = S / N
SIGMA = TAU_HAT / math.sqrt(N)
W, H = 640, 340
X0, X1, Y0, Y1 = 70, 610, 270, 40
T_LO, T_HI = 0.8, 4.0
D_LO = -2.5


def lnl(tau):
    return -N * math.log(tau) - S / tau - (-N * math.log(TAU_HAT) - N)


def half_point(a, b):
    """Bisection for lnl = -1/2 between a and b."""
    for _ in range(80):
        m = (a + b) / 2
        if (lnl(m) + 0.5) * (lnl(a) + 0.5) < 0:
            b = m
        else:
            a = m
    return (a + b) / 2


gx = lambda t: X0 + (X1 - X0) * (t - T_LO) / (T_HI - T_LO)
gy = lambda d: Y1 + (Y0 - Y1) * d / D_LO


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


def curve(f, colour, width, dash=""):
    pts, t = [], T_LO
    while t <= T_HI + 1e-9:
        d = f(t)
        if d >= D_LO:
            pts.append(f"{gx(t):.0f},{gy(d):.1f}")
        t += 0.02
    dd = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="{width}"{dd}/>'


lo, hi = half_point(0.8, TAU_HAT), half_point(TAU_HAT, 4.0)
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
parts += [seg(X0, Y0, X1 + 6, Y0), seg(X0, Y0, X0, Y1 - 6)]
for t in (1, 1.5, 2, 2.5, 3, 3.5, 4):
    parts += [seg(gx(t), Y0, gx(t), Y0 + 4), text(gx(t), Y0 + 17, f"{t:g}", INK, 11)]
for d in (0, -0.5, -1, -1.5, -2, -2.5):
    parts += [seg(X0 - 4, gy(d), X0, gy(d)), text(X0 - 8, gy(d) + 4, f"{d:g}".replace("-", "−"), INK, 11, "end")]
parts += [text((X0 + X1) / 2, Y0 + 38, "mean lifetime τ (μs)", INK, 12),
          text(X0 - 42, (Y0 + Y1) / 2, "ln L(τ) − ln L at the maximum", INK, 12, "middle",
               f' transform="rotate(-90 {X0 - 42} {(Y0 + Y1) / 2})"')]
# Interval band and markers.
parts.append(f'<rect x="{gx(lo):.1f}" y="{Y1}" width="{gx(hi) - gx(lo):.1f}" height="{Y0 - Y1}" '
             f'fill="{OCHRE}" fill-opacity="0.12"/>')
parts.append(seg(X0, gy(-0.5), X1, gy(-0.5), INK, 1, "2 3"))
for t in (lo, hi):
    parts.append(seg(gx(t), gy(-0.5), gx(t), Y0, OCHRE, 1.4))
parts.append(seg(gx(TAU_HAT), gy(0), gx(TAU_HAT), gy(-1.2), INK, 1, "4 3"))
parts.append(curve(lambda t: -(t - TAU_HAT) ** 2 / (2 * SIGMA ** 2), BLUE, 1.6, "6 3"))
parts.append(curve(lnl, RED, 2.2))
parts += [f'<circle cx="{gx(TAU_HAT):.1f}" cy="{gy(0):.1f}" r="4" fill="{RED}"/>',
          text(gx(TAU_HAT) + 8, gy(0) - 8, "maximum at τ = 1.80 μs", RED, 12, "start"),
          text(X1 - 4, gy(-0.5) - 6, "drop of 1/2", INK, 11, "end"),
          text(gx(lo) - 4, Y0 - 8, f"{lo:.2f}", OCHRE, 12, "end"),
          text(gx(hi) + 4, Y0 - 8, f"{hi:.2f}", OCHRE, 12, "start")]
lx, ly = gx(1.42), gy(-1.6)
parts += [seg(lx, ly, lx + 24, ly, RED, 2.2), text(lx + 30, ly + 4, "exact log-likelihood", RED, 12, "start"),
          seg(lx, ly + 20, lx + 24, ly + 20, BLUE, 1.6, "6 3"),
          text(lx + 30, ly + 24, "parabola, σ = 0.57 μs", BLUE, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
