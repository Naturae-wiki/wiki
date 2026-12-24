"""Growth of a tiny error in the Lorenz system, and the Lyapunov exponent of the logistic map.

Left: distance between two Lorenz trajectories started 1e-6 apart (sigma = 10, rho = 28, beta = 8/3).
Right: orbit average of ln|r(1 - 2x)| against r.
Used by content/mechanics/nonlinear-dynamics-and-chaos/lyapunov-exponents.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/lyapunov-separation-and-spectrum.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=None, extra=""):
    fill = f' fill="{color}"' if color else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}{extra}>{s}</text>')


def line(pts, color=INK, w=1.6, dash="", extra=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def head(x, y, dx, dy, color=INK, s=5):
    """Arrowhead at pixel (x, y) pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<path d="M{x + a:.1f} {y + b:.1f}L{x - a - b * .8:.1f} {y - b + a * .8:.1f}'
               f'L{x - a + b * .8:.1f} {y - b - a * .8:.1f}z" fill="{color}"/>')


def dot(x, y, color=INK, filled=True, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else "#fff"}" '
               f'stroke="{color}" stroke-width="1.6"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


def rk4(f, s, h):
    """One fourth-order Runge-Kutta step."""
    a = f(s)
    b = f([x + h / 2 * k for x, k in zip(s, a)])
    c = f([x + h / 2 * k for x, k in zip(s, b)])
    d = f([x + h * k for x, k in zip(s, c)])
    return [x + h / 6 * (p + 2 * q + 2 * r + t) for x, p, q, r, t in zip(s, a, b, c, d)]


Y0, Y1 = 290, 34


def frame(x0, x1, xl):
    out.append(f'<path d="M{x0} {Y1}V{Y0}H{x1}" fill="none" stroke="{INK}"/>')
    text((x0 + x1) / 2, Y0 + 36, xl, "middle")


# --- Left ---
A, SX, SY = 52, 8.6, 26.5           # pixels per time unit and per decade
LO = -7


def to(t, d):
    return A + SX * t, Y0 - SY * (log10(d) - LO)


def lorenz(s):
    x, y, z = s
    return [10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z]


frame(A, A + 30 * SX, f"time {it('t')}")
s = [1.0, 1.0, 1.0]
for _ in range(5000):
    s = rk4(lorenz, s, .01)
b, a, pts, hit = [s[0] + 1e-6, s[1], s[2]], s, [(0, 1e-6)], None
for k in range(1, 3001):
    a, b = rk4(lorenz, a, .01), rk4(lorenz, b, .01)
    d = dist(a, b)
    if hit is None and d >= 1:
        hit = k / 100
    if k % 10 == 0:
        pts.append((k / 100, d))
print("reaches 1 at", hit)
line([to(*p) for p in pts], BLUE, 1.4)
line([to(0, 1e-6), to(19, 1e-6 * exp(.906 * 19))], RED, 2, "7 4")
line([to(0, 1), to(30, 1)], INK, 1, "2 4")
text(A + 6, to(0, 1)[1] - 6, f"tolerance {it('Δ')} = 1")
text(*to(12.5, 4e-5), "growth as", color=RED)
x, y = to(12.5, 4e-5)
text(x, y + 20, f'e<tspan dy="-5" font-size="11">0.906 {it("t")}</tspan>', color=RED)
text(A + 30 * SX, to(0, .22)[1], "levels off", "end")
for t in range(0, 31, 5):
    out.append(f'<path d="M{A + SX * t} {Y0}v4" stroke="{INK}"/>')
    text(A + SX * t, Y0 + 17, str(t), "middle")
for e in range(-6, 3, 2):
    y = to(0, 10.0 ** e)[1]
    out.append(f'<path d="M{A} {y:.1f}h-4" stroke="{INK}"/>')
    text(A - 7, y + 4, "1" if e == 0 else f'10<tspan dy="-5" font-size="11">{str(e).replace("-", "−")}</tspan>', "end")
text(A + 4, Y1 - 12, "distance between the two trajectories")

# --- Right ---
B, W = 376, 272
LY = 100                            # pixels per unit of lambda


def tr(r, v):
    return B + (r - 2.8) / 1.2 * W, 120 - LY * v


frame(B, B + W, f"parameter {it('r')}")
pts = []
for k in range(0, W * 2 // 3 + 1):
    r = min(4, 2.8 + 1.2 * k * 1.5 / W)
    x, v = .3, 0
    for _ in range(1000):
        x = r * x * (1 - x)
    for _ in range(6000):
        v += log(max(1e-300, abs(r * (1 - 2 * x))))
        x = r * x * (1 - x)
    pts.append(tr(r, max(v / 6000, -1.68)))
line([tr(2.8, 0), tr(4, 0)], INK, 1, "2 4")
line(pts, BLUE, 1.4)
for r in (2.8, 3.1, 3.4, 3.7, 4):
    out.append(f'<path d="M{tr(r, 0)[0]:.1f} {Y0}v4" stroke="{INK}"/>')
    text(tr(r, 0)[0], Y0 + 17, f"{r:g}", "middle")
for v in (.5, 0, -.5, -1, -1.5):
    y = tr(0, v)[1]
    out.append(f'<path d="M{B} {y:.1f}h-4" stroke="{INK}"/>')
    text(B - 7, y + 4, f"{v:g}".replace("-", "−"), "end")
text(B + 4, Y1 - 12, f"Lyapunov exponent {it('λ')} of the logistic map")
dot(*tr(4, log(2)), RED, r=4)
text(tr(4, 0)[0] - 8, tr(4, log(2))[1] + 2, "ln 2", "end", RED)
text(B + 8, tr(0, .12)[1], "chaotic above the line")
text(tr(3.8, 0)[0], tr(0, -.85)[1], "period 3", "end")
save(660, 334)
