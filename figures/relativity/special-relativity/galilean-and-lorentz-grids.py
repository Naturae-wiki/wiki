"""Coordinate grid of a moving frame S' drawn on the axes of S: Galilean and Lorentz versions.

S' moves at v = 0.5 c along x. Left: Galilean rule x' = x - v t, t' = t. Right: Lorentz
transformation. Solid lines are x' = 0, 1, 2, ...; dashed lines are ct' = 0, 1, 2, ...
A light pulse from the origin (thick, x = ct) crosses the Galilean grid at c/2 but the Lorentz
grid at c. All line positions and the marked events are computed.
Used by content/relativity/special-relativity/lorentz-transformations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/galilean-and-lorentz-grids.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 352
BETA = 0.5
GAMMA = 1 / sqrt(1 - BETA**2)
M = 3.6                     # both axes run from 0 to M
SIDE, Y0 = 256, 300         # side of each square plot and pixel row of its bottom
PANELS = (52, 380)          # pixel column of the left edge of each plot


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def clipped(a, slope):
    """Points where u = a + slope * w enters and leaves the square 0..M, as (u, w) pairs."""
    lo, hi = 0.0, M
    if slope:
        lo, hi = max(lo, -a / slope), min(hi, (M - a) / slope)
    elif not 0 <= a <= M:
        return None
    return ((a + slope * lo, lo), (a + slope * hi, hi)) if hi - lo > 1e-6 else None


def grid(lorentz):
    """Lines x' = n as x = a + beta ct, and ct' = n as ct = a + slope x, in units of the axes."""
    k = 1 / GAMMA if lorentz else 1.0
    tilt = BETA if lorentz else 0.0
    positions, times = [], []
    for n in range(-3, 5):
        seg = clipped(n * k, BETA)
        if seg:
            positions.append((n, seg))
        seg = clipped(n * k, tilt)
        if seg:
            times.append((n, [(w, u) for u, w in seg]))   # here w is x and u is ct
    return positions, times


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for x0, lorentz in zip(PANELS, (False, True)):
    def px(x):
        return x0 + x / M * SIDE

    def py(ct):
        return Y0 - ct / M * SIDE

    def seg(p, q):
        return f"M{px(p[0]):.1f} {py(p[1]):.1f}L{px(q[0]):.1f} {py(q[1]):.1f}"

    positions, times = grid(lorentz)
    for lines, color, dash in ((positions, BLUE, ""), (times, RED, ' stroke-dasharray="6 4"')):
        thin = "".join(seg(*s) for n, s in lines if n)
        axis = "".join(seg(*s) for n, s in lines if n == 0)
        out.append(f'<g fill="none" stroke="{color}"{dash}><path d="{thin}"/>'
                   f'<path d="{axis}" stroke-width="2.6"/></g>')
    # axes of S, light ray
    out.append(f'<path d="M{x0} {Y0 - SIDE - 8}V{Y0}H{x0 + SIDE + 8}" fill="none" stroke="{INK}"/>')
    ticks = "".join(f"M{px(n):.1f} {Y0}v5M{x0} {py(n):.1f}h-5" for n in range(1, 4))
    out.append(f'<path d="{ticks}" stroke="{INK}"/>')
    out.append(f'<path d="{seg((0, 0), (M, M))}" stroke="{OCHRE}" stroke-width="4"/>')
    # event on the light ray
    ev = GAMMA * (1 + BETA) if lorentz else 2.0      # x = ct of the event
    xp = GAMMA * (ev - BETA * ev) if lorentz else ev - BETA * ev
    tp = GAMMA * (ev - BETA * ev) if lorentz else ev
    out.append(f'<circle cx="{px(ev):.1f}" cy="{py(ev):.1f}" r="5.5" fill="{INK}"/>')
    lx, ly = px(ev) + 13, py(ev) + 14
    out.append(f'<rect x="{lx - 4:.1f}" y="{ly - 14:.1f}" width="98" height="18" fill="#fff"/>')
    out.append(f'<text x="{lx:.1f}" y="{ly:.1f}">{it("x′")} = {xp:.0f}, {it("ct′")} = {tp:.0f}</text>')
    # text
    name = "Lorentz: light at c in S′" if lorentz else "Galilei: light at c/2 in S′"
    out.append(f'<g text-anchor="middle"><text x="{x0 + SIDE / 2}" y="20" font-size="15">{name}</text>')
    for n in range(1, 4):
        out.append(f'<text x="{px(n):.1f}" y="{Y0 + 19}">{n}</text>')
        out.append(f'<text x="{x0 - 13}" y="{py(n) + 5:.1f}">{n}</text>')
    out.append(f'<text x="{x0 + SIDE / 2}" y="{Y0 + 40}">position x in S</text>')
    out.append(f'<text transform="translate({x0 - 30} {Y0 - SIDE / 2}) rotate(-90)">'
               f'time ct in S</text></g>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
