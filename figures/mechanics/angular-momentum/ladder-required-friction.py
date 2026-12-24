"""Friction a ladder needs at its foot, against the position of the climber.

Uniform 12 kg ladder, 75 kg climber, frictionless wall. Torques about the foot give the smallest
static friction coefficient mu = (m/2 + s M) / ((m + M) tan(theta)), with s the fraction of the
length climbed. One curve for each of three angles with the floor.
Used by content/mechanics/angular-momentum/static-equilibrium.md.
Run: python figures/mechanics/angular-momentum/ladder-required-friction.py
"""
from math import hypot, radians, tan
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.0, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, w=2.0):
    """Straight arrow in pixel coordinates."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    return (line(x1, y1, bx, by, color, w)
            + f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
              f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def save(width, height, body):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" '
            f'font-size="12" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *body, "</svg>"]) + "\n",
                                                  encoding="utf-8")


LADDER, CLIMBER = 12.0, 75.0      # masses in kg
MU = 0.40                        # friction coefficient available
CURVES = [(60, RED, ""), (70, OCHRE, "9 4"), (75, BLUE, "2 3")]


def needed(s, deg):
    return (LADDER / 2 + s * CLIMBER) / ((LADDER + CLIMBER) * tan(radians(deg)))


def px(s):
    return 72 + 430 * s


def py(mu):
    return 250 - mu / 0.6 * 225


out = [f'<rect x="{px(0)}" y="{py(0.6):.1f}" width="430" height="{py(MU) - py(0.6):.1f}" '
       f'fill="{INK}" fill-opacity="0.07"/>']
out.append(f'<path d="M{px(0)} {py(0.6):.1f}V{py(0)}H{px(1)}" stroke="{INK}"/>')
for i in range(5):
    s = i / 4
    out.append(line(px(s), py(0), px(s), py(0) + 4) + text(px(s), py(0) + 18, f"{s:g}", "middle"))
for i in range(7):
    out.append(line(px(0) - 4, py(i / 10), px(0), py(i / 10))
               + text(px(0) - 8, py(i / 10) + 4, f"{i / 10:.1f}", "end"))
out.append(line(px(0), py(MU), px(1), py(MU), INK, 1.5))
for deg, color, dash in CURVES:
    out.append(line(px(0), py(needed(0, deg)), px(1), py(needed(1, deg)), color, 2.5, dash))
    out.append(text(px(1) + 8, py(needed(1, deg)) + 4, f'{it("θ")} = {deg}°', color=color))
s = (MU * (LADDER + CLIMBER) * tan(radians(60)) - LADDER / 2) / CLIMBER
print(f"slips at s = {s:.3f} for 60 degrees")
out.append(line(px(s), py(MU), px(s), py(0), INK, 1, "3 3"))
out.append(f'<circle cx="{px(s):.1f}" cy="{py(MU):.1f}" r="5" fill="{RED}"/>')
out.append(text(px(0) + 10, py(0.5) + 4, "foot slips: more friction needed than available"))
out.append(text(px(0) + 10, py(MU) + 16, f'available: {it("μ")} = 0.40'))
out.append(text(px(s) - 6, py(0.03), f'{it("s")} = {s:.2f}', "end"))
out.append(text(px(0.5), 288, f'fraction {it("s")} of the ladder climbed', "middle"))
out.append(f'<text transform="translate(24 138) rotate(-90)" text-anchor="middle" fill="{INK}">'
           f'friction coefficient needed</text>')
save(660, 300, out)
