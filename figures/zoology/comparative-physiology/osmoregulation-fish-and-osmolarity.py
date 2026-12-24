"""Water and salt budget of a bony fish in fresh water and in the sea (computed from a two-line
balance), and osmolarity of body fluids against the surroundings.

Used by content/zoology/comparative-physiology/osmoregulation-in-animals.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

# model fish of 1 kg, per day (assumed round values); mL and mOsm
fw_in, fw_urine_c = 100, 30
fw_salt = fw_in * fw_urine_c / 1000
sw_loss, sw_urine, sw_c, sw_urine_c = 90, 10, 1000, 350
sw_drink = sw_loss + sw_urine
sw_gill = (sw_drink * sw_c - sw_urine * sw_urine_c) / 1000
print("fresh: salt lost in urine", fw_salt, "| sea: drinks", sw_drink, "gill salt", sw_gill)

fig = Svg(660, 540, font=13)

def fish(cx, cy):
    body = [(cx + 78 * cos(2 * pi * i / 60), cy + 33 * sin(2 * pi * i / 60)) for i in range(60)]
    fig.path([(cx + 70, cy), (cx + 106, cy - 28), (cx + 98, cy), (cx + 106, cy + 28)], close=True, fill="#efe8da")
    fig.path(body, close=True, fill="#efe8da")
    fig.circle(cx - 56, cy - 9, 3, fill=INK)
    fig.path([(cx - 34 + 7 * cos(a / 10), cy + 20 * sin(a / 10)) for a in range(-14, 15)], width=1.6)

for cx, title, plasma in ((165, "Fresh water, below 10 mOsm/L", 300), (495, "Sea water, 1000 mOsm/L", 350)):
    fig.text(cx, 24, title, weight="bold")
    fish(cx, 135)
    fig.text(cx + 22, 131, "plasma"); fig.text(cx + 22, 147, f"{plasma} mOsm/L")
fig.line(330, 14, 330, 262, color=OCHRE, width=1, dash="3 5")
# fresh water: water in, salt in at gill, dilute urine
fig.arrow(120, 72, 126, 116, BLUE, 3); fig.text(112, 62, f"water in by osmosis, {fw_in} mL", color=BLUE)
fig.arrow(120, 204, 128, 160, RED, 2, dash="5 3"); fig.text(14, 222, "salt from gill pumps", color=RED, anchor="start"); fig.text(14, 239, f"and food, {fw_salt:g} mOsm", color=RED, anchor="start")
fig.arrow(212, 160, 224, 204, BLUE, 3); fig.text(246, 222, "much dilute urine,", color=BLUE); fig.text(246, 239, f"{fw_in} mL", color=BLUE)
# sea
fig.arrow(461, 116, 455, 72, BLUE, 3); fig.text(470, 62, f"water lost by osmosis, {sw_loss} mL", color=BLUE)
fig.arrow(372, 137, 414, 137, BLUE, 3); fig.text(374, 108, "drinks", color=BLUE); fig.text(374, 125, f"{sw_drink} mL", color=BLUE)
fig.arrow(458, 160, 450, 204, RED, 2, dash="5 3"); fig.text(344, 222, "salt pumped out", color=RED, anchor="start"); fig.text(344, 239, f"at the gills, {sw_gill:g} mOsm", color=RED, anchor="start")
fig.arrow(542, 160, 554, 204, BLUE, 1.6); fig.text(580, 222, "little urine,", color=BLUE); fig.text(580, 239, f"{sw_urine} mL", color=BLUE)

# bars
fig.text(330, 290, "Osmolarity of body fluids (rounded, mOsm/L)", weight="bold")
X0, S = 200, 0.40
rows = [("marine mussel, crab", 1000, 0), ("shark", 610, 420), ("marine bony fish", 350, 0),
        ("freshwater bony fish", 300, 0), ("human", 290, 0)]
for i, (name, salt, org) in enumerate(rows):
    y = 306 + 36 * i
    fig.text(X0 - 10, y + 17, name, anchor="end")
    fig.rect(X0, y, S * salt, 24, fill="#dbe5ec", stroke=BLUE)
    if org:
        fig.rect(X0 + S * salt, y, S * org, 24, fill="#f0dcc0", stroke=OCHRE)
        fig.text(X0 + S * (salt + org / 2), y + 17, "urea and TMAO")
        fig.text(X0 + S * salt / 2, y + 17, "mostly salts")
        fig.text(X0 + S * (salt + org) + 8, y + 17, str(salt + org), anchor="start")
    else:
        fig.text(X0 + S * salt + 8, y + 17, str(salt), anchor="start")
x = X0 + S * 1000
fig.line(x, 300, x, 486, RED, 1.4, dash="6 4")
fig.line(X0, 486, X0 + S * 1100, 486)
fig.line(X0, 300, X0, 486)
for v in (0, 250, 500, 750, 1000):
    fig.line(X0 + S * v, 486, X0 + S * v, 491); fig.text(X0 + S * v, 506, str(v))
fig.text(x, 526, "sea water", color=RED)
fig.save(__file__)
