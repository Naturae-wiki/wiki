"""Alpha particles of 5 MeV on a fixed gold nucleus.

Left: hyperbolic paths for several impact parameters, to scale. Right: the Rutherford differential
cross section against the scattering angle, on a logarithmic scale.
Used by content/mechanics/gravitation-and-central-forces/rutherford-scattering.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/rutherford-trajectories.py
"""
from math import atan, cos, degrees, hypot, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s, sub=""):
    """Italic symbol, with an optional subscript (then the last thing in the label)."""
    low = f'<tspan dy="4" font-size="11">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>')


def poly(pts, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.8, dash=""):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    path(poly([(x0, y0), (bx, by)]), color, width, dash)
    out.append(f'<path d="{poly([(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)], True)}" fill="{color}"/>')

K_OVER_E = 2 * 79 * 1.44 / 5      # fm: closest approach head-on
# --- Left: trajectories, 1 fm = 1 pixel ---
Nx, Ny, S = 190, 200, 0.95
XMIN, XMAX, YMIN, YMAX = 12, 335, 34, 262


def track(b):
    """Points of the path for impact parameter b (fm), and the scattering angle."""
    theta = 2 * atan(K_OVER_E / (2 * b))
    q = 2 * b / K_OVER_E
    ecc, p = sqrt(1 + q * q), q * b
    axis, half = (pi + theta) / 2, (pi - theta) / 2
    pts = []
    for k in range(-60, 61):
        phi = half * sin(k / 60 * pi / 2) * 0.9995
        r = p / (ecc * cos(phi) - 1)
        x, y = Nx + S * r * cos(axis - phi), Ny - S * r * sin(axis - phi)
        if XMIN < x < XMAX and YMIN < y < YMAX:
            pts.append((x, y))
    return pts, theta


# Impact parameter, colour, dashes, position and alignment of the label.
SHOWN = [(5, RED, "", 14, 78, "start"), (12, RED, "7 3", 58, 50, "end"), (22.75, OCHRE, "", 160, 50, "end"),
         (45, GREEN, "7 3", 226, 50, "end"), (90, BLUE, "", 294, 66, "start")]
for b, color, dash, lx, ly, side in SHOWN:
    pts, theta = track(b)
    path(poly(pts), color, 1.8, dash)
    text(lx, ly, f"{b:.0f} fm", color, side)
    text(lx, ly + 15, f"{degrees(theta):.0f}°", color, side)
path(f"M{XMIN} {Ny}H{Nx - S * K_OVER_E:.1f}", INK, 1, "1 4")
path(f"M{Nx - S * K_OVER_E:.1f} {Ny}a{S * K_OVER_E:.1f} {S * K_OVER_E:.1f} 0 1 0 {2 * S * K_OVER_E:.1f} 0a{S * K_OVER_E:.1f} {S * K_OVER_E:.1f} 0 1 0 {-2 * S * K_OVER_E:.1f} 0", INK, 0.9, "2 3")
dot(Nx, Ny, 7, OCHRE)
text(Nx + 11, Ny + 17, "Au")
path(f"M230 278h{50 * S:.1f}M230 274v8M{230 + 50 * S:.1f} 274v8", INK, 1.2)
text(284, 282, "50 fm")
arrow(14, Ny + 28, 60, Ny + 28)
text(14, Ny + 46, "beam")
text(12, 20, f"paths labelled by {it('b')} and deflection")

# --- Right: cross section in barn per steradian ---
def px(th):
    return 405 + th / 180 * 240


def py(barn):
    return 262 - log10(barn) / 5 * 222


def sigma(th):
    return (K_OVER_E / 4) ** 2 / sin(radians(th) / 2) ** 4 / 100


path("M405 40V262H645")
path("".join(f"M405 {py(10 ** n):.1f}h-4" for n in range(6)) + "".join(f"M{px(t):.1f} 262v4" for t in range(0, 181, 30)))
for n, lab in enumerate(["1", "10", "100", "1000", "10⁴", "10⁵"]):
    text(397, py(10 ** n) + 4, lab, INK, "end")
for t in range(0, 181, 30):
    text(px(t), 280, f"{t}°", INK, "middle")
path(poly([(px(t), py(sigma(t))) for t in [7, 8, 9, 10, 12, 14, 17, 20, 25, 30, 35, 40, 50] + list(range(60, 181, 10))]), INK, 2)
for t, color in ((10, BLUE), (90, OCHRE), (180, RED)):
    dot(px(t), py(sigma(t)), 4.5, color)
text(px(10) + 10, py(sigma(10)) + 1, "10°: 22 400", BLUE)
text(px(90) + 2, py(sigma(90)) - 12, "90°: 5.2", OCHRE)
text(px(180), py(sigma(180)) - 12, "180°: 1.3", RED, "end")
text(525, 304, f"scattering angle {it('θ')}", INK, "middle")
text(362, 20, "cross section (barn per steradian)")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
