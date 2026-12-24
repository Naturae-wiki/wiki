"""Recurrence for two independent oscillators, watched once per unit of time.

The state is a pair of phases (as fractions of a turn). In each step they advance by sqrt(2) - 1 and
sqrt(3) - 1, a map that preserves area on the unit square with opposite edges joined. Left: the first
states, and a small square A around the start. Right: mean first-return time to squares of several
sizes, averaged over 200 to 2000 returns, against the prediction 1/(area of A).
Used by content/mechanics/hamiltonian-mechanics/poincare-recurrence-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import hypot, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


STEP = (sqrt(2) - 1, sqrt(3) - 1)
START = (0.5, 0.5)
SIDE = 0.2


def state(n):
    return tuple((s + n * d) % 1 for s, d in zip(START, STEP))


def inside(z, side):
    return max(abs(z[0] - 0.5), abs(z[1] - 0.5)) < side / 2


visits = [n for n in range(1, 200) if inside(state(n), SIDE)]
print("returns to side", SIDE, visits[:6])

# --- Left: the square of phases ---
X0, Y0, U = 48, 272, 232


def pix(z):
    return X0 + U * z[0], Y0 - U * z[1]


line([pix(c) for c in ((0, 0), (1, 0), (1, 1), (0, 1))], INK, 1.2, close=True)
lo, hi = 0.5 - SIDE / 2, 0.5 + SIDE / 2
line([pix(c) for c in ((lo, lo), (hi, lo), (hi, hi), (lo, hi))], RED, 1.8, "", RED, True, 0.14)
last = visits[1]
for n in range(1, last + 1):
    z = pix(state(n))
    if inside(state(n), SIDE):
        dot(*z, RED, 4.5)
        text(z[0] + (7 if n > 41 else -8), z[1] + (14 if n > 41 else -8), str(n), RED, extra=' font-weight="bold"')
    else:
        dot(*z, BLUE, 2)
        if n <= 4:
            text(z[0] + 6, z[1] + 4, str(n), BLUE)
s = pix(START)
line([(s[0] - 5, s[1] - 5), (s[0] + 5, s[1] + 5)], INK, 2)
line([(s[0] - 5, s[1] + 5), (s[0] + 5, s[1] - 5)], INK, 2)
text(s[0] - 8, s[1] + 4, "0", anchor="end", extra=' font-weight="bold"')
text(*[v + d for v, d in zip(pix((hi, hi)), (5, 4))], "A", RED, extra=' font-weight="bold"')
text(X0 + U / 2, 20, f"the first {last} states", anchor="middle", extra=' font-weight="bold"')
text(X0 + U / 2, Y0 + 32, "phase of oscillator 1 (turns)", anchor="middle")
out.append(f'<text transform="translate(16 {Y0 - U / 2:.0f}) rotate(-90)" text-anchor="middle">'
           'phase of oscillator 2 (turns)</text>')
for v in (0, 1):
    text(X0 + U * v, Y0 + 16, str(v), anchor="middle")
    text(X0 - 7, Y0 - U * v + 4, str(v), anchor="end")

# --- Right: mean return time against the side of the square ---
XR, WR = 392, 240
LX, LY = (-2.0, 0.0), (0.0, 4.0)


def pr(side, time):
    return (XR + WR * (log10(side) - LX[0]) / (LX[1] - LX[0]),
            Y0 - U * (log10(time) - LY[0]) / (LY[1] - LY[0]))


text(XR + WR / 2, 20, "mean time to return", anchor="middle", extra=' font-weight="bold"')
line([(XR, Y0 - U), (XR, Y0), (XR + WR, Y0)], INK, 1.2)
for k in range(5):
    line([pr(0.01, 10 ** k), (XR - 4, pr(0.01, 10 ** k)[1])], INK, 1)
    text(XR - 8, pr(0.01, 10 ** k)[1] + 4, f"{10 ** k}", anchor="end")
for side in (0.01, 0.1, 1):
    line([pr(side, 1), (pr(side, 1)[0], Y0 + 4)], INK, 1)
    text(pr(side, 1)[0], Y0 + 17, f"{side:g}", anchor="middle")
text(XR + WR / 2, Y0 + 34, "side of the square A", anchor="middle")
line([pr(0.01, 1e4), pr(1, 1)], INK, 1.5, "6 4")
text(*pr(0.09, 300), "1 / (side)²")
for side, count in ((0.5, 2000), (0.2, 2000), (0.1, 1000), (0.05, 1000), (0.02, 200)):
    n, seen, first = 0, 0, None
    while seen < count:
        n += 1
        if inside(state(n), side):
            seen += 1
    mean = n / count
    dot(*pr(side, mean), RED, 4.5)
    print("side", side, "mean return", mean, "predicted", 1 / side ** 2)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
