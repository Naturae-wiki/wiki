"""Magnetic field lines carried by a shear flow, with and without resistivity.

Flow u_x = U sin(ky) across an initially uniform field B_y = B0. The induction equation has the
exact solution B_x/B0 = A(t) cos(ky), with A = R_m (1 - exp(-Ukt/R_m)) and R_m = U/(k eta_m);
for R_m to infinity A = Ukt. Left: one field line at Ukt = 6, displaced by (A/k) sin(ky), in ideal
MHD and for R_m = 5, with the fluid elements that started on it. Right: A against Ukt.
Used by content/plasma-physics/magnetohydrodynamics/frozen-in-flux.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H, T = 660, 330, 6.0


def amp(t, rm):
    return t if rm is None else rm * (1 - exp(-t / rm))


def poly(pts, color, width=2.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return ('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def arrow(x0, x1, y, color=INK):
    s = 1 if x1 > x0 else -1
    return (f'<path d="M{x0:.1f} {y:.1f}H{x1 - 5 * s:.1f}" stroke="{color}" stroke-width="1.6"/>'
            f'<path d="M{x1:.1f} {y:.1f}l{-8 * s} -4v8z" fill="{color}"/>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: one field line; ky runs from 0 to 2 pi, upwards ---
XC, YB, YT, S = 205, 290, 50, 17     # S pixels per unit of 1/k across; heights are not to scale


def yy(ky):
    return YB - ky / (2 * pi) * (YB - YT)


def line(a):
    return [(XC + S * a * sin(2 * pi * i / 60), yy(2 * pi * i / 60)) for i in range(61)]


o.append(poly([(XC, YB), (XC, YT)], INK, 1.3, "2 4"))
o.append(poly(line(amp(T, None)), RED))
o.append(poly(line(amp(T, 5)), BLUE, 2.2, "7 4"))
for i in range(13):
    ky = 2 * pi * i / 12
    o.append(f'<circle cx="{XC + S * T * sin(ky):.1f}" cy="{yy(ky):.1f}" r="4" fill="{RED}"/>')
for i in range(1, 12):
    ky = 2 * pi * i / 12
    if abs(sin(ky)) > 0.1:
        o.append(arrow(48, 48 + 32 * sin(ky), yy(ky)))
o.append(f'<path d="M48 {YB}V{YT}" stroke="{INK}" stroke-width="0.8"/>')
o.append(f'<text x="48" y="38" text-anchor="middle">flow u</text>')
o.append(f'<text x="{XC}" y="38" text-anchor="middle">line at the start</text>')
o.append(f'<text x="{XC}" y="315" text-anchor="middle">after a time t = 6/(Uk)</text>')
# --- right: growth of the field ---
X0, X1, Y0, Y1, TM, AM = 400, 620, 280, 50, 10.0, 10.0


def px(t):
    return X0 + t / TM * (X1 - X0)


def py(a):
    return Y0 - a / AM * (Y0 - Y1)


o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{px(T):.1f} {Y0}V{Y1}" stroke="{INK}" stroke-width="0.9" stroke-dasharray="2 4"/>')
for v in range(0, 11, 2):
    o.append(f'<path d="M{px(v):.1f} {Y0}v4M{X0} {py(v):.1f}h-4" stroke="{INK}"/>'
             f'<text x="{px(v):.1f}" y="{Y0 + 18}" text-anchor="middle">{v}</text>'
             f'<text x="{X0 - 8}" y="{py(v) + 4.5:.1f}" text-anchor="end">{v}</text>')
for rm, color, dash in ((None, RED, ""), (20, INK, "2 4"), (5, BLUE, "7 4")):
    o.append(poly([(px(i / 4), py(amp(i / 4, rm))) for i in range(41)], color, 2.2, dash))
o.append(f'<text x="{px(5.7):.0f}" y="{py(7.6):.0f}" text-anchor="end" fill="{RED}">ideal</text>')
o.append(f'<text x="{px(7.7):.0f}" y="{py(5.4):.0f}">R<tspan '
         'font-size="10" dy="3">m</tspan><tspan dy="-3"> = 20</tspan></text>')
o.append(f'<text x="{px(7.7):.0f}" y="{py(2.9):.0f}" fill="{BLUE}">R'
         '<tspan font-size="10" dy="3">m</tspan><tspan dy="-3"> = 5</tspan></text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="315" text-anchor="middle">time, Ukt</text>')
o.append(f'<text transform="translate(362 165) rotate(-90)" text-anchor="middle">'
         'field along the flow / initial field</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
