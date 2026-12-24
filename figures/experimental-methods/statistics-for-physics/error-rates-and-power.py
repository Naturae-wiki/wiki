"""Error rates of a Poisson counting test with background b = 3.2.

Left: count distributions for b and b + 8, with the critical value n >= 9.
Right: power against false-alarm rate for s = 4, 6, 8, one point per critical value.
Used by content/experimental-methods/statistics-for-physics/hypothesis-testing.md.
Writes a small hand-built SVG next to this script.
"""
from math import exp, factorial
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, B, NC = 660, 310, 3.2, 9
Y0 = 250


def pmf(n, mu):
    return exp(-mu) * mu ** n / factorial(n)


def tail(n, mu):
    return 1 - sum(pmf(k, mu) for k in range(n))


def X(n):
    return 56 + 13 * n


def Y(p):
    return Y0 - 800 * p


def U(a):
    return 420 + 215 * a


def V(p):
    return Y0 - 205 * p


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for n in range(21):
    for mu, dx, st in ((B, 0, f'fill="{BLUE}"'),
                       (B + 8, 5.5, f'fill="none" stroke="{RED}" stroke-width="1.3"')):
        p = pmf(n, mu)
        if p > 6e-4:
            o.append(f'<rect x="{X(n) + dx:.1f}" y="{Y(p):.1f}" width="5" height="{800 * p:.1f}" {st}/>')
o.append(f'<g fill="none" stroke="{INK}"><path d="M50 30V{Y0}H335"/>'
         f'<path d="M{X(NC) - 2} 40V{Y0}" stroke-dasharray="6 4" stroke-width="1.6"/>'
         f'<path d="M{X(NC) - 2} 48h22m-6 -4l6 4l-6 4"/>')
o.append('<path d="' + "".join(f"M50 {Y(p):.0f}h-4" for p in (0, .1, .2)) + '"/>')
o.append(f'<path d="M{U(0)} {V(1)}V{V(0)}H{U(1)}"/>'
         f'<path d="M{U(0)} {V(0)}L{U(1)} {V(1)}" stroke-dasharray="2 4"/></g>')
o.append(f'<text x="{X(NC) + 26}" y="53">reject background</text>')
o.append(f'<text x="{X(4) + 1}" y="96" fill="{BLUE}">b = 3.2</text>')
o.append(f'<text x="{X(13) + 4}" y="142" fill="{RED}">b + s = 11.2</text>')
o.append('<g text-anchor="middle">')
for n in (0, 5, 10, 15, 20):
    o.append(f'<text x="{X(n) + 5}" y="{Y0 + 18}">{n}</text>')
o.append(f'<text x="192" y="{Y0 + 42}">number of events n</text>'
         f'<text transform="translate(14 140) rotate(-90)">probability</text>')
for a in (0, .5, 1):
    o.append(f'<text x="{U(a):.0f}" y="{Y0 + 18}">{a:g}</text>'
             f'<text x="{U(0) - 16}" y="{V(a) + 5:.0f}">{a:g}</text>')
o.append(f'<text x="{U(.5):.0f}" y="{Y0 + 42}">false-alarm rate α</text>'
         f'<text transform="translate(382 148) rotate(-90)">power 1 − β</text></g>')
for p in (0, .1, .2):
    o.append(f'<text x="43" y="{Y(p) + 5:.0f}" text-anchor="end">{p:g}</text>')
for s, c, d in ((4, GREEN, "2 3"), (6, INK, "7 4"), (8, RED, "")):
    pts = [(U(tail(n, B)), V(tail(n, B + s))) for n in range(0, 25)]
    o.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
             + f'" fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="{d or "none"}"/>')
    o += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.6" fill="{c}"/>' for a, b in pts[:16]]
for i, (s, c, d) in enumerate(((8, RED, "none"), (6, INK, "7 4"), (4, GREEN, "2 3"))):
    y = 172 + 21 * i
    o.append(f'<path d="M{U(.62):.0f} {y - 4}h30" stroke="{c}" stroke-width="2" stroke-dasharray="{d}"/>'
             f'<text x="{U(.62) + 38:.0f}" y="{y}">s = {s}</text>')
a, b = U(tail(NC, B)), V(tail(NC, B + 8))
o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6.5" fill="none" stroke="{RED}" stroke-width="1.6"/>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
