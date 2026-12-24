"""sRGB encoding curve and the light emitted by eight equally spaced codes.
Used by content/computer-graphics/images/digital-images-and-colour.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def encode(light):
    return 12.92 * light if light <= 0.0031308 else 1.055 * light ** (1 / 2.4) - 0.055


def decode(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


d = Diagram(660, 470)
at = d.axes(80, 300, 500, 260, [(i / 5, f"{i / 5:.1f}") for i in range(6)],
            [(k / 255, str(k)) for k in (0, 64, 128, 192, 255)], "linear light L", "stored code")
d.line([at(0, 0), at(1, 1)], color=GREY, dash="5 4")
d.line([at((i / 200) ** 2, encode((i / 200) ** 2)) for i in range(201)], color=BLUE, lw=2.5)
for light in (0.1, 0.5):
    v = encode(light)
    d.line([at(light, 0), at(light, v), at(0, v)], color=RED, lw=1.2, dash="3 3")
    x, y = at(light, v)
    d.node(x, y, r=4, fill=RED, stroke=RED)
    d.text(x + 8, at(0, 0.05)[1], f"L = {light}: code {round(255 * v)}", color=RED, anchor="start", size=13)
d.text(*at(0.80, 0.70), "proportional code", color=GREY, anchor="start", size=13)
for i in range(8):
    k = round(i * 255 / 7)
    x = 80 + i * 62.5
    d.box(x, 368, 62.5, 36, fill=f"#{k:02x}{k:02x}{k:02x}", lw=1)
    d.text(x + 31, 418, str(k), size=13)
    d.text(x + 31, 440, f"{decode(k / 255):.3f}", size=13)
d.text(72, 418, "code", size=13, anchor="end")
d.text(72, 440, "light", size=13, anchor="end")
d.save(__file__)
