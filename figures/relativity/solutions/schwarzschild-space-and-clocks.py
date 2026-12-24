"""Space and clocks around a spherical mass, with lengths in units of the Schwarzschild radius r_s.

Left: section of the surface z = 2 sqrt(r_s (r - r_s)), whose slant length between two circles equals
the proper radial distance in the Schwarzschild geometry; marks at r = 1, 2, 3, 4, 5, 6 r_s.
Right: rate of a clock at rest, sqrt(1 - r_s/r), and radial stretch, 1/sqrt(1 - r_s/r), against r.
Used by content/relativity/solutions/schwarzschild-solution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/schwarzschild-space-and-clocks.py
"""
from math import log, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
S = 42                      # left panel: pixels per r_s, the same on both axes
XL, YL = 40, 250            # left panel: pixel of r = 0, z = 0


def proper(a, b):
    """Proper radial distance between the circles r = a and r = b, in units of r_s."""
    def f(x):
        return sqrt(x * (x - 1)) + log(sqrt(x) + sqrt(x - 1))
    return f(b) - f(a)


def z(r):
    return 2 * sqrt(r - 1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def rs(after=""):
    """r_s, followed by the text that goes back to the base line."""
    return it("r") + '<tspan font-size="10" dy="3">s</tspan>' + (f'<tspan dy="-3">{after}</tspan>' if after else "")


def lx(r):
    return XL + S * r


def ly(h):
    return YL - S * h


def rx(r):
    return 400 + (r - 0) / 8 * 260


def ry(v):
    return YL - v / 3 * 215


def poly(pts, color, extra=""):
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2.2"{extra}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: embedding profile ---
out.append(f'<path d="M{XL} {YL}H{lx(6.4):.0f}M{XL} {YL}V{ly(5):.0f}" stroke="{INK}" fill="none"/>')
for n in range(1, 7):
    out.append(f'<path d="M{lx(n)} {YL}V{ly(z(n)):.1f}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 4"/>')
    out.append(f'<text x="{lx(n)}" y="{YL + 18}" text-anchor="middle">{n}</text>')
out.append(poly([(lx(1 + (i / 40) ** 2 * 5.2), ly(z(1 + (i / 40) ** 2 * 5.2))) for i in range(41)], BLUE))
for n in range(1, 7):
    out.append(f'<circle cx="{lx(n)}" cy="{ly(z(n)):.1f}" r="4" fill="{BLUE}"/>')
for n in range(1, 6):
    m = n + 0.5 if n > 1 else 1.3
    out.append(f'<text x="{lx(m) - 8:.0f}" y="{ly(z(m)) - 7:.0f}" text-anchor="end" fill="{BLUE}">{proper(n, n + 1):.2f}</text>')
out.append(f'<text x="{lx(3.2):.0f}" y="{YL + 40}" text-anchor="middle">{it("r")}/{rs()}</text>')
out.append(f'<text x="{XL}" y="20">radial distance between circles, in {rs()}</text>')
# --- right: clock rate and radial stretch ---
out.append(f'<path d="M{rx(0)} {YL}H{rx(8)}M{rx(0)} {YL}V{ry(3):.0f}" stroke="{INK}" fill="none"/>')
out.append(f'<path d="M{rx(1):.1f} {YL}V{ry(3):.0f}" stroke="{INK}" stroke-dasharray="3 4"/>')
out.append(f'<path d="M{rx(0)} {ry(1):.1f}H{rx(8)}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 4"/>')
for n in range(0, 9, 2):
    out.append(f'<text x="{rx(n):.0f}" y="{YL + 18}" text-anchor="middle">{n}</text>')
for v in range(4):
    out.append(f'<text x="{rx(0) - 8:.0f}" y="{ry(v) + 5:.0f}" text-anchor="end">{v}</text>')
rate = [1 + (i / 40) ** 2 * 7 for i in range(41)]
out.append(poly([(rx(r), ry(sqrt(1 - 1 / r))) for r in rate], RED))
r0 = 9 / 8                  # where the stretch equals 3
stretch = [r0 + (i / 40) ** 2 * (8 - r0) for i in range(41)]
out.append(poly([(rx(r), ry(1 / sqrt(1 - 1 / r))) for r in stretch], BLUE, ' stroke-dasharray="8 4"'))
out.append(f'<text x="{rx(2.1):.0f}" y="{ry(1.62):.0f}" fill="{BLUE}">radial stretch 1/√(1 − {rs("/" + it("r") + ")")}</text>')
out.append(f'<text x="{rx(2.1):.0f}" y="{ry(0.42):.0f}" fill="{RED}">clock rate √(1 − {rs("/" + it("r") + ")")}</text>')
out.append(f'<text x="{rx(4):.0f}" y="{YL + 40}" text-anchor="middle">{it("r")}/{rs()}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
