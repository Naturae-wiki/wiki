"""Spin precession about z in the two pictures, seen from the +z axis at omega t = 60 degrees.

Left (Schrodinger): the spin direction <sigma> turns by +60 degrees, the measured axes x and y stay.
Right (Heisenberg): the spin direction stays, the axes that sigma_x(t) and sigma_y(t) refer to
turn by -60 degrees. The projection of the spin on the x axis is cos 60 = 0.5 in both.
Used by content/quantum-mechanics/postulates-and-formalism/schrodinger-and-heisenberg-pictures.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/two-pictures-spin.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, R, CY = 720, 350, 112, 180
TH = pi / 3


def text(x, y, s, colour=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def ray(cx, r, a, colour, width, dash="", r0=0.0):
    """Arrow from radius r0 to radius r at angle a (anticlockwise from the right)."""
    x, y = cx + r * cos(a), CY - r * sin(a)
    head = " ".join(f"{x - 11 * cos(a + s):.1f},{y + 11 * sin(a + s):.1f}" for s in (0.4, -0.4))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{cx + r0 * cos(a):.1f} {CY - r0 * sin(a):.1f}L{x - 6 * cos(a):.1f} {y + 6 * sin(a):.1f}" '
            f'stroke="{colour}" stroke-width="{width}"{d}/><polygon points="{x:.1f},{y:.1f} {head}" fill="{colour}"/>')


def arc(cx, r, a, b, colour):
    """Arc from angle a to angle b with an arrowhead at b."""
    n = 16
    pts = " ".join(f"{cx + r * cos(a + (b - a) * i / n):.1f},{CY - r * sin(a + (b - a) * i / n):.1f}" for i in range(n + 1))
    s = 1 if b > a else -1
    x, y = cx + r * cos(b), CY - r * sin(b)
    t = b + s * pi / 2 - s * 0.12                 # direction of travel at the end
    head = " ".join(f"{x - 9 * cos(t + q):.1f},{y + 9 * sin(t + q):.1f}" for q in (0.45, -0.45))
    return (f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="1.5"/>'
            f'<polygon points="{x:.1f},{y:.1f} {head}" fill="{colour}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']
for cx, title, spin, axes in ((175, "Schrödinger picture: the state turns", TH, 0.0),
                              (535, "Heisenberg picture: the operators turn", 0.0, -TH)):
    out.append(text(cx, 22, title, size=14))
    out.append(f'<circle cx="{cx}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-opacity="0.35"/>')
    if axes:                                       # where the axes were at t = 0
        out.append(f'<path d="M{cx} {CY}V{CY - R - 22}" stroke="{BLUE}" stroke-opacity="0.6" stroke-dasharray="2 4"/>')
    else:
        out.append(f'<path d="M{cx} {CY}H{cx + R}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="2 4"/>')
    out.append(ray(cx, R + 28, axes, BLUE, 1.6, "7 4"))
    out.append(ray(cx, R + 28, axes + pi / 2, BLUE, 1.6, "7 4"))
    out.append(ray(cx, R, spin, RED, 3))
    # projection of the spin on the x axis
    px, py = cx + R * 0.5 * cos(axes), CY - R * 0.5 * sin(axes)
    out.append(f'<path d="M{cx + R * cos(spin):.1f} {CY - R * sin(spin):.1f}L{px:.1f} {py:.1f}" '
               f'stroke="{INK}" stroke-dasharray="3 3"/>')
    out.append(f'<path d="M{cx} {CY}L{px:.1f} {py:.1f}" stroke="{GREEN}" stroke-width="5"/>')
    out.append(arc(cx, 26, 0, TH if spin else -TH, INK))
S = 175
out += [text(S + R + 34, CY + 5, "x", BLUE, "start", 15), text(S - 12, CY - R - 20, "y", BLUE, size=15),
        text(S + 66, CY - R + 2, "spin", RED, "start"), text(S + 28, CY + 20, "0.5", GREEN),
        text(S + 27, CY - 12, 'ωt', INK, "start"),
        text(S + R - 4, CY + 20, "spin at 0", RED, "end", 11)]
S = 535
ax, ay = S + (R + 28) * cos(TH), CY + (R + 28) * sin(TH)
out += [text(ax + 8, ay + 12, 'x axis of X(t)', BLUE, "middle"),
        text(S + (R + 28) * cos(pi / 6) + 4, CY - (R + 28) * sin(pi / 6) - 8, 'y', BLUE, "start", 15),
        text(S - 8, CY - R - 12, 'y axis at 0', BLUE, "end", 11),
        text(S + R + 6, CY + 5, "spin", RED, "start"), text(S + 4, CY + 40, "0.5", GREEN, "end"),
        text(S + 38, CY + 26, 'ωt', INK, "start")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
