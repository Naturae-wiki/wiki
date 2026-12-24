"""Bands of a texture along a receding edge, screen-linear and perspective-correct. Used by texture-mapping."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

Z0, Z1, N = 1, 4, 8
d = Diagram(640, 260)
X, W = 40, 560


def screen(u):
    """Screen fraction at which texture coordinate u appears: inverse of the page's formula."""
    return u * Z1 / (Z0 * (1 - u) + u * Z1)


for y, name, f in ((45, "Interpolated on the screen (wrong)", lambda u: u), (150, "Perspective-correct", screen)):
    d.text(X, y - 16, name, anchor="start", bold=True)
    for k in range(N):
        a, b = f(k / N), f((k + 1) / N)
        d.box(X + W * a, y, W * (b - a), 48, k + 1, fill=PALE["blue"] if k % 2 else "#ffffff", size=13)
d.line([(X + W / 2, 38), (X + W / 2, 212)], color=RED, dash="5 4")
d.text(X + W / 2, 224, "middle of the screen: u = 0.5 above, u = 0.2 below", size=13, color=RED)
d.text(X, 246, "near end, z = 1", size=13, anchor="start")
d.text(X + W, 246, "far end, z = 4", size=13, anchor="end")
d.save(__file__)
