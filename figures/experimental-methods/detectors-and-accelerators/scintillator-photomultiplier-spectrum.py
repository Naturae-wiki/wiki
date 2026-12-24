"""Scintillation counter: signal chain and pulse-height spectrum of 662 keV gamma rays.

Top: scintillator, photocathode, dynodes and anode of a photomultiplier (schematic).
Bottom: computed spectra. The Compton continuum is the Klein-Nishina distribution of electron
recoil energies for single scattering; the full-energy peak holds 40 % of the events in the
inorganic crystal (illustrative share) and none in the plastic. Both are smeared with a Gaussian
of FWHM proportional to sqrt(E): 7 % (crystal) and 15 % (plastic) at 662 keV.
Used by content/experimental-methods/detectors-and-accelerators/scintillation-detectors.md.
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


# --- top: signal chain ---
out.append(f'<rect x="60" y="45" width="130" height="90" fill="{OCHRE}" fill-opacity="0.2" stroke="{INK}"/>')
path("M190 45H470V135H190")
path("M193 47V133", RED, 4)
text(125, 36, "scintillator")
text(330, 36, "photomultiplier (vacuum)")
arrow(8, 70, 88, 86, INK, 1.8)
text(30, 62, "gamma")
out.append(f'<circle cx="92" cy="87" r="4" fill="{INK}"/>')
for x, y in ((188, 60), (188, 90), (188, 122)):
    path(f"M97 {88 + (y - 88) * 0.05:.1f}L{x} {y}", OCHRE, 1.8, "3 3")
for x, y in ((62, 60), (80, 133), (120, 47)):
    path(f"M92 87L{x} {y}", OCHRE, 1.8, "3 3")
dyn = [(250, 112), (295, 68), (340, 112), (385, 68)]
prev = (196, 90)
for i, (x, y) in enumerate(dyn):
    s = 1 if y > 90 else -1
    path(f"M{x - 16} {y + 8 * s}Q{x} {y - 2 * s} {x + 16} {y + 8 * s}", BLUE, 3)
    for k in range(i + 1):
        o = (k - i / 2) * 5
        path(f"M{prev[0] + o:.1f} {prev[1]:.1f}L{x + o:.1f} {y + 2 * s:.1f}", BLUE, 1)
    prev = (x, y + 2 * s)
path("M440 62V120", INK, 4)
for k in range(5):
    path(f"M{385 + (k - 2) * 5} 66L438 {80 + 7 * k}", BLUE, 1)
path("M440 91H500")
text(505, 95, "charge pulse", "start")
text(505, 112, "to electronics", "start")
text(196, 152, "photocathode", color=RED)
text(318, 152, "dynodes", color=BLUE)
text(440, 152, "anode")

# --- bottom: spectra ---
MC2, EG = 511.0, 661.7
EDGE = EG * (2 * EG / MC2) / (1 + 2 * EG / MC2)
Y0, Y1 = 385, 190


def compton(t):
    """Klein-Nishina d(sigma)/dT, arbitrary units, for electron recoil energy t (keV)."""
    if t >= EDGE:
        return 0.0
    p = (EG - t) / EG
    c = 1 - MC2 * (1 / (EG - t) - 1 / EG)
    return p + 1 / p - (1 - c * c)


STEP = 2.0
grid = [STEP * (i + 0.5) for i in range(int(EDGE / STEP))]
norm = sum(compton(t) for t in grid) * STEP


def spectrum(e, peak, res):
    def gauss(t):
        s = res * sqrt(EG * t) / 2.355
        return exp(-0.5 * ((e - t) / s) ** 2) / (s * sqrt(2 * pi))
    return (1 - peak) * sum(compton(t) / norm * gauss(t) for t in grid) * STEP + peak * gauss(EG)


def X(e):
    return 70 + e / 800 * 560


top = spectrum(EG, 0.4, 0.07) * 1.08


def Y(c):
    return Y0 - c / top * (Y0 - Y1)


path(f"M70 {Y1}V{Y0}H630")
for e in range(0, 801, 100):
    path(f"M{X(e):.1f} {Y0}v5")
    text(X(e), Y0 + 19, str(e))
es = [30 + 5 * i for i in range(153)]
curve([(X(e), Y(spectrum(e, 0.4, 0.07))) for e in es], RED, 2.2)
curve([(X(e), Y(spectrum(e, 0.0, 0.15))) for e in es], BLUE, 2.2, "7 4")
path(f"M{X(EDGE):.1f} 255V{Y0}", INK, 1, "2 4")
text(X(EDGE), 248, "Compton edge")
text(X(EDGE), 232, "478 keV")
text(X(EG) - 28, 205, "full-energy peak", "end", RED)
text(X(110), 325, "plastic", color=BLUE)
text(X(110), 372, "NaI(Tl) crystal", color=RED)
text(350, Y0 + 38, "energy deposited in the scintillator (keV)")
vtext(48, (Y0 + Y1) / 2, "counts per keV")
save(660, 430)
