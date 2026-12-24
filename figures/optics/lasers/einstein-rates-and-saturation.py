"""Einstein's rate equations: balance of the three processes, and approach to the steady state.

Left: a two-level system (equal degeneracies) in equilibrium with radiation of 0.5 photons per mode;
the widths of the arrows are proportional to the rates. Right: fraction of the atoms in the upper level
after the radiation is switched on, for four mean photon numbers per mode.
Used by content/optics/lasers/einstein-coefficients.md.
"""
from math import atan2, cos, exp, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


W, H = 660, 350

# --- Left: rates in units of A21 N ---
NB = 0.5
n2 = NB / (1 + 2 * NB)
n1 = 1 - n2
rates = [("absorption", NB * n1, 1), ("spontaneous", n2, -1), ("stimulated", NB * n2, -1)]
YU, YL = 90, 255
line([(16, YU), (300, YU)], w=2.5)
line([(16, YL), (300, YL)], w=2.5)
text(16, YU - 40, f"upper level: {n2:.0%} of the atoms".replace("%", " %"), "start")
text(16, YL + 48, f"lower level: {n1:.0%} of the atoms".replace("%", " %"), "start")
for (name, r, d), c, x in zip(rates, (BLUE, RED, OCHRE), (62, 160, 258)):
    w = 100 * r
    a, b = (YL - 3, YU + 4) if d > 0 else (YU + 3, YL - 4)
    neck = b + 20 * d
    hw = w / 2 + 9
    pts = [(x - w / 2, a), (x - w / 2, neck), (x - hw, neck), (x, b), (x + hw, neck), (x + w / 2, neck), (x + w / 2, a)]
    line(pts + pts[:1], c, 1.4, fill=c, extra=' fill-opacity=".35"')
    text(x, YU - 14 if d > 0 else YL + 22, name, color=c)
    text(x + w / 2 + 6, 178, f"{r:.3f}", "start")
text(158, 330, "rates in units of A × number of atoms")

# --- Right: n2(t) = n2_inf (1 - exp(-(1 + 2 nb) t)), t in units of 1/A21 ---
X = lambda t: 392 + 84 * t
Y = lambda f: 280 - 420 * f
line([(X(0), Y(0.58)), (X(0), Y(0)), (X(3) + 8, Y(0))])
for t in range(4):
    line([(X(t), Y(0)), (X(t), Y(0) + 4)])
    text(X(t), Y(0) + 18, str(t))
for f in range(0, 6):
    line([(X(0) - 4, Y(f / 10)), (X(0), Y(f / 10))])
    text(X(0) - 8, Y(f / 10) + 4.5, f"{f / 10:g}", "end")
line([(X(0), Y(0.5)), (X(3), Y(0.5))], INK, 1.2, "2 3")
text(X(1.5), Y(0.5) - 9, "limit: equal populations")
for nb, c, d in ((0.1, GREEN, "2 3"), (0.5, OCHRE, "9 3 2 3"), (2, RED, "8 4"), (10, BLUE, "")):
    lim, k = nb / (1 + 2 * nb), 1 + 2 * nb
    ts = [3 * (i / 60) ** 2 for i in range(61)]
    line([(X(t), Y(lim * (1 - exp(-k * t)))) for t in ts], c, 2, d)
    text(X(3), Y(lim) + (-9 if nb == 0.1 else 18), f"{nb:g} photons per mode" if nb == 0.1 else f"{nb:g}", "end", c)
text(X(1.5), 330, "time, in units of 1/A")
text(X(1.5), 16, "fraction of atoms in the upper level")
save(W, H)
