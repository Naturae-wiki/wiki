"""Left: a double pendulum in two configurations, A and B, with some intermediate ones.
Right: the same configurations as points of its configuration space, the square of the two angles
theta1 and theta2; opposite edges are the same angle, so the square closes into a torus.
Used by content/mechanics/lagrangian-mechanics/generalized-coordinates.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/double-pendulum-configuration-space.py
"""
from math import cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.5, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


def write(parts, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


L1, L2, SCALE = 0.4, 0.3, 215       # rod lengths in metres, pixels per metre
A, B = (30, 60), (-60, -100)        # (theta1, theta2) in degrees
OX, OY = 160, 85                    # pivot
SX, SY, SIDE = 400, 40, 200         # square of angles from -180 to 180 degrees


def path(s):
    """Configuration at parameter s in [0, 1] on a smooth path from A to B."""
    return (A[0] + s * (B[0] - A[0]), A[1] + s * (B[1] - A[1]) + 70 * sin(pi * s))


def joints(t1, t2):
    x1 = OX + SCALE * L1 * sin(radians(t1))
    y1 = OY + SCALE * L1 * cos(radians(t1))
    return (x1, y1), (x1 + SCALE * L2 * sin(radians(t2)), y1 + SCALE * L2 * cos(radians(t2)))


def sq(t1, t2):
    return SX + (t1 + 180) / 360 * SIDE, SY + SIDE - (t2 + 180) / 360 * SIDE


out = [line([(OX - 34, OY), (OX + 34, OY)], INK, 3)]
for s in (0.25, 0.5, 0.75):
    p1, p2 = joints(*path(s))
    out.append(line([(OX, OY), p1, p2], "#b5aea6", 1.2))
    out.append(dot(*p1, 3, "#b5aea6") + dot(*p2, 3, "#b5aea6"))
for (t1, t2), color, dash, name in ((A, BLUE, "", "A"), (B, RED, "7 4", "B")):
    p1, p2 = joints(t1, t2)
    out.append(line([(OX, OY), p1, p2], color, 2.5, dash))
    out.append(dot(*p1, 7, color) + dot(*p2, 6, color))
    out.append(text(p2[0] + (12 if name == "A" else -12), p2[1] + 4, name,
                    "start" if name == "A" else "end", color, 14))
# angles of configuration A
p1, p2 = joints(*A)
out.append(line([(OX, OY), (OX, OY + 62)], INK, 1, "3 3"))
out.append(line([p1, (p1[0], p1[1] + 50)], INK, 1, "3 3"))
out.append(line([(OX + 48 * sin(radians(5 * i)), OY + 48 * cos(radians(5 * i))) for i in range(7)], INK, 1))
out.append(line([(p1[0] + 28 * sin(radians(10 * i)), p1[1] + 28 * cos(radians(10 * i)))
                 for i in range(7)], INK, 1))
out.append(text(OX + 8, OY + 40, f'{it("θ")}₁'))
out.append(text(p1[0] + 15, p1[1] + 42, f'{it("θ")}₂'))
out.append(text(OX, 22, "Real space: two bobs, four coordinates", "middle", size=13))

# --- configuration space ---
out.append(text(SX + SIDE / 2, 22, "Configuration space: one point", "middle", size=13))
x0, x1, y0, y1 = SX, SX + SIDE, SY, SY + SIDE
out.append(line([(x0, y0), (x0, y1)], INK, 2) + line([(x1, y0), (x1, y1)], INK, 2))
out.append(line([(x0, y0), (x1, y0)], INK, 2, "5 3") + line([(x0, y1), (x1, y1)], INK, 2, "5 3"))
ax, ay = sq(0, 0)
out.append(line([(ax, y0), (ax, y1)], INK, 0.5) + line([(x0, ay), (x1, ay)], INK, 0.5))
out.append(line([sq(*path(i / 24)) for i in range(25)], INK, 1.5, "2 3"))
for s in (0.25, 0.5, 0.75):
    out.append(dot(*sq(*path(s)), 3, "#8d857c"))
for (t1, t2), color, name in ((A, BLUE, "A"), (B, RED, "B")):
    x, y = sq(t1, t2)
    out.append(dot(x, y, 5, color))
    out.append(text(x + 10, y + 5, name, "start", color, 14))
for t1 in (-180, 180):
    for t2 in (-180, 180):
        x, y = sq(t1, t2)
        out.append(f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="{OCHRE}"/>')
for v in (-180, 0, 180):
    lab = f"{v}°".replace("-", "−")
    out.append(text(sq(v, 0)[0], y1 + 20, lab, "middle"))
    out.append(text(x0 - 10, sq(0, v)[1] + 4, lab, "end"))
out.append(text(SX + SIDE / 2 + 50, y1 + 20, f'{it("θ")}₁', "middle"))
out.append(text(x0 - 12, ay - 46, f'{it("θ")}₂', "end"))
out.append(text(SX + SIDE / 2, y1 + 42, "corners: one configuration, both rods up", "middle", OCHRE))
write(out, 660, 300)
