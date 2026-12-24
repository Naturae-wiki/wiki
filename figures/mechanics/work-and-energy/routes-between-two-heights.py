"""Three routes from 800 m to 1500 m: gravity does the same work on each.

Horizontal lines are levels of equal potential energy for a 60 kg hiker, one every 100 m.
Used by content/mechanics/work-and-energy/gravitational-potential-energy-near-the-earth.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/routes-between-two-heights.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 350


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def curve(points, color=INK, width=2.0, extra=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, extra)


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by, half = x1 - size * ux, y1 - size * uy, 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
M, G = 60.0, 9.81
ROUTES = [  # name, colour, dashes, corner points (pixel column, height in m)
    ("over the summit", RED, "8 4", [(110, 800), (180, 1080), (235, 1370), (300, 1700), (375, 1620), (500, 1500)]),
    ("direct", INK, "", [(110, 800), (500, 1500)]),
    ("winding", BLUE, "2 4", [(110, 800), (250, 800), (330, 1100), (395, 1000), (440, 1300), (500, 1500)]),
]


def py(h):
    """Height in metres -> pixel row."""
    return 300 - (h - 800) * 0.27


for h in range(800, 1701, 100):
    out.append(line(f"M72 {py(h):.1f}H560", INK, 0.5, ' stroke-opacity="0.45"'))
    out.append(text(66, py(h) + 4, h, INK, "end"))
    out.append(text(612, py(h) + 4, f"{M * G * (h - 800) / 1000:.0f}", OCHRE, "end"))
out.append(text(40, 24, "height (m)") + text(596, 24, f"{it('U')} − {it('U')}({it('A')}) (kJ)", OCHRE))

labels = []
for name, color, dashes, pts in ROUTES:
    extra = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append(curve([(x, py(h)) for x, h in pts], color, 2.6, extra))
    steps = [b[1] - a[1] for a, b in zip(pts, pts[1:])]
    up, down = sum(s for s in steps if s > 0), -sum(s for s in steps if s < 0)
    assert up - down == 700
    label = f"up {up} m" + (f", down {down} m" if down else "")
    x, y, anchor = {"over the summit": (214, 1500, "end"), "direct": (284, 1300, "start"),
                    "winding": (404, 900, "start")}[name]
    labels.append(text(x, py(y) - 5, name, color, anchor) + text(x, py(y) + 13, label, color, anchor))
out += labels
for x, h, name, dx in ((110, 800, "A", -12), (500, 1500, "B", 14)):
    out.append(f'<circle cx="{x}" cy="{py(h):.1f}" r="5" fill="{INK}"/>' + text(x + dx, py(h) - 7, it(name)))
out.append(text(330, 338, f"net climb 700 m on every route: the work of gravity is −{M * G * 700 / 1000:.0f} kJ each time"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
