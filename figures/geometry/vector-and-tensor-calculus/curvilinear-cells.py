"""Coordinate cells of polar and spherical coordinates, with sides h_i dq_i.

Used by content/geometry/vector-and-tensor-calculus/curvilinear-coordinates.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/curvilinear-cells.py
"""
from math import atan2, cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, alpha=1):
    """Polyline through pixel points."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += f' fill-opacity="{alpha}"' if alpha < 1 else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{extra}/>')


def arrow(p, q, color=INK, width=1.8, head=8, dash=""):
    """Straight arrow from pixel point p to q."""
    a = atan2(q[1] - p[1], q[0] - p[0])
    bx, by = q[0] - head * cos(a), q[1] - head * sin(a)
    sx, sy = 0.42 * head * sin(a), 0.42 * head * cos(a)
    line([p, (bx, by)], color, width, dash)
    line([q, (bx + sx, by - sy), (bx - sx, by + sy)], color, 0.5, fill=color, close=True)


def text(x, y, s, color=INK, anchor="middle", size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
               f'fill="{color}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i, up=False):
    """Italic symbol with a subscript (or superscript)."""
    d = -5 if up else 4
    return f'{it(s)}<tspan dy="{d}" font-size="10">{i}</tspan><tspan dy="{-d}"> </tspan>'


def write(w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


# --- Left: polar grid, two cells with the same steps, unit vectors at two points ---
OX, OY, S = 40, 285, 62          # origin and pixels per unit of rho


def pol(rho, deg):
    return OX + S * rho * cos(radians(deg)), OY - S * rho * sin(radians(deg))


def cell(rho, deg, d_rho=1.0, d_deg=15):
    arc = [deg + d_deg * k / 6 for k in range(7)]
    line([pol(rho, a) for a in arc] + [pol(rho + d_rho, a) for a in reversed(arc)],
         RED, 2, fill=RED, alpha=0.2, close=True)


for rho in (1, 2, 3, 4):
    line([pol(rho, a) for a in range(0, 91, 5)], INK, 0.7)
for deg in range(0, 91, 15):
    line([pol(0, 0), pol(4, deg)], INK, 0.7)
cell(1, 15)
cell(3, 15)
for rho, deg in ((3, 60), (3, 0)):
    p, a = pol(rho, deg), radians(deg)
    arrow(p, (p[0] + 44 * cos(a), p[1] - 44 * sin(a)), BLUE, 2.4)
    arrow(p, (p[0] - 44 * sin(a), p[1] - 44 * cos(a)), GREEN, 2.4, dash="5 3")
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3.5" fill="{INK}"/>')
hat = lambda s, i: f'{it(s)}\u0302<tspan dy="4" font-size="10">{i}</tspan>'
text(162, 111, hat("e", "ρ"), BLUE, "start")
text(88, 112, hat("e", "φ"), GREEN, "end")
text(270, 301, hat("e", "ρ"), BLUE)
text(236, 243, hat("e", "φ"), GREEN, "start")
text(*[c + d for c, d in zip(pol(3.5, 30), (2, -8))], "dρ", RED)
x, y = pol(4, 22.5)
text(x + 6, y + 2, "ρ dφ", RED, "start")
text(OX, 20, "(a) plane polar grid", anchor="start")

# --- Right: spherical cell in an oblique view ---
CX, CY, R, AZ, EL = 440, 235, 150, radians(28), radians(20)


def view(r, th, ph):
    th, ph = radians(th), radians(ph)
    x, y, z = r * sin(th) * cos(ph), r * sin(th) * sin(ph), r * cos(th)
    return (CX + R * (y * cos(AZ) - x * sin(AZ)),
            CY - R * (z * cos(EL) - sin(EL) * (x * cos(AZ) + y * sin(AZ))))


def edge(a, b, color, width=2, dash="", n=8):
    line([view(*(p + (q - p) * k / n for p, q in zip(a, b))) for k in range(n + 1)], color, width, dash)


r0, r1, t0, t1, p0, p1 = 1.0, 1.32, 42, 62, 45, 75
arrow(view(0, 0, 0), view(1.35, 0, 0), INK, 1.2)
arrow(view(0, 0, 0), view(1.25, 90, 0), INK, 1.2)
arrow(view(0, 0, 0), view(1.35, 90, 90), INK, 1.2)
text(CX + 9, CY - 1.35 * R * cos(EL) + 4, it("z"), anchor="start")
x, y = view(1.25, 90, 0)
text(x - 9, y + 6, it("x"))
x, y = view(1.35, 90, 90)
text(x + 10, y + 5, it("y"))
for ph in (p0, p1):
    line([view(0, 0, 0), view(r0 * sin(radians(t1)), 90, ph)], INK, 0.8, "3 3")
    line([view(r0 * sin(radians(t1)), 90, ph), view(r0, t1, ph)], INK, 0.8, "3 3")
    line([view(0, 0, 0), view(r0, t0, ph)], INK, 0.8)
line([view(r0 * cos(radians(t0)), 0, 0), view(r0, t0, p0)], OCHRE, 1.5, "6 3")
faces = [[(r1, t0, p0), (r1, t0, p1), (r1, t1, p1), (r1, t1, p0)]]
line([view(*c) for c in faces[0]], RED, 0.1, fill=RED, alpha=0.2, close=True)
for ph in (p0, p1):                       # edges along r
    for th in (t0, t1):
        edge((r0, th, ph), (r1, th, ph), BLUE)
for r in (r0, r1):
    for ph in (p0, p1):                   # edges along theta
        edge((r, t0, ph), (r, t1, ph), GREEN, 2, "5 3")
    for th in (t0, t1):                   # edges along phi
        edge((r, th, p0), (r, th, p1), RED, 2.4)
x, y = view(r0, t1, p0)
text(x - 4, y + 10, "dr", BLUE, "end")
x, y = view(r1, (t0 + t1) / 2, p1)
text(x + 8, y + 2, "r dθ", GREEN, "start")
x, y = view(r0, t1, p1)
text(x + 7, y + 22, "r sin θ dφ", RED, "start")
x, y = view(r0 * 0.5, 0, 0)
text(CX - 6, view(r0 * cos(radians(t0)), 0, 0)[1] + 4, "r sin θ", OCHRE, "end")
text(370, 20, "(b) spherical cell", anchor="start")
write(660, 330)
