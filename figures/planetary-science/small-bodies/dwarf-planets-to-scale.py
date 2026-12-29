"""The five IAU dwarf planets drawn to scale (mean diameters, Haumea as an elongated body of the
same mean diameter), with the Moon for comparison, and their densities and semimajor axes from
the OpenStax Astronomy 2e data tables. Used by planetary-science/small-bodies/dwarf-planets."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

bodies = [  # name, diameter km, density g/cm3, a in au (None for the Moon)
    ("Moon", 3476, "3.3", None), ("Pluto", 2370, "1.9", 39.5), ("Eris", 2326, "2.5", 68.0),
    ("Haumea", 1700, "3", 43.1), ("Makemake", 1400, "2", 45.8), ("Ceres", 950, "2.2", 2.77)]
scale = 0.04                                      # pixels per km
d = Diagram(820, 316)
x, base = 20, 140
for i, (name, D, rho, a) in enumerate(bodies):
    r = D * scale / 2
    cx = 82 + 132 * i
    fill = PALE["grey"] if a is None else PALE["blue"]
    if name == "Haumea":                          # mean diameter kept; the 2 : 1 axis ratio is illustrative
        rx, ry = r * 1.41, r * 0.71
        d.shapes.append(f'<ellipse cx="{cx:.1f}" cy="{base}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    else:
        d.node(cx, base, "", r=r, fill=fill)
    d.text(cx, 245, name, size=14, bold=True)
    d.text(cx, 264, f"{D} km", size=12)
    d.text(cx, 282, f"{rho} g/cm³", size=12)
    d.text(cx, 300, "Earth's moon" if a is None else f"a = {a} au", size=12, color=GREY)
d.text(410, 22, "Drawn to the same scale: 1000 km = 40 px", size=13, color=GREY)
d.save(__file__)
