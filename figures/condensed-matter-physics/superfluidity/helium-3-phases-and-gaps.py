"""Phase diagram of liquid helium-3 in zero magnetic field, and the energy gaps of the A and B phases.

Left: superfluid transition Tc(P) and A-B transition T_AB(P): polynomial fits of D. S. Greywall,
Phys. Rev. B 33, 7520 (1986), eqs. 5 and 15, with coefficients as given in github.com/hindmars/he3_tools.
Right: weak-coupling gaps at T = 0 as polar plots: B, 1.764 k Tc in all directions;
A, 2.029 k Tc sin(theta), with theta measured from the vertical axis l.
Used by content/condensed-matter-physics/superfluidity/superfluid-helium-3.md.

Run: python figures/condensed-matter-physics/superfluidity/helium-3-phases-and-gaps.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 720, 330
X0, X1, Y0, Y1 = 60, 340, 270, 24
CX, CY, S = 540, 150, 52                   # polar plot: pixels per k_B Tc
TC = (0.92938375, 0.13867188, -0.69302185e-2, 0.25685169e-3, -0.57248644e-5, 0.5301091e-7)
TAB = (2.273, -0.10322623e-1, -0.53633181e-2, 0.83437032e-3, -0.61709783e-4, 0.17038992e-5)
PPCP, PMELT = 21.22, 34.34


def poly(c, x):
    return sum(a * x**i for i, a in enumerate(c))


def px(t):
    return X0 + t / 3 * (X1 - X0)


def py(p):
    return Y0 - p / 38 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def path(pts):
    return "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


ps = [PMELT * i / 60 for i in range(61)]
tc = [(px(poly(TC, p)), py(p)) for p in ps]
pab = [PPCP + (PMELT - PPCP) * i / 30 for i in range(31)]
tab = [(px(poly(TAB, p - PPCP)), py(p)) for p in pab]
tcu = [(px(poly(TC, p)), py(p)) for p in pab]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
top = py(PMELT)
out.append(f'<path d="M{X0} {Y0}L{path(tc[:1])}L{path([q for q in tc if q[1] > py(PPCP)])}L{path(tab)}L{X0} {top:.1f}Z" fill="{BLUE}" fill-opacity="0.12"/>')
out.append(f'<path d="M{path(tab)}L{path(tcu[::-1])}Z" fill="{RED}" fill-opacity="0.22"/>')
ticks = "".join(f"M{px(t):.1f} {Y0}v4" for t in range(4)) + "".join(f"M{X0} {py(p):.1f}h-4" for p in (0, 10, 20, 30))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{path(tc)}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
out.append(f'<path d="M{path(tab)}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"/>')
out.append(f'<path d="M{X0} {top:.1f}H{X1}" stroke="{INK}" stroke-dasharray="1.5 3"/>')
out.append(f'<circle cx="{px(2.273):.1f}" cy="{py(PPCP):.1f}" r="4"/>')
out += [text(px(t), Y0 + 17, t) for t in range(4)]
out += [text(X0 - 8, py(p) + 4, p, anchor="end") for p in (0, 10, 20, 30)]
out.append(text((X0 + X1) / 2, Y0 + 38, "temperature (mK)"))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">pressure (bar)</text>')
out += [text(px(.9), py(17), "B phase", BLUE, extra=' font-size="14"'), text(px(2.5), py(6), "normal liquid", extra=' font-size="14"'),
        text(px(1.3), top - 7, "solid"), text(px(2.75), py(26.5), "A phase", RED), text(px(2.36), py(PPCP) + 14, "21.22 bar", anchor="start"),
        f'<path d="M{px(2.5):.1f} {py(27.2):.1f}L{px(2.29):.1f} {py(28.5):.1f}" stroke="{RED}"/>']

DB, DA = 1.764, 2.029
out.append(text(CX, 18, "gap / (Boltzmann constant × Tc), by direction"))
out.append(f'<circle cx="{CX}" cy="{CY}" r="{DB * S:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
a = [(CX + DA * S * sin(t) ** 2, CY - DA * S * sin(t) * cos(t)) for t in (pi * i / 40 for i in range(41))]
for s in (1, -1):
    out.append(f'<path d="M{path([(CX + s * (x - CX), y) for x, y in a])}Z" fill="{RED}" fill-opacity="0.12" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 3"/>')
out.append(f'<path d="M{CX} {CY + 108}V{CY - 112}M{CX - 4} {CY - 104}L{CX} {CY - 112}L{CX + 4} {CY - 104}" fill="none" stroke="{INK}"/>')
out.append(text(CX + 12, CY - 104, "l", extra=' font-size="14"'))
out += [text(CX, 282, "B phase, solid: 1.76 in all directions", BLUE),
        text(CX, 302, "A phase, dashed: 2.03 sin θ, zero along ±l", RED), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
