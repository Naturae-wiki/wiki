"""Parallel transport of a phase around a loop, and its independence of the gauge.

(a) A U(1) bundle over a closed loop: over each point stands a fibre, the circle of phases (cut
open and drawn as a vertical segment). The connection lifts the loop to a curve in the bundle; it
returns to the same fibre a height q Phi / hbar = 2 pi / 3 above its start.
(b) The transported phase against the distance along the loop in two gauges; the curves differ on
the way, but the change over the whole loop is the same.
Used by content/geometry/differential-geometry/fiber-bundles-and-gauge-connections.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/phase-transport-holonomy.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 320
HOL = 2 * pi / 3
CX, CY, RX, RY = 160, 268, 118, 28     # base loop
BOT, HT = 215, 130                     # bottom of the bundle (centre) and height of 2 pi
START = 0.55                           # phase at which the transport starts


def base(s):
    """Point of the loop at fraction s, starting at the front."""
    a = pi / 2 + 2 * pi * s
    return CX - RX * cos(a), RY * sin(a)


def lift(s):
    x, dy = base(s)
    return x, BOT + dy - HT * (START + HOL * s) / (2 * pi)


def gauge2(s):
    """Phase in a gauge changed by lambda(s) = 1.1 sin(2 pi s) + 0.5 (cos(4 pi s) - 1)."""
    return HOL * s + 1.1 * sin(2 * pi * s) + 0.5 * (cos(4 * pi * s) - 1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(pts, color, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" {extra}/>'


def bx(s):
    return 405 + s * 215


def by(p):
    return 235 - (p + 0.5) / 4.0 * 185


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">']
out.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" stroke-width="2"/>')
out.append(f'<ellipse cx="{CX}" cy="{BOT}" rx="{RX}" ry="{RY}" stroke-width="0.7"/>'
           f'<ellipse cx="{CX}" cy="{BOT - HT}" rx="{RX}" ry="{RY}" stroke-width="0.7"/>')
fib = ""
for i in range(16):
    x, dy = base(i / 16)
    fib += f"M{x:.1f} {BOT + dy:.1f}v{-HT}"
out.append(f'<path d="{fib}" stroke-width="0.7" stroke-opacity="0.55"/>')
xf, dyf = base(0)
out.append(f'<path d="M{xf:.1f} {BOT + dyf:.1f}v{-HT}" stroke-width="1.6"/>')
out.append(f'<path d="M{xf:.1f} {BOT + dyf + 4:.1f}V{CY + dyf - 5:.1f}" stroke-dasharray="2 3"/>')
back = [i / 60 for i in range(61) if 0.25 <= i / 60 <= 0.75]
out.append(poly([lift(i / 60) for i in range(16)], BLUE, 'stroke-width="2.5"'))
out.append(poly([lift(s) for s in back], BLUE, 'stroke-width="2.5" stroke-dasharray="6 3"'))
out.append(poly([lift(i / 60) for i in range(45, 61)], BLUE, 'stroke-width="2.5"'))
xs, ys = lift(0)
xe, ye = lift(1)
out.append(f'<path d="M{xs + 9:.1f} {ys:.1f}h6V{ye:.1f}h-6" stroke="{RED}" stroke-width="1.5"/>')
# (b)
out.append(f'<path d="M{bx(0)} 50V{by(-0.5):.1f}H{bx(1)}M{bx(0)} {by(0):.1f}H{bx(1)}'
           + "".join(f"M{bx(s):.1f} {by(-0.5):.1f}v4" for s in (0, 0.5, 1))
           + "".join(f"M{bx(0)} {by(p):.1f}h-4" for p in (0, pi / 3, 2 * pi / 3, pi)) + '" stroke-width="1"/>')
out.append(f'<path d="M{bx(0)} {by(HOL):.1f}H{bx(1)}" stroke="{RED}" stroke-dasharray="2 3"/>')
out.append(poly([(bx(s / 40), by(HOL * s / 40)) for s in (0, 40)], BLUE, 'stroke-width="2"'))
out.append(poly([(bx(s / 50), by(gauge2(s / 50))) for s in range(51)], GREEN, 'stroke-width="2" stroke-dasharray="7 4"'))
out.append("</g>")
out.append(f'<circle cx="{xs:.1f}" cy="{ys:.1f}" r="4.5"/><rect x="{xe - 4.5:.1f}" y="{ye - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
out.append(f'<circle cx="{xf:.1f}" cy="{CY + dyf:.1f}" r="4"/>')
out.append(f'<circle cx="{bx(0)}" cy="{by(0):.1f}" r="4.5"/><rect x="{bx(1) - 4.5:.1f}" y="{by(HOL) - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
out.append('<text x="8" y="18">(a) lifting a loop into the bundle</text><text x="352" y="18">(b) transported phase in two gauges</text>')
out.append(f'<text x="{xs + 20:.1f}" y="{(ys + ye) / 2 + 4:.1f}" fill="#fff" stroke="#fff" stroke-width="4">{it("q")}Φ/ħ</text>')
out.append(f'<text x="{xs + 20:.1f}" y="{(ys + ye) / 2 + 4:.1f}" fill="{RED}">{it("q")}Φ/ħ</text>')
out.append(f'<text x="{xs - 38:.1f}" y="{ys + 5:.1f}" stroke="#fff" stroke-width="4" paint-order="stroke">start</text>')
out.append(f'<text x="{xe - 32:.1f}" y="{ye - 7:.1f}" fill="{RED}" stroke="#fff" stroke-width="4" paint-order="stroke">end</text>')
out.append(f'<text x="{CX + RX + 8}" y="{BOT - HT + 14}">fibre:</text><text x="{CX + RX + 8}" y="{BOT - HT + 29}">phase</text>')
out.append(f'<text x="{CX + RX + 8}" y="{BOT - HT + 44}">0 to 2π</text>')
out.append(f'<text x="{CX - 46}" y="{CY + 5}">loop in space</text>')
for p, s in ((0, "0"), (pi / 3, "π/3"), (2 * pi / 3, "2π/3"), (pi, "π")):
    out.append(f'<text x="{bx(0) - 8}" y="{by(p) + 4:.1f}" text-anchor="end">{s}</text>')
for s, l in ((0, "0"), (0.5, "½"), (1, "1")):
    out.append(f'<text x="{bx(s) - 4:.1f}" y="{by(-0.5) + 18:.1f}">{l}</text>')
out.append(f'<text x="435" y="{by(-0.5) + 37:.1f}">fraction of the loop travelled</text>')
out.append(f'<text x="{bx(0.6):.1f}" y="{by(1.72):.1f}" fill="{BLUE}" text-anchor="end">first gauge</text>')
out.append(f'<text x="{bx(0.22):.1f}" y="{by(-0.33):.1f}" fill="{GREEN}">second gauge</text>')
out.append(f'<text x="{bx(0.5):.1f}" y="{by(HOL) - 8:.1f}" fill="{RED}">same final change</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
