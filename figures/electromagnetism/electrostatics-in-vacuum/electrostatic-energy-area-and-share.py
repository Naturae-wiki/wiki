"""Energy of a charged capacitor as an area, and where the field energy of a charged sphere sits.

Left: potential difference q/C against the charge q moved so far; the shaded area is Q dphi / 2.
Right: fraction of the total field energy found within a distance r of the centre, for charge Q
on the surface of a sphere of radius R (1 - R/r outside, none inside) and for the same charge
spread through its volume (r^5/6R^5 inside, 1 - 5R/6r outside).
Used by content/electromagnetism/electrostatics-in-vacuum/electrostatic-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/electrostatic-energy-area-and-share.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=14, italic=False):
    slant = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += ' fill-opacity="0.15"' if fill != "none" else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def poly(points, close="", **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + close, **kw)


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


# --- Left: charging a capacitor ---
X0, Y0, SX, SY = 60, 240, 210, 170
poly([(X0, Y0), (X0 + SX, Y0 - SY), (X0 + SX, Y0)], "z", color="none", fill=BLUE)
Q0 = 0.6                                     # charge already moved
xq, w = X0 + Q0 * SX, 12
path(f"M{xq} {Y0}V{Y0 - Q0 * SY:.0f}H{xq + w}V{Y0}z", RED, 1.5, "", RED)
path(f"M{X0} 45V{Y0}H{X0 + SX + 30}")
poly([(X0, Y0), (X0 + SX, Y0 - SY)], color=BLUE, width=2.4)
path(f"M{X0} {Y0 - SY}H{X0 + SX}V{Y0}", INK, 1, "4 4")
text(X0 + SX, Y0 + 19, "Q", italic=True)
text(X0 - 8, Y0 - SY + 5, "Δφ", "end", italic=True)
text(xq + w / 2, Y0 + 19, "dq", color=RED, italic=True)
text(X0 + 0.36 * SX, Y0 - 0.72 * SY, "slope 1/C", color=BLUE)
text(X0 + SX / 2, Y0 + 44, "charge moved so far, q")
text(X0 + SX / 2 + 8, 22, "Work of charging = shaded area")

# --- Right: energy within a radius ---
X1, SX, SY, RM = 395, 60, 180, 4.0


def ball(r):
    """Fraction of the energy within r (in units of R), charge spread through the volume."""
    return r**5 / 6 if r < 1 else 1 - 5 / (6 * r)


def shell(r):
    """The same with all the charge on the surface."""
    return 0 if r < 1 else 1 - 1 / r


path(f"M{X1} {Y0}V{Y0 - SY}H{X1 + SX}V{Y0}z", "none", 0, "", RED)
path(f"M{X1} 45V{Y0}H{X1 + RM * SX + 8:.0f}" + "".join(f"M{X1 + k * SX} {Y0}v4" for k in range(5))
     + "".join(f"M{X1} {Y0 - f * SY:.0f}h-4" for f in (0, 0.5, 1)))
path(f"M{X1} {Y0 - SY}H{X1 + RM * SX:.0f}", INK, 1, "2 4")
for f, color, dash in ((ball, BLUE, ""), (shell, RED, "7 4")):
    poly([(X1 + SX * r, Y0 - SY * f(r)) for r in [i / 20 for i in range(81)]], color=color, width=2.4, dash=dash)
for k in range(5):
    text(X1 + k * SX, Y0 + 19, str(k), size=13)
for f, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    text(X1 - 8, Y0 - f * SY + 5, s, "end", size=13)
text(X1 + SX / 2, 54, "sphere", color=RED)
text(X1 + 1.55 * SX, Y0 - 0.66 * SY, "volume", "end", BLUE)
text(X1 + 2.2 * SX, Y0 - 0.4 * SY, "surface", "start", RED)
text(X1 + 2 * SX, Y0 + 44, "distance from the centre, r/R")
text(X1 + 2 * SX - 10, 22, "Share of the field energy within r")
write(660, 295)
