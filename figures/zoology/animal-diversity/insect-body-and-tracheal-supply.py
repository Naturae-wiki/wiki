"""Left: schematic insect (head, thorax with legs and wings, abdomen, spiracles). Right: greatest depth
that diffusion along air-filled tracheae can supply, L = sqrt(2 D phi c0 / m), against oxygen use m,
for tracheae filling 1 % and 10 % of the cross-section. D = 0.176 cm^2/s, c0 = 0.21.
Used by zoology/animal-diversity/insects.
"""
import sys
from math import cos, log10, pi, sin, sqrt, tanh
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

D, C0 = 0.176, 0.21
REST, FLIGHT = 0.3, 50.0  # mL of oxygen per cm^3 of tissue per hour, illustrative


def depth(m, phi):
    """cm, for m in mL/(cm^3 h)"""
    return sqrt(2 * D * phi * C0 / (m / 3600))


fig = Svg(660, 370, font=13)
fig.text(150, 22, "Body plan", size=14, weight="bold")


def oval(cx, cy, a, b, fill):
    fig.path([(cx + a * cos(2 * pi * i / 40), cy + b * sin(2 * pi * i / 40)) for i in range(40)], INK, 1.8, fill=fill, close=True)


Y = 190
# legs, antenna and wings first, so that the body covers their bases
for x, dx in ((98, -22), (122, 4), (146, 30)):
    fig.path([(x, Y + 20), (x + dx * 0.6, Y + 48), (x + dx * 0.9, Y + 80), (x + dx * 0.9 + 9, Y + 84)], INK, 2)
fig.path([(46, Y - 14), (34, Y - 42), (18, Y - 56)], INK, 1.8)
for bx, a, b, ang in ((122, 56, 19, 1.05), (150, 45, 15, 0.6)):  # wings on the second and third segment
    cx, cy, c, d = bx + a * cos(ang), Y - 16 - a * sin(ang), cos(ang), sin(ang)
    pts = [(a * cos(2 * pi * k / 32), b * sin(2 * pi * k / 32)) for k in range(32)]
    fig.path([(cx + u * c + v * d, cy - u * d + v * c) for u, v in pts], BLUE, 1.8, fill="#dfe8ee", close=True)
oval(54, Y, 23, 19, "#efe6d6")
oval(122, Y, 46, 25, "#efe6d6")
oval(225, Y + 3, 59, 22, "#efe6d6")
fig.line(107, Y - 23, 107, Y + 23, INK, 1.1)
fig.line(137, Y - 23, 137, Y + 23, INK, 1.1)
for x in (190, 207, 224, 241, 258):
    fig.line(x, Y - 14, x, Y + 20, INK, 1)
fig.circle(46, Y - 5, 5, fill=INK)
fig.line(117, Y + 4, 268, Y + 4, RED, 1.6)
for x in (122, 150, 182, 198, 215, 232, 249):
    fig.line(x, Y + 4, x, Y + 12, RED, 1.4)
    fig.circle(x, Y + 12, 2.8, fill=RED, stroke=RED)
fig.text(12, Y - 64, "antenna", anchor="start")
fig.text(205, 62, "two pairs of wings", color=BLUE, anchor="start")
fig.text(42, Y + 40, "head")
fig.text(122, Y + 108, "thorax: 3 segments,")
fig.text(122, Y + 125, "3 pairs of legs")
fig.text(232, Y - 26 + 70, "abdomen")
fig.text(232, Y + 70, "spiracles and", color=RED)
fig.text(232, Y + 87, "tracheae", color=RED)

X0, W, BASE, TOP = 375, 260, 285, 60
lx = lambda m: X0 + W * (log10(m) + 1) / 3
ly = lambda d: BASE - (BASE - TOP) * (log10(d) + 1) / 3
fig.text(X0 + W / 2, 22, "How deep can diffusion reach?", size=14, weight="bold")
fig.line(X0, BASE, X0 + W, BASE)
fig.line(X0, BASE, X0, TOP - 5)
fig.text(X0 + 5, 48, "depth L (cm)", anchor="start")
for m in (0.1, 1, 10, 100):
    fig.line(lx(m), BASE, lx(m), BASE + 5)
    fig.text(lx(m), BASE + 20, f"{m:g}")
for d in (0.1, 1, 10, 100):
    fig.line(X0 - 5, ly(d), X0, ly(d))
    fig.text(X0 - 9, ly(d) + 4, f"{d:g}", anchor="end")
fig.text(X0 + W / 2, BASE + 40, "oxygen use (mL per cm^3 of tissue per hour)")
for phi, col, dash in ((0.01, BLUE, None), (0.1, GREEN, "7 4")):
    fig.line(lx(0.1), ly(depth(0.1, phi)), lx(100), ly(depth(100, phi)), col, 2.4, dash)
for m, s in ((REST, "rest"), (FLIGHT, "flight")):
    d = depth(m, 0.01)
    fig.line(lx(m), BASE, lx(m), ly(d), INK, 1.1, "2 4")
    fig.circle(lx(m), ly(d), 4.5, fill=BLUE, stroke=BLUE)
    fig.text(lx(m) + (6 if m < 1 else -6), BASE - 8, s, anchor="start" if m < 1 else "end")
fig.text(lx(1.1), ly(5.2) - 8, "10% air tubes", color=GREEN, anchor="start")
fig.text(lx(0.42), ly(0.55), "1% air tubes", color=BLUE, anchor="start")
fig.save(__file__)
if __name__ == "__main__":
    for m in (REST, FLIGHT):
        print(m, m / 3600, [round(depth(m, p), 3) for p in (0.01, 0.1)])
    kw = 2.0e-5 * 0.031
    print("air/water D*c", D / kw, "sqrt", sqrt(D / kw), "rest depth water um", depth(REST, 0.01) / sqrt(D / kw) * 1e4)
    p, do, dc = 0.1, 0.2, 1.8
    r = 1 / do + 1 / dc
    s = r * 1.0 / D
    print("flutter r", r, "s", s, "f", 1 / (1 + (1 - p) / p * tanh(sqrt(s)) / sqrt(s)), "slow s->0", p)
    print("beats per impulse", 185 / 3, 195 / 5.5, "size 1/4 ->", 4 ** 0.5)
