"""Left: Lennard-Jones potential of two argon atoms, epsilon / k_B = 120 K, sigma = 0.34 nm.
Right: measured compressibility factor of air against pressure at three temperatures (values from
the table in Wikipedia, "Compressibility factor").
Used by content/thermodynamics/thermodynamic-phase-transitions/real-gases.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/lennard-jones-and-measured-z.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def curve(points, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * v:.1f} {by + 3.5 * u:.1f}'
               f'L{bx + 3.5 * v:.1f} {by - 3.5 * u:.1f}Z" fill="{color}"/>')


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def vtext(x, y, s):
    """Text turned a quarter turn, for vertical axes."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


X0, X1, Y0, Y1 = 62, 300, 262, 30


def lj(r):
    """Potential energy in units of k_B, that is in kelvin; r in nm."""
    s = (0.34 / r) ** 6
    return 4 * 120 * (s * s - s)


def px(r):
    return X0 + (r - 0.3) / 0.6 * (X1 - X0)


def py(u):
    return Y0 - (u + 150) / 350 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(r / 10):.1f} {Y0}v4" for r in range(3, 10))
     + "".join(f"M{X0} {py(u):.1f}h-4" for u in (-100, 0, 100, 200)))
path(f"M{X0} {py(0):.1f}H{X1}", INK, 1, "2 3")
rs = [0.3275 + 0.004 * i for i in range(30)] + [0.45 + 0.025 * i for i in range(19)]
curve([(px(r), py(lj(r))) for r in rs], INK, 2.4)
rm = 0.34 * 2 ** (1 / 6)
dot(px(0.34), py(0), 4.5, RED)
dot(px(rm), py(-120), 4.5, BLUE)
path(f"M{px(rm):.1f} {py(0):.1f}V{py(-120) - 5:.1f}", BLUE, 1.5, "4 3")
text(px(0.348), py(0) - 8, it("σ"), "start", RED)
text(px(rm) + 6, py(-45), it("ε"), "start", BLUE)
text(px(0.355), py(140), "steep repulsion:", "start", RED)
text(px(0.355), py(140) + 16, "atoms have a size", "start", RED)
text(px(0.50), py(-82), "weak attraction:", "start", BLUE)
text(px(0.50), py(-82) + 16, "atoms pull together", "start", BLUE)
for r in range(3, 10):
    text(px(r / 10), Y0 + 17, f"{r / 10:g}", "middle")
for u in (-100, 0, 100, 200):
    text(X0 - 8, py(u) + 4, str(u).replace("-", "−"), "end")
text((X0 + X1) / 2, Y0 + 38, f'distance {it("r")} (nm)', "middle")
vtext(18, 146, f'{it("u")} / {it("k")}<tspan font-size="9" dy="3">B</tspan><tspan dy="-3"> (K)</tspan>')

P = (1, 5, 10, 20, 40, 60, 80, 100, 150, 200, 250, 300, 400, 500)
Z = {200: (.9978, .9886, .9767, .9539, .9100, .8701, .8374, .8142, .8061, .8549, .9311, 1.0185, 1.2054, 1.3944),
     300: (.9999, .9987, .9974, .9950, .9917, .9901, .9903, .9930, 1.0074, 1.0326, 1.0669, 1.1089, 1.2073, 1.3163),
     1000: (1.0004, 1.0018, 1.0037, 1.0068, 1.0142, 1.0215, 1.0290, 1.0365, 1.0556, 1.0744, 1.0948, 1.1131, 1.1515,
            1.1889)}
X0, X1 = 392, 640


def qx(p):
    return X0 + p / 500 * (X1 - X0)


def qy(z):
    return Y0 - (z - 0.7) / 0.7 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{qx(p):.1f} {Y0}v4" for p in range(0, 501, 100))
     + "".join(f"M{X0} {qy(z / 10):.1f}h-4" for z in range(7, 15)))
path(f"M{X0} {qy(1):.1f}H{X1}", INK, 1, "2 3")
for T, color, dash, kind in ((200, BLUE, "", "c"), (300, OCHRE, "8 4", "s"), (1000, RED, "2 3", "t")):
    pts = [(qx(p), qy(z)) for p, z in zip(P, Z[T])]
    curve([(X0, qy(1))] + pts, color, 2, dash)
    for x, y in pts[4:]:
        if kind == "c":
            dot(x, y, 3.5, color)
        elif kind == "s":
            out.append(f'<rect x="{x - 3.2:.1f}" y="{y - 3.2:.1f}" width="6.4" height="6.4" fill="{color}"/>')
        else:
            out.append(f'<path d="M{x:.1f} {y - 4.5:.1f}l4 7h-8Z" fill="{color}"/>')
text(qx(258), qy(0.90), "200 K", "start", BLUE)
text(qx(318), qy(1.19), "300 K", "end", OCHRE)
text(qx(455), qy(1.115), "1000 K", "middle", RED)
text(qx(495), qy(1) + 16, "ideal gas", "end")
for p in range(0, 501, 100):
    text(qx(p), Y0 + 17, p, "middle")
for z in range(7, 15):
    text(X0 - 8, qy(z / 10) + 4, f"{z / 10:.1f}", "end")
text((X0 + X1) / 2, Y0 + 38, f'pressure {it("p")} (bar)', "middle")
vtext(352, 146, f'{it("Z")} = {it("pV")} / {it("nRT")}, air')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
