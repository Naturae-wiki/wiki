"""Free propagator of an electron and its action on a wave packet.

Left: real part of K(x, t; 0, 0) at t = 10 fs; its local wavelength at x is h t / (m x), the de
Broglie wavelength of an electron that covers x in the time t. Right: densities at 0, 10 and 20 fs
of a Gaussian packet (width 0.5 nm, momentum of a 1 eV electron), from the integral with K.
Used by content/quantum-mechanics/path-integral/propagator.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/path-integral/free-propagator-and-packet.py
"""
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
HBAR, M_E, EV = 1.054571817e-34, 9.1093837e-31, 1.602176634e-19
D = HBAR / M_E * 1e18 * 1e-15          # hbar/m in nm^2/fs
V0 = sqrt(2 * EV / M_E) * 1e9 * 1e-15  # speed of a 1 eV electron in nm/fs
S0 = 0.5                               # initial width, nm
Y0, Y1 = 250, 40


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def lx(x):
    return 60 + (x + 8) / 16 * 250


def ly(k):
    return (Y0 + Y1) / 2 - k / 0.45 * (Y0 - Y1) / 2


def rx(x):
    return 400 + (x + 3) / 22 * 265


def ry(d):
    return Y0 - d / 0.88 * (Y0 - Y1)


def line(pts, colour, dash="", width=1.8):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" stroke="{colour}" stroke-width="{width}"{style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none" stroke-linejoin="round">']
T = 10.0
amp = sqrt(1 / (2 * pi * D * T))  # 1/nm
out.append(f'<path stroke="{INK}" d="M60 {Y1}V{Y0}H310M400 {Y1}V{Y0}H665'
           + "".join(f"M{lx(x):.1f} {Y0}v4" for x in range(-8, 9, 4))
           + "".join(f"M60 {ly(k):.1f}h-4" for k in (-.4, -.2, 0, .2, .4))
           + "".join(f"M{rx(x):.1f} {Y0}v4" for x in range(0, 19, 6))
           + "".join(f"M400 {ry(d):.1f}h-4" for d in (0, .2, .4, .6, .8)) + '"/>')
for s in (1, -1):
    out.append(f'<path d="M60 {ly(s * amp):.1f}H310" stroke="{RED}" stroke-dasharray="6 4"/>')
xs = [-8 + i * 0.05 for i in range(321)]
out.append(line([(lx(x), ly(amp * cos(x * x / (2 * D * T) - pi / 4))) for x in xs], BLUE, width=1.6))
for t, c, dash in ((0, INK, "7 3"), (10, BLUE, ""), (20, GREEN, "2 3")):
    s = S0 * sqrt(1 + (D * t / (2 * S0 * S0)) ** 2)
    xc = V0 * t
    pts = [(xc + s * u / 8) for u in range(-30, 31)]
    pts = [x for x in pts if -3 <= x <= 19]
    out.append(line([(rx(x), ry(exp(-(x - xc) ** 2 / (2 * s * s)) / (s * sqrt(2 * pi)))) for x in pts],
                    c, dash, 2.1))
out.append("</g>")


def text(x, y, s, anchor="start", colour=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}">{s}</text>')


for x in range(-8, 9, 4):
    text(lx(x), Y0 + 18, str(x).replace("-", "−"), "middle")
for k in (-.4, -.2, 0, .2, .4):
    text(52, ly(k) + 4, f"{k:g}".replace("-", "−"), "end")
for x in range(0, 19, 6):
    text(rx(x), Y0 + 18, str(x), "middle")
for d in (0, .2, .4, .6, .8):
    text(392, ry(d) + 4, f"{d:g}", "end")
text(185, Y0 + 40, "end point x (nm), start at 0", "middle")
text(532, Y0 + 40, "position x (nm)", "middle")
text(60, 20, f"Re {it('K')} (nm⁻¹) at {it('t')} = 10 fs; dashed: ±|{it('K')}|")
text(400, 20, "density of a packet (nm⁻¹)")
text(rx(0) + 24, ry(.72), f"{it('t')} = 0")
text(rx(V0 * 10), ry(.345), "10 fs", "middle", BLUE)
text(rx(V0 * 20), ry(.195), "20 fs", "middle", GREEN)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
