"""Silicon detector as a reverse-biased diode, and cobalt-60 lines in germanium and NaI(Tl).

Left: field against depth in a 300 um n-type silicon plate with 1e12 donors per cm3, from
Poisson's equation, at 30 V (partly depleted) and 100 V (fully depleted); above it, a particle
track with the electrons and holes drifting apart. Right: the 1173 and 1332 keV lines as
Gaussians of equal area with FWHM 1.8 keV at 1332 keV (germanium) and 5.5 % (NaI), scaled as
sqrt(E); the continuum under the peaks is left out.
Used by content/experimental-methods/detectors-and-accelerators/semiconductor-detectors.md.
"""

from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=1.5, head=8):
    a = atan2(y2 - y1, x2 - x1)
    path(f"M{x1:.1f} {y1:.1f}L{x2 - head * 0.7 * cos(a):.1f} {y2 - head * 0.7 * sin(a):.1f}", color, width)
    p = [(x2 - head * cos(a + s), y2 - head * sin(a + s)) for s in (0.4, -0.4)]
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} '
               f'{p[1][0]:.1f},{p[1][1]:.1f}" fill="{color}"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")


Q, EPS = 1.602176634e-19, 11.7 * 8.8541878128e-14   # C, F/cm
N, D = 1e12, 0.03                                    # cm^-3, cm
VD = Q * N * D * D / (2 * EPS)
Y0, Y1 = 300, 165


def X(um):
    return 70 + um / 300 * 210


def Y(e):
    return Y0 - e / 6 * (Y0 - Y1)


# --- plate with a track ---
out.append(f'<rect x="{X(0):.1f}" y="45" width="{X(300) - X(0):.1f}" height="95" fill="{BLUE}" '
           f'fill-opacity="0.12" stroke="{INK}"/>')
path(f"M{X(0):.1f} 45V140", RED, 6)
path(f"M{X(300):.1f} 45V140", BLUE, 6)
text(X(0), 36, "p+ (−)", color=RED)
text(X(300), 36, "n+ (+)", color=BLUE)
text(X(150), 36, "n-type silicon")
arrow(35, 118, 320, 72, INK, 1.6)
for um in (60, 150, 240):
    x = X(um)
    y = 118 - (x - 35) * 46 / 285
    out.append(f'<circle cx="{x - 7:.1f}" cy="{y - 11:.1f}" r="4" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    out.append(f'<circle cx="{x + 7:.1f}" cy="{y + 12:.1f}" r="4" fill="{BLUE}"/>')
    arrow(x - 13, y - 11, x - 33, y - 11, RED, 1.4, 7)
    arrow(x + 13, y + 12, x + 33, y + 12, BLUE, 1.4, 7)
text(X(82), 60, "holes", color=RED)
text(X(110), 134, "electrons", color=BLUE)

# --- field ---
path(f"M{X(0):.1f} {Y1}V{Y0}H{X(300):.1f}")
for um in (0, 100, 200, 300):
    path(f"M{X(um):.1f} {Y0}v5")
    text(X(um), Y0 + 19, str(um))
for e in (0, 2, 4, 6):
    path(f"M{X(0):.1f} {Y(e):.1f}h-5")
    text(X(0) - 9, Y(e) + 4, str(e), "end")
slope = Q * N * D / EPS / 1000                       # kV/cm across the whole plate
w30 = 300 * sqrt(30 / VD)
curve([(X(0), Y(2 * 30 / (w30 * 1e-4) / 1000)), (X(w30), Y(0)), (X(300), Y(0))], RED, 2.4, "7 4")
mean = 100 / D / 1000
curve([(X(0), Y(mean + slope / 2)), (X(300), Y(mean - slope / 2))], BLUE, 2.4)
text(X(165), Y(4.3), "100 V", "start", BLUE)
text(X(45), Y(0.8), "30 V", "middle", RED)
text(X(150), Y0 + 38, "depth (µm)")
vtext(32, (Y0 + Y1) / 2, "field (kV/cm)")


# --- spectra ---
def gx(e):
    return 400 + (e - 1100) / 300 * 240


def gy(c):
    return Y0 - (log10(max(c, 1e-3)) + 3) / 3 * (Y0 - 60)


def lines(e, fwhm):
    tot = 0
    for e0 in (1173.2, 1332.5):
        s = fwhm * sqrt(e0 / 1332.5) / 2.355
        tot += exp(-0.5 * ((e - e0) / s) ** 2) / (s * sqrt(2 * pi))
    return tot


path(f"M400 60V{Y0}H640")
for e in (1100, 1200, 1300, 1400):
    path(f"M{gx(e):.1f} {Y0}v5")
    text(gx(e), Y0 + 19, str(e))
for c, s in ((1, "1"), (0.1, "0.1"), (0.01, "0.01"), (0.001, "0.001")):
    path(f"M400 {gy(c):.1f}h-5")
    text(391, gy(c) + 4, s, "end")
curve([(gx(1100 + 5 * i), gy(lines(1100 + 5 * i, 73.3))) for i in range(61)], RED, 2.2, "7 4")
for e0 in (1173.2, 1332.5):
    curve([(gx(e0 + 0.2 * i), gy(lines(e0 + 0.2 * i, 1.8))) for i in range(-14, 15)], BLUE, 2)
text(520, 36, "cobalt-60 lines, equal counts")
text(gx(1253), gy(0.25), "germanium", color=BLUE)
text(gx(1253), gy(0.017), "NaI(Tl)", color=RED)
text(520, Y0 + 38, "energy (keV)")
vtext(345, 180, "fraction of counts per keV")
save(660, 350)
