"""Kinematics of a two-body decay in flight, and threshold energies.

Left: momenta (MeV/c) of the muon and of the neutrino from the decay of a charged pion that moves
at 0.5 c along x: the circle of radius p* = 29.8 MeV/c of the rest frame becomes one ellipse for each
product, p_x = gamma (p* cos + beta E*/c), p_y = p* sin. A pair with opposite p_y is drawn.
Right: least kinetic energy of the beam for p + p -> p + p + X against the rest energy of X, for a
proton target at rest, K = m_X c^2 (2 + m_X/2m_p), and in total for two equal colliding beams, m_X c^2.
Used by content/relativity/special-relativity/reaction-kinematics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/decay-ellipse-and-threshold.py
"""
from math import cos, degrees, asin, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
MPI, MMU, MP, MPI0 = 139.57039, 105.65838, 938.27209, 134.9768   # rest energies, MeV
BETA = 0.5
G = 1 / sqrt(1 - BETA**2)
P = (MPI**2 - MMU**2) / (2 * MPI)            # momentum of both products in the rest frame
E_MU = (MPI**2 + MMU**2) / (2 * MPI)
S = 2.45                                     # left panel: pixels per MeV/c


def lx(p):
    return 88 + S * p


def ly(p):
    return 165 - S * p


def boost(angle, energy):
    return G * (P * cos(angle) + BETA * energy), P * sin(angle)


def rx(m):
    return 425 + m / 2 * 230


def ry(k):
    return 270 - k / 7 * 220


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def arrow(a, b, color, extra=""):
    (x0, y0), (x1, y1) = a, b
    n = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 10 * u, y1 - 10 * v
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="2.2"{extra}/>'
            f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * v:.1f} {by + 4 * u:.1f}L{bx + 4 * v:.1f} {by - 4 * u:.1f}z" '
            f'fill="{color}"/>')


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: ellipses ---
out.append(f'<path d="M{lx(-25):.0f} {ly(0)}H{lx(108):.0f}M{lx(0)} {ly(45):.0f}V{ly(-45):.0f}" stroke="{INK}"/>')
for e, color, dash in ((E_MU, RED, ""), (P, BLUE, ' stroke-dasharray="7 4"')):
    out.append(f'<ellipse cx="{lx(G * BETA * e):.1f}" cy="{ly(0)}" rx="{S * G * P:.1f}" ry="{S * P:.1f}" '
               f'fill="none" stroke="{color}" stroke-width="2"{dash}/>')
f = radians(80)
mu, nu = boost(f, E_MU), boost(f + pi, P)
o = (lx(0), ly(0))
out.append(arrow(o, (lx(mu[0]), ly(mu[1])), RED))
out.append(arrow(o, (lx(nu[0]), ly(nu[1])), BLUE))
t_max = asin((P / MMU) / (G * BETA))
out.append(f'<path d="M{lx(0)} {ly(0)}L{lx(72 * cos(t_max)):.1f} {ly(72 * sin(t_max)):.1f}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(text(lx(74), ly(33), "muon", f' fill="{RED}"') + text(lx(20), ly(-38), "neutrino", f' fill="{BLUE}"'))
for v in (40, 80):
    out.append(f'<path d="M{lx(v):.1f} {ly(0)}v5" stroke="{INK}"/>' + text(lx(v), ly(0) + 19, str(v), MID))
out.append(text(lx(0), ly(45) - 10, f'{it("p")}<tspan font-size="10" dy="3">y</tspan>', MID))
out.append(text(lx(40), 310, f'{it("p")}<tspan font-size="10" dy="3">x</tspan><tspan dy="-3">, in MeV/</tspan>{it("c")}'))
# --- right: thresholds ---
out.append(f'<path d="M{rx(0)} 270H{rx(2)}M{rx(0)} 270V{ry(7):.0f}" stroke="{INK}" fill="none"/>')
for v in range(0, 8, 2):
    out.append(f'<path d="M{rx(0)} {ry(v):.1f}h-4" stroke="{INK}"/>' + text(rx(0) - 8, ry(v) + 5, str(v), END))
for v in (0, 0.5, 1, 1.5, 2):
    out.append(f'<path d="M{rx(v):.1f} 270v4" stroke="{INK}"/>' + text(rx(v), 289, f"{v:g}", MID))
mp = MP / 1000


def fixed(m):
    return m * (2 + m / (2 * mp))


pts = " ".join(f"{rx(i / 10):.1f},{ry(fixed(i / 10)):.1f}" for i in range(21))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
out.append(f'<path d="M{rx(0)} {ry(0)}L{rx(2)} {ry(2):.1f}" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="7 4"/>')
for m, name, dx, dy in ((MPI0 / 1000, "pion: 0.28", -8, -46), (2 * mp, "proton + antiproton: 5.63", -10, -4)):
    out.append(f'<circle cx="{rx(m):.1f}" cy="{ry(fixed(m)):.1f}" r="4.5" fill="{INK}"/>')
    out.append(text(rx(m) + dx, ry(fixed(m)) + dy, name, END if dx < -9 else ""))
out.append(f'<path d="M{rx(MPI0 / 1000) + 2:.1f} {ry(0.28) - 7:.1f}l6 -34" stroke="{INK}"/>')
out.append(text(rx(1.02), ry(2.9), "target at rest", END + f' fill="{RED}"'))
out.append(text(rx(1.95), ry(0.4), "colliding beams", END + f' fill="{BLUE}"'))
out.append(text(rx(0) - 20, 26, "least kinetic energy, GeV"))
out.append(text(rx(1), 314, "rest energy of the new particles, GeV", MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"p* = {P:.2f}, largest muon angle {degrees(t_max):.1f} deg, thresholds {fixed(MPI0/1000):.4f} {fixed(2*mp):.4f}")
