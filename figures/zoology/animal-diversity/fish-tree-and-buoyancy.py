"""Left: tree of the living vertebrates that shows which groups are called fishes.
Right: net vertical force on a fish with a fixed amount of swim-bladder gas, neutral at 10 m, against depth,
and on a fish whose lift comes from oil. Tissue 1080, sea water 1026 kg/m3.

Used by content/zoology/animal-diversity/fishes.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 400, font=13)
# --- tree
tips = [("hagfishes", 70), ("lampreys", 110), ("cartilaginous fishes", 160), ("ray-finned fishes", 210),
        ("coelacanths", 255), ("lungfishes", 295), ("tetrapods", 340)]
TX = 178
for name, y in tips:
    fig.text(TX + 6, y + 5, name, anchor="start", weight="bold" if name == "tetrapods" else None)


def node(x, ya, yb, xa=TX, xb=TX):
    """Bracket at x joining branches at heights ya and yb, which end at xa and xb."""
    fig.path([(xa, ya), (x, ya), (x, yb), (xb, yb)], INK, 2)


node(140, 70, 110)
node(142, 295, 340)
node(112, 255, 317, xb=142)
node(82, 210, 286, xb=112)
node(52, 160, 248, xb=82)
node(22, 90, 204, xa=140, xb=52)
fig.line(8, 147, 22, 147, INK, 2)
for x, y, n in [(37, 204, "1"), (67, 248, "2"), (97, 286, "3"), (160, 340, "4")]:
    fig.circle(x, y, 9, fill="#ffffff", stroke=RED)
    fig.text(x, y + 4.5, n, color=RED)
fig.text(165, 26, "Living vertebrates", 14, weight="bold")
for x, y, s in [(8, 372, "1 jaws, paired fins"), (160, 372, "2 air sac from the gut"),
                (8, 391, "3 fleshy lobed fins"), (160, 391, "4 limbs with digits")]:
    fig.text(x, y, s, anchor="start")

# --- graph
RW, RT, G, P0 = 1026.0, 1080.0, 9.81, 101.3e3
F = 1 - RW / RT


def pressure(z):
    return P0 + RW * G * z


def net(z, z0=10.0):
    v = (1 - F) + F * pressure(z0) / pressure(z)
    return 100 * (RW * v / (RT * (1 - F)) - 1)


L, R, T, B = 400, 640, 50, 330


def px(z):
    return L + z / 40 * (R - L)


def py(f):
    return T + (6 - f) / 10 * (B - T)


fig.text(520, 26, "Net force (% of weight)", 14, weight="bold")
fig.rect(L, T, R - L, B - T, width=1.2)
for z in (0, 10, 20, 30, 40):
    fig.line(px(z), B, px(z), B + 5, width=1.2)
    fig.text(px(z), B + 20, str(z))
for f in (-4, -2, 0, 2, 4, 6):
    fig.line(L - 5, py(f), L, py(f), width=1.2)
    fig.text(L - 9, py(f) + 4.5, f"{f:+d}".replace("-", "\u2212") if f else "0", anchor="end")
fig.text(520, 372, "depth (m)")
fig.line(L, py(0), R, py(0), GREEN, 2.2, "7 5")
fig.path([(px(i / 2), py(net(i / 2))) for i in range(81)], BLUE, 2.6)
fig.circle(px(10), py(0), 5, fill=BLUE, stroke=BLUE)
fig.text(px(12), py(0) - 12, "oil: nearly constant", color=GREEN, anchor="start")
fig.text(px(11), py(4.2), "gas: pushed up", color=BLUE, anchor="start")
fig.text(px(11), py(3.5), "above 10 m", color=BLUE, anchor="start")
fig.text(px(4), py(-3.4), "gas: pulled down below 10 m", color=BLUE, anchor="start")
fig.save(__file__)
