"""Left: a mercury barometer, where the air pressure on the open dish balances a mercury column
about 760 mm high under a near-vacuum. Right: reduction of station pressure to sea level by adding
the weight of a fictitious air column between the station and sea level (example of the page:
station at 500 m, 955.0 hPa, 15 °C, giving about 1013 hPa).
Used by the page meteorology/atmosphere/atmospheric-pressure-and-its-measurement."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(770, 360)
# barometer
d.box(80, 230, 140, 60, fill=PALE["grey"])            # dish of mercury
d.box(120, 40, 60, 230, fill="#ffffff")               # tube
d.box(120, 110, 60, 160, fill=PALE["grey"], stroke="none")
d.box(120, 40, 60, 230)
d.text(150, 75, "vacuum", size=12)
d.text(150, 190, "Hg", size=14, bold=True)
d.line([(240, 110), (240, 230)], arrow=True, color=RED)
d.line([(240, 230), (240, 110)], arrow=True, color=RED)
d.line([(180, 110), (250, 110)], color=GREY, dash="3,3")
d.text(250, 180, "h ≈ 760 mm", size=13, anchor="start", color=RED)
for x in (97, 203):
    d.line([(x, 175), (x, 225)], arrow=True, color=BLUE)
d.text(60, 160, "air pressure p", size=13, anchor="start", color=BLUE)
d.text(150, 320, "mercury barometer: p = ρ g h", size=14)
# reduction to sea level
d.line([(390, 290), (700, 290)], color=INK, lw=2)
d.text(700, 276, "sea level", size=12, anchor="end")
d.line([(400, 290), (470, 200), (520, 120), (560, 170), (600, 290)], color=INK, lw=2)
d.node(520, 120, "", r=6, fill=INK)
d.text(530, 100, "station, z = 500 m", size=13, anchor="start")
d.text(530, 80, "measured p_st = 955.0 hPa", size=13, anchor="start")
d.box(505, 128, 30, 160, fill=PALE["blue"], dash="5,3", stroke=BLUE)
d.text(612, 200, "imagined air column,", size=12, anchor="start", color=BLUE)
d.text(612, 217, "mean T from station T", size=12, anchor="start", color=BLUE)
d.text(612, 234, "and 6.5 K/km lapse rate", size=12, anchor="start", color=BLUE)
d.text(520, 320, "p_sl = p_st exp(g z / R_d T_mean) ≈ 1013 hPa", size=14)
d.save(__file__)
