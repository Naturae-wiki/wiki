"""From the impacts of one molecule to a steady force on the wall.

Left: the path of a molecule in a box, with specular reflections: at the right-hand wall only v_x
changes sign. Right: the force it exerts on that wall against time: a pulse of area 2 m v_x every
2L/v_x. The dashed line is the average, m v_x^2/L, with the same area under it.
Used by content/thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/kinetic-theory-of-gases/wall-impacts.py
"""
from math import atan2, cos, hypot, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 270
X0, Y0, BW, BH = 24, 36, 220, 160       # the box; its width is L
V = (1.0, 0.36)                         # velocity (arbitrary units); V[1] > 0 points down
PX, PW, PY = 372, 262, 196              # right plot: first column, width, row of zero force
PERIOD, PULSE = 78.0, 6.0               # pixels between impacts and pixels an impact lasts
PEAK = 130.0                            # height of a pulse; the average is PEAK * PULSE / PERIOD


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, then back to the baseline."""
    return f'<tspan dy="4" font-size="9">{s}</tspan><tspan dy="-4">\u200b</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>'


def line(points, *style):
    """Polyline through pixel points, with the style arguments of path()."""
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style)


def arrow(x0, y0, x1, y1, color=INK, width=1.6, head=7):
    """Straight arrow from (x0, y0) to (x1, y1)."""
    a = atan2(y1 - y0, x1 - x0)
    p, q = ((x1 - head * cos(a + s), y1 - head * sin(a + s)) for s in (0.42, -0.42))
    xb, yb = x1 - 0.8 * head * cos(a), y1 - 0.8 * head * sin(a)
    return (line([(x0, y0), (xb, yb)], color, width)
            + f'<polygon points="{x1:.1f},{y1:.1f} {p[0]:.1f},{p[1]:.1f} {q[0]:.1f},{q[1]:.1f}" fill="{color}"/>')


out = []

# --- Left: straight flights with specular reflections, ending on the left-hand wall ---
x, y, vx, vy = X0 + 60.0, Y0 + 34.0, *V
route = [(x, y)]
while len(route) < 4:
    tx = ((X0 + BW if vx > 0 else X0) - x) / vx
    ty = ((Y0 + BH if vy > 0 else Y0) - y) / vy
    t = min(tx, ty)
    x, y = x + vx * t, y + vy * t
    route.append((x, y))
    if tx < ty:
        vx = -vx
    else:
        vy = -vy
out.append(f'<rect x="{X0}" y="{Y0}" width="{BW}" height="{BH}" fill="none" stroke="{INK}" stroke-width="2"/>')
out.append(line(route, BLUE, 1.3, "6 4"))
out.append(f'<circle cx="{route[0][0]:.1f}" cy="{route[0][1]:.1f}" r="5" fill="{BLUE}"/>')
hx, hy = route[1]
s = hypot(*V)
for sx, sy in ((-1, -1), (-1, 1)):                      # before and after the impact
    far = (hx + sx * 62 * V[0] / s, hy + sy * 62 * V[1] / s)
    pts = (*far, hx - 3, hy - 1) if sy < 0 else (hx - 3, hy + 1, *far)
    out.append(arrow(*pts, RED, 2.2, 9))
out.append(text(hx - 84, hy - 52, f'before: +{it("v")}{sub("x")}', "start", RED))
out.append(text(hx - 84, hy + 58, f'after: −{it("v")}{sub("x")}', "start", RED))
out.append(arrow(hx + 4, hy, hx + 44, hy, GREEN, 2.2, 9))
out.append(text(hx + 8, hy - 26, "momentum", "start", GREEN))
out.append(text(hx + 8, hy - 10, f'to wall 2{it("mv")}{sub("x")}', "start", GREEN))
yb = Y0 + BH + 18
out.append(arrow(X0 + 100, yb, X0, yb, INK, 1, 6) + arrow(X0 + 120, yb, X0 + BW, yb, INK, 1, 6))
out.append(text(X0 + 110, yb + 4, "L", "middle"))
out.append(text(X0, 24, "one molecule in a box"))

# --- Right: force on the right-hand wall against time ---
out.append(text(PX - 4, 24, "force on the right-hand wall"))
out.append(arrow(PX, PY, PX + PW + 10, PY, INK, 1, 6) + arrow(PX, PY, PX, 34, INK, 1, 6))
d = f"M{PX} {PY}"
hits = [PX + 26 + i * PERIOD for i in range(3)]
for h in hits:
    d += f"H{h:.1f}V{PY - PEAK:.1f}h{PULSE:.1f}V{PY}"
out.append(f'<path d="{d}z" fill="{GREEN}" stroke="{GREEN}"/>')
mean = PEAK * PULSE / PERIOD
out.append(line([(PX, PY - mean), (PX + PW, PY - mean)], OCHRE, 2, "7 4"))
out.append(text(hits[2] + 14, PY - mean - 26, "average force", "start", OCHRE))
out.append(text(hits[2] + 14, PY - mean - 9, f'{it("mv")}{sub("x")}² / {it("L")}', "start", OCHRE))
out.append(text(hits[0] + 14, 82, "area", "start", GREEN))
out.append(text(hits[0] + 14, 98, f'2{it("mv")}{sub("x")}', "start", GREEN))
out.append(arrow(hits[0] + 40, yb, hits[0] + 3, yb, INK, 1, 6) + arrow(hits[0] + 40, yb, hits[1] + 3, yb, INK, 1, 6))
out.append(text((hits[0] + hits[1]) / 2 - 15, yb + 18, f'2{it("L")} / {it("v")}{sub("x")}'))
out.append(text(PX + PW + 8, yb + 2, "time", "end"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
