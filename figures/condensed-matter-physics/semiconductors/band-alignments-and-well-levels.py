"""Three alignments of band edges, and the bound states of electrons in a thin GaAs layer.

Left: schematic type I, II and III alignments. Right: conduction band edge of a 10 nm GaAs layer
between Al0.3Ga0.7As barriers, step 0.261 eV, masses 0.067 and 0.092 m_e, with the three bound
levels and their envelope functions; psi and psi'/m are continuous at the interfaces.
Used by content/condensed-matter-physics/semiconductors/heterostructures.md.

Run: python figures/condensed-matter-physics/semiconductors/band-alignments-and-well-levels.py
"""
from math import cos, exp, sin, sqrt
from pathlib import Path

from scipy.constants import e, hbar, m_e
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 330
STEP, L, MW, MB = 0.261, 10e-9, 0.067 * m_e, 0.092 * m_e


def waves(E):
    """Wave number in the well and decay constant in the barrier, E in eV."""
    return sqrt(2 * MW * E * e) / hbar, sqrt(2 * MB * (STEP - E) * e) / hbar


def mismatch(E, odd):
    K, q = waves(E)
    a = K * L / 2
    if odd:
        return K / MW * cos(a) + q / MB * sin(a)
    return K / MW * sin(a) - q / MB * cos(a)


def psi(x, E, odd):
    K, q = waves(E)
    f = sin if odd else cos
    if abs(x) <= L / 2:
        return f(K * x)
    s = f(K * L / 2) * exp(-q * (abs(x) - L / 2))
    return -s if odd and x < 0 else s


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def sub(s, low):
    return f'{s}<tspan font-size="9" dy="3">{low}</tspan><tspan dy="-3">&#8203;</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# (name, subtitle, edges of A: Ec Ev, edges of B: Ec Ev) as pixel rows; A | B | A
CASES = (("type I", "straddling", (90, 230), (120, 205)), ("type II", "staggered", (90, 185), (135, 235)),
         ("type III", "broken gap", (80, 145), (170, 245)))
for i, (name, note, a, b) in enumerate(CASES):
    x = 30 + i * 118
    for x0, w, (c, v) in ((x, 32, a), (x + 32, 36, b), (x + 68, 32, a)):
        out.append(f'<rect x="{x0}" y="{v}" width="{w}" height="{270 - v}" fill="#9db4c4"/>')
    out.append(f'<path d="M{x} {a[0]}h32V{b[0]}h36V{a[0]}h32" fill="none" stroke="{RED}" stroke-width="2.2"/>')
    out.append(f'<path d="M{x} {a[1]}h32V{b[1]}h36V{a[1]}h32" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
    out.append(text(x + 16, 290, "A") + text(x + 50, 290, "B") + text(x + 84, 290, "A"))
    out.append(text(x + 50, 24, name, extra=' font-weight="bold"') + text(x + 50, 40, note))
    out.append(f'<circle cx="{x + 50}" cy="{b[0] - 8}" r="4.5" fill="{RED}"/>')
    for hx in ([x + 50] if i == 0 else [x + 16, x + 84]):
        hv = b[1] if i == 0 else a[1]
        out.append(f'<circle cx="{hx}" cy="{hv + 9}" r="4.5" fill="#ffffff" stroke="{BLUE}" stroke-width="1.6"/>')
out.append(text(12, 94, sub("E", "c"), RED, "start") + text(12, 234, sub("E", "v"), BLUE, "start"))
out.append(text(198, 316, "filled dot: electron; open dot: hole", extra=' font-size="11"'))


def px(x):
    return 545 + x * 1e9 / 11 * 125


def py(E):
    return 268 - E / 0.32 * 215


# --- Right: well with levels ---
out.append(text(545, 24, "electrons in 10 nm of GaAs", extra=' font-weight="bold"'))
out.append(f'<path d="M420 {py(0.31):.1f}V268' + "".join(f"M420 {py(v / 10):.1f}h-4" for v in range(4)) + f'" fill="none" stroke="{INK}"/>')
for v in range(4):
    out.append(text(412, py(v / 10) + 4, v * 100, anchor="end"))
out.append(text(0, 0, "energy (meV)", extra=f' transform="translate(380 {py(0.15):.0f}) rotate(-90)"'))
ta, tb = py(STEP), py(0)
out.append(f'<path d="M420 {ta:.1f}H{px(-5e-9):.1f}V{tb:.1f}H{px(5e-9):.1f}V{ta:.1f}H670" fill="none" stroke="{INK}" stroke-width="2.4"/>')
roots = []
for odd in (False, True):
    grid = [STEP * (i + 0.5) / 400 for i in range(400)]
    roots += [(brentq(mismatch, a, b, args=(odd,)), odd) for a, b in zip(grid, grid[1:])
              if mismatch(a, odd) * mismatch(b, odd) < 0]
for (E, odd), color, dash in zip(sorted(roots), (RED, BLUE, GREEN), ("", "7 4", "2 3")):
    out.append(f'<path d="M{px(-5e-9):.1f} {py(E):.1f}H{px(5e-9):.1f}" stroke="{INK}" stroke-width="0.8"/>')
    pts = " ".join(f"{px(x * 1e-10):.1f},{py(E) - 17 * psi(x * 1e-10, E, odd):.1f}" for x in range(-80, 81, 4))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="{dash or "none"}"/>')
    out.append(text(px(8.3e-9), py(E) + (18 if E > 0.2 else 4), f"{E * 1e3:.0f} meV", color, "start"))
out.append(text(px(-8e-9), 290, "AlGaAs") + text(px(0), 290, "GaAs") + text(px(8e-9), 290, "AlGaAs"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
