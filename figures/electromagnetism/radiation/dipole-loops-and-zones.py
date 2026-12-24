"""Electric field lines of an oscillating dipole at one instant, and its field strength against distance.

Left: with p = p0 cos(wt) along z, the lines of E are the curves sin^2(theta) h(x) = const, where
x = kr, tau = wt - x and h = cos(tau)/x - sin(tau). Drawn at wt = 1.5, for |const| = 0.25, 0.5, 0.75.
Right: amplitudes on the equator, 1/x^3 (static), 1/x (radiation) and the total |1/x^3 - i/x^2 - 1/x|.
Used by content/electromagnetism/radiation/oscillating-dipole-radiation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/dipole-loops-and-zones.py
"""
from math import asin, atan2, cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 345
CX, CY, S, WT = 170, 178, 11.8, 1.5           # dipole, pixels per unit of kr, phase
XMIN, XMAX = 0.75, 12.3
X0, X1, Y0, Y1 = 420, 700, 285, 40            # right plot

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def h(x):
    return cos(WT - x) / x - sin(WT - x)


def root(lo, hi, c):
    """Point between lo and hi where |h| = c."""
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (abs(h(lo)) > c) == (abs(h(m)) > c) else (lo, m)
    return (lo + hi) / 2


# --- Left: field lines ---
STEP = 0.02
grid = [XMIN + i * STEP for i in range(int((XMAX - XMIN) / STEP) + 1)]
for c in (0.25, 0.5, 0.75):
    runs, cur = [], []
    for a, b in zip(grid, grid[1:]):
        ina, inb = abs(h(a)) > c, abs(h(b)) > c
        if ina:
            cur.append(a)
        if ina != inb:
            cur.append(root(a, b, c))
            if ina:
                runs.append(cur)
                cur = []
    if cur:
        runs.append(cur)
    d = ""
    for run in runs:
        n = min(14, len(run) - 1)             # denser near the ends, where the curve turns
        xs = [run[0] + (run[-1] - run[0]) * (1 - cos(pi * i / n)) / 2 for i in range(n + 1)]
        th = [asin(min(1.0, sqrt(c / max(abs(h(x)), c)))) for x in xs]
        up = [(x * sin(t), x * cos(t)) for x, t in zip(xs, th)]
        for sx in (1, -1):
            top = [(CX + sx * S * u, CY - S * v) for u, v in up]
            low = [(CX + sx * S * u, CY + S * v) for u, v in up]
            closed_in, closed_out = abs(th[0] - pi / 2) < .05, abs(th[-1] - pi / 2) < .05
            if closed_out and closed_in:
                chains = [top + low[::-1] + top[:1]]
            elif closed_out:
                chains = [top + low[::-1]]
            elif closed_in:
                chains = [top[::-1] + low]
            else:
                chains = [top, low]
            for ch in chains:
                d += "M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in ch)
    out.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-linejoin="round"/>')
out.append(f'<path d="M{CX} {CY + 7}V{CY - 3}" stroke="{RED}" stroke-width="4"/>'
           f'<polygon points="{CX},{CY - 10} {CX - 6},{CY - 1} {CX + 6},{CY - 1}" fill="{RED}"/>')
lam = 2 * pi * S
out.append(f'<path d="M20 334H{20 + lam:.1f}M20 329v10M{20 + lam:.1f} 329v10" stroke="{INK}" fill="none"/>')
text(20 + lam + 8, 339, "one wavelength", "start")
text(CX, 18, "field lines at one instant")


# --- Right: amplitudes on log scales, x from 0.1 to 10, field from 0.05 to 1000 ---
LO, HI = -1.3, 3.0


def px(x):
    return X0 + (log10(x) + 1) / 2 * (X1 - X0)


def py(v):
    return Y0 - (log10(v) - LO) / (HI - LO) * (Y0 - Y1)


ticks = "".join(f"M{px(x):.1f} {Y0}v5" for x in (0.1, 1, 10))
ticks += "".join(f"M{X0} {py(v):.1f}h-5" for v in (0.1, 1, 10, 100, 1000))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{px(1):.1f} {py(60):.0f}V{Y0}" stroke="{INK}" stroke-dasharray="1 5"/>')
for f, color, dash, w, xa, xb in (
        (lambda x: x**-3, RED, ' stroke-dasharray="2 4"', 2.4, .1, 10**(-LO / 3)),
        (lambda x: 1 / x, GREEN, ' stroke-dasharray="8 4"', 2.2, .1, 10),
        (lambda x: abs(x**-3 - 1j * x**-2 - 1 / x), INK, "", 2.4, .1, 10)):
    pts = [xa * (xb / xa) ** (i / 40) for i in range(41)]
    out.append('<polyline points="' + " ".join(f"{px(x):.1f},{py(f(x)):.1f}" for x in pts)
               + f'" fill="none" stroke="{color}" stroke-width="{w}"{dash}/>')
for x in (0.1, 1, 10):
    text(px(x), Y0 + 20, f"{x:g}")
for v in (0.1, 1, 10, 100, 1000):
    text(X0 - 9, py(v) + 4, f"{v:g}", "end")
text((X0 + X1) / 2, Y0 + 42, "distance, kr")
text(X0 - 40, 18, "electric field on the equator", "start")
text(px(0.2), py(330), "near zone:", "start")
text(px(0.2), py(330) + 17, "static dipole, 1/r³", "start", RED)
text(px(1.7), py(4.2), "far zone:", "start")
text(px(1.7), py(4.2) + 17, "radiation, 1/r", "start", GREEN)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
