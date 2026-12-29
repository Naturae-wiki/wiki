"""Dynamical mass-to-light ratio inside the half-light radius, M = 4 sigma^2 R / G, against luminosity
for Local Group dwarfs without detected atomic hydrogen and for globular clusters. Data: Local Volume
Database v1.1.3 (A. B. Pace, CC0). Used by extragalactic-astronomy/galaxy-types/dwarf-galaxies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, PALE

# name, absolute visual magnitude, half-light radius (pc), velocity dispersion (km/s)
GALAXIES = [
    ("NGC 147", -16.57, 1051, 16.00), ("M 32", -16.34, 91, 92.00), ("Sagittarius", -13.50, 1566, 11.40),
    ("Fornax", -13.39, 695, 12.10), ("Andromeda VII", -12.78, 775, 13.00),
    ("Cassiopeia III", -12.40, 922, 8.40), ("Leo I", -11.82, 229, 9.29), ("Andromeda II", -11.72, 942, 7.80),
    ("Andromeda I", -11.35, 747, 10.20), ("Andromeda VI", -11.30, 399, 13.20),
    ("Lacerta I", -11.21, 520, 10.30), ("Cetus", -11.19, 574, 8.30), ("Sculptor", -10.77, 223, 9.20),
    ("Andromeda XIX", -10.05, 2150, 7.80), ("Andromeda XXIII", -9.76, 896, 6.80),
    ("Antlia II", -9.73, 2379, 5.98), ("Tucana", -9.54, 204, 6.20), ("Andromeda III", -9.49, 268, 9.30),
    ("Leo II", -9.48, 148, 7.53), ("Carina", -9.39, 244, 6.60), ("Andromeda V", -9.30, 302, 10.50),
    ("Andromeda XVIII", -9.16, 235, 9.90), ("Andromeda XXV", -9.08, 562, 3.70),
    ("Andromeda XXI", -8.94, 730, 6.10), ("Perseus I", -8.87, 272, 4.20), ("Draco", -8.87, 220, 9.55),
    ("Ursa Minor", -8.86, 250, 8.86), ("Canes Venatici I", -8.73, 326, 7.66), ("Sextans", -8.72, 486, 7.90),
    ("Andromeda XIV", -8.64, 296, 5.30), ("Andromeda IX", -8.63, 393, 10.90),
    ("Andromeda XXVIII", -8.51, 227, 4.90), ("Andromeda XV", -8.37, 245, 4.00),
    ("Crater II", -8.18, 1054, 2.34), ("Andromeda XXIX", -8.17, 242, 5.70),
    ("Andromeda XXVII", -7.90, 326, 14.80), ("Andromeda XVII", -7.80, 215, 2.90),
    ("Cassiopeia II", -7.74, 182, 11.80), ("Andromeda XVI", -7.47, 126, 3.80),
    ("Andromeda X", -7.30, 175, 6.40), ("Eridanus II", -7.12, 179, 6.90), ("Andromeda XIII", -6.77, 113, 5.80),
    ("Andromeda XXII", -6.39, 120, 2.80), ("Andromeda XI", -6.38, 109, 7.60),
    ("Andromeda XX", -6.35, 72, 7.10), ("Bootes I", -6.02, 215, 4.00), ("Andromeda XXVI", -5.98, 165, 8.60),
    ("Bootes III", -5.83, 467, 1.69), ("Hercules", -5.81, 119, 2.25), ("Centaurus I", -5.35, 71, 4.20),
    ("Canes Venatici II", -5.17, 54, 5.28), ("Ursa Major I", -5.14, 150, 7.16), ("Leo IV", -4.95, 101, 3.29),
    ("Hydrus I", -4.71, 52, 2.70), ("Carina II", -4.57, 77, 3.40), ("Ursa Major II", -4.42, 92, 6.30),
    ("Leo V", -4.40, 35, 3.37), ("Aquarius II", -4.36, 124, 4.70), ("Coma Berenices", -4.29, 55, 3.33),
    ("Pisces II", -4.28, 56, 3.72), ("Pegasus IV", -4.25, 42, 3.33), ("Columba I", -4.20, 97, 5.96),
    ("Pegasus III", -4.17, 82, 2.76), ("Grus I", -4.13, 113, 2.50), ("Tucana II", -3.75, 162, 3.80),
    ("Leo VI", -3.56, 87, 2.85), ("Eridanus IV", -3.55, 56, 6.10), ("Horologium I", -3.38, 32, 4.90),
    ("Reticulum II", -3.10, 36, 3.60), ("Tucana IV", -3.00, 98, 4.30), ("Bootes II", -2.94, 33, 1.92),
    ("Pictor II", -2.65, 32, 3.50), ("Willman 1", -2.53, 20, 4.70), ("Carina III", -2.40, 20, 5.60),
    ("DELVE 2", -2.10, 20, 2.10), ("Segue 1", -1.30, 20, 3.97), ("Tucana V", -1.10, 23, 1.20),
]
# absolute visual magnitude, half-light radius (pc), velocity dispersion (km/s)
CLUSTERS = [
    (-3.78, 2.9, 6.1), (-4.86, 4.7, 2.3), (-6.70, 3.2, 5.7), (-6.76, 5.8, 3.5), (-7.67, 2.6, 5.2),
    (-9.38, 21.3, 4.6), (-7.25, 4.5, 3.3), (-8.70, 6.5, 3.8), (-8.68, 3.4, 3.9), (-7.71, 4.6, 3.4),
    (-7.29, 7.6, 2.9), (-8.51, 3.5, 4.5), (-8.60, 3.5, 5.7), (-8.09, 3.5, 2.4), (-7.77, 3.0, 6.2),
    (-8.20, 2.0, 4.6), (-6.02, 3.8, 3.3), (-7.36, 1.7, 3.3), (-8.59, 3.2, 7.0), (-7.16, 2.1, 5.2),
    (-7.13, 2.6, 4.3), (-10.00, 3.6, 6.0), (-7.86, 2.9, 4.9), (-7.74, 3.0, 4.7), (-7.60, 4.6, 4.0),
    (-6.62, 3.3, 2.1), (-8.54, 3.2, 3.7), (-7.55, 3.0, 5.1), (-7.50, 4.3, 3.2), (-9.18, 2.0, 6.2),
    (-9.05, 3.1, 6.8), (-7.36, 2.5, 4.0), (-5.89, 8.9, 1.8), (-8.28, 8.3, 4.5), (-4.94, 20.5, 3.2),
    (-7.09, 0.9, 5.1),
]
G = 4.30091e-3  # pc (km/s)^2 / solar mass
LABEL = {"Fornax": (0, 17, "middle"),
         "Segue 1": (2, 17, "middle"),
         "M 32": (-10, 0, "end")}
W, H, X0, Y0 = 590, 350, 80, 40


def px(lum):
    return X0 + W * (math.log10(lum) - 2) / 7


def py(ratio):
    return Y0 + H * (3.7 - math.log10(ratio)) / 4.4


def point(m, r, s):
    lum = 10**(0.4 * (4.83 - m))
    return px(lum), py(4 * s**2 * r / G / (lum / 2))


d = Diagram(700, 460)
d.shapes.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (X0, py(3), W, py(1) - py(3), PALE["grey"]))
d.text(X0 + 8, (py(3) + py(1)) / 2, "old stars alone, 1 to 3", size=13, anchor="start")
d.line([(X0, Y0), (X0, Y0 + H), (X0 + W, Y0 + H)])
for k, t in zip(range(2, 10), "²³⁴⁵⁶⁷⁸⁹"):
    d.line([(px(10**k), Y0 + H), (px(10**k), Y0 + H + 5)])
    d.text(px(10**k), Y0 + H + 18, "10" + t)
for q in (1, 10, 100, 1000):
    d.line([(X0 - 5, py(q)), (X0, py(q))])
    d.text(X0 - 10, py(q), q, anchor="end")
for m, r, s in CLUSTERS:
    x, y = point(m, r, s)
    d.shapes.append('<path d="M%.1f %.1fl4.5 8h-9z" fill="%s"/>' % (x, y - 5, RED))
for n, m, r, s in GALAXIES:
    x, y = point(m, r, s)
    d.node(x, y, r=4.5, fill=BLUE, stroke="#ffffff", lw=0.7)
    if n in LABEL:
        dx, dy, a = LABEL[n]
        d.text(x + dx, y + dy, n, size=13, anchor=a)
d.text(X0 + W / 2, Y0 + H + 44, "luminosity in visible light (Suns)", size=15)
d.text(X0 - 60, 14, "mass / light inside the half-light radius (Suns)", size=15, anchor="start")
d.node(500, 32, r=4.5, fill=BLUE, stroke="#ffffff")
d.text(512, 32, "dwarf galaxies", size=13, anchor="start")
d.shapes.append('<path d="M500 48l4.5 8h-9z" fill="%s"/>' % RED)
d.text(512, 53, "globular clusters", size=13, anchor="start")
d.save(__file__)
