"""Life cycle of a trematode and host regulation, used by ecology/species-interactions/parasitism-in-ecology.

Left: the three hosts of Euhaplorchis californiensis. Right: host numbers from
dH/dt = (r - a m) H, dm/dt = m [L H/(H0 + H) - (mu + b + a) - a m/k], with b = 1.2, d = 0.7,
a = 0.1, mu = 1, L = 6 per year, H0 = 100, start H = 20, m = 1; k = 0.5 (solid), k = 5 (dashed);
dotted: the same hosts without parasites.
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

b, d, a, mu, L, H0 = 1.2, 0.7, 0.1, 1.0, 6.0, 100.0
r = b - d


def hosts(k, T=30, dt=0.002, every=125):
    H, m, out = 20.0, 1.0, []
    f = lambda H, m: (H * (r - a * m), m * (L * H / (H0 + H) - (mu + b + a) - a * m / k))
    for i in range(int(T / dt) + 1):
        if i % every == 0:
            out.append((i * dt, H))
        x = f(H, m)
        y = f(H + dt / 2 * x[0], m + dt / 2 * x[1])
        H, m = H + dt * y[0], m + dt * y[1]
    return out


if __name__ == "__main__":
    fig = Svg(660, 340, 13)
    fig.text(150, 22, "One parasite, three hosts", weight="bold")
    for x, y, s, t in ((150, 72, "bird", "adult worms, sexual"), (222, 232, "killifish", "cysts on the brain"),
                       (72, 232, "snail", "asexual")):
        w = 150 if s == "bird" else 136 if s == "killifish" else 104
        fig.rect(x - w / 2, y - 24, w, 48, rx=8, width=1.5)
        fig.text(x, y - 4, s, weight="bold")
        fig.text(x, y + 14, t)
    fig.arrow(112, 100, 72, 204, BLUE)
    fig.arrow(128, 246, 151, 246, BLUE)
    fig.arrow(222, 204, 188, 100, RED)
    fig.text(82, 148, "eggs in", color=BLUE, anchor="end")
    fig.text(76, 165, "droppings", color=BLUE, anchor="end")
    fig.text(215, 148, "fish is", color=RED, anchor="start")
    fig.text(221, 165, "eaten", color=RED, anchor="start")
    fig.path([(139, 254), (139, 284)], BLUE, 1)
    fig.text(139, 300, "swimming larvae", color=BLUE)

    X0, X1, Y0, Y1 = 370, 630, 275, 45
    px = lambda t: X0 + (X1 - X0) * t / 30
    py = lambda h: Y0 - (Y0 - Y1) * h / 300
    fig.line(X0, Y0, X1, Y0)
    fig.line(X0, Y0, X0, Y1)
    for t in (0, 10, 20, 30):
        fig.line(px(t), Y0, px(t), Y0 + 5)
        fig.text(px(t), Y0 + 20, str(t))
    for h in (0, 100, 200, 300):
        fig.line(X0 - 5, py(h), X0, py(h))
        fig.text(X0 - 9, py(h) + 4, str(h), anchor="end")
    fig.text(X0 - 30, 22, "Hosts per unit area", weight="bold", anchor="start")
    fig.text((X0 + X1) / 2, 315, "time (years)")
    T = log(15) / r
    fig.path([(px(T * i / 20), py(20 * exp(r * T * i / 20))) for i in range(21)], INK, 2, "2 4")
    fig.path([(px(t), py(h)) for t, h in hosts(0.5)], RED, 2.3)
    fig.path([(px(t), py(h)) for t, h in hosts(5)], BLUE, 2.1, "7 4")
    fig.text(px(6.6), py(288), "no parasites", anchor="start")
    fig.text(px(16), py(140), "clumped, k = 0.5", color=RED, anchor="start")
    fig.text(px(15), py(12), "more even, k = 5", color=BLUE, anchor="start")
    fig.save(__file__)
