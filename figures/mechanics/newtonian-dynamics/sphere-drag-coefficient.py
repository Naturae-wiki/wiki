"""Drag coefficient of a smooth sphere against the Reynolds number, on logarithmic axes.

The curve is the empirical Clift-Gauvin fit, good up to Re = 2e5; the dashed line is Stokes' law, 24/Re.

Used by content/mechanics/newtonian-dynamics/drag-forces.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/sphere-drag-coefficient.py
"""
from math import hypot, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
FILL = "#e8e2d8"
W, H = 660, 340
X0, X1, Y0, Y1 = 62, 645, 288, 30       # plot frame
RE_LO, RE_HI = -2, 6                    # powers of ten on the horizontal axis
C_LO, C_HI = -1, 3.5                    # powers of ten on the vertical axis


def cd(re):
    """Clift-Gauvin fit for a smooth sphere, Re <= 2e5."""
    return 24 / re * (1 + 0.152 * re**0.677) + 0.417 / (1 + 5070 * re**-0.94)


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Small lowered index."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def line(x1, y1, x2, y2, color=INK, width=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{d}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.4, dash=""):
    """Arrow whose tip is exactly at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    h = min(9, 0.6 * n)
    bx, by = x2 - h * ux, y2 - h * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} "
            f"{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}")
    return line(x1, y1, bx, by, color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def rect(x, y, w, h, fill=FILL, stroke=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}"/>'


def poly(pts, color, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def px(re):
    return X0 + (log10(re) - RE_LO) / (RE_HI - RE_LO) * (X1 - X0)


def py(c):
    return Y0 - (log10(c) - C_LO) / (C_HI - C_LO) * (Y0 - Y1)


def power(k):
    return f'10<tspan font-size="9" dy="-5">{str(k).replace("-", "−")}</tspan>'


out.append(f'<rect x="{X0}" y="{Y1}" width="{px(1) - X0:.1f}" height="{Y0 - Y1}" fill="{BLUE}" opacity="0.10"/>')
out.append(f'<rect x="{px(1e3):.1f}" y="{Y1}" width="{px(2e5) - px(1e3):.1f}" height="{Y0 - Y1}" fill="{RED}" opacity="0.10"/>')
out.append(line(X0, Y1, X0, Y0) + line(X0, Y0, X1, Y0))
for k in range(RE_LO, RE_HI + 1):
    out.append(line(px(10**k), Y0, px(10**k), Y0 + 4) + text(px(10**k) - 9, Y0 + 19, power(k)))
for k in range(-1, 4):
    out.append(line(X0, py(10**k), X0 - 4, py(10**k)) + text(X0 - 33, py(10**k) + 5, power(k)))
out.append(text((X0 + X1) / 2, Y0 + 42, f'Reynolds number Re = {it("ρvd")} / {it("η")}', INK, "middle"))
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle" fill="{INK}">drag coefficient of a sphere</text>')
out.append(line(px(0.01), py(2400), px(240), py(0.1), INK, 1.4, "6 4"))
out.append(poly([(px(r), py(cd(r))) for r in [10 ** (i / 6) for i in range(-12, 32)] + [2e5]], RED, 2.6))
out.append(text((X0 + px(1)) / 2, Y1 - 8, "viscous: force ∝ speed", BLUE, "middle"))
out.append(text((px(1e3) + px(2e5)) / 2, Y1 - 8, "inertial: force ∝ speed²", RED, "middle"))
out.append(text((px(1) + px(1e3)) / 2, Y1 - 8, "in between", INK, "middle"))
out.append(text(px(40), py(0.16), "Stokes: 24 / Re", INK, "end"))
# Three spheres in air (density 1.2 kg/m3, viscosity 1.8e-5 Pa s): label, Re, marker
for label, note, re, dx, dy, a in (("cloud droplet", "20 µm across, 1.2 cm/s", 0.016, 22, -4, "start"),
                                   ("raindrop", "2 mm across, 6.5 m/s", 867, 0, -34, "middle"),
                                   ("smooth ball", "6 cm across, 10 m/s", 4.0e4, 30, -34, "middle")):
    x, y = px(re), py(cd(re))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>')
    out.append(text(x + dx, y + dy, label, INK, a) + text(x + dx, y + dy + 14, note, INK, a, ' font-size="11"'))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
