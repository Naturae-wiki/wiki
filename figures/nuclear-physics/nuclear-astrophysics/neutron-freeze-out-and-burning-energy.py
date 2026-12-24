"""Neutrons in the early universe and the energy released by stellar burning.

Left: neutron-to-proton ratio against time after the Big Bang, from the Born-level weak rates
(n + nu, n + e+, free decay and their inverses, normalized to a mean life of 879.4 s) in a radiation
background with electron-positron annihilation, and the equilibrium ratio exp(-1.293 MeV / kT).
Right: energy released per nucleon when hydrogen is turned into each nuclide, from atomic masses.
Used by content/nuclear-physics/nuclear-astrophysics/nucleosynthesis.md.

Run: python figures/nuclear-physics/nuclear-astrophysics/neutron-freeze-out-and-burning-energy.py
"""
from math import exp, log, log10, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
Y0, Y1 = 272, 34
ME, DM, TAU = 0.510999, 1.293332, 879.4          # MeV, MeV, s
MPL, HBAR = 1.220890e22, 6.582120e-22            # Planck mass in MeV, hbar in MeV s
# Atomic masses in u (AME2020)
MASS = {("¹H", 1): 1.00782503, ("⁴He", 4): 4.00260325, ("¹²C", 12): 12.0, ("¹⁶O", 16): 15.99491462,
        ("²⁰Ne", 20): 19.99244018, ("²⁴Mg", 24): 23.98504170, ("²⁸Si", 28): 27.97692653,
        ("⁵⁶Fe", 56): 55.93493633}


def fd(x):
    return 1 / (exp(x) + 1) if x < 600 else 0.0


def pairs(t):
    """Energy density and pressure of electrons and positrons at temperature t (natural units)."""
    def en(y): return sqrt(y * y + (ME / t) ** 2)
    r = quad(lambda y: y * y * en(y) * fd(en(y)), 0, 60)[0]
    p = quad(lambda y: y ** 4 / en(y) * fd(en(y)), 0, 60)[0]
    return 2 / pi ** 2 * t ** 4 * r, 2 / (3 * pi ** 2) * t ** 4 * p


def background(t):
    """Entropy density of photons and pairs, neutrino temperature, Hubble rate in 1/s."""
    rg = pi ** 2 / 15 * t ** 4
    re, pe = pairs(t)
    s = (4 * rg / 3 + re + pe) / t
    tn = (s * 45 / (11 * pi ** 2)) ** (1 / 3)
    rho = rg + re + 21 / 8 * pi ** 2 / 15 * tn ** 4
    return s, tn, sqrt(8 * pi / 3 * rho) / MPL / HBAR


K = 1 / TAU / quad(lambda e: e * sqrt(e * e - ME ** 2) * (DM - e) ** 2, ME, DM)[0]


def rates(t, tn):
    """Rates n -> p and p -> n in 1/s."""
    def ep(e): return e * sqrt(max(e * e - ME ** 2, 0))
    np_ = (quad(lambda q: q * q * ep(q + DM) * fd(q / tn) * (1 - fd((q + DM) / t)), 0, 60 * tn, limit=200)[0]
           + quad(lambda e: ep(e) * (e + DM) ** 2 * fd(e / t) * (1 - fd((e + DM) / tn)), ME, ME + 60 * t, limit=200)[0]
           + quad(lambda e: ep(e) * (DM - e) ** 2 * (1 - fd(e / t)) * (1 - fd((DM - e) / tn)), ME, DM)[0])
    pn = (quad(lambda e: ep(e) * (e - DM) ** 2 * fd(e / t) * (1 - fd((e - DM) / tn)), DM, DM + 60 * t, limit=200)[0]
          + quad(lambda q: q * q * ep(q - DM) * fd(q / tn) * (1 - fd((q - DM) / t)), DM + ME, DM + ME + 60 * tn, limit=200)[0])
    return K * np_, K * pn


def neutrons():
    """Times (s), temperatures (MeV) and neutron fractions."""
    temps = np.geomspace(10, 0.05, 240)
    bg = [background(t) for t in temps]
    hub = [b[2] for b in bg]
    time = [1 / (2 * hub[0])]
    for i in range(1, len(temps)):
        time.append(time[-1] + log(bg[i - 1][0] / bg[i][0]) / 6 * (1 / hub[i] + 1 / hub[i - 1]))
    lt = np.log(time)
    r = np.array([rates(t, b[1]) for t, b in zip(temps, bg)])

    def rhs(x, y):
        return [(np.interp(x, lt, r[:, 1]) * (1 - y[0]) - np.interp(x, lt, r[:, 0]) * y[0]) * exp(x)]
    sol = solve_ivp(rhs, (lt[0], lt[-1]), [1 / (1 + exp(DM / 10))], method="LSODA", t_eval=lt, rtol=1e-8)
    return np.array(time), temps, sol.y[0]


def px(t): return 62 + (log10(t) + 1) / 4 * 280
def py(r): return Y0 - (log10(r) + 2) / 2 * (Y0 - Y1)
def qx(a): return 424 + a / 60 * 280
def qy(e): return Y0 - e / 9 * (Y0 - Y1)


if __name__ == "__main__":
    time, temps, xn = neutrons()
    ratio = xn / (1 - xn)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
         f'<path d="M62 {Y1 - 4}V{Y0}H346M424 {Y1 - 4}V{Y0}H708" fill="none" stroke="{INK}"/>']
    t = "".join(f"M{px(10.0 ** k):.1f} {Y0}v5" for k in range(-1, 4))
    t += "".join(f"M62 {py(v):.1f}h-5" for v in (.01, .03, .1, .3, 1))
    t += "".join(f"M{qx(a):.1f} {Y0}v5" for a in range(0, 61, 10))
    t += "".join(f"M424 {qy(e):.1f}h-5" for e in range(0, 10, 2))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    o += [f'<text x="{px(10.0 ** k):.1f}" y="{Y0 + 18}" text-anchor="middle">{10.0 ** k:g}</text>' for k in range(-1, 4)]
    o += [f'<text x="54" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}</text>' for v in (.01, .03, .1, .3, 1)]
    o += [f'<text x="{qx(a):.1f}" y="{Y0 + 18}" text-anchor="middle">{a}</text>' for a in range(0, 61, 10)]
    o += [f'<text x="416" y="{qy(e) + 4:.1f}" text-anchor="end">{e}</text>' for e in range(0, 10, 2)]
    i7 = int(np.argmin(abs(temps - .075)))
    sel = [i for i in range(len(time)) if time[i] >= .1]
    solid = " ".join(f"{px(time[i]):.1f},{py(ratio[i]):.1f}" for i in sel[::3] if i <= i7)
    eq = " ".join(f"{px(time[i]):.1f},{py(exp(-DM / temps[i])):.1f}" for i in sel[::3] if exp(-DM / temps[i]) > .01)
    o.append(f'<polyline points="{eq}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="8 4"/>'
             f'<polyline points="{solid}" fill="none" stroke="{RED}" stroke-width="2"/>'
             f'<circle cx="{px(time[i7]):.1f}" cy="{py(ratio[i7]):.1f}" r="4" fill="{RED}"/>'
             f'<path d="M{px(time[i7]):.1f} {py(ratio[i7]) + 6:.1f}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>'
             + "".join(f'<text x="{px(time[i7]) - 6:.1f}" y="{Y0 - 46 + 17 * j}" text-anchor="end">{w}</text>'
                       for j, w in enumerate(("helium forms", f"at {round(time[i7], -1):.0f} s,", f"n/p = 1/{1 / ratio[i7]:.0f}")))
             + f'<text x="{px(12):.0f}" y="{py(.26):.0f}" fill="{RED}">actual ratio</text>'
             f'<text x="{px(.2):.0f}" y="{py(.085):.0f}" fill="{BLUE}">equilibrium</text>'
             f'<text x="204" y="{Y0 + 42}" text-anchor="middle">time after the Big Bang, s</text>'
             '<text x="8" y="16">neutrons per proton</text>')
    pts = [(n, a, (MASS[("¹H", 1)] - m / a) * 931.494) for (n, a), m in MASS.items()]
    o.append('<polyline points="' + " ".join(f"{qx(a):.1f},{qy(e):.1f}" for _, a, e in pts)
             + f'" fill="none" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="2 3"/>')
    off = {"¹H": (8, -4, "start"), "⁴He": (8, 14, "start"), "¹²C": (2, 20, "middle"), "¹⁶O": (4, 19, "middle"),
           "²⁰Ne": (-7, -10, "middle"), "²⁴Mg": (10, -14, "middle"), "²⁸Si": (14, 18, "middle"), "⁵⁶Fe": (0, -10, "middle")}
    for n, a, e in pts:
        dx, dy, an = off[n]
        o.append(f'<circle cx="{qx(a):.1f}" cy="{qy(e):.1f}" r="3.5" fill="{GREEN}"/>'
                 f'<text x="{qx(a) + dx:.1f}" y="{qy(e) + dy:.1f}" text-anchor="{an}">{n}</text>')
        print(n, round(e, 3))
    o.append(f'<text x="{qx(5):.0f}" y="{qy(3.6):.0f}" fill="{GREEN}">hydrogen burning: 6.68</text>'
             f'<text x="{qx(20):.0f}" y="{qy(5.6):.0f}" fill="{GREEN}">all later stages: {pts[-1][2] - pts[1][2]:.2f}</text>'
             f'<text x="564" y="{Y0 + 42}" text-anchor="middle">mass number</text>'
             '<text x="376" y="16">energy released from hydrogen, MeV per nucleon</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
    print(time[i7], 1 / ratio[i7], 2 * xn[i7])
