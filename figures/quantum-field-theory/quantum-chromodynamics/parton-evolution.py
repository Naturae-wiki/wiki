"""Factorization: separation of scales, and the evolution of a parton distribution.

Left: a hard collision of two protons as a product of two parton distributions f and one
short-distance cross section. Right: momentum-weighted valence u-quark distribution of the model
proton of the parton-model page, x u_v = 3.963 x^0.7 (1-x)^3 taken at Q = 2 GeV, and the same
distribution at Q = 100 GeV from the lowest-order evolution equation, solved exactly for the
moments and inverted numerically.
Used by content/quantum-field-theory/quantum-chromodynamics/factorization-theorems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/quantum-chromodynamics/parton-evolution.py
"""
from cmath import exp as cexp, log as clog
from math import gamma, log, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
YT, YB = 30, 266
A_Z, M_Z, M_B = 0.1176, 91.1876, 4.18
NORM = 2 * gamma(4.7) / (gamma(0.7) * gamma(4))     # two valence u quarks


def run(a, q0, q, b0):
    """One-loop coupling."""
    return a / (1 + b0 * a / (2 * pi) * log(q / q0))


A_B = run(A_Z, M_Z, M_B, 23 / 3)
A_2, A_100 = run(A_B, M_B, 2.0, 25 / 3), run(A_Z, M_Z, 100.0, 23 / 3)


def psi(z):
    """Digamma function of a complex argument with positive real part."""
    s = 0
    while z.real < 8:
        s -= 1 / z
        z += 1
    return s + clog(z) - 1 / (2 * z) - 1 / (12 * z ** 2) + 1 / (120 * z ** 4) - 1 / (252 * z ** 6)


def splitting(n):
    """Moment of the quark splitting function P_qq."""
    return 4 / 3 * (1.5 + 1 / (n * (n + 1)) - 2 * (psi(n + 1) + 0.5772156649015329))


def moment(n, evolved):
    a = n - 0.3
    m = NORM * 6 / (a * (a + 1) * (a + 2) * (a + 3))
    if evolved:
        p = splitting(n)
        m *= cexp(-2 * p * (3 / 25 * log(A_B / A_2) + 3 / 23 * log(A_100 / A_B)))
    return m


def xu(x, evolved=True):
    """x u_v(x) from the inverse Mellin transform (Simpson rule along Re n = 1.5)."""
    h, n, s = 0.05, 2400, 0
    for i in range(n + 1):
        z = complex(1.5, i * h)
        w = 1 if i in (0, n) else 4 if i % 2 else 2
        s += w * (moment(z, evolved) * cexp((1 - z) * log(x))).real
    return s * h / 3 / pi


def px(x):
    return 396 + x * 268


def py(v):
    return YB - v / 0.8 * (YB - YT)


if __name__ == "__main__":
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}" stroke-width="1.6">']
    for y, s in ((70, 1), (230, -1)):
        out.append(f'<path d="M14 {y - 4}H60M14 {y}H60M14 {y + 4}H60"/>')
        out.append(f'<path d="M96 {y - 8 * s}H300M98 {y}H300" stroke="{GREEN}" stroke-dasharray="7 3"/>')
        out.append(f'<path d="M90 {y + 14 * s}L160 {150 - 20 * s}" stroke-width="2.2"/>')
    out.append('<path d="M194 138L300 112M194 162L300 188" stroke-width="2.2"/></g>')
    for y in (70, 230):
        out.append(f'<ellipse cx="78" cy="{y}" rx="21" ry="25" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<circle cx="176" cy="150" r="25" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    out.append(f'<g text-anchor="middle"><text x="78" y="75" fill="{BLUE}">f</text>'
               f'<text x="78" y="235" fill="{BLUE}">f</text><text x="176" y="155" fill="{RED}">σ̂</text>'
               f'<text x="24" y="56">P₁</text><text x="24" y="252">P₂</text>'
               f'<text x="98" y="124">x₁P₁</text><text x="98" y="186">x₂P₂</text></g>')
    out.append(f'<text x="196" y="50" fill="{GREEN}">spectators</text>')
    out.append(f'<text x="212" y="146" fill="{RED}">hard collision,</text>'
               f'<text x="212" y="162" fill="{RED}">time ~ 1/Q</text>')
    out.append(f'<text x="14" y="24" fill="{BLUE}">parton distribution, scale 1 GeV</text>')
    out.append(f'<text x="14" y="296" fill="{BLUE}">parton distribution, scale 1 GeV</text>')
    out.append(f'<g fill="none" stroke="{INK}"><path d="M{px(0):.1f} {YT}V{YB}H{px(1):.1f}'
               + "".join(f"M{px(i / 5):.1f} {YB}v4" for i in range(6))
               + "".join(f"M{px(0):.1f} {py(i / 5):.1f}h-4" for i in range(5)) + '"/>')
    xs = [0.003, 0.01, 0.02, 0.03, 0.045] + [0.06 + 0.02 * i for i in range(46)] + [0.98]
    for f, c, d in ((lambda x: NORM * x ** .7 * (1 - x) ** 3, INK, ' stroke-dasharray="7 4"'),
                    (xu, BLUE, "")):
        p = " ".join(f"{px(x):.1f},{py(max(f(x), 0)):.1f}" for x in xs)
        out.append(f'<polyline points="{p}" stroke="{c}" stroke-width="2.2"{d}/>')
    out.append(f'<path d="M524 46h28" stroke-width="2.2" stroke-dasharray="7 4"/>'
               f'<path d="M524 66h28" stroke="{BLUE}" stroke-width="2.2"/></g>')
    out.append('<text x="560" y="50">Q = 2 GeV</text><text x="560" y="70">Q = 100 GeV</text>')
    out.append('<g text-anchor="middle">')
    for i in range(6):
        out.append(f'<text x="{px(i / 5):.1f}" y="{YB + 18}">{i / 5:g}</text>')
    out.append(f'<text x="{px(.5):.1f}" y="{YB + 40}">momentum fraction x</text>')
    out.append(f'<text transform="translate(350 {(YT + YB) / 2}) rotate(-90)">x times valence u density</text></g>')
    out.append('<g text-anchor="end">')
    for i in range(5):
        out.append(f'<text x="{px(0) - 8:.1f}" y="{py(i / 5) + 4:.1f}">{i / 5:.1f}</text>')
    out.append("</g></svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
    if __import__("sys").argv[1:]:
        for x in (.01, .02, .05, .1, .2, .3, .5, .7):
            print(x, round(NORM * x ** .7 * (1 - x) ** 3, 4), round(xu(x, False), 4), round(xu(x), 4))
