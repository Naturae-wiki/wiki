"""Specific energy (energy per kilogram) of some energy stores, on a logarithmic scale.

Water raised by 100 m is computed as g * h, and deuterium-tritium fusion from 17.6 MeV released
per reaction of a deuteron (2.0141 u) with a triton (3.0160 u). The other values are those of
the table in the Wikipedia article "Energy density": lead-acid battery 0.17 MJ/kg, lithium-ion
battery 0.36-0.875 MJ/kg, wood 18.0, petrol 46.4, hydrogen 119.93-141.86 (lower and higher
heating value), uranium fissioned completely 8.062e7 MJ/kg. A bar spans a range where one is
given. The class of each store (gravitational, electrochemical, chemical, nuclear) is written
next to its name and also shown by the fill pattern.
Used by content/geophysics/climate-and-energy/physics-of-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/climate-and-energy/specific-energy-of-carriers.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
G = 9.81                      # m/s^2
EV = 1.602176634e-19          # J
U = 1.66053907e-27            # kg
DT = 17.6e6 * EV / ((2.0141 + 3.0160) * U)   # J/kg released by D-T fusion

# name, class, lowest and highest value in J/kg, colour
ROWS = [
    ("water raised by 100 m", "gravitational", G * 100, G * 100, OCHRE),
    ("lead-acid battery", "electrochemical", 0.17e6, 0.17e6, BLUE),
    ("lithium-ion battery", "electrochemical", 0.36e6, 0.875e6, BLUE),
    ("wood", "chemical", 18.0e6, 18.0e6, GREEN),
    ("petrol", "chemical", 46.4e6, 46.4e6, GREEN),
    ("hydrogen", "chemical", 119.93e6, 141.86e6, GREEN),
    ("uranium, complete fission", "nuclear", 8.062e13, 8.062e13, RED),
    ("deuterium-tritium fusion", "nuclear", DT, DT, RED),
]
W, H = 660, 300
X0, X1 = 215, 575             # pixel columns of 10^2 and 10^15 J/kg
LO, HI = 2, 15
TOP, STEP = 34, 27


def px(value):
    return X0 + (log10(value) - LO) / (HI - LO) * (X1 - X0)


def label(value):
    """Short text such as '981 J/kg' or '46 MJ/kg'."""
    for factor, unit in ((1e12, "TJ/kg"), (1e6, "MJ/kg"), (1e3, "kJ/kg"), (1, "J/kg")):
        if value >= factor:
            return f"{value / factor:.3g} {unit}"


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<defs>'
       f'<pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse">'
       f'<path d="M0 6L6 0" stroke="{BLUE}" stroke-width="2"/></pattern>'
       f'<pattern id="d" width="6" height="6" patternUnits="userSpaceOnUse">'
       f'<circle cx="3" cy="3" r="2" fill="{GREEN}"/></pattern>'
       f'<pattern id="v" width="5" height="6" patternUnits="userSpaceOnUse">'
       f'<path d="M2 0V6" stroke="{RED}" stroke-width="2"/></pattern></defs>']
FILL = {"gravitational": OCHRE, "electrochemical": "url(#h)", "chemical": "url(#d)",
        "nuclear": "url(#v)"}
YB = TOP + STEP * len(ROWS)
grid = "".join(f"M{px(10 ** e):.0f} {TOP - 8}V{YB}" for e in range(LO, HI + 1))
out.append(f'<path d="{grid}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{X0} {TOP - 8}V{YB}H{X1}" fill="none" stroke="{INK}"/>')
for i, (name, kind, low, high, color) in enumerate(ROWS):
    y = TOP + STEP * i
    out.append(f'<rect x="{X0}" y="{y}" width="{px(high) - X0:.0f}" height="14" '
               f'fill="{FILL[kind]}" stroke="{color}"/>')
    if high > low:   # darker cap over the quoted range
        out.append(f'<rect x="{px(low):.0f}" y="{y}" width="{px(high) - px(low):.0f}" '
                   f'height="14" fill="{color}"/>')
    out.append(f'<text x="{X0 - 8}" y="{y + 6}" text-anchor="end">{name}</text>')
    out.append(f'<text x="{X0 - 8}" y="{y + 18}" text-anchor="end" font-size="10" '
               f'fill="{color}">{kind}</text>')
    text = label(low) if high == low else f"{label(low).split()[0]}–{label(high)}"
    out.append(f'<text x="{px(high) + 6:.0f}" y="{y + 11}">{text}</text>')
out.append('<g text-anchor="middle">')
for e in range(LO, HI + 1, 2):
    out.append(f'<text x="{px(10 ** e):.0f}" y="{YB + 17}">10{str(e).translate(SUP)}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{YB + 38}">specific energy (J/kg), '
           f'logarithmic scale</text>')
out.append("</g>")
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
