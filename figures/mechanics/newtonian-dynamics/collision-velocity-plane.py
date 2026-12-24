"""All outcomes of a head-on collision in the plane of the final velocities.

A 2 kg body at 3 m/s meets a 1 kg body at rest. Momentum conservation confines the outcome to a
straight line; kinetic energy conservation to an ellipse. They meet at the elastic outcome.
Used by content/mechanics/newtonian-dynamics/collisions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/collision-velocity-plane.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 380


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript; the next text returns to the baseline with up()."""
    return f'<tspan dy="3" font-size="10">{s}</tspan>'


def up(s):
    return f'<tspan dy="-3">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color, width=2.2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 8 * cos(a), y1 - 8 * sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = " ".join(f"{px:.1f},{py:.1f}" for px, py in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}/><polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="none">']
M1, M2, V1, V2 = 2.0, 1.0, 3.0, 0.0
P = M1 * V1 + M2 * V2
K0 = M1 * V1 ** 2 / 2 + M2 * V2 ** 2 / 2
VCM = P / (M1 + M2)
KCM = (M1 + M2) * VCM ** 2 / 2
VE = 2 * VCM - V1, 2 * VCM - V2                       # elastic outcome
S = 62


def pix(a, b):
    return 62 + S * (a + 0.4), 326 - S * (b + 0.0)


def ellipse(k, style, n=40):
    """Arc of constant kinetic energy k in the part of the plane that is drawn."""
    a, b = sqrt(2 * k / M1), sqrt(2 * k / M2)
    pts = [(a * cos(t), b * sin(t)) for t in (pi * 0.55 * i / n for i in range(n + 1))]
    p = " ".join("%.1f,%.1f" % pix(*q) for q in pts if q[0] >= -0.4)
    return f'<polyline points="{p}" {style}/>'


def line(a, b, style):
    (x0, y0), (x1, y1) = pix(*a), pix(*b)
    return f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" {style}/>'


def on_line(v1):
    return v1, (P - M1 * v1) / M2


d = "M%.1f %.1fV%.1fH%.1f" % (pix(-0.4, 5)[0], pix(0, 5)[1], pix(0, 0)[1], pix(4.2, 0)[0])
d += "".join("M%.1f %.1fv4" % pix(k, 0) for k in range(5))
d += "".join("M%.1f %.1fh-4" % pix(-0.4, k) for k in range(6))
out.append(f'<path d="{d}" stroke="{INK}"/>')
for k in range(5):
    out.append(text(pix(k, 0)[0], 343, k, anchor="middle"))
for k in range(6):
    out.append(text(55, pix(0, k)[1] + 4, k, anchor="end"))
v1p, v2p = it("v") + sub(1) + up("′"), it("v") + sub(2) + up("′")
out.append(text(pix(1.9, 0)[0], 364, "final velocity of body 1, " + v1p + " (m/s)", anchor="middle"))
out.append(text(0, 0, "final velocity of body 2, " + v2p + " (m/s)", anchor="middle",
                extra=' transform="translate(20 171) rotate(-90)"'))

out.append(ellipse(K0, f'stroke="{RED}" stroke-width="2"'))
out.append(ellipse(KCM, f'stroke="{RED}" stroke-width="1.5" stroke-dasharray="3 3"'))
out.append(line((0, 0), (4.1, 4.1), f'stroke="{INK}" stroke-width="1" stroke-dasharray="8 4"'))
out.append(line(on_line(0.5), on_line(3), f'stroke="{BLUE}" stroke-width="1.6"'))
out.append(line(VE, (VCM, VCM), f'stroke="{BLUE}" stroke-width="6" stroke-opacity="0.55"'))
(xb, yb), (xe, ye), (xs, ys) = pix(V1, V2), pix(*VE), pix(VCM, VCM)
out.append(f'<rect x="{xb - 6:.1f}" y="{yb - 6:.1f}" width="12" height="12" fill="{INK}"/>'
           f'<circle cx="{xe:.1f}" cy="{ye:.1f}" r="6.5" fill="{RED}"/>'
           f'<path d="M{xs:.1f} {ys - 8:.1f}l8 14h-16z" fill="{GREEN}"/>')
out.append(text(xb + 10, yb - 10, "before (3, 0)"))
out.append(text(pix(2.95, 0)[0], pix(0, 2.55)[1], "bodies move together:", INK))
out.append(text(pix(2.95, 0)[0], pix(0, 2.55)[1] + 15, v1p + " = " + v2p, INK))

# Key on the right.
X = 372
key = [
    (f'<path d="M{X} 0h28" stroke="{BLUE}" stroke-width="1.6"/>', "momentum conserved: 2" + v1p + " + " + v2p + " = 6"),
    (f'<path d="M{X} 0h28" stroke="{RED}" stroke-width="2"/>', f"kinetic energy {K0:g} J, as before"),
    (f'<path d="M{X} 0h28" stroke="{RED}" stroke-width="1.5" stroke-dasharray="3 3"/>', f"kinetic energy {KCM:g} J, the least possible"),
    (f'<circle cx="{X + 14}" cy="0" r="6.5" fill="{RED}"/>', f"elastic ({VE[0]:g}, {VE[1]:g})"),
    (f'<path d="M{X} 0h28" stroke="{BLUE}" stroke-width="6" stroke-opacity="0.55"/>', "inelastic, energy between 6 and 9 J"),
    (f'<path d="M{X + 14} -8l8 14h-16z" fill="{GREEN}"/>', f"perfectly inelastic ({VCM:g}, {VCM:g})"),
]
for k, (mark, label) in enumerate(key):
    y = 34 + 23 * k
    out.append(f'<g transform="translate(0 {y})">{mark}</g>')
    out.append(text(X + 38, y + 4, label))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
