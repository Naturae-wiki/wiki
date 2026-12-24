"""Cold white dwarfs with two nucleons per electron (mu_e = 2).

Left: energy of a uniform star, kinetic energy of the electrons plus gravitational energy, per electron
and in units of m_e c^2, against radius for three masses; the critical mass of this model is 1.75 solar
masses. Right: mass-radius relation from the full equation of hydrostatic equilibrium with the cold
electron gas (solid, limit 1.46 solar masses) and its non-relativistic limit (dashed).
Used by content/statistical-mechanics/quantum-statistics/compact-stars.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/white-dwarf-energy-and-radius.py
"""
from math import asinh, pi, sqrt
from pathlib import Path
from re import sub as replace

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 30                    # pixel rows of the bottom and the top of both plots


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def width(s):
    """Approximate width in pixels of a label at 12 px, without its markup."""
    return 6.9 * len(replace("<[^>]*>|\u200b", "", s))


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    if "<" in s and anchor != "start":  # some viewers misplace anchored text that contains tspans
        x -= width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def axes(xa, xb, fx, fy, xticks, yticks, xlabel, ylabel, yx):
    """Axes of one plot, with ticks, numbers and labels; yx is the column of the vertical label."""
    d = f"M{xa} {Y1 - 8}V{Y0}H{xb}" + "".join(f"M{fx(v):.1f} {Y0}v4" for v in xticks)
    d += "".join(f"M{xa} {fy(v):.1f}h-4" for v in yticks)
    s = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
    s += [text(fx(v), Y0 + 17, f"{v:g}".replace("-", "−"), "middle") for v in xticks]
    s += [text(xa - 8, fy(v) + 4, f"{v:g}".replace("-", "−"), "end") for v in yticks]
    s.append(text((xa + xb) / 2, Y0 + 40, xlabel, "middle"))
    s.append(f'<text transform="translate({yx} {(Y0 + Y1 + width(ylabel)) / 2:.0f}) rotate(-90)">'
             f'{ylabel}</text>')
    return s


def dot(x, y, color, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


XA, XB, XC, XD = 62, 320, 412, 664  # columns of both plots
HBAR, ME, MU, C, G, MSUN = 1.0545718e-34, 9.1093837e-31, 1.6605391e-27, 2.99792458e8, 6.6743e-11, 1.98841e30
MB = 2 * MU                         # mass per electron
KC = ME * C / HBAR
N0 = KC**3 / (3 * pi**2)            # electron density at which p_F = m_e c


def energy(mass, r):
    """Energy per electron / (m_e c^2) of a uniform star; mass in solar masses, r in metres."""
    m = mass * MSUN
    x = (9 * pi / 4 * m / MB) ** (1 / 3) / (r * KC)
    kinetic = 3 / (8 * x**3) * (x * (1 + 2 * x * x) * sqrt(1 + x * x) - asinh(x)) - 1
    return kinetic - 0.6 * G * m * MB / (r * ME * C * C)


def star(xc):
    """Mass (solar) and radius (m) for central p_F / (m_e c) = xc, by fourth-order Runge-Kutta.

    With y = sqrt(1 + p_F^2/(m_e c)^2), hydrostatic equilibrium is dy/dr = -G m MB / (m_e c^2 r^2).
    """
    def slope(r, y, m):
        n = N0 * max(y * y - 1, 0) ** 1.5
        return -G * m * MB / (ME * C * C * r * r), 4 * pi * r * r * MB * n

    y = sqrt(1 + xc * xc)
    h = 2e-3 * sqrt(ME * C * C * y / (4 * pi * G * MB * MB * N0 * xc**3))
    r, m = h, 4 / 3 * pi * h**3 * MB * N0 * xc**3
    while y > 1:
        a = slope(r, y, m)
        b = slope(r + h / 2, y + h / 2 * a[0], m + h / 2 * a[1])
        c = slope(r + h / 2, y + h / 2 * b[0], m + h / 2 * b[1])
        d = slope(r + h, y + h * c[0], m + h * c[1])
        y += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        m += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
        r += h
    return m / MSUN, r


def lx(r):
    return XA + r / 16 * (XB - XA)


def ly(e):
    return Y0 - (e + 1.0) / 1.5 * (Y0 - Y1)


def rx(m):
    return XC + m / 1.6 * (XD - XC)


def ry(r):
    return Y0 - r / 20 * (Y0 - Y1)


SUN = f'{it("M")}{sub("☉")}'
out += axes(XA, XB, lx, ly, (0, 4, 8, 12, 16), (-1, -0.5, 0, 0.5), "radius (1000 km)",
            f'energy per electron / {it("m")}{sub("e")}{it("c")}²', 18)
out += axes(XC, XD, rx, ry, (0, 0.4, 0.8, 1.2, 1.6), (0, 5, 10, 15, 20), f"mass / {SUN}",
            "radius (1000 km)", 372)

# --- Left: energy of the uniform star ---
out.append(path([(XA, ly(0)), (XB, ly(0))], INK, "1 3", 1))
for mass, color, dash in ((0.6, GREEN, "2 4"), (1.2, BLUE, "7 4"), (2.0, RED, "")):
    pts = [(r / 10, energy(mass, r * 1e5)) for r in list(range(4, 40, 2)) + list(range(40, 161, 4))]
    out.append(path([(lx(r), ly(e)) for r, e in pts if -1 <= e <= 0.5], color, dash))
    if mass < 1.7:
        best = min(range(1000, 14000, 10), key=lambda r: energy(mass, r * 1e3))
        print(mass, "minimum at", best, "km")
        out.append(dot(lx(best / 1e3), ly(energy(mass, best * 1e3)), color))
out.append(text(lx(8.5), ly(0.06), f"0.6 {SUN}", "start", GREEN))
out.append(text(lx(8.5), ly(-0.42), f"1.2 {SUN}", "start", BLUE))
out.append(text(lx(6), ly(-0.8), f"2.0 {SUN}: no minimum", "start", RED))

# --- Right: mass-radius relation ---
stars = [star(x) for x in (0.23, 0.27, 0.32, 0.4, 0.5, 0.62, 0.78, 1, 1.3, 1.7, 2.2, 3, 4, 6, 9, 14, 25, 60)]
coefficient = 1.2250 * (9 * pi / 4) ** (2 / 3) * HBAR**2 / (G * ME * MB ** (5 / 3) * MSUN ** (1 / 3))
out.append(path([(rx(m), ry(coefficient * m ** (-1 / 3) / 1e6)) for m in (i / 40 for i in range(6, 65))],
                BLUE, "7 4"))
out.append(path([(rx(1.456), Y0), (rx(1.456), Y1)], INK, "2 3", 1.5))
out.append(path([(rx(m), ry(r / 1e6)) for m, r in stars if r < 2e7], RED, "", 2.5))
out.append(text(rx(1.456) - 6, Y1 + 8, f"limit 1.46 {SUN}", "end"))
out.append(text(rx(0.62), ry(12.8), f'{it("R")} ∝ {it("M")}<tspan dy="-4" font-size="9">−1/3</tspan>',
                "start", BLUE))
out.append(text(rx(0.16), ry(3), "electrons at any speed", "start", RED))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
