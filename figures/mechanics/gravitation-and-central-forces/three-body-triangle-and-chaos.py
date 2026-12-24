"""Left: Lagrange's triangular solution for masses 1, 2 and 3. Right: three bodies of mass 3, 4 and 5
released from rest at the corners of a 3-4-5 triangle; distance between the positions of the
lightest one in two runs whose starting points differ by 1e-3 or 1e-6 (units with G = 1).
Integrated with an adaptive Dormand-Prince 5(4) method; takes some tens of seconds.
Used by content/mechanics/gravitation-and-central-forces/three-body-problem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/three-body-triangle-and-chaos.py
"""
from math import atan2, cos, degrees, exp, hypot, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def svg(w, h):
    """Wrap everything drawn so far and write it next to this script."""
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            f'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def poly(pts, color=INK, width=2, dash="", close=False):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else ""), color, width, dash)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    a = atan2(y1 - y0, x1 - x0)
    path(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * cos(a):.1f} {y1 - 7 * sin(a):.1f}", color, width, dash)
    tips = [(x1, y1)] + [(x1 - 10 * cos(a + s), y1 - 10 * sin(a + s)) for s in (0.4, -0.4)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in tips) + f'" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{turn}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    return f'{it(s)}<tspan dy="3" font-size="11">{i}</tspan><tspan dy="-3">\u200b</tspan>'


# --- Left ---
CX, CY, SIDE = 150, 165, 130
MASS = (1.0, 2.0, 3.0)
corners = [(0.0, 0.0), (SIDE, 0.0), (SIDE / 2, SIDE * sqrt(3) / 2)]
gx = sum(m * c[0] for m, c in zip(MASS, corners)) / 6
gy = sum(m * c[1] for m, c in zip(MASS, corners)) / 6
rel = [(x - gx, y - gy) for x, y in corners]
STYLE = ((BLUE, "", 7), (OCHRE, "7 4", 9), (RED, "2 3", 11))


def turned(k):
    a = radians(k)
    return [(CX + x * cos(a) - y * sin(a), CY - x * sin(a) - y * cos(a)) for x, y in rel]


for (x, y), (color, dash, _) in zip(rel, STYLE):
    r = hypot(x, y)
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{r:.1f}" fill="none" stroke="{color}" stroke-width="1.3"{dashes}/>')
poly(turned(75), INK, 0.8, "3 4", True)
poly(turned(0), INK, 1.4, "", True)
for (x, y), (color, _, size), m in zip(turned(0), STYLE, (1, 2, 3)):
    dot(x, y, size, color)
    out.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" fill="#fff" text-anchor="middle" font-size="11">{m}</text>')
for (x, y), (color, _, size) in zip(turned(75), STYLE):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size - 2}" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
path(f"M{CX - 4} {CY}h8M{CX} {CY - 4}v8", INK, 1.4)
text(CX, 30, "equilateral triangle, masses 1 : 2 : 3", anchor="middle")
text(CX, 292, "dashed triangle: 75° later", anchor="middle", size=11)

# --- Right ---
M = (3.0, 4.0, 5.0)
C = [[], [1 / 5], [3 / 40, 9 / 40], [44 / 45, -56 / 15, 32 / 9],
     [19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729],
     [9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656],
     [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84]]
ERR = [71 / 57600, 0, -71 / 16695, 71 / 1920, -17253 / 339200, 22 / 525, -1 / 40]


def deriv(y):
    a = [0.0] * 6
    for i, j in ((0, 1), (0, 2), (1, 2)):
        dx, dy = y[2 * j] - y[2 * i], y[2 * j + 1] - y[2 * i + 1]
        q = (dx * dx + dy * dy) ** -1.5
        a[2 * i] += M[j] * dx * q
        a[2 * i + 1] += M[j] * dy * q
        a[2 * j] -= M[i] * dx * q
        a[2 * j + 1] -= M[i] * dy * q
    return y[6:] + a


def run(shift, times, tol=1e-12):
    """Positions of the lightest body at the given times."""
    y = [1.0 + shift, 3.0, -2.0, -1.0, 1.0, -1.0] + [0.0] * 6
    t, h, k1, res = 0.0, 1e-3, deriv(y), []
    for goal in times:
        while t < goal:
            step = min(h, goal - t)
            ks = [k1]
            for row in C[1:]:
                z = [yi + step * sum(c * k[n] for c, k in zip(row, ks)) for n, yi in enumerate(y)]
                ks.append(deriv(z))
            err = max(abs(step * sum(e * k[n] for e, k in zip(ERR, ks))) for n in range(12)) / tol
            if err <= 1:
                t, y, k1 = (goal if step < h else t + step), z, ks[-1]
            if err > 1 or step == h:
                h = step * min(4, max(0.2, 0.9 * (err + 1e-9) ** -0.2))
        res.append((y[0], y[1]))
    return res


TIMES = [i * 0.75 for i in range(94)]
ref = run(0, TIMES)


def qx(t):
    return 385 + t / 70 * 255


def qy(d):
    return 262 - (log10(d) + 8) * 22


path("M385 40V262H645", INK)
for t in range(0, 71, 10):
    path(f"M{qx(t):.1f} 262v4")
    text(qx(t), 279, t, anchor="middle")
for e in range(-8, 3, 2):
    path(f"M385 {qy(10.0 ** e):.1f}h-4")
    s = "1" if e == 0 else f'10<tspan dy="-4" font-size="11">{str(e).replace("-", "−")}</tspan>'
    text(377, qy(10.0 ** e) + 4, s, anchor="end")
for shift, color, dash in ((1e-3, RED, "6 3"), (1e-6, BLUE, "")):
    other = run(shift, TIMES)
    d = [hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(ref, other)]
    print(shift, [f"{t:g}:{v:.2g}" for t, v in list(zip(TIMES, d))[::8]])
    poly([(qx(t), qy(v)) for t, v in zip(TIMES, d)], color, 1.8, dash)
text(qx(3), qy(1e-3) - 14, "shift 0.001", RED)
text(qx(3), qy(1e-6) - 14, "shift 0.000001", BLUE)
text(333, 151, "distance between the two runs", anchor="middle", rot=-90)
text(qx(35), 297, "time", anchor="middle")
text(qx(35), 30, "3-4-5 problem, two nearly equal starts", anchor="middle")
svg(660, 305)
