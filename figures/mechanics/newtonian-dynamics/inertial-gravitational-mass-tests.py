"""Left: gravity and centrifugal force on a body hanging at latitude 45 degrees (centrifugal force
enlarged). Right: sensitivity of tests of the proportionality of the two masses, by year.
Dates and sensitivities from the table in Wikipedia, 'Equivalence principle'; the last two points are
the uncertainties of the published results (Schlamminger et al. 2008, MICROSCOPE final result 2022).
Used by content/mechanics/newtonian-dynamics/inertial-and-gravitational-mass.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/inertial-gravitational-mass-tests.py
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


CX, CY, R, LAT = 78, 235, 150, radians(45)
poly([(CX + R * cos(radians(a)), CY - R * sin(radians(a))) for a in range(-8, 99, 3)], INK, 1.6)
path(f"M{CX} {CY + 15}V60", INK, 1, "8 3 2 3")
path(f"M{CX - 40} {CY}H{CX + R + 12}", INK, 0.8, "3 4")
bx, by = CX + (R + 32) * cos(LAT), CY - (R + 32) * sin(LAT)
G, C = 104, 42
gx, gy = bx - G * cos(LAT), by + G * sin(LAT)
arrow(bx, by, gx, gy, BLUE, 2.4)
arrow(bx, by, bx + C, by, RED, 2.4, "6 3")
path(f"M{gx:.1f} {gy:.1f}h{C}L{bx + C:.1f} {by:.1f}", INK, 0.8, "2 3")
arrow(bx, by, gx + C, gy, INK, 2)
dot(bx, by, 6, INK)
text(gx - 10, gy - 14, f"{sub('m', 'g')} {sub('g', 0)}", BLUE, anchor="end")
text(bx + C + 5, by - 8, f"{sub('m', 'i')} {it('ω')}²{it('R')} cos {it('λ')}", RED, anchor="middle")
text(228, 150, "resultant:", size=11)
text(228, 164, "plumb line", size=11)
text(CX + 44, CY - 12, it("λ"))
poly([(CX + 38 * cos(radians(a)), CY - 38 * sin(radians(a))) for a in range(0, 46, 5)], INK, 1)
text(CX - 6, 52, "axis", size=11, anchor="middle")
text(CX + R + 16, CY + 4, "equator", size=11)
path(f"M{CX} {CY}L{gx:.1f} {gy:.1f}", BLUE, 0.7, "2 4")

DATA = [(1686, 1e-3, "Newton", 9, 1, "p"), (1832, 2e-5, "Bessel", 9, 1, "p"),
        (1922, 2e-9, "Eötvös", -10, 4, "t"), (1964, 3e-11, "Roll, Krotkov, Dicke", -10, 4, "t"),
        (2008, 2e-13, "Schlamminger et al.", -10, 4, "t"), (2022, 3e-15, "MICROSCOPE", -10, 4, "s")]


def qx(y):
    return 395 + (y - 1680) / 350 * 245


def qy(e):
    return 262 + (log10(e) + 16) * -14.6


path(f"M395 40V{qy(1e-16):.0f}H645", INK)
for e in range(-16, 0, 2):
    path(f"M395 {qy(10.0 ** e):.1f}h-4")
    text(387, qy(10.0 ** e) + 4, f'10<tspan dy="-4" font-size="11">−{-e}</tspan>', anchor="end")
for y in (1700, 1800, 1900, 2000):
    path(f"M{qx(y):.1f} 262v4")
    text(qx(y), 279, y, anchor="middle")
for y, e, name, dx, dy, kind in DATA:
    x, v = qx(y), qy(e)
    if kind == "p":
        dot(x, v, 5, OCHRE)
    elif kind == "t":
        out.append(f'<rect x="{x - 4.5:.1f}" y="{v - 4.5:.1f}" width="9" height="9" fill="{BLUE}"/>')
    else:
        out.append(f'<polygon points="{x:.1f},{v - 6:.1f} {x - 6:.1f},{v + 5:.1f} {x + 6:.1f},{v + 5:.1f}" fill="{RED}"/>')
    text(x + dx, v + dy + 3 * (dx > 0), name, anchor="start" if dx > 0 else "end", size=11)
dot(520, 48, 5, OCHRE)
text(530, 52, "pendulum", size=11)
out.append(f'<rect x="515.5" y="59.5" width="9" height="9" fill="{BLUE}"/>')
text(530, 68, "torsion balance", size=11)
out.append(f'<polygon points="520,74 514,85 526,85" fill="{RED}"/>')
text(530, 84, "satellite", size=11)
text(341, 155, "difference still allowed", anchor="middle", rot=-90)
text(520, 297, "year", anchor="middle")
svg(660, 305)
