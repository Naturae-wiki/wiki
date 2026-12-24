"""Two models of transport through the Golgi stack, and the exit kinetics that three models predict.

Used by content/cell-biology/organelles-and-compartments/golgi-apparatus.md.
Curves: fraction of a pulse of cargo still in the Golgi, all with a mean transit time of 20 min (assumed).
"""
import sys
from math import exp, factorial
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

T, N = 20.0, 5
fig = Svg(660, 500, font=13)
YS = (66, 98, 130, 162)


def stack(x, w):
    for y in YS:
        fig.rect(x, y, w, 15, fill="#e8ddc6", width=1.4, rx=7)


def cargo(x, y):
    fig.circle(x, y, 3.6, fill=RED, stroke=RED, width=1)


def enzyme(x, y):
    fig.rect(x - 3.5, y - 3.5, 7, 7, fill=BLUE, stroke=BLUE, width=1)


# left: stable cisternae, cargo hops forward
fig.text(24, 24, "a  Vesicle transport", anchor="start", weight="bold")
fig.text(24, 43, "cisternae stay, cargo hops", anchor="start")
stack(70, 140)
for y in YS:
    cargo(90, y + 7.5), cargo(108, y + 7.5)
    enzyme(150, y + 7.5), enzyme(168, y + 7.5)
for y in YS[:-1]:
    fig.curved(212, y + 7, 252, y + 23, 214, y + 38, color=RED)
    fig.circle(233, y + 23, 7.5, fill="#fbf8f2", stroke=INK)
    cargo(233, y + 23)
# right: maturation
X = 350
fig.text(X, 24, "b  Cisternal maturation", anchor="start", weight="bold")
fig.text(X, 43, "cisternae advance, enzymes go back", anchor="start")
stack(X + 46, 140)
for y in YS:
    cargo(X + 66, y + 7.5), cargo(X + 84, y + 7.5)
    enzyme(X + 126, y + 7.5), enzyme(X + 144, y + 7.5)
for y in YS[:-1]:
    fig.curved(X + 188, y + 39, X + 228, y + 23, X + 190, y + 8, color=BLUE)
    fig.circle(X + 209, y + 23, 7.5, fill="#fbf8f2", stroke=INK)
    enzyme(X + 209, y + 23)
fig.arrow(X + 34, 66, X + 34, 177, width=3)
for x0 in (28, X - 6):
    fig.text(x0, 78, "cis", anchor="start", italic=True)
    fig.text(x0, 174, "trans", anchor="start", italic=True)
cargo(30, 206)
fig.text(42, 211, "cargo", anchor="start")
enzyme(100, 206)
fig.text(112, 211, "resident enzyme", anchor="start")

# curves
L, R, TOP, BOT = 70, 640, 262, 450
px = lambda t: L + (R - L) * t / 60
py = lambda f: BOT - (BOT - TOP) * f
fig.text(24, 244, "c  Fraction of a pulse of cargo still in the Golgi", anchor="start", weight="bold")
fig.line(L, BOT, R, BOT)
fig.line(L, BOT, L, TOP)
for t in range(0, 61, 10):
    fig.line(px(t), BOT, px(t), BOT + 5)
    fig.text(px(t), BOT + 20, str(t))
for f in (0, 0.5, 1):
    fig.line(L - 5, py(f), L, py(f))
    fig.text(L - 10, py(f) + 5, f"{f:g}", anchor="end")
fig.text((L + R) / 2, BOT + 40, "time after the pulse, min")
ts = [k for k in range(61)]
mixed = lambda t: exp(-t / T)
hops = lambda t: sum((N * t / T) ** j / factorial(j) for j in range(N)) * exp(-N * t / T)
fig.path([(px(t), py(mixed(t))) for t in ts], color=GREEN, width=2.4, dash="3 4")
fig.path([(px(t), py(hops(t))) for t in ts], color=RED, width=2.4)
fig.path([(px(0), py(1)), (px(T), py(1)), (px(T), py(0))], color=BLUE, width=2.4, dash="9 5")
KX = 390
for k, (c, d, s) in enumerate(((BLUE, "9 5", "maturation: all leave together"),
                               (RED, None, "five steps by vesicle"),
                               (GREEN, "3 4", "one well-mixed pool"))):
    fig.line(KX, 276 + 22 * k, KX + 36, 276 + 22 * k, c, 2.4, d)
    fig.text(KX + 46, 281 + 22 * k, s, anchor="start")
fig.save(__file__)
for t in (5, 10, 20, 40):
    print(t, round(mixed(t), 4), round(hops(t), 4))
