"""Compound nucleus: two ways in, several ways out, and a neutron resonance.

Left: energies of the entrance and exit channels of the compound nucleus 64Zn above its ground
state, from atomic masses (AME2020), with the excited state at 20 MeV used in the text.
Right: single-level Breit-Wigner cross section of 113Cd(n,gamma) for the resonance at 0.178 eV,
with a neutron width proportional to the square root of the energy.
Used by content/nuclear-physics/nuclear-reactions/compound-nucleus-reactions.md.

Run: python figures/nuclear-physics/nuclear-reactions/compound-nucleus-and-cd113-resonance.py
"""
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 340
Y0, Y1 = 285, 30
EXC = 20.0  # excitation energy of 64Zn, MeV
ENTRANCE = [("p + ⁶³Cu", 7.71, 34, RED), ("α + ⁶⁰Ni", 3.96, 92, BLUE)]
EXITS = [("⁶³Zn + n", 11.86), ("⁶²Cu + n + p", 18.58), ("⁶²Zn + 2n", 20.98)]
ER, GN, GG, G = 0.1779, 0.6379e-3, 0.1124, 0.75  # eV, eV, eV, spin factor
MN, MCD = 1.008665, 112.904408  # masses in u
E_LO, E_HI, S_LO, S_HI = -3, 1, 1, 5  # powers of ten


def sigma(e):
    """Capture cross section in barn at neutron laboratory energy e in eV."""
    mu = MN * MCD / (MN + MCD) * 931.494e6           # reduced mass, eV
    ecm = e * MCD / (MN + MCD)
    lam2 = (197.32698e6) ** 2 / (2 * mu * ecm)       # 1/k^2 in fm^2
    gn = GN * sqrt(e / ER)
    return pi * lam2 / 100 * G * gn * GG / ((e - ER) ** 2 + (gn + GG) ** 2 / 4)


def ey(e): return Y0 - e / 23.5 * (Y0 - Y1)
def px(e): return 440 + (log10(e) - E_LO) / (E_HI - E_LO) * 262
def py(s): return Y0 - (log10(s) - S_LO) / (S_HI - S_LO) * (Y0 - Y1)


if __name__ == "__main__":
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
         '<defs>']
    for i, c in enumerate((RED, BLUE, GREEN)):
        o.append(f'<marker id="a{i}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" '
                 f'markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    o.append('</defs>')
    # left: level scheme
    o.append(f'<g fill="none" stroke="{INK}"><path d="M150 {Y0}h90" stroke-width="2.5"/>'
             f'<path d="M150 {ey(EXC):.1f}h90" stroke-width="2.5"/>')
    o.append("".join(f'<path d="M150 {ey(e):.1f}h90" stroke-opacity="0.45"/>'
                     for e in (0.99, 1.8, 2.3, 2.7, 3.0, 3.2, 3.37)))
    o.append(f'<rect x="150" y="{ey(EXC - .8):.1f}" width="90" height="{ey(3.6) - ey(EXC - .8):.1f}" '
             f'fill="{INK}" fill-opacity="0.09" stroke="none"/></g>')
    for i, (name, e, x, c) in enumerate(ENTRANCE):
        y = ey(e)
        o.append(f'<path d="M{x - 26} {y:.1f}h52" stroke="{c}" stroke-width="2"/>')
        dash = ' stroke-dasharray="6 3"' if i else ""
        o.append(f'<path d="M{x} {y:.1f}V{ey(EXC):.1f}H147" fill="none" stroke="{c}" '
                 f'stroke-width="1.6" marker-end="url(#a{i})"{dash}/>')
        o.append(f'<text x="{x}" y="{y + 16:.1f}" text-anchor="middle" font-size="11" fill="{c}">{name}'
                 f'</text><text x="{x}" y="{y + 30:.1f}" text-anchor="middle" font-size="11">{e:.2f}</text>')
    for name, e in EXITS:
        y = ey(e)
        if e < EXC:
            o.append(f'<path d="M243 {ey(EXC):.1f}L281 {y:.1f}" stroke="{GREEN}" stroke-width="1.6" '
                     f'marker-end="url(#a2)"/>')
        o.append(f'<path d="M284 {y:.1f}h50" stroke="{GREEN}" stroke-width="2"/>')
        ty = y - 18 if e > EXC else y + 14
        o.append(f'<text x="284" y="{ty:.1f}" font-size="11" fill="{GREEN}">{name}</text>'
                 f'<text x="284" y="{ty + 13:.1f}" font-size="11">{e:.2f}</text>')
    o.append(f'<text x="195" y="{Y0 + 17}" text-anchor="middle">⁶⁴Zn ground state, 0</text>'
             f'<text x="195" y="{ey(EXC) - 8:.1f}" text-anchor="middle">⁶⁴Zn*, 20</text>'
             f'<text x="195" y="{ey(11):.1f}" text-anchor="middle" font-size="11">dense levels</text>'
             f'<text x="8" y="16">energy above the ⁶⁴Zn ground state, MeV</text>'
             f'<text x="195" y="{H - 8}" text-anchor="middle">two entrances, common exits</text>')
    # right: resonance
    o.append(f'<path d="M440 {Y1}V{Y0}H702" fill="none" stroke="{INK}"/>')
    t = "".join(f"M{px(10.0 ** k):.1f} {Y0}v5" for k in range(E_LO, E_HI + 1))
    t += "".join(f"M440 {py(10.0 ** k):.1f}h-5" for k in range(S_LO, S_HI + 1))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    for k, s in zip(range(E_LO, E_HI + 1), ("0.001", "0.01", "0.1", "1", "10")):
        o.append(f'<text x="{px(10.0 ** k):.1f}" y="{Y0 + 18}" text-anchor="middle">{s}</text>')
    for k, s in zip(range(S_LO, S_HI + 1), ("10", "10²", "10³", "10⁴", "10⁵")):
        o.append(f'<text x="431" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">{s}</text>')
    pts = []
    for i in range(161):
        e = 10 ** (E_LO + 4 * i / 160)
        s = sigma(e)
        if s >= 10:
            pts.append(f"{px(e):.1f},{py(s):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    a = sigma(1e-3) * sqrt(1e-3)
    o.append(f'<path d="M{px(1e-3):.1f} {py(a / sqrt(1e-3)):.1f}L{px(10):.1f} {py(a / sqrt(10)):.1f}" '
             f'stroke="{RED}" stroke-dasharray="6 4"/>')
    o.append(f'<circle cx="{px(.0253):.1f}" cy="{py(sigma(.0253)):.1f}" r="4" fill="{INK}"/>'
             f'<path d="M{px(ER):.1f} {py(sigma(ER)):.1f}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>')
    o.append(f'<text x="{px(.0253) - 28:.1f}" y="{py(sigma(.0253)) + 26:.1f}" text-anchor="middle">thermal</text>'
             f'<text x="{px(ER) - 6:.1f}" y="{Y0 - 40}" text-anchor="end">0.178 eV</text>'
             f'<text x="{px(.55):.1f}" y="{py(4000):.1f}" fill="{BLUE}">Breit-Wigner</text>'
             f'<text x="{px(2.4):.1f}" y="{py(520):.1f}" fill="{RED}">1/v law</text>'
             f'<text x="571" y="{H - 14}" text-anchor="middle">neutron energy, eV</text>'
             f'<text x="396" y="16">capture cross section of ¹¹³Cd, barn</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
