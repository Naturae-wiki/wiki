"""Cosmological distances against redshift in a flat universe with matter and vacuum energy.

H0 = 70 km/s/Mpc, matter 0.31, radiation 9.1e-5, the rest vacuum energy. (a) Luminosity, comoving,
light-travel and angular diameter distance. (b) Angle covered by a galaxy 30 kpc across, against
the angle it would cover at the same comoving distance in a space that does not expand.
Used by content/cosmology/homogeneous-universe/cosmological-distances.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/distances-against-redshift.py
"""
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 340
Y0, Y1 = 278, 44
OR, OM = 9.1e-5, 0.31
OL = 1 - OR - OM
DH = 299792.458 / 70        # c/H0 in Mpc


def integral(f, z, n=200):
    """Simpson's rule from 0 to z."""
    h = z / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(i * h) for i in range(n + 1))


def rate(z): return sqrt(OR * (1 + z) ** 4 + OM * (1 + z) ** 3 + OL)
def comoving(z): return DH * integral(lambda x: 1 / rate(x), z)
def travel(z): return DH * integral(lambda x: 1 / ((1 + x) * rate(x)), z)


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       text(8, 20, "(a) Four distances to one object", "start"),
       text(372, 20, "(b) Apparent size of a 30 kpc galaxy", "start")]

# --- (a) distances in Gpc ---
L, R, ZM, VM = 52, 320, 5.0, 14.0
def px(z): return L + z / ZM * (R - L)
def py(v): return Y0 - v / VM * (Y0 - Y1)


out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for z in range(6):
    out.append(f'<path d="M{px(z):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(z), Y0 + 20, z))
for v in (0, 4, 8, 12):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, v, "end"))
zs = [i / 12 for i in range(61)]
for f, color, dash in ((lambda z: comoving(z) * (1 + z), RED, "8 4"), (comoving, BLUE, ""),
                       (travel, GREEN, "2 4"), (lambda z: comoving(z) / (1 + z), INK, "10 3 2 3")):
    out.append(line([(px(z), py(f(z) / 1000)) for z in zs if f(z) <= VM * 1000], color, dash))
out.append(text(px(1.65), py(12.6), "luminosity", "end", RED))
out.append(text(px(3.1), py(7.4), "comoving", "end", BLUE))
out.append(text(px(3.3), py(4.1), "light-travel", "start", GREEN))
out.append(text(px(2.6), py(0.6), "angular diameter", "start"))
out.append(text((L + R) / 2, Y0 + 44, "redshift z"))
out.append(text(0, 0, "distance / Gpc", extra=f' transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)"'))

# --- (b) angle in arcseconds, logarithmic axes ---
L, R, XA, XB, VA, VB = 418, 668, -1, 1, -0.4, 1.4
def px(z): return L + (log10(z) - XA) / (XB - XA) * (R - L)
def py(v): return Y0 - (log10(v) - VA) / (VB - VA) * (Y0 - Y1)


ARC = 0.030 * 648000 / pi   # 30 kpc, over a distance in Mpc, in arcseconds
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for z in (0.1, 0.3, 1, 3, 10):
    out.append(f'<path d="M{px(z):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(z), Y0 + 20, f"{z:g}"))
for v in (0.5, 1, 2, 5, 10, 20):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, f"{v:g}", "end"))
zs = [10 ** (-1 + i / 20) for i in range(41)]
out.append(line([(px(z), py(ARC / comoving(z))) for z in zs], RED, "8 4"))
out.append(line([(px(z), py(ARC * (1 + z) / comoving(z))) for z in zs], BLUE))
zm = 1.593                  # minimum of (1 + z)/comoving(z), found numerically
v = ARC * (1 + zm) / comoving(zm)
print("smallest angle", round(v, 2), "at z", zm, " at z=1, 8:", [round(ARC * (1 + z) / comoving(z), 2) for z in (1, 8)])
out.append(f'<circle cx="{px(zm):.1f}" cy="{py(v):.1f}" r="4.5"/>')
out.append(text(px(zm), py(v) - 30, "smallest, z = 1.6"))
out.append(f'<path d="M{px(zm):.1f} {py(v) - 25:.1f}v17" stroke="{INK}"/>')
out.append(text(R, py(9.6), "expanding", "end", BLUE))
out.append(text(px(2.6), py(0.72), "not expanding", "end", RED))
out.append(text((L + R) / 2, Y0 + 44, "redshift z"))
out.append(text(0, 0, "angle / arcseconds", extra=f' transform="translate({L - 36} {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
