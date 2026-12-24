"""A bead on a vertical hoop turning at constant rate about its vertical diameter. Left: the setup.
Right: the angle of the bead, and below it the energy E = T + U and the energy function h against
time, from a numerical solution of the equation of motion.
Used by content/mechanics/lagrangian-mechanics/energy-function.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/bead-on-hoop-h-and-energy.py
"""
from math import cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 360
M, R, OM, G = 0.10, 0.50, 6.0, 9.81  # bead (kg), hoop radius (m), hoop rate (rad/s), gravity
TH0, TMAX = radians(20), 3.0         # starting angle, from rest on the hoop, and time shown (s)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points):
    """SVG path data through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow with a filled head."""
    d = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by, h = x1 - size * ux, y1 - size * uy, size * 0.42
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {bx - h * uy:.1f},{by + h * ux:.1f} '
               f'{bx + h * uy:.1f},{by - h * ux:.1f}" fill="{color}"/>')



def acc(th):
    """Angular acceleration of the bead along the hoop."""
    return (OM * OM * cos(th) - G / R) * sin(th)


def energies(th, w):
    """Energy function h and energy E, in joules."""
    kin, rot = 0.5 * M * (R * w) ** 2, 0.5 * M * (R * OM * sin(th)) ** 2
    u = -M * G * R * cos(th)
    return kin - rot + u, kin + rot + u


# --- Solve with small leapfrog steps ---
th, w, dt, data = TH0, 0.0, 0.0005, []
for i in range(int(TMAX / dt) + 1):
    if i % 100 == 0:
        data.append((i * dt, th, *energies(th, w)))
    w += dt / 2 * acc(th)
    th += dt * w
    w += dt / 2 * acc(th)

# --- Left: the setup ---
CX, CY, S = 140, 185, 100
path(f"M{CX} 48V325", INK, 1, ' stroke-dasharray="8 3 2 3"')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="none" stroke="{INK}" stroke-width="3"/>')
a = radians(57)
bx, by = CX + S * sin(a), CY + S * cos(a)
path(f"M{CX} {CY}L{bx:.1f} {by:.1f}", INK, 1.2)
path(f"M{CX} {by:.1f}H{bx:.1f}", GREEN, 1.4, ' stroke-dasharray="5 3"')
path(f"M{CX} {CY + 34}A34 34 0 0 0 {CX + 34 * sin(a):.1f} {CY + 34 * cos(a):.1f}", INK, 1.2)
text(CX + 21, CY + 50, it("θ"))
text(CX + 46, CY + 22, it("R"))
text(CX + 6, by + 16, f"{it('R')} sin {it('θ')}", GREEN, "start")
dot(bx, by, RED, 7)
arrow(bx, by, bx, by + 48, RED)
text(bx + 7, by + 42, it("mg"), RED, "start")
path(f"M{CX - 24} 62A24 8 0 0 0 {CX + 22} 65", BLUE, 2)
out.append(f'<polygon points="{CX + 27},{58} {CX + 25},{69} {CX + 17},{62}" fill="{BLUE}"/>')
text(CX + 34, 66, f"{it('Ω')} = 6 rad/s, kept by a motor", BLUE, "start")

# --- Right: plots against time ---
X0, SX = 390, 82


def tx(t):
    return X0 + SX * t


def ay(deg):
    return 165 - deg * 0.95


def ey(e):
    return 270 - 75 * e


path(f"M{X0} 80V165H{tx(3.1):.1f}")
path("".join(f"M{X0} {ay(d):.1f}h-4" for d in (0, 30, 60, 90)) + "".join(f"M{tx(t / 2):.1f} 165v4" for t in range(7)))
for d in (0, 30, 60, 90):
    text(X0 - 8, ay(d) + 4, f"{d}°", INK, "end")
path(curve([(tx(t), ay(degrees(th))) for t, th, _, _ in data]), INK, 2)
text(0, 0, f"angle {it('θ')}", INK, "middle", ' transform="translate(338 122) rotate(-90)"')
path(f"M{X0} 215V322H{tx(3.1):.1f}")
path("".join(f"M{X0} {ey(e / 2):.1f}h-4" for e in (-1, 0, 1)) + "".join(f"M{tx(t / 2):.1f} 322v4" for t in range(7)))
path(f"M{X0} {ey(0)}H{tx(3.1):.1f}", INK, 0.6, ' stroke-dasharray="2 3"')
for e in (-0.5, 0, 0.5):
    text(X0 - 8, ey(e) + 4, f"{e:.1f}".replace("-", "−"), INK, "end")
for t in range(4):
    text(tx(t), 339, str(t))
path(curve([(tx(t), ey(e)) for t, _, _, e in data]), RED, 2.2, ' stroke-dasharray="7 4"')
path(curve([(tx(t), ey(h)) for t, _, h, _ in data]), BLUE, 2.4)
text(0, 0, "energy (J)", INK, "middle", ' transform="translate(338 268) rotate(-90)"')
text(tx(1.5), 355, "time (s)")
text(tx(1.5), 206, f"dashed: {it('E')} = {it('T')} + {it('U')}", RED)
text(tx(2.35), ey(-0.5) - 6, f"{it('h')}, constant", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
