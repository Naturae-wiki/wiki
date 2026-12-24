"""CHSH: the four measurement axes, and |S| as a function of the angle between neighbours.

Axes a, b, a', b' at 0, phi, 2 phi, 3 phi. With S = E(a,b) - E(a,b') + E(a',b) + E(a',b'), the
singlet E = -cos gives |S| = |3 cos(phi) - cos(3 phi)|; the local model E = -1 + 2 angle/pi gives
the dashed line, never above 2.
Used by content/quantum-mechanics/foundations-and-interpretations/chsh-inequality.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/chsh-settings-and-violation.py
"""
from math import cos, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"


def singlet(t):
    return -cos(radians(t))


def local(t):
    t = t % 360
    return -1 + 2 * min(t, 360 - t) / 180


def chsh(E, phi):
    return abs(3 * E(phi) - E(3 * phi))


out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 300" width="660" height="300" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: the axes at the best angle, 45 degrees between neighbours ---
cx, cy, r = 140, 195, 115
out.append('<text x="140" y="20" text-anchor="middle" font-weight="bold">Best settings (spin)</text>')
for ang, name, color, dash in ((0, "a", BLUE, ""), (90, "a′", BLUE, ""),
                               (45, "b", RED, "7 4"), (135, "b′", RED, "7 4")):
    c, s = cos(radians(ang)), sin(radians(ang))
    x, y = cx + r * c, cy - r * s
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="{color}" stroke-width="2.2"{extra}/>')
    tip = [(x + 4 * c, y - 4 * s), (x - 8 * c - 4 * s, y + 8 * s - 4 * c), (x - 8 * c + 4 * s, y + 8 * s + 4 * c)]
    out.append(f'<polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in tip)}" fill="{color}"/>')
    out.append(f'<text x="{cx + (r + 16) * c:.1f}" y="{cy - (r + 16) * s + 5:.1f}" text-anchor="middle" '
               f'font-size="14" font-weight="bold">{name}</text>')
for k in range(3):
    m = radians(45 * k + 22.5)
    p, q = radians(45 * k + 4), radians(45 * k + 41)
    out.append(f'<path d="M{cx + 38 * cos(p):.1f} {cy - 38 * sin(p):.1f}A38 38 0 0 0 '
               f'{cx + 38 * cos(q):.1f} {cy - 38 * sin(q):.1f}" fill="none" stroke="{INK}"/>')
    out.append(f'<text x="{cx + 57 * cos(m):.1f}" y="{cy - 57 * sin(m) + 4:.1f}" text-anchor="middle">45°</text>')
out.append('<text x="140" y="232" text-anchor="middle">solid: first side, dashed: second side</text>')
out.append('<text x="140" y="252" text-anchor="middle">b′ and a are 135° apart</text>')

# --- Right: |S| against the angle ---
x0, x1, y0, y1 = 350, 635, 245, 40
X = lambda t: x0 + (x1 - x0) * t / 90
Y = lambda v: y0 - (y0 - y1) * v / 3
d = f"M{x0} {y1}V{y0}H{x1}"
for t in (0, 15, 30, 45, 60, 75, 90):
    d += f"M{X(t):.1f} {y0}v4"
    out.append(f'<text x="{X(t):.1f}" y="{y0 + 17}" text-anchor="middle">{t}°</text>')
for v in (0, 1, 2, 3):
    d += f"M{x0} {Y(v):.1f}h-4"
    out.append(f'<text x="{x0 - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v}</text>')
out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
out.append(f'<rect x="{x0}" y="{Y(2 * sqrt(2)):.1f}" width="{x1 - x0}" height="{Y(2) - Y(2 * sqrt(2)):.1f}" '
           f'fill="{BLUE}" fill-opacity="0.12"/>')
out.append(f'<path d="M{x0} {Y(2):.1f}H{x1}M{x0} {Y(2 * sqrt(2)):.1f}H{x1}" stroke="{INK}" stroke-width="0.8"/>')
pts = " ".join(f"{X(t):.1f},{Y(chsh(singlet, t)):.1f}" for t in range(0, 91, 3))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
pts = " ".join(f"{X(t):.1f},{Y(chsh(local, t)):.1f}" for t in (0, 60, 90))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 4"/>')
out.append(f'<circle cx="{X(45):.1f}" cy="{Y(2 * sqrt(2)):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(f'<text x="{x0 - 8}" y="20">|<tspan font-style="italic">S</tspan>|</text>')
out.append(f'<text x="{x1}" y="{Y(2 * sqrt(2)) - 8:.1f}" text-anchor="end">quantum maximum 2√2</text>')
out.append(f'<text x="{X(3):.1f}" y="{Y(2) + 16:.1f}">local bound 2</text>')
out.append(f'<path d="M{X(5):.1f} {Y(1.05):.1f}h26" stroke="{BLUE}" stroke-width="2.2"/>'
           f'<text x="{X(5) + 33:.1f}" y="{Y(1.05) + 4:.1f}">singlet state</text>')
out.append(f'<path d="M{X(5):.1f} {Y(0.75):.1f}h26" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 4"/>'
           f'<text x="{X(5) + 33:.1f}" y="{Y(0.75) + 4:.1f}">a local model</text>')
out.append(f'<text x="{(x0 + x1) / 2}" y="{y0 + 37}" text-anchor="middle">angle φ between neighbouring axes</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
