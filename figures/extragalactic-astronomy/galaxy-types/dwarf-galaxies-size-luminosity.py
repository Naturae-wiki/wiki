"""Half-light radius against absolute magnitude for the confirmed dwarf galaxies within 1.5 Mpc and the
globular clusters of the Milky Way, from the Local Volume Database v1.1.3 (A. B. Pace, CC0), with lines
of constant mean surface brightness. Used by extragalactic-astronomy/galaxy-types/dwarf-galaxies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

# name, absolute visual magnitude, half-light radius in parsecs
GALAXIES = [
    ("LMC", -18.08, 2544), ("SMC", -16.76, 1070), ("NGC 147", -16.57, 1051), ("NGC 205", -16.51, 451),
    ("M 32", -16.34, 91), ("NGC 6822", -15.68, 1673), ("NGC 185", -15.60, 490), ("IC 1613", -15.12, 1440),
    ("IC 10", -14.93, 534), ("NGC 3109", -14.87, 689), ("Sextans B", -14.42, 356), ("WLM", -14.38, 799),
    ("Sextans A", -14.24, 920), ("Sagittarius", -13.50, 1566), ("Fornax", -13.39, 695),
    ("Andromeda VII", -12.78, 775), ("Cassiopeia III", -12.40, 922), ("UGC 4879", -12.23, 301),
    ("Pegasus dIrr", -12.14, 652), ("Leo A", -12.11, 406), ("Leo I", -11.82, 229),
    ("Sagittarius dIrr", -11.79, 258), ("Andromeda II", -11.72, 942), ("Andromeda I", -11.35, 747),
    ("Andromeda VI", -11.30, 399), ("Lacerta I", -11.21, 520), ("Cetus", -11.19, 574),
    ("Sculptor", -10.77, 223), ("Aquarius", -10.47, 320), ("Antlia", -10.40, 355),
    ("Andromeda XIX", -10.05, 2150), ("Phoenix", -9.87, 242), ("Antlia B", -9.79, 236),
    ("Andromeda XXIII", -9.76, 896), ("Antlia II", -9.73, 2379), ("LGS 3", -9.61, 330), ("Tucana", -9.54, 204),
    ("Andromeda III", -9.49, 268), ("Leo II", -9.48, 148), ("Carina", -9.39, 244), ("Andromeda V", -9.30, 302),
    ("Andromeda XVIII", -9.16, 235), ("Andromeda XXV", -9.08, 562), ("Andromeda XXI", -8.94, 730),
    ("Perseus I", -8.87, 272), ("Draco", -8.87, 220), ("Ursa Minor", -8.86, 250),
    ("Canes Venatici I", -8.73, 326), ("Sextans", -8.72, 486), ("Andromeda XIV", -8.64, 296),
    ("Andromeda IX", -8.63, 393), ("Andromeda XXVIII", -8.51, 227), ("Andromeda XV", -8.37, 245),
    ("Crater II", -8.18, 1054), ("Andromeda XXIX", -8.17, 242), ("Leo T", -7.98, 155),
    ("Andromeda XXVII", -7.90, 326), ("Andromeda XVII", -7.80, 215), ("Cassiopeia II", -7.74, 182),
    ("Andromeda XXIV", -7.62, 403), ("Andromeda XVI", -7.47, 126), ("Andromeda X", -7.30, 175),
    ("Pegasus W", -7.20, 93), ("Eridanus II", -7.12, 179), ("Tucana B", -6.90, 82), ("Sculptor A", -6.90, 87),
    ("Andromeda XIII", -6.77, 113), ("Andromeda XII", -6.58, 223), ("Andromeda XXII", -6.39, 120),
    ("Andromeda XI", -6.38, 109), ("Andromeda XX", -6.35, 72), ("Pisces VII", -6.10, 75),
    ("Bootes I", -6.02, 215), ("Andromeda XXVI", -5.98, 165), ("Andromeda XXXVI", -5.91, 63),
    ("Bootes III", -5.83, 467), ("Hercules", -5.81, 119), ("Leo M", -5.77, 83), ("Pegasus VII", -5.70, 121),
    ("Centaurus I", -5.35, 71), ("Pegasus V", -5.30, 50), ("Andromeda XXXV", -5.20, 52),
    ("Canes Venatici II", -5.17, 54), ("Ursa Major I", -5.14, 150), ("Hydra II", -5.10, 78),
    ("Leo IV", -4.95, 101), ("Leo K", -4.73, 62), ("Hydrus I", -4.71, 52), ("Carina II", -4.57, 77),
    ("Ursa Major II", -4.42, 92), ("Leo V", -4.40, 35), ("Aquarius II", -4.36, 124),
    ("Coma Berenices", -4.29, 55), ("Pisces II", -4.28, 56), ("Pegasus IV", -4.25, 42),
    ("Columba I", -4.20, 97), ("Grus II", -4.19, 94), ("Pegasus III", -4.17, 82), ("Grus I", -4.13, 113),
    ("Tucana II", -3.75, 162), ("Leo VI", -3.56, 87), ("Eridanus IV", -3.55, 56), ("Horologium I", -3.38, 32),
    ("Reticulum III", -3.30, 62), ("Bootes V", -3.20, 20), ("Reticulum II", -3.10, 36),
    ("Tucana IV", -3.00, 98), ("Bootes II", -2.94, 33), ("Carina IV", -2.80, 33), ("Pictor II", -2.65, 32),
    ("Phoenix II", -2.60, 27), ("Willman 1", -2.53, 20), ("Aquarius III", -2.50, 36),
    ("Carina III", -2.40, 20), ("Leo Minor I", -2.40, 26), ("DELVE 2", -2.10, 20), ("Segue 2", -1.95, 35),
    ("Triangulum II", -1.30, 17), ("Segue 1", -1.30, 20), ("Tucana V", -1.10, 23), ("Draco II", -0.80, 16),
]
# absolute visual magnitude, half-light radius in parsecs
CLUSTERS = [
    (-6.1, 4.0), (-5.3, 2.5), (-6.1, 14.9), (-1.7, 5.2), (-6.0, 14.2), (-4.3, 4.0), (-3.8, 2.9), (-6.8, 4.1),
    (-6.5, 4.6), (-3.6, 4.4), (-5.4, 15.0), (-4.9, 4.7), (-4.0, 2.5), (-6.9, 2.1), (-8.4, 0.5), (-5.8, 6.5),
    (-6.6, 3.1), (-5.2, 4.1), (-6.7, 3.2), (-7.2, 10.3), (-9.0, 1.3), (-6.9, 3.9), (-9.3, 4.0), (-6.8, 5.8),
    (-8.4, 2.2), (-7.8, 3.2), (-8.4, 1.7), (-7.7, 2.6), (-6.3, 2.4), (-9.4, 21.3), (-9.6, 2.5), (-7.3, 5.2),
    (-6.1, 2.5), (-7.6, 5.8), (-7.2, 4.5), (-7.9, 3.3), (-8.7, 6.5), (-6.3, 12.4), (-10.5, 7.6), (-8.7, 3.4),
    (-8.6, 2.4), (-6.7, 9.6), (-7.7, 4.6), (-8.1, 6.2), (-9.1, 4.5), (-7.3, 7.6), (-8.5, 3.5), (-8.2, 3.1),
    (-7.1, 2.0), (-8.3, 2.9), (-8.2, 1.9), (-7.3, 9.6), (-7.0, 2.5), (-8.3, 1.8), (-6.4, 3.7), (-6.5, 2.6),
    (-8.6, 3.5), (-7.0, 2.7), (-8.1, 3.5), (-6.7, 3.4), (-7.8, 3.0), (-7.1, 3.0), (-8.9, 1.9), (-8.9, 3.2),
    (-7.6, 2.9), (-7.0, 1.9), (-7.4, 2.2), (-7.4, 1.8), (-7.9, 1.6), (-6.3, 1.7), (-8.1, 2.7), (-8.2, 2.0),
    (-6.1, 1.5), (-6.3, 3.2), (-7.2, 2.4), (-8.5, 4.0), (-7.2, 5.1), (-6.0, 3.8), (-7.8, 3.1), (-9.6, 2.6),
    (-7.1, 2.2), (-7.4, 2.5), (-8.8, 3.5), (-6.6, 5.2), (-8.9, 1.3), (-9.8, 2.1), (-7.8, 2.8), (-6.7, 4.3),
    (-7.5, 1.7), (-7.5, 2.5), (-6.4, 2.5), (-5.0, 2.7), (-7.8, 3.7), (-6.2, 2.6), (-8.2, 2.3), (-6.5, 1.5),
    (-7.5, 2.3), (-6.1, 1.5), (-7.7, 2.1), (-7.4, 3.5), (-7.4, 1.7), (-8.0, 1.6), (-7.6, 2.4), (-7.4, 1.9),
    (-6.3, 1.4), (-6.2, 1.5), (-8.6, 3.2), (-7.2, 2.1), (-7.1, 2.6), (-10.0, 3.6), (-6.1, 2.6), (-7.5, 3.6),
    (-8.1, 4.2), (-7.9, 2.9), (-8.1, 3.4), (-7.7, 3.0), (-7.6, 4.6), (-6.6, 3.3), (-8.5, 3.2), (-7.5, 3.0),
    (-6.9, 4.1), (-7.5, 4.3), (-9.2, 2.0), (-9.1, 3.1), (-7.4, 2.5), (-5.9, 8.9), (-2.5, 2.0), (-8.3, 8.3),
    (-5.4, 19.2), (-5.9, 18.6), (-4.9, 20.5), (-7.1, 2.3), (-6.2, 3.5), (-7.5, 4.0), (-5.1, 6.1), (-4.4, 7.0),
    (-3.1, 7.5), (-5.3, 27.7), (-5.6, 18.7), (-5.5, 16.9), (-6.2, 7.6), (-7.5, 1.5), (-7.1, 2.4), (-6.1, 4.7),
    (-7.3, 3.3), (-9.1, 1.8), (-7.1, 0.9), (-5.3, 6.4), (-6.5, 15.1), (-6.6, 1.7), (-7.0, 3.5), (-6.1, 1.8),
    (-6.8, 2.9), (-6.8, 3.0), (-4.2, 8.3),
]
LABEL = {"SMC": (0, -14, "middle"), "Fornax": (-9, 0, "end"), "Draco": (-9, 6, "end"), "M 32": (-10, 0, "end"),
         "Antlia II": (9, 0, "start"), "Crater II": (9, 4, "start")}
W, H, X0, Y0 = 590, 440, 80, 20


def px(r):
    return X0 + W * (math.log10(r) + 0.3) / 4.5


def py(m):
    return Y0 + H * (m + 19) / 19.5


def mag(mu, r):
    """Magnitude at which the mean surface brightness inside r (parsecs) is mu."""
    return mu - 36.57 - 2.5 * math.log10(2 * math.pi * (r / 1000)**2)


d = Diagram(700, 520)
pts = [(px(r), py(mag(m, r))) for r, m in ((1500, 25), (6000, 25), (6000, 28), (1500, 28))]
d.shapes.append('<polygon points="%s" fill="%s"/>' % (" ".join("%.1f,%.1f" % p for p in pts), PALE["ochre"]))
d.text(px(3200), py(-14.2), "ultra-", size=13)
d.text(px(3200), py(-13.55), "diffuse", size=13)
d.line([(X0, Y0), (X0, Y0 + H), (X0 + W, Y0 + H)])
for r in (1, 10, 100, 1000, 10000):
    d.line([(px(r), Y0 + H), (px(r), Y0 + H + 5)])
    d.text(px(r), Y0 + H + 18, r)
for m in (-15, -10, -5, 0):
    d.line([(X0 - 5, py(m)), (X0, py(m))])
    d.text(X0 - 10, py(m), str(m).replace("-", "−"), anchor="end")
for mu in (20, 25, 30):
    r = [10**(k / 100) for k in range(-30, 421) if -19 <= mag(mu, 10**(k / 100)) <= 0.5]
    d.line([(px(r[0]), py(mag(mu, r[0]))), (px(r[-1]), py(mag(mu, r[-1])))], color=GREY, lw=1, dash="6 4")
    d.text(px(r[0]) + 12, py(mag(mu, r[0])) - 8, mu, size=13, color=GREY, anchor="start")
for m, r in CLUSTERS:
    x, y = px(r), py(m)
    d.shapes.append('<path d="M%.0f %.0fl4 7h-8z" fill="%s"/>' % (x, y - 4, RED))
for n, m, r in GALAXIES:
    d.node(px(r), py(m), r=4, fill=BLUE, stroke="#ffffff", lw=0.7)
    if n in LABEL:
        dx, dy, a = LABEL[n]
        d.text(px(r) + dx, py(m) + dy, n, size=13, anchor=a)
d.text(X0 + W / 2, Y0 + H + 42, "half-light radius (parsecs)", size=15)
d.text(X0 + 12, Y0 + 6, "absolute visual magnitude", size=15, anchor="start")
d.node(X0 + 24, Y0 + 34, r=4, fill=BLUE, stroke="#ffffff")
d.text(X0 + 36, Y0 + 34, "dwarf galaxies", size=13, anchor="start")
d.shapes.append('<path d="M%d %dl4 7h-8z" fill="%s"/>' % (X0 + 24, Y0 + 51, RED))
d.text(X0 + 36, Y0 + 55, "globular clusters", size=13, anchor="start")
d.save(__file__)
