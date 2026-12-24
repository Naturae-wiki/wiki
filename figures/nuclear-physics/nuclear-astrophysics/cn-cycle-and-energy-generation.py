"""The CN cycle and the energy generation rates of the pp chain and the CNO cycle.

Left: the six steps of the CN cycle, with the energy of each step from atomic masses.
Right: energy generation per unit mass against temperature for density 100 g/cm3, hydrogen mass
fraction 0.7 and nitrogen-14 mass fraction 0.01. The thermal averages are integrated numerically
with constant S factors (Solar fusion III, arXiv:2405.06470): 4.09e-25 MeV b for p+p and
1.68e-3 MeV b for p+14N. No electron screening; the pp chain is taken as pure ppI.
Used by content/nuclear-physics/nuclear-astrophysics/pp-chain-and-cno-cycle.md.

Run: python figures/nuclear-physics/nuclear-astrophysics/cn-cycle-and-energy-generation.py
"""
from math import cos, exp, log10, pi, sin, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
Y0, Y1 = 272, 34
U, KB, C, ALPHA, NA = 931.494, 8.617333e-11, 2.99792458e10, 1 / 137.036, 6.02214076e23
MEV_J = 1.602177e-13


def sigma_v(z, m1, m2, s, t):
    """Thermal average of sigma v in cm3/s for a proton and a nucleus of charge z; s in MeV b."""
    mu, kt = m1 * m2 / (m1 + m2) * U, KB * t
    eg = 2 * mu * (pi * ALPHA * z) ** 2
    e0 = (eg * kt * kt / 4) ** (1 / 3)
    e = np.linspace(e0 / 400, 12 * e0, 6000)
    f = np.exp(-e / kt - np.sqrt(eg / e))
    return sqrt(8 / (pi * mu)) * C * kt ** -1.5 * s * 1e-24 * float(f.sum()) * (e[1] - e[0])


def eps(t, rho=100, x=0.7, xn=0.01):
    """Energy generation in W/kg of the pp chain (ppI) and of the CNO cycle."""
    n1, n14 = rho * x * NA / 1.00783, rho * xn * NA / 14.0031
    pp = n1 ** 2 / 2 * sigma_v(1, 1.00728, 1.00728, 4.09e-25, t) * 26.20 / 2
    cno = n1 * n14 * sigma_v(7, 1.00728, 13.9992, 1.68e-3, t) * 25.03
    return pp * MEV_J / rho * 1e3, cno * MEV_J / rho * 1e3


def px(t): return 432 + (t / 1e6 - 5) / 25 * 272
def py(e): return Y0 - (log10(e) + 5) / 7 * (Y0 - Y1)


if __name__ == "__main__":
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
         f'<path d="M432 {Y1 - 4}V{Y0}H708" fill="none" stroke="{INK}"/>']
    # --- cycle ---
    cx, cy, r = 178, 172, 92
    names = ["¹²C", "¹³N", "¹³C", "¹⁴N", "¹⁵O", "¹⁵N"]
    steps = ["+p: 1.94", "β⁺: 2.22", "+p: 7.55", "+p: 7.30", "β⁺: 2.75", "+p: 4.97"]
    for i, (n, s) in enumerate(zip(names, steps)):
        a, b = pi / 3 * i - pi / 2, pi / 3 * (i + 1) - pi / 2
        x, y = cx + r * cos(a), cy + r * sin(a)
        slow, beta = i == 3, s[0] == "β"
        col = RED if slow else BLUE if beta else INK
        d = 0.27
        p, q = (cx + r * cos(a + d), cy + r * sin(a + d)), (cx + r * cos(b - d), cy + r * sin(b - d))
        o.append(f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 1 {q[0]:.1f} {q[1]:.1f}" fill="none" '
                 f'stroke="{col}" stroke-width="{3 if slow else 1.8}"' + (' stroke-dasharray="6 3"' if beta else "") + "/>")
        tx_, ty_ = -sin(b - d), cos(b - d)
        tip = (q[0] + 7 * tx_, q[1] + 7 * ty_)
        o.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {q[0] - 4.5 * ty_:.1f},{q[1] + 4.5 * tx_:.1f} '
                 f'{q[0] + 4.5 * ty_:.1f},{q[1] - 4.5 * tx_:.1f}" fill="{col}"/>')
        o.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="15">{n}</text>')
        m = (a + b) / 2
        lx, ly = cx + (r + 12) * cos(m), cy + (r + 12) * sin(m) + 4
        an = "start" if cos(m) > .1 else "end"
        o.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{an}" fill="{col}">{s}</text>')
    o.append(f'<text x="{cx}" y="{cy - 8}" text-anchor="middle">4 ¹H → ⁴He</text>'
             f'<text x="{cx}" y="{cy + 10}" text-anchor="middle">26.73 MeV</text>'
             f'<text x="{cx - 62}" y="{cy + r + 26}" text-anchor="end" fill="{RED}">slowest step</text>'
             f'<text x="{cx - 114}" y="{cy - 66}" text-anchor="middle">⁴He leaves</text>'
             '<text x="8" y="16">CN cycle, energy of each step in MeV</text>')
    # --- rates ---
    t = "".join(f"M{px(v * 1e6):.1f} {Y0}v5" for v in (5, 10, 15, 20, 25, 30))
    t += "".join(f"M432 {py(10.0 ** k):.1f}h-5" for k in range(-5, 3))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    o += [f'<text x="{px(v * 1e6):.1f}" y="{Y0 + 18}" text-anchor="middle">{v}</text>' for v in (5, 10, 15, 20, 25, 30)]
    for k, s in ((-4, "10⁻⁴"), (-2, "0.01"), (0, "1"), (2, "100")):
        o.append(f'<text x="423" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">{s}</text>')
    ts = np.arange(5e6, 30.1e6, 0.5e6)
    ev = [eps(v) for v in ts]
    for j, c, d in ((0, BLUE, "8 4"), (1, RED, "")):
        pts = " ".join(f"{px(v):.1f},{py(e[j]):.1f}" for v, e in zip(ts, ev) if 1e-5 < e[j] < 1e2)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2"'
                 + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    lo, hi = 1e7, 3e7
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if eps(mid)[0] > eps(mid)[1] else (lo, mid)
    e = eps(lo)[0]
    o.append(f'<circle cx="{px(lo):.1f}" cy="{py(e):.1f}" r="4" fill="{INK}"/>'
             f'<path d="M{px(15.5e6):.1f} {Y0}V{Y1 + 6}" stroke="{INK}" stroke-dasharray="2 3"/>'
             f'<text x="{px(15.5e6) - 5:.1f}" y="{Y1 + 14}" text-anchor="end">centre of the Sun</text>'
             f'<text x="{px(7e6):.0f}" y="{py(3e-3):.0f}" fill="{BLUE}">pp chain</text>'
             f'<text x="{px(23.6e6):.0f}" y="{py(3):.0f}" fill="{RED}">CNO</text>'
             f'<text x="{px(19.6e6):.0f}" y="{py(4e-3) + 9:.0f}">equal at {lo / 1e6:.1f}</text>'
             f'<text x="570" y="{Y0 + 42}" text-anchor="middle">temperature, million K</text>'
             '<text x="382" y="16">energy generation, W/kg</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
    print(lo, e, eps(15e6), eps(20e6), eps(30e6))
