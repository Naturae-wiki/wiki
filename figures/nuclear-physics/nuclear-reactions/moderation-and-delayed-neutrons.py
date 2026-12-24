"""Slowing down of neutrons and the kinetics of a reactor.

Left: mean logarithmic energy of a 2 MeV neutron after n elastic collisions with free nuclei of
mass number A, E = E0 exp(-xi n). Right: relative power after a step of reactivity, from the point
kinetics equations with six groups of delayed neutrons of uranium-235 (generation time 1e-4 s),
and the same positive step if every neutron were prompt.
Used by content/nuclear-physics/nuclear-reactions/nuclear-reactors.md.

Run: python figures/nuclear-physics/nuclear-reactions/moderation-and-delayed-neutrons.py
"""
from math import exp, log, log10
from pathlib import Path

import numpy as np
from scipy.linalg import expm

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
Y0, Y1 = 272, 34
E0, ETH = 2e6, 0.0253  # eV
HALF = np.array([55.72, 22.72, 6.22, 2.30, 0.610, 0.230])  # s
BETA = np.array([2.15, 14.24, 12.74, 25.68, 7.48, 2.73]) * 1e-4
LAM, GEN = log(2) / HALF, 1e-4


def xi(a):
    """Mean logarithmic energy loss per collision with a nucleus of mass number a."""
    al = ((a - 1) / (a + 1)) ** 2
    return 1.0 if a == 1 else 1 + al * log(al) / (1 - al)


def power(rho, times):
    """Relative power at the given times after a step rho from a critical steady state."""
    m = np.zeros((7, 7))
    m[0, 0] = (rho - BETA.sum()) / GEN
    m[0, 1:] = LAM
    m[1:, 0] = BETA / GEN
    m[1:, 1:] = -np.diag(LAM)
    y0 = np.concatenate([[1.0], BETA / GEN / LAM])
    return [float((expm(m * t) @ y0)[0]) for t in times]


def px(n): return 62 + n / 120 * 280
def py(e): return Y0 - (log10(e) + 2) / 9 * (Y0 - Y1)
def tx(t): return 424 + t / 60 * 280
def ty(p): return Y0 - (log10(p) + 2) / 3 * (Y0 - Y1)


if __name__ == "__main__":
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
         f'<path d="M62 {Y1 - 4}V{Y0}H346M424 {Y1 - 4}V{Y0}H708" fill="none" stroke="{INK}"/>']
    t = "".join(f"M{px(n):.1f} {Y0}v5" for n in range(0, 121, 20))
    t += "".join(f"M62 {py(10.0 ** k):.1f}h-5" for k in range(-2, 7, 2))
    t += "".join(f"M{tx(s):.1f} {Y0}v5" for s in range(0, 61, 10))
    t += "".join(f"M424 {ty(10.0 ** k):.1f}h-5" for k in (-2, -1, 0, 1))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    o += [f'<text x="{px(n):.1f}" y="{Y0 + 18}" text-anchor="middle">{n}</text>' for n in range(0, 121, 20)]
    o += [f'<text x="{tx(s):.1f}" y="{Y0 + 18}" text-anchor="middle">{s}</text>' for s in range(0, 61, 10)]
    for k, s in ((-2, "0.01"), (0, "1"), (2, "100"), (4, "10⁴"), (6, "10⁶")):
        o.append(f'<text x="54" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">{s}</text>')
    for k, s in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
        o.append(f'<text x="416" y="{ty(10.0 ** k) + 4:.1f}" text-anchor="end">{s}</text>')
    o.append(f'<path d="M62 {py(ETH):.1f}H342" stroke="{INK}" stroke-dasharray="2 3"/>'
             f'<text x="{px(33):.0f}" y="{py(ETH) - 6:.1f}">thermal, 0.025 eV</text>')
    for a, c, d in ((1, RED, ""), (2, BLUE, "8 4"), (12, GREEN, "2 3")):
        n = log(E0 / ETH) / xi(a)
        o.append(f'<path d="M{px(0):.1f} {py(E0):.1f}L{px(n):.1f} {py(ETH):.1f}" stroke="{c}" '
                 f'stroke-width="2"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
                 f'<circle cx="{px(n):.1f}" cy="{py(ETH):.1f}" r="3.5" fill="{c}"/>')
    o.append(f'<path d="M150 64L{px(4):.0f} {py(E0 * exp(-3.4)):.0f}" stroke="{RED}" stroke-width=".7"/>'
             f'<text x="153" y="66" fill="{RED}">hydrogen, 18 collisions</text>'
             f'<path d="M168 88L{px(9.5):.0f} {py(E0 * exp(-7)):.0f}" stroke="{BLUE}" stroke-width=".7"/>'
             f'<text x="171" y="90" fill="{BLUE}">deuterium, 25</text>'
             f'<text x="{px(64):.0f}" y="{py(E0 * exp(-xi(12) * 58)):.0f}" fill="{GREEN}">carbon-12, 115</text>'
             f'<text x="204" y="{Y0 + 42}" text-anchor="middle">number of collisions</text>'
             '<text x="8" y="16">neutron energy, eV</text>')
    ts = [0, .005, .01, .02, .04, .08, .15, .3, .6] + [i * 1.5 for i in range(1, 41)]
    for rho, c, d in ((1e-3, RED, ""), (-.05, BLUE, "8 4")):
        pts = " ".join(f"{tx(s):.1f},{ty(p):.1f}" for s, p in zip(ts, power(rho, ts))
                       if p >= .01)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2"'
                 + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    tend = log(10) * GEN / 1e-3
    o.append(f'<path d="M{tx(0):.1f} {ty(1):.1f}L{tx(tend):.1f} {ty(10):.1f}" stroke="{GREEN}" '
             'stroke-width="2.4" stroke-dasharray="2 3"/>'
             f'<text x="436" y="54" fill="{GREEN}">ρ = +0.001, all neutrons prompt</text>'
             f'<text x="500" y="{ty(2.7):.0f}" fill="{RED}">ρ = +0.001</text>'
             f'<text x="500" y="{ty(.13):.0f}" fill="{BLUE}">shutdown, ρ = −0.05</text>'
             f'<text x="564" y="{Y0 + 42}" text-anchor="middle">time after the step, s</text>'
             '<text x="376" y="16">fission power / initial power</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
    print(power(1e-3, [.05, 1, 10, 60]), power(-.05, [.05, 1, 10, 60]))
