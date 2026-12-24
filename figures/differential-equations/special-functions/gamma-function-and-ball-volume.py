"""Gamma function on the real axis, and the volume of the unit ball in n dimensions.

Left: Gamma(x) for real x, with its poles at 0, -1, -2, -3 (dashed) and the factorials
Gamma(n + 1) = n! marked. Right: V_n = pi^(n/2) / Gamma(n/2 + 1) for n = 0 to 16.
Used by content/differential-equations/special-functions/gamma-and-beta-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/gamma-function-and-ball-volume.py
"""
from math import gamma, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
TOP, BOT = 30, 282
XA, XB = -3.98, 4.4          # left plot: range of x
YA, YB = -6.6, 7.0           # left plot: range of Gamma


def px(x):
    return 34 + (x - XA) / (XB - XA) * 316


def py(y):
    return BOT - (y - YA) / (YB - YA) * (BOT - TOP)


def nx(n):
    return 408 + n / 16 * 232


def ny(v):
    return BOT - v / 6 * (BOT - TOP)


def ball(n):
    return pi ** (n / 2) / gamma(n / 2 + 1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']

# --- Left plot ---
ticks = "".join(f"M{px(k):.1f} {py(0):.1f}v4" for k in range(-3, 5))
ticks += "".join(f"M{px(0):.1f} {py(k):.1f}h-4" for k in (-6, -4, -2, 2, 4, 6))
out.append(f'<path d="M{px(XA):.1f} {py(0):.1f}H{px(XB):.1f}M{px(0):.1f} {TOP}V{BOT}{ticks}"/>')
poles = "".join(f"M{px(-k):.1f} {TOP}V{BOT}" for k in (1, 2, 3))
out.append(f'<path d="{poles}" stroke="{RED}" stroke-dasharray="5 4"/>')
for a, b in ((-3.98, -3), (-3, -2), (-2, -1), (-1, 0), (0, XB)):
    pts = []
    for i in range(1, 600):
        x = a + (b - a) * i / 600
        g = gamma(x)
        if YA <= g <= YB and (i % 12 == 0 or not YA <= gamma(a + (b - a) * (i + 1) / 600 - 1e-9) <= YB
                              or not pts or i < 60 and i % 3 == 0):
            pts.append(f"{px(x):.1f},{py(g):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" stroke="{BLUE}" stroke-width="2"/>')

# --- Right plot ---
ticks = "".join(f"M{nx(k):.1f} {BOT}v4" for k in range(0, 17, 2))
ticks += "".join(f"M{nx(0):.1f} {ny(k):.1f}h-4" for k in range(7))
out.append(f'<path d="M{nx(0):.1f} {TOP}V{BOT}H{nx(16):.1f}{ticks}"/>')
curve = " ".join(f"{nx(i / 4):.1f},{ny(ball(i / 4)):.1f}" for i in range(65))
out.append(f'<polyline points="{curve}" stroke="{BLUE}" stroke-dasharray="4 3"/>')
out.append("</g>")

for n in (1, 2, 3, 4):
    out.append(f'<circle cx="{px(n):.1f}" cy="{py(gamma(n)):.1f}" r="4.5" fill="{RED}"/>')
for n in range(17):
    out.append(f'<circle cx="{nx(n):.1f}" cy="{ny(ball(n)):.1f}" r="4" fill="{RED}"/>')


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{extra}>{s}</text>')


for k in (-3, -2, -1, 1, 2, 3, 4):
    if k < 0:  # beside the dashed line, on the side away from the curve
        text(px(k) + 4, py(0) - 6, str(k).replace("-", "−"), "start")
    else:
        text(px(k), py(0) + 17, str(k))
for k in (2, 4, 6):
    text(px(0) - 7, py(k) + 4, str(k), "end")
for k in (-6, -4, -2):
    text(px(0) + 5, py(k) + 4, str(k).replace("-", "−"), "start")
text(px(1) + 4, py(1) - 10, "0!", "start")
text(px(2), py(1) - 10, "1!")
text(px(3) - 8, py(2) - 6, "2!", "end")
text(px(4) - 8, py(6) + 2, "3!", "end")
text(px(XB), py(0) + 32, it("x"), "end")
text(px(1.3), 50, "Γ(x)", extra=f' fill="{BLUE}" font-size="14"')
text(px(2.3), py(-4), "dashed: poles", extra=f' fill="{RED}"')
text(px(2.3), py(-4) + 16, "at 0, −1, −2, −3", extra=f' fill="{RED}"')
for k in range(0, 17, 2):
    text(nx(k), BOT + 17, str(k))
for k in range(7):
    text(nx(0) - 8, ny(k) + 4, str(k), "end")
text(nx(8), BOT + 36, "dimension n")
text(nx(8), 18, "volume of the unit ball")
text(nx(6) + 10, ny(ball(6)) - 3, "largest at n = 5", "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
