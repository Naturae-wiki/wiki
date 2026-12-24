"""Principal planes of two compound systems, with paraxial rays traced surface by surface.

Top: a telephoto pair (f1 = 100 mm, f2 = -50 mm, 70 mm apart), whose rear principal plane lies far in
front of the first lens. Bottom: a thick biconvex lens (n = 1.5, radii 50 mm, thickness 20 mm) with
both principal planes inside the glass.
Used by content/optics/geometrical-optics/compound-optical-systems.md.
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


W, H = 660, 440


def label(x, y, s, sub="", prime=False, color=INK, anchor="middle"):
    down = f'<tspan font-size="10" dy="3">{sub}</tspan>' if sub else ""
    text(x, y, it(s) + ("′" if prime else "") + down, anchor, color)


# --- Top: telephoto pair. Lengths in mm, heights in units of the incoming height. ---
F1, F2, D = 100.0, -50.0, 70.0
f = 1 / (1 / F1 + 1 / F2 - D / (F1 * F2))
bfd = f * (1 - D / F1)
xh = D + bfd - f                       # rear principal plane, measured from the first lens
X = lambda x: 268 + 2.15 * x
Y = lambda h: 108 - 62 * h
line([(8, Y(0)), (W - 8, Y(0))], w=0.8)
h2 = 1 - D / F1
for s, c, dash in ((1, BLUE, ""), (-1, BLUE, "")):
    line([(X(-120), Y(s)), (X(0), Y(s)), (X(D), Y(s * h2)), (X(D + bfd), Y(0))], c, 2, dash)
    head((X(-120), Y(s)), (X(0), Y(s)), c, 0.45)
    head((X(0), Y(s)), (X(D), Y(s * h2)), c, 0.55)
line([(X(xh), Y(1)), (X(D), Y(h2))], RED, 1.4, "6 4")
line([(X(xh), 22), (X(xh), 178)], RED, 1.6, "2 4")
# lens symbols: arrowheads out for converging, in for diverging
line([(X(0), Y(1.25)), (X(0), Y(-1.25))], w=2)
line([(X(D), Y(0.75)), (X(D), Y(-0.75))], w=2)
for s in (1, -1):
    line([(X(0) - 6, Y(1.25 * s) + 7 * s), (X(0), Y(1.25 * s)), (X(0) + 6, Y(1.25 * s) + 7 * s)], w=2)
    line([(X(D) - 6, Y(0.75 * s) - 7 * s), (X(D), Y(0.75 * s)), (X(D) + 6, Y(0.75 * s) - 7 * s)], w=2)
label(X(0) + 12, 28, "f", "1", anchor="start")
text(X(0) + 27, 28, "= 100 mm", "start")
label(X(D) - 2, 50, "f", "2", anchor="start")
text(X(D) + 13, 50, "= −50 mm", "start")
label(X(xh) + 8, 28, "H", prime=True, color=RED, anchor="start")
out.append(f'<circle cx="{X(D + bfd):.1f}" cy="{Y(0):.1f}" r="4" fill="{INK}"/>')
label(X(D + bfd) + 10, Y(0) - 8, "F", prime=True, anchor="start")


def dim(xa, xb, y, s, color=INK):
    line([(xa, y), (xb, y)], color, 1)
    head((xa, y), (xb, y), color)
    head((xb, y), (xa, y), color)
    w = 7.6 * len(s) + 8
    out.append(f'<rect x="{(xa + xb) / 2 - w / 2:.1f}" y="{y - 9:.1f}" width="{w:.0f}" height="18" fill="#fff" '
               f'fill-opacity=".9"/>')
    text((xa + xb) / 2, y + 4.5, s, color=color)


dim(X(xh), X(D + bfd), 200, f"f = {f:.0f} mm", RED)
dim(X(0), X(D + bfd), 224, f"length {D + bfd:.0f} mm")
line([(X(D + bfd), Y(0) + 6), (X(D + bfd), 230)], w=0.8)
line([(X(0), Y(-1.25)), (X(0), 230)], w=0.8)
line([(X(xh), 178), (X(xh), 206)], RED, 0.8)

# --- Bottom: thick lens, same scale on both axes. ---
n, R, T = 1.5, 50.0, 20.0
P = (n - 1) / R
f = 1 / (2 * P - P * P * T / n)
inset = f * P * T / n                  # depth of each principal plane below its vertex
X = lambda x: 288 + 4.1 * x
Y = lambda h: 345 - 4.1 * h
sag = lambda h: R - sqrt(R * R - h * h)
line([(8, Y(0)), (W - 8, Y(0))], w=0.8)
A = 16.5
hs = [A * i / 12 for i in range(-12, 13)]
glass = [(X(sag(h)), Y(h)) for h in hs] + [(X(T - sag(h)), Y(h)) for h in reversed(hs)]
line(glass + glass[:1], INK, 1.6, fill="#2F5D7C", extra=' fill-opacity=".10"')
hin = 11.0
slope = hin / f
x = T                                  # where the outgoing ray, aimed from H' at height hin, leaves the glass
for _ in range(30):
    x = T - sag(hin - slope * (x - (T - inset)))
hout = hin - slope * (x - (T - inset))
ray = [(X(-68), Y(hin)), (X(sag(hin)), Y(hin)), (X(x), Y(hout)), (X(T - inset + f), Y(0)),
       (X(88), Y(-slope * (88 - (T - inset + f))))]
line(ray, BLUE, 2)
head(ray[0], ray[1], BLUE, 0.5)
head(ray[2], ray[3], BLUE, 0.55)
line([ray[1], (X(T - inset), Y(hin)), ray[2]], BLUE, 1.2, "3 3")
mir = [(X(T) - (px - X(0)), 2 * Y(0) - py) for px, py in ray][::-1]
line(mir, OCHRE, 2, "9 4")
head(mir[1], mir[2], OCHRE, 0.5)
head(mir[3], mir[4], OCHRE, 0.55)
line([mir[2], (X(inset), Y(-hin)), mir[3]], OCHRE, 1.2, "3 3")
for xp, pr, dx, an in ((inset, False, -5, "end"), (T - inset, True, 5, "start")):
    line([(X(xp), 268), (X(xp), 422)], RED, 1.6, "2 4")
    label(X(xp) + dx, 268, "H", prime=pr, color=RED, anchor=an)
for xp, pr, dx in ((inset - f, False, -6), (T - inset + f, True, 6)):
    out.append(f'<circle cx="{X(xp):.1f}" cy="{Y(0):.1f}" r="4" fill="{INK}"/>')
    label(X(xp) + dx, Y(0) - 10, "F", prime=pr)
dim(X(T - inset), X(T - inset + f), 424, f"f = {f:.1f} mm", RED)
dim(X(inset - f), X(inset), 424, f"f = {f:.1f} mm", RED)
save(W, H)
