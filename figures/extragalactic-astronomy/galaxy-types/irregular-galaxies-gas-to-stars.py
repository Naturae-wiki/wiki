"""Ratio of atomic hydrogen mass to stellar mass against stellar mass for the galaxies within 3 Mpc
(the Milky Way, Andromeda and Triangulum are not in the table) with both values in the Local Volume
Database v1.1.3 (A. B. Pace, CC0). Stellar masses there assume 2 solar masses per solar luminosity.
Used by extragalactic-astronomy/galaxy-types/irregular-galaxies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE

# name, log10 stellar mass, log10 hydrogen mass (solar masses)
DATA = [
    ("AGC749235", 5.30, 6.06),
    ("Leo T", 5.43, 5.60),
    ("Leo P", 5.94, 5.97),
    ("LGS 3", 6.08, 5.37),
    ("Antlia B", 6.15, 5.49),
    ("Phoenix", 6.18, 5.07),
    ("Antlia", 6.39, 5.84),
    ("Aquarius", 6.42, 6.54),
    ("Pavo", 6.48, 5.79),
    ("Sagittarius dIrr", 6.95, 7.04),
    ("ESO 294-G010", 7.00, 5.52),
    ("GR 8", 7.05, 7.04),
    ("Leo A", 7.08, 7.04),
    ("Pegasus dIrr", 7.09, 6.74),
    ("ESO 410-G005", 7.09, 5.86),
    ("UGC 4879", 7.13, 5.88),
    ("ESO 006-001", 7.20, 6.11),
    ("DDO 147", 7.31, 7.46),
    ("Sextans A", 7.93, 7.87),
    ("WLM", 7.98, 7.84),
    ("Sextans B", 8.00, 7.69),
    ("NGC 4190", 8.01, 7.46),
    ("NGC 3109", 8.18, 8.65),
    ("IC 10", 8.21, 7.67),
    ("IC 1613", 8.28, 7.79),
    ("NGC 185", 8.47, 5.09),
    ("NGC 6822", 8.51, 8.30),
    ("IC 5152", 8.66, 7.94),
    ("NGC 205", 8.84, 5.61),
    ("NGC 1560", 8.89, 8.91),
    ("NGC 404", 8.93, 7.91),
    ("SMC", 8.94, 8.64),
    ("NGC 4214", 9.29, 8.45),
    ("LMC", 9.46, 8.64),
    ("ESO 274-001", 9.52, 8.31),
    ("NGC 300", 9.63, 9.25),
    ("NGC 55", 9.65, 9.13),
]
ELLIPTICAL = {"NGC 185", "NGC 205"}
LABEL = {"SMC": (10, 0, "start"), "LMC": (2, 17, "middle"), "WLM": (10, 2, "start"),
         "Leo T": (9, -10, "start"), "NGC 3109": (0, -14, "middle"),
         "NGC 185": (-12, 0, "end"), "NGC 205": (12, 0, "start"), "NGC 55": (10, 0, "start")}
W, H, X0, Y0 = 560, 340, 100, 20   # plot area


def px(s):
    return X0 + W * (s - 5) / 5.2


def py(q):
    return Y0 + H * (1.2 - q) / 5


d = Diagram(720, 420)
d.line([(X0, Y0), (X0, Y0 + H), (X0 + W, Y0 + H)])
for k, t in zip(range(5, 11), ("10⁵", "10⁶", "10⁷", "10⁸", "10⁹", "10¹⁰")):
    d.line([(px(k), Y0 + H), (px(k), Y0 + H + 5)])
    d.text(px(k), Y0 + H + 18, t)
for k, t in zip(range(-3, 2), ("0.001", "0.01", "0.1", "1", "10")):
    d.line([(X0 - 5, py(k)), (X0, py(k))])
    d.text(X0 - 10, py(k), t, anchor="end")
d.line([(X0, py(0)), (X0 + W, py(0))], lw=1, dash="6 4")
d.text(X0 + W, py(0) - 12, "equal masses", size=13, anchor="end")
d.text(X0 + W / 2, Y0 + H + 42, "stellar mass (solar masses)", size=15)
d.text(X0 + 12, Y0 + 4, "hydrogen mass / stellar mass", size=15, anchor="start")
for name, s, h in DATA:
    x, y = px(s), py(h - s)
    if name in ELLIPTICAL:
        d.box(x - 5, y - 5, 10, 10, fill=RED, stroke=RED)
    else:
        d.node(x, y, r=4.5, fill=BLUE, stroke="#ffffff", lw=0.7)
    if name in LABEL:
        dx, dy, a = LABEL[name]
        d.text(x + dx, y + dy, name, size=13, anchor=a)
d.save(__file__)
