"""Hartree-Fock results for the uniform electron gas.

Left: one-electron energy against wave number for the density of sodium, free electrons
(E = hbar^2 k^2 / 2m) and Hartree-Fock (with the exchange term). Right: energy per electron
against the spacing parameter r_s, split into kinetic and exchange parts.
Used by content/condensed-matter-physics/many-body-physics/hartree-fock-approximation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/hartree-fock-electron-gas.py
"""
from math import log, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
Y0, Y1 = 278, 30
HB2_2M = 0.0380998      # hbar^2 / 2 m_e in eV nm^2
KE2 = 1.4399645         # e^2 / 4 pi eps0 in eV nm
A0 = 0.0529177          # Bohr radius in nm
KF = 9.095              # Fermi wave number of sodium in nm^-1
AL = (9 * pi / 4) ** (1 / 3)
RS_NA = AL / (KF * A0)


def f(x):
    """Dimensionless exchange function; F(0) = 1, F(1) = 1/2."""
    if x < 1e-6:
        return 1.0
    if abs(x - 1) < 1e-9:
        return 0.5
    return 0.5 + (1 - x * x) / (4 * x) * log(abs((1 + x) / (1 - x)))


def free(x):
    return HB2_2M * (KF * x) ** 2


def hf(x):
    return free(x) - 2 / pi * KE2 * KF * f(x)


def kin(rs):
    return 0.6 * HB2_2M * (AL / (rs * A0)) ** 2


def exch(rs):
    return -3 / (4 * pi) * KE2 * AL / (rs * A0)


def px(x):
    return 58 + x / 1.5 * 250


def py(e):
    return Y0 - (e + 10) / 18 * (Y0 - Y1)


def qx(rs):
    return 408 + (rs - 1) / 9 * 250


def qy(e):
    return Y0 - (e + 6) / 12 * (Y0 - Y1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    return f'<tspan dy="3" font-size="9">{s}</tspan>'


def line(pts, color, dash="", w=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
# left
ticks = "".join(f"M{px(x):.1f} {Y0}v4" for x in (0, .5, 1, 1.5))
ticks += "".join(f"M58 {py(e):.1f}h-4" for e in range(-10, 9, 2))
o.append(f'<path d="M58 {Y1}V{Y0}H{px(1.5):.1f}{ticks}"/>')
o.append(f'<path d="M{px(1):.1f} {Y1}V{Y0}" stroke-dasharray="2 4"/>')
xs = [i / 40 for i in range(61)]
xs += [0.985, 0.995, 1.005, 1.015]
xs.sort()
o.append(line([(px(x), py(free(x))) for x in xs], BLUE, "7 4"))
o.append(line([(px(x), py(hf(x))) for x in xs], RED))
# right
ticks = "".join(f"M{qx(r):.1f} {Y0}v4" for r in range(1, 11))
ticks += "".join(f"M408 {qy(e):.1f}h-4" for e in range(-6, 7, 2))
o.append(f'<path d="M408 {Y1}V{Y0}H{qx(10):.1f}{ticks}"/>')
o.append(f'<path d="M408 {qy(0):.1f}H{qx(10):.1f}" stroke-width=".6"/>')
rr = [1 + i * .1 for i in range(91)]
o.append(line([(qx(r), qy(kin(r))) for r in rr if kin(r) <= 6], BLUE, "7 4"))
o.append(line([(qx(r), qy(exch(r))) for r in rr if exch(r) >= -6], GREEN, "2 3"))
o.append(line([(qx(r), qy(kin(r) + exch(r))) for r in rr if kin(r) + exch(r) <= 6], RED))
o.append("</g>")
o.append(f'<circle cx="{qx(RS_NA):.1f}" cy="{qy(kin(RS_NA) + exch(RS_NA)):.1f}" r="4.5" fill="{RED}"/>')
# text
o.append('<g text-anchor="middle">')
for x in (0, .5, 1, 1.5):
    o.append(f'<text x="{px(x):.1f}" y="{Y0 + 17}">{x:g}</text>')
for r in range(1, 11):
    o.append(f'<text x="{qx(r):.1f}" y="{Y0 + 17}">{r}</text>')
o.append(f'<text text-anchor="start" x="{px(.75) - 72:.1f}" y="{Y0 + 38}">wave number {it("k")} / {it("k")}{sub("F")}</text>')
o.append(f'<text text-anchor="start" x="{qx(5.5) - 70:.1f}" y="{Y0 + 38}">spacing parameter {it("r")}{sub("s")}</text>')
mid = (Y0 + Y1) // 2
o.append(f'<text transform="translate(18 {mid}) rotate(-90)">one-electron energy (eV)</text>')
o.append(f'<text transform="translate(372 {mid}) rotate(-90)">energy per electron (eV)</text>')
o.append(f'<text x="{px(.75):.1f}" y="16">density of sodium</text>')
o.append("</g>")
o.append('<g text-anchor="end">')
for e in range(-10, 9, 2):
    o.append(f'<text x="51" y="{py(e) + 4:.1f}">{str(e).replace("-", "−")}</text>')
for e in range(-6, 7, 2):
    o.append(f'<text x="401" y="{qy(e) + 4:.1f}">{str(e).replace("-", "−")}</text>')
o.append("</g>")
o.append(f'<text x="{px(.2):.1f}" y="{py(free(.36)) - 26:.1f}" fill="{BLUE}">free electrons</text>')
o.append(f'<text x="{px(.48):.1f}" y="{py(-8.6):.1f}" fill="{RED}">Hartree-Fock</text>')
o.append(f'<text x="{qx(3.1):.1f}" y="{qy(3.6):.1f}" fill="{BLUE}">kinetic</text>')
o.append(f'<text x="{qx(3.3):.1f}" y="{qy(-4.6):.1f}" fill="{GREEN}">exchange</text>')
o.append(f'<text x="{qx(5.6):.1f}" y="{qy(-.7):.1f}" fill="{RED}">total</text>')
o.append(f'<text x="{qx(RS_NA) - 8:.1f}" y="{qy(-1.95):.1f}" fill="{RED}">Na</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
