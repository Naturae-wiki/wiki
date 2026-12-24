"""Spectra and partials of musical resonators.

(a) Harmonics of the force on the bridge of a plucked string, |sin(n pi q)| / n relative to n = 1,
for plucking points q = 1/2 and q = 1/5.
(b) First partials as multiples of the lowest one: string or open pipe (1, 2, 3, ...), cylinder
closed at one end (1, 3, 5, ...), ideal circular membrane (ratios of zeros of Bessel functions).
Used by content/acoustics/acoustics/musical-acoustics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/acoustics/acoustics/musical-partials.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
Y0, Y1 = 268, 50


def bessel(m, x, n=200):
    """J_m(x) from its integral representation, by the midpoint rule."""
    return sum(cos(m * t - x * sin(t)) for t in (pi * (i + 0.5) / n for i in range(n))) / n


def zeros(m, top):
    """Positive zeros of J_m below top, by scanning and bisection."""
    found, x = [], 0.5
    while x < top:
        a, b = x, x + 0.1
        if bessel(m, a) * bessel(m, b) < 0:
            for _ in range(40):
                c = (a + b) / 2
                a, b = (c, b) if bessel(m, a) * bessel(m, c) > 0 else (a, c)
            found.append(a)
        x += 0.1
    return found


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def ax(n):
    return 40 + n * 27


def ay(v):
    return Y0 - v / 1.05 * (Y0 - Y1)


def bx(r):
    return 385 + (r - 0.7) / 5.6 * 280


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M50 {Y1}V{Y0}H328M{bx(0.7):.0f} {Y0}H{bx(6.3):.0f}" fill="none" stroke="{INK}"/>']

out.append(text(8, 20, "(a) Force on the bridge, plucked string", "start"))
for v in (0, 0.5, 1):
    out.append(f'<path d="M50 {ay(v):.1f}h-4" stroke="{INK}"/>' + text(42, ay(v) + 4, f"{v:g}", "end"))
for n in range(1, 11):
    out.append(text(ax(n), Y0 + 19, n))
    for q, dx, color in ((1 / 2, -10, BLUE), (1 / 5, 1, RED)):
        v = abs(sin(n * pi * q)) / n / sin(pi * q)
        if v > 1e-6:
            fill = f'fill="{color}"' if q == 1 / 2 else 'fill="none"'
            out.append(f'<rect x="{ax(n) + dx}" y="{ay(v):.1f}" width="9" height="{Y0 - ay(v):.1f}" '
                       f'{fill} stroke="{color}" stroke-width="1.6"/>')
out.append(f'<rect x="150" y="62" width="10" height="10" fill="{BLUE}" stroke="{BLUE}"/>')
out.append(text(168, 72, "plucked in the middle", "start"))
out.append(f'<rect x="150" y="84" width="10" height="10" fill="none" stroke="{RED}" stroke-width="1.6"/>')
out.append(text(168, 94, "plucked at 1/5", "start"))
out.append(text(190, Y0 + 42, "harmonic number"))
out.append(text(0, 0, "relative amplitude", extra=f' transform="translate(14 {(Y0 + Y1) // 2}) rotate(-90)"'))

out.append(text(370, 20, "(b) Partials of three resonators", "start"))
for r in range(1, 7):
    out.append(f'<path d="M{bx(r):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-opacity="0.3" stroke-dasharray="2 4"/>'
               + text(bx(r), Y0 + 19, r))
drum = sorted(z for m in range(12) for z in zeros(m, 6.25 * 2.405))
rows = [("string, open pipe", [1, 2, 3, 4, 5, 6], BLUE), ("closed cylinder", [1, 3, 5], RED),
        ("ideal drum", [z / drum[0] for z in drum if z / drum[0] < 3.7], GREEN)]
for i, (name, ratios, color) in enumerate(rows):
    y = 116 + 66 * i
    out.append(f'<rect x="{bx(1) - 6:.0f}" y="{y - 48}" width="{len(name) * 8}" height="17" fill="#fbf8f2"/>')
    out.append(text(bx(1) - 3, y - 35, name, "start", color))
    d = "".join(f"M{bx(r):.1f} {y}V{y - 26}" for r in ratios)
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="4"/>')
    out.append(f'<path d="M{bx(0.7):.0f} {y}H{bx(6.3):.0f}" stroke="{INK}" stroke-width="0.8"/>')
out.append(text(bx(4.6), 116 + 66 * 2 - 9, "(first nine)", "start", GREEN))
out.append(text(bx(3.5), Y0 + 42, "frequency / lowest frequency"))
print("membrane ratios", [round(z / drum[0], 3) for z in drum][:9])
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
