"""A thrown dumbbell of two unequal masses, drawn at equal time steps.

Each end follows a looping path; the centre of mass follows the parabola of a single particle.
Used by content/mechanics/newtonian-dynamics/center-of-mass.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/tumbling-dumbbell.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript; the next text returns to the baseline with up()."""
    return f'<tspan dy="3" font-size="10">{s}</tspan>'


def up(s):
    return f'<tspan dy="-3">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color, width=2.2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 8 * cos(a), y1 - 8 * sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = " ".join(f"{px:.1f},{py:.1f}" for px, py in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}/><polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="none">']
G, VX, VY = 9.81, 3.6, 5.4                 # m/s^2, m/s
M1, M2, LEN = 2.0, 1.0, 0.60               # kg, kg, m
R1, R2 = LEN * M2 / (M1 + M2), LEN * M1 / (M1 + M2)   # distances of the ends from the centre of mass
T = 2 * VY / G
OMEGA = 2 * pi * 1.5 / T                   # one and a half turns during the flight
S = 135                                    # pixels per metre


def state(t):
    x, y = VX * t, VY * t - G * t * t / 2
    a = 0.6 - OMEGA * t
    p1 = x - R1 * cos(a), y - R1 * sin(a)
    p2 = x + R2 * cos(a), y + R2 * sin(a)
    # The definition of the centre of mass gives (x, y) back.
    assert abs((M1 * p1[0] + M2 * p2[0]) / (M1 + M2) - x) < 1e-9
    return (x, y), p1, p2


def pix(p):
    return 62 + S * p[0], 262 - S * p[1]


def path(k, n, style):
    pts = " ".join("%.1f,%.1f" % pix(state(T * i / n)[k]) for i in range(n + 1))
    return f'<polyline points="{pts}" {style}/>'


out.append(path(2, 60, f'stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="2 3"'))
out.append(path(1, 60, f'stroke="{RED}" stroke-width="1.3" stroke-dasharray="7 3"'))
out.append(path(0, 30, f'stroke="{INK}" stroke-width="2.2"'))
N = 8
for i in range(N + 1):
    c, a, b = (pix(p) for p in state(T * i / N))
    out.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{INK}" stroke-width="1.6"/>'
               f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="9" fill="{RED}"/>'
               f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="6" fill="{BLUE}"/>'
               f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="2"/>')
out.append(f'<circle cx="256" cy="178" r="9" fill="{RED}"/><path d="M272 178h26" stroke="{RED}" '
           f'stroke-width="1.3" stroke-dasharray="7 3"/>')
out.append(text(306, 182, "2 kg end", RED))
out.append(f'<circle cx="256" cy="202" r="6" fill="{BLUE}"/><path d="M272 202h26" stroke="{BLUE}" '
           f'stroke-width="1.3" stroke-dasharray="2 3"/>')
out.append(text(306, 206, "1 kg end", BLUE))
out.append(f'<path d="M272 226h26" stroke="{INK}" stroke-width="2.2"/><circle cx="256" cy="226" r="4" '
           f'fill="#fff" stroke="{INK}" stroke-width="2"/>')
out.append(text(306, 230, "center of mass: a parabola"))
out.append(f'<path d="M262 252v8h{S / 2:.1f}v-8" stroke="{INK}"/>')
out.append(text(262 + S / 4, 276, "0.5 m", anchor="middle"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
