"""Legendre polynomials, and the potential of two hemispheres at opposite voltages.

Left: P_1 to P_4 on [-1, 1]. Right: potential on the axis outside a sphere of radius a whose
upper half is at +V0 and lower half at -V0. Solid: exact, V0 [1 - (r^2 - a^2)/(r sqrt(r^2 + a^2))].
Dashed and dotted: the Legendre series cut after n = 1 and after n = 3.
Used by content/differential-equations/special-functions/legendre-polynomials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/legendre-polynomials-and-hemispheres.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
TOP, BOT = 30, 270
VMAX = 1.5


def legendre(n, x):
    a, b = 0.0, 1.0
    for k in range(n):
        a, b = b, ((2 * k + 1) * x * b - k * a) / (k + 1)
    return b


def exact(s):
    """Potential on the axis in units of V0, at s = r/a."""
    return 1 - (s * s - 1) / (s * sqrt(s * s + 1))


def px(x):
    return 180 + 134 * x


def py(y):
    return (TOP + BOT) / 2 - y * (BOT - TOP) / 2


def rx(s):
    return 402 + (s - 1) / 2 * 236


def ry(v):
    return BOT - v / VMAX * (BOT - TOP)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(name, n):
    return f'{it(name)}<tspan font-size="9" dy="3">{n}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']
ticks = "".join(f"M{px(x):.1f} {BOT}v4" for x in (-1, -0.5, 0, 0.5, 1))
ticks += "".join(f"M{px(-1):.1f} {py(y):.1f}h-4" for y in (-1, -0.5, 0, 0.5, 1))
out.append(f'<path d="M{px(-1):.1f} {TOP}V{BOT}H{px(1):.1f}M{px(-1):.1f} {py(0):.1f}H{px(1):.1f}{ticks}"/>')
STYLE = {1: (INK, "2 3"), 2: (GREEN, "8 4"), 3: (RED, "9 3 2 3"), 4: (BLUE, "")}
for n, (color, dash) in STYLE.items():
    m = 1 if n == 1 else 60
    pts = " ".join(f"{px(2 * i / m - 1):.1f},{py(legendre(n, 2 * i / m - 1)):.1f}" for i in range(m + 1))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash or "none"}"/>')

ticks = "".join(f"M{rx(s):.1f} {BOT}v4" for s in (1, 1.5, 2, 2.5, 3))
ticks += "".join(f"M{rx(1):.1f} {ry(v):.1f}h-4" for v in (0, 0.5, 1, 1.5))
out.append(f'<path d="M{rx(1):.1f} {TOP}V{BOT}H{rx(3):.1f}{ticks}"/>')
CURVES = [(exact, BLUE, "none", "exact"),
          (lambda s: 1.5 / s**2, RED, "8 4", "only n = 1"),
          (lambda s: 1.5 / s**2 - 0.875 / s**4, OCHRE, "2 3", "n = 1 and 3")]
for k, (f, color, dash, _) in enumerate(CURVES):
    pts = " ".join(f"{rx(1 + i / 20):.1f},{ry(f(1 + i / 20)):.1f}" for i in range(41))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
    out.append(f'<path d="M508 {50 + 19 * k}h30" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
out.append("</g>")


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{extra}>{s}</text>')


for x in (-1, -0.5, 0, 0.5, 1):
    text(px(x), BOT + 17, f"{x:g}".replace("-", "−"))
    text(px(-1) - 8, py(x) + 4, f"{x:g}".replace("-", "−"), "end")
text(px(0), BOT + 36, "x = cos θ")
for n, x, y in ((1, -0.80, -0.93), (2, -0.80, 0.62), (3, -0.44, 0.52), (4, 0.03, 0.46)):
    text(px(x) - 8, py(y), sub("P", n), "start", f' fill="{STYLE[n][0]}" font-size="14"')
for s in (1, 1.5, 2, 2.5, 3):
    text(rx(s), BOT + 17, f"{s:g}")
for v in (0, 0.5, 1, 1.5):
    text(rx(1) - 8, ry(v) + 4, f"{v:g}", "end")
text(rx(2), BOT + 36, "distance on the axis, r/a")
text(rx(1) + 8, 24, f"{it('V')}/{sub('V', 0)}", "start")
for k, c in enumerate(CURVES):
    text(544, 54 + 19 * k, c[3].replace("n =", f"{it('n')} ="), "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
