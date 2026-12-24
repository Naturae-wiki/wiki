"""The Schwarzschild horizon in ingoing Eddington-Finkelstein coordinates, and a fall through it.
Lengths in units of the Schwarzschild radius r_s.

Left: time coordinate c t* = v - r against r. Ingoing light: straight lines at 45 degrees; outgoing
light: dr/d(ct*) = (1 - r_s/r)/(1 + r_s/r), i.e. ct* = r + 2 r_s ln|r/r_s - 1| + const. Future light
cones at several radii, and three outgoing rays that start near the horizon.
Right: radius of a body falling from rest at infinity, against its own time tau and against the
coordinate time t, both from the moment it passes r = 5 r_s.
Used by content/relativity/solutions/event-horizons.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/horizon-light-cones-and-fall.py
"""
from math import hypot, log, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 360
S = 92                      # left panel: pixels per r_s, both axes


def lx(r):
    return 45 + S * r


def ly(t):
    return 300 - S * t


def rx(t):
    return 440 + t / 16 * 215


def ry(r):
    return 300 - r / 5 * 255


def out_slope(r):
    """dr/d(ct*) of outgoing light."""
    return (1 - 1 / r) / (1 + 1 / r)


def out_ray(r):
    """ct* of an outgoing ray, up to a constant."""
    return r + 2 * log(abs(r - 1))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def poly(pts, color, extra=""):
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"{extra}/>')


def cone(r, t, size=0.42):
    """Future light cone at (r, ct*): ingoing edge at 45 degrees, outgoing edge from the metric."""
    k = out_slope(r)
    a = (r - size / sqrt(2), t + size / sqrt(2))
    n = hypot(k, 1)
    b = (r + size * k / n, t + size / n)
    return (f'<path d="M{lx(a[0]):.1f} {ly(a[1]):.1f}L{lx(r):.1f} {ly(t):.1f}L{lx(b[0]):.1f} {ly(b[1]):.1f}z" '
            f'fill="{BLUE}" fill-opacity="0.25" stroke="{BLUE}" stroke-width="1.6"/>')


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
RS = it("r") + '<tspan font-size="10" dy="3">s</tspan>'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: light cones ---
out.append(f'<path d="M{lx(0)} 300H{lx(3.5):.0f}" stroke="{INK}"/>')
out.append(f'<path d="M{lx(0)} 300V32" stroke="{INK}" stroke-width="4" stroke-dasharray="7 3"/>')
out.append(f'<path d="M{lx(1)} 300V32" stroke="{INK}" stroke-width="2.2"/>')
for r0, r1 in ((0.93, 0.05), (1.07, 3.5), (1.4, 3.5)):
    pts = []
    for i in range(61):
        r = r0 + (r1 - r0) * (i / 60) ** 2
        t = out_ray(r) - out_ray(r0)
        if t > 2.9 or r <= 0:
            break
        pts.append((lx(r), ly(t)))
    out.append(poly(pts, RED, ' stroke-dasharray="7 4"'))
for r, t in ((0.5, 0.55), (1, 1.25), (1.75, 0.12), (2.7, 0.3), (2.7, 1.9)):
    out.append(cone(r, t))
for n in (1, 2, 3):
    out.append(text(lx(n), 319, str(n), MID))
out.append(text(lx(0), 319, "0", MID))
out.append(text(lx(1.75), 343, f'{it("r")}/{RS}', MID))
out.append(text(lx(1), 22, "horizon", MID) + text(lx(0) - 12, 22, "singularity"))
out.append(f'<text transform="translate(28 190) rotate(-90)">{it("ct")}*/{RS}</text>')
# --- right: fall ---
out.append(f'<path d="M{rx(0)} 300H{rx(16)}M{rx(0)} 300V{ry(5):.0f}" stroke="{INK}" fill="none"/>')
out.append(f'<path d="M{rx(0)} {ry(1):.1f}H{rx(16)}" stroke="{INK}" stroke-dasharray="3 4"/>')
tau = [(2 / 3 * (5**1.5 - r**1.5), r) for r in (5 * (1 - i / 40) for i in range(41))]
out.append(poly([(rx(t), ry(r)) for t, r in tau], RED))
t, r, pts = 0.0, 5.0, [(0.0, 5.0)]
while t < 16:                        # coordinate time: dt = dr / ((1 - 1/r) sqrt(1/r))
    h = 0.002 * (r - 1)
    m = r - h / 2
    t += h * sqrt(m) / (1 - 1 / m)
    r -= h
    pts.append((t, r))
step = len(pts) // 45
out.append(poly([(rx(a), ry(b)) for a, b in pts[::step] if a <= 16], BLUE, ' stroke-dasharray="8 4"'))
for n in range(0, 6):
    out.append(text(rx(0) - 8, ry(n) + 5, str(n), END))
for n in (0, 5, 10, 15):
    out.append(f'<path d="M{rx(n):.1f} 300v4" stroke="{INK}"/>' + text(rx(n), 319, str(n), MID))
out.append(text(rx(0) - 8, 22, f'{it("r")}/{RS}'))
out.append(text(rx(3.5), 343, f'time, in units of {RS}<tspan dy="-3">/</tspan>{it("c")}'))
out.append(text(rx(3.4), ry(0.32), "own time τ", MID + f' fill="{RED}"'))
out.append(text(rx(7.6), ry(2.3), f'distant time {it("t")}', f' fill="{BLUE}"'))
out.append(text(rx(16), ry(1) + 18, "horizon", END))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"horizon crossed at tau = {2 / 3 * (5**1.5 - 1):.2f}, centre at {2 / 3 * 5**1.5:.2f} r_s/c")
