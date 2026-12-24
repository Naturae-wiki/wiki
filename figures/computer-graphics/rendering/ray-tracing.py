"""Eye ray, shadow ray and mirror ray of the worked example. Used by ray-tracing."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(640, 480)
S = 80


def px(y, z):
    """Scene point (y, z) to pixels: z to the right, y upwards."""
    return 60 + S * z, 140 - S * y


c, R = (0.6, 5), 1
h = c[1]
t = h - math.sqrt(h * h - (c[0] ** 2 + c[1] ** 2 - R * R))
p = (0, t)
n = ((p[0] - c[0]) / R, (p[1] - c[1]) / R)
dn = n[1]                                  # d = (0, 1)
r = (-2 * dn * n[0], 1 - 2 * dn * n[1])
lamp, b, br = (-4, 1.2), (-2, 2.7), 0.5
L = math.dist(p, lamp)
l = ((lamp[0] - p[0]) / L, (lamp[1] - p[1]) / L)
tb = L / 2 - br


def along(v, k):
    return px(p[0] + k * v[0], p[1] + k * v[1])


d.node(*px(*c), r=S * R, fill=PALE["blue"])
d.node(*px(*b), r=S * br, fill=PALE["ochre"])
d.node(*px(0, 0), r=5, fill=INK)
d.text(px(0, 0)[0], px(0, 0)[1] - 18, "eye")
d.line([px(0, 0), px(*p)], lw=2, arrow=True)
d.text(px(0, 2)[0], px(0, 2)[1] - 14, f"eye ray, t = {t:.1f}")
d.line([px(*p), along(l, tb)], color=RED, lw=2, arrow=True)
d.line([along(l, tb + 2 * br), px(*lamp)], color=RED, dash="5 4")
d.node(*px(*lamp), r=8, fill=PALE["ochre"], stroke=RED)
d.text(px(*lamp)[0] - 16, px(*lamp)[1], "lamp", anchor="end")
x, y = along(l, 1.75)
d.text(x - 10, y - 12, "shadow ray", anchor="end", color=RED)
d.text(px(*b)[0] - 50, px(*b)[1], "blocker", anchor="end")
d.line([px(*p), along(r, 3.2)], color=GREEN, lw=2, arrow=True)
x, y = along(r, 2.6)
d.text(x + 12, y, "mirror ray", anchor="start", color=GREEN)
d.line([px(*p), along(n, 1.3)], color=BLUE, lw=1.5, arrow=True)
x, y = along(n, 1.3)
d.text(x - 12, y, "n", color=BLUE)
d.text(px(*c)[0] + 6, px(*c)[1], "sphere")
d.save(__file__)
