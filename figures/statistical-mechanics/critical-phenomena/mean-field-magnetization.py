"""Mean-field theory of the Ising model with z = 4 neighbours and no external field.

Left: graphical solution of m = tanh(z J m / k T): the curves for three temperatures against the
straight line. Right: the resulting spontaneous magnetization compared with the exact result for
the square lattice.
Used by content/statistical-mechanics/critical-phenomena/mean-field-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/critical-phenomena/mean-field-magnetization.py
"""
from math import log, sinh, sqrt, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 290
Y0, Y1 = 240, 24
Z = 4
TC2 = 2 / log(1 + sqrt(2))


def solve(tau):
    """Positive root of m = tanh(m / tau), with tau = T / T_c < 1, by bisection."""
    lo, hi = 1e-9, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tanh(mid / tau) > mid else (lo, mid)
    return lo


def lx(m):
    return 52 + m / 1.2 * 260


def rx(T):
    return 400 + T / 5 * 262


def y(m):
    return Y0 - m / 1.2 * (Y0 - Y1)


def line(pts, fx, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{fx(a):.1f},{y(b):.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
ticks = f"M{lx(0)} {Y1}V{Y0}H{lx(1.2)}M{rx(0)} {Y1}V{Y0}H{rx(5)}"
ticks += "".join(f"M{lx(m):.1f} {Y0}v4" for m in (0, .5, 1))
ticks += "".join(f"M{rx(T):.1f} {Y0}v4" for T in range(6))
ticks += "".join(f"M{x0} {y(m):.1f}h-4" for m in (0, .5, 1) for x0 in (lx(0), rx(0)))
out.append(f'<path d="{ticks}" fill="none" stroke="{INK}"/>')

grid = [i / 25 for i in range(31)]
out.append(line([(0, 0), (1.15, 1.15)], lx, INK))
for tau, color, dash in ((0.5, BLUE, ""), (1, RED, "7 4"), (1.5, GREEN, "2 4")):
    out.append(line([(m, tanh(m / tau)) for m in grid], lx, color, dash))
m = solve(0.5)
out.append(f'<circle cx="{lx(m):.1f}" cy="{y(m):.1f}" r="5" fill="{BLUE}"/>')
out.append(f'<circle cx="{lx(0):.1f}" cy="{y(0):.1f}" r="4" fill="#fff" stroke="{INK}"/>')
sub = '<tspan dy="3" font-size="9">c</tspan>'
Tc = "T" + sub
out.append(f'<text x="{lx(.09):.1f}" y="{y(.70):.1f}" fill="{BLUE}">0.5 {Tc}</text>')
out.append(f'<text x="{lx(.95):.1f}" y="{y(.66):.1f}" fill="{RED}">T = {Tc}</text>')
out.append(f'<text x="{lx(.95):.1f}" y="{y(.45):.1f}" fill="{GREEN}">1.5 {Tc}</text>')
out.append(f'<text x="{lx(1.12):.1f}" y="{y(1.165):.1f}" text-anchor="end">line: left side, m</text>')

taus = [i / 40 for i in range(4, 36)] + [1 - 10 ** (-k / 5) for k in range(5, 20)]
out.append(line([(0, 1)] + [(Z * t, solve(t)) for t in sorted(taus)] + [(Z, 0), (5, 0)], rx, BLUE))
T2 = [i / 20 for i in range(8, 43)] + [TC2 * (1 - 10 ** (-k / 4)) for k in range(5, 24)]
ex = [(T, (1 - sinh(2 / T) ** -4) ** 0.125) for T in sorted(T2)]
out.append(line([(0, 1)] + ex + [(TC2, 0)], rx, RED, "7 4"))
out.append(f'<text x="{rx(3.1):.1f}" y="{y(.84):.1f}" fill="{BLUE}">mean field, z = 4</text>')
out.append(f'<text x="{rx(2.15):.1f}" y="{y(.30):.1f}" fill="{RED}" text-anchor="end">exact,</text>')
out.append(f'<text x="{rx(2.15):.1f}" y="{y(.22):.1f}" fill="{RED}" text-anchor="end">square lattice</text>')

out.append('<g text-anchor="middle">')
for v in (0, .5, 1):
    out.append(f'<text x="{lx(v):.1f}" y="{Y0 + 17}">{v:g}</text>')
for T in range(6):
    out.append(f'<text x="{rx(T):.1f}" y="{Y0 + 17}">{T}</text>')
out.append(f'<text x="{lx(.6):.1f}" y="{Y0 + 38}">magnetization per spin m</text>')
out.append(f'<text x="{rx(2.5):.1f}" y="{Y0 + 38}">temperature T, in units of J/k</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">right side, tanh(zJm/kT)</text>')
out.append(f'<text transform="translate(362 {(Y0 + Y1) / 2}) rotate(-90)">spontaneous magnetization m</text></g>')
out.append('<g text-anchor="end">')
for v in (0, .5, 1):
    out.append(f'<text x="{lx(0) - 7:.1f}" y="{y(v) + 4:.1f}">{v:g}</text>'
               f'<text x="{rx(0) - 7:.1f}" y="{y(v) + 4:.1f}">{v:g}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
