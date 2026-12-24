"""Gravitational redshift: two wave crests in the Schwarzschild metric, and clocks on satellites.

Left: spacetime diagram (r horizontal, ct vertical, in units of r_s) of two successive crests sent
from a source at rest at r = 1.3 r_s to a receiver at rest at r = 4 r_s, along the radial light rays
c t = r + r_s ln(r/r_s - 1) + const. The second ray is the first one shifted in t.
Right: gain per day of a clock on a circular orbit of radius r over a clock at rest on the
(non-rotating) Earth: gravitational part, part due to the orbital speed, and their sum.
Used by content/relativity/solutions/gravitational-redshift.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/redshift-crests-and-satellite-clocks.py
"""
from math import log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
GM, C, R_E, DAY = 3.986004e14, 299792458.0, 6.371e6, 86400.0  # Earth, SI units
RA, RB, DT = 1.3, 4.0, 1.7  # source, receiver, coordinate time between crests (units of r_s)
YB = 270


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def lx(r):
    return 40 + 55 * (r - 0.6)


def ly(t):
    return YB - 27 * (t + 0.4)


def ray(r):
    """ct on a radial outgoing light ray, zero at the source."""
    return r - RA + log((r - 1) / (RA - 1))


def rx(x):
    return 400 + (x - 1) / 7 * 255


def ry(v):
    return 178 - v * 2.5


def grav(x):
    return GM / C**2 / R_E * (1 - 1 / x) * DAY * 1e6


def speed(x):
    return -GM / (2 * x * R_E * C**2) * DAY * 1e6


def poly(pts, color, extra=""):
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2.2"{extra}/>')


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: two crests ---
out.append(f'<path d="M{lx(0.6):.0f} {YB}H{lx(5):.0f}M{lx(0.6):.0f} {YB}V28" stroke="{INK}" fill="none"/>')
out.append(f'<path d="M{lx(1):.1f} {YB}V28" stroke="{INK}" stroke-dasharray="3 4"/>')
for r in (RA, RB):
    out.append(f'<path d="M{lx(r):.1f} {YB}V28" stroke="{INK}" stroke-width="2.5"/>')
rs = [RA + (RB - RA) * (i / 30) ** 1.5 for i in range(31)]
for k, extra in ((0, ""), (1, ' stroke-dasharray="8 4"')):
    out.append(poly([(lx(r), ly(ray(r) + k * DT)) for r in rs], RED, extra))
for r, side in ((RA, 1), (RB, 1)):
    y0, y1 = ly(ray(r)), ly(ray(r) + DT)
    x = lx(r) + 9 * side
    out.append(f'<path d="M{x - 4:.1f} {y0:.1f}h8M{x - 4:.1f} {y1:.1f}h8M{x:.1f} {y0:.1f}V{y1:.1f}" '
               f'stroke="{BLUE}" stroke-width="1.8"/>')
out.append(text(lx(RB) + 17, ly(ray(RB) + DT / 2) + 5, f'Δ{it("t")}', f' fill="{BLUE}"'))
out.append(text(lx(RA) + 40, ly(0.35), f'the same Δ{it("t")}', f' fill="{BLUE}"'))
out.append(f'<path d="M{lx(RA) + 37:.0f} {ly(0.5):.0f}L{lx(RA) + 15:.0f} {ly(0.75):.0f}" stroke="{BLUE}"/>')
out.append(text(lx(RA) + 4, 20, "source", MID))
out.append(text(lx(RB), 20, "receiver", MID))
out.append(text(lx(RA) + 5, YB + 18, "1.3", MID))
out.append(text(lx(1) - 5, YB + 18, "1", MID))
out.append(text(lx(RB), YB + 18, "4", MID))
out.append(text(lx(2.7), YB + 42, f'{it("r")}/{it("r")}<tspan font-size="10" dy="3">s</tspan>', MID))
out.append(text(lx(0.6) - 10, 150, f'{it("ct")}', MID))
# --- right: satellite clocks ---
out.append(f'<path d="M{rx(1):.0f} 28V{YB}M{rx(1):.0f} {ry(0):.0f}H{rx(8):.0f}M{rx(1):.0f} {YB}H{rx(8):.0f}" stroke="{INK}" fill="none"/>')
for v in (-20, 0, 20, 40, 60):
    out.append(text(rx(1) - 8, ry(v) + 5, str(v).replace("-", "−"), END))
for n in range(1, 9):
    out.append(f'<path d="M{rx(n):.1f} {YB}v4" stroke="{INK}"/>')
    out.append(text(rx(n), YB + 18, str(n), MID))
xs = [1 + 7 * (i / 40) ** 1.5 for i in range(41)]
out.append(poly([(rx(x), ry(grav(x))) for x in xs], RED, ' stroke-dasharray="8 4"'))
out.append(poly([(rx(x), ry(speed(x))) for x in xs], BLUE, ' stroke-dasharray="2 4"'))
out.append(poly([(rx(x), ry(grav(x) + speed(x))) for x in xs], INK))
g = 2.6562e7 / R_E
out.append(f'<circle cx="{rx(g):.1f}" cy="{ry(grav(g) + speed(g)):.1f}" r="4.5" fill="{INK}"/>')
out.append(text(rx(g) + 4, ry(grav(g) + speed(g)) + 20, "GPS: +38.5"))
out.append(text(rx(4.4), ry(52), "gravity", f' fill="{RED}"'))
out.append(text(rx(3.2), ry(-20), "orbital speed", f' fill="{BLUE}"'))
out.append(text(rx(1) - 8, 18, "clock gain, μs per day"))
out.append(text(rx(4.5), YB + 42, f'orbit radius {it("r")} / Earth radius', MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
