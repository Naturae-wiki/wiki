"""Thomson scattering: why light scattered at 90 degrees is polarized, and the angular distribution.

Left: an unpolarized beam travelling to the right moves the electron vertically and across the page;
only the second motion radiates towards an observer straight above. Right: differential cross section
over r_e^2 against the scattering angle for the two linear polarizations and for unpolarized light.
Used by content/electromagnetism/radiation/thomson-scattering.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/thomson-geometry-and-angles.py
"""
from math import cos, radians
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def across(x, y, color):
    """Oscillation perpendicular to the page: a dot in a circle."""
    out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{color}" stroke-width="2"/>'
               f'<circle cx="{x}" cy="{y}" r="2.8" fill="{color}"/>')


def head(x, y, dx, dy, color=INK):
    """Arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    out.append(f'<polygon points="{x},{y} {x - 10 * dx - 5 * dy},{y - 10 * dy + 5 * dx} '
               f'{x - 10 * dx + 5 * dy},{y - 10 * dy - 5 * dx}" fill="{color}"/>')


def swing(x, y, half, color):
    """Oscillation in the plane of the page: a vertical double arrow."""
    line(f"M{x} {y - half + 8}V{y + half - 8}", color, 2.4)
    head(x, y - half, 0, -1, color)
    head(x, y + half, 0, 1, color)


# --- Left: geometry ---
EX, EY = 185, 215
line(f"M20 {EY}H{EX - 30}")
head(EX - 22, EY, 1, 0)
line(f"M{EX + 22} {EY}H312")
head(320, EY, 1, 0)
line(f"M{EX} {EY - 42}V78")
head(EX, 68, 0, -1)
swing(58, EY, 28, RED)           # incident, in the plane of the page
across(100, EY, BLUE)                                        # incident, across the page
swing(EX, EY, 34, RED)          # motion of the electron
across(EX, EY, BLUE)
across(EX, 115, BLUE)                                        # scattered upwards
text(74, EY + 50, "incident light:")
text(74, EY + 67, "both polarizations")
text(EX + 12, EY + 50, "electron", "start")
text(258, EY - 12, "beam goes on")
text(EX, 58, "observer at 90°")
text(EX + 16, 112, "only motion across", "start")
text(EX + 16, 129, "the page is seen", "start")
text(170, 20, "scattering at a right angle")

# --- Right: graph ---
X0, X1, Y0, Y1 = 420, 670, 270, 60


def px(d):
    return X0 + d / 180 * (X1 - X0)


def py(v):
    return Y0 - v * (Y0 - Y1)


line(f"M{X0} {Y1 - 8}V{Y0}H{X1}" + "".join(f"M{px(d):.1f} {Y0}v5" for d in range(0, 181, 45))
     + "".join(f"M{X0} {py(v):.1f}h-5" for v in (0, .5, 1)), w=1.4)
for d in range(0, 181, 45):
    text(px(d), Y0 + 20, f"{d}°")
for v in (0, .5, 1):
    text(X0 - 9, py(v) + 5, f"{v:g}", "end")
text((X0 + X1) / 2, Y0 + 42, "scattering angle θ")
text(545, 20, "dσ/dΩ / (classical electron radius)²")
for f, col, dash in ((lambda c: 1, BLUE, "8 5"), (lambda c: c * c, RED, "2 4"),
                     (lambda c: (1 + c * c) / 2, INK, "")):
    pts = "L".join(f"{px(d):.1f} {py(f(cos(radians(d)))):.1f}" for d in range(0, 181, 5))
    line("M" + pts, col, 2.4, f'stroke-dasharray="{dash}"')
text(px(90), py(1) - 8, "perpendicular", color=BLUE)
text(px(90), py(.5) - 38, "unpolarized")
text(px(90), py(.5) + 32, "in the", color=RED)
text(px(90), py(.5) + 49, "plane", color=RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
