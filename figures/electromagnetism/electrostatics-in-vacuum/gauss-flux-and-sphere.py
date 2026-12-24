"""Gauss's law: counting crossings of a closed surface, and the field of a charged sphere.

Left: a folded closed surface r(t) = R0 (1 + 0.42 cos 3t), rays from a charge inside it and from
a charge outside it. Crossings are found numerically: filled dots are outward, open dots inward,
and the script asserts that they sum to +1 per inner ray and 0 per outer ray.
Right: E(r) for a sphere charged uniformly in volume and for a charged shell.
Used by content/electromagnetism/electrostatics-in-vacuum/gauss-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/gauss-flux-and-sphere.py
"""
from math import atan2, cos, hypot, pi, sin, radians
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
CX, CY, R0 = 140, 172, 84             # centre and mean radius of the surface, pixels
INNER, OUTER = (84, 6), (178, 112)    # charges, relative to the centre, y upwards


def outside(x, y):
    """Positive outside the closed surface, negative inside."""
    return hypot(x, y) - R0 * (1 + 0.42 * cos(3 * atan2(y, x)))


def crossings(x0, y0, angle, length):
    """Crossings of the surface along a ray: (x, y, +1 outward / -1 inward)."""
    found, step = [], 0.25
    prev = outside(x0, y0)
    for i in range(1, int(length / step)):
        x, y = x0 + i * step * cos(angle), y0 + i * step * sin(angle)
        now = outside(x, y)
        if prev * now < 0:
            found.append((x, y, 1 if now > 0 else -1))
        prev = now
    return found


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def ray(origin, angle, length, color, dash, net):
    x0, y0 = origin
    cr = crossings(x0, y0, angle, length)
    assert sum(c[2] for c in cr) == net, (angle, cr)
    x1, y1 = CX + x0 + length * cos(angle), CY - y0 - length * sin(angle)
    ux, uy = cos(angle), -sin(angle)
    s = (f'<path d="M{CX + x0} {CY - y0}L{x1 - 8 * ux:.1f} {y1 - 8 * uy:.1f}" stroke="{color}" '
         f'stroke-width="1.4"{dash}/><polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * ux - 4 * uy:.1f},'
         f'{y1 - 9 * uy + 4 * ux:.1f} {x1 - 9 * ux + 4 * uy:.1f},{y1 - 9 * uy - 4 * ux:.1f}" fill="{color}"/>')
    for x, y, sign in cr:
        fill = color if sign > 0 else "#fff"
        s += (f'<circle cx="{CX + x:.1f}" cy="{CY - y:.1f}" r="4.2" fill="{fill}" '
              f'stroke="{color}" stroke-width="1.6"/>')
    return s


def charge(x, y, color):
    return (f'<circle cx="{CX + x}" cy="{CY - y}" r="10" fill="{color}"/>'
            f'<path d="M{CX + x - 5} {CY - y}h10m-5 -5v10" stroke="#fff" stroke-width="2"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
pts = []
for i in range(90):
    t = i * pi / 45
    r = R0 * (1 + 0.42 * cos(3 * t))
    pts.append(f"{CX + r * cos(t):.1f},{CY - r * sin(t):.1f}")
out.append(f'<polygon points="{" ".join(pts)}" fill="{INK}" fill-opacity="0.07" stroke="{INK}" stroke-width="2"/>')
for deg, length in ((8, 70), (52, 70), (95, 70), (130, 75), (180, 160), (222, 190), (265, 70), (308, 70)):
    out.append(ray(INNER, radians(deg), length, RED, "", 1))
for deg, length in ((193, 290), (207, 270)):
    out.append(ray(OUTER, radians(deg), length, BLUE, ' stroke-dasharray="6 4"', 0))
out += [charge(*INNER, RED), charge(*OUTER, BLUE)]
out.append(text(CX + OUTER[0], CY - OUTER[1] - 18, "outside: net 0", BLUE, "middle"))
out.append(text(CX + INNER[0] + 28, CY - INNER[1] + 78, "inside:", RED))
out.append(text(CX + INNER[0] + 28, CY - INNER[1] + 94, "net +1 per ray", RED))
out.append(f'<circle cx="60" cy="314" r="4.2" fill="{INK}" stroke="{INK}" stroke-width="1.6"/>'
           f'<circle cx="170" cy="314" r="4.2" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
out.append(text(70, 318.5, "leaves (+1)") + text(180, 318.5, "enters (−1)"))

# --- Right: E(r) ---
X0, X1, YB, YT = 432, 646, 270, 36


def px(u):
    return X0 + u / 3 * (X1 - X0)


def py(e):
    return YB - e / 1.15 * (YB - YT)


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(u):.1f} {YB}v4" for u in range(4))
           + "".join(f"M{X0} {py(e):.1f}h-4" for e in (0, .5, 1)) + f'" fill="none" stroke="{INK}"/>')
curve = " ".join(f"{px(1 + i / 15):.1f},{py((1 + i / 15) ** -2):.1f}" for i in range(31))
out.append(f'<polyline points="{px(0)},{py(0)} {curve}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
out.append(f'<path d="M{px(0)} {YB - 1.5}H{px(1):.1f}V{py(1):.1f}" fill="none" stroke="{BLUE}" '
           f'stroke-width="2.4" stroke-dasharray="6 4"/>')
out.append(text(px(0) + 6, py(0.84), "volume", RED) + text(px(1) + 7, py(0.04), "shell: zero inside", BLUE))
out.append(text(px(1.45), py(0.62), "both: 1 / r²"))
for u, s in enumerate(("0", "R", "2R", "3R")):
    out.append(text(px(u), YB + 18, s, anchor="middle"))
for e in (0, .5, 1):
    out.append(text(X0 - 8, py(e) + 4.5, f"{e:g}", anchor="end"))
out.append(text((X0 + X1) / 2, YB + 38, "distance from the centre, r", anchor="middle"))
out.append(f'<text transform="translate(392 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'field E, relative to the surface</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
