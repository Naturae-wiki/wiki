"""Optical tweezers: restoring force from refraction, and power spectrum of a trapped bead.

Rays are traced through the sphere with Snell's law (index ratio 1.57/1.33, polystyrene in
water). Spectra: S(f) = kT / (2 pi^2 gamma (fc^2 + f^2)), 1 um bead in water at 298 K.
Used by content/biophysics/biophysics/optical-tweezers.md

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, hypot, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H, M = 680, 350, 1.57 / 1.33
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for k, c in (("r", RED), ("b", BLUE), ("g", GREEN)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, anchor="middle", extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>')


def path(d, c=INK, w=1.4, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>')


def refract(d, n, r):
    """Unit direction d meets a surface of unit normal n (against d); r = n1/n2."""
    ci = -(d[0] * n[0] + d[1] * n[1])
    ct = sqrt(1 - r * r * (1 - ci * ci))
    return tuple(r * a + (r * ci - ct) * b for a, b in zip(d, n))


def hit(p, d, c, R, far):
    f = (p[0] - c[0], p[1] - c[1])
    b = f[0] * d[0] + f[1] * d[1]
    s = -b + (1 if far else -1) * sqrt(b * b - f[0]**2 - f[1]**2 + R * R)
    return (p[0] + s * d[0], p[1] + s * d[1])


def trace(p, d, c, R, y_end):
    """Points of the ray entering, crossing and leaving the bead, down to y_end; exit direction."""
    L = hypot(*d)
    d = (d[0] / L, d[1] / L)
    a = hit(p, d, c, R, False)
    d2 = refract(d, ((a[0] - c[0]) / R, (a[1] - c[1]) / R), 1 / M)
    b = hit(a, d2, c, R, True)
    d3 = refract(d2, ((c[0] - b[0]) / R, (c[1] - b[1]) / R), M)
    s = (y_end - b[1]) / d3[1]
    return [p, a, b, (b[0] + s * d3[0], y_end)], d, d3


def ray(pts, c, w, k):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, f'marker-end="url(#{k})"')


def bead(c, R):
    o.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{R}" fill="{BLUE}" fill-opacity=".15" stroke="{INK}" stroke-width="1.6"/>')


# sideways
text(108, 18, "bead beside the axis", extra='font-weight="bold"')
C, R = (128, 160), 44
path("M88 34V300", INK, 1, 'stroke-dasharray="2 5"')
text(80, 48, "axis:", "end")
text(80, 63, "brightest", "end")
bead(C, R)
s1, i1, e1 = trace((100, 70), (0, 1), C, R, 252)
s2, i2, e2 = trace((156, 70), (0, 1), C, R, 252)
ray(s1, RED, 4, "r")
ray(s2, RED, 1.3, "r")
o.append(f'<path d="M128 160H52" stroke="{GREEN}" stroke-width="4" marker-end="url(#g)"/>')
text(48, 146, "force on", extra=f'fill="{GREEN}"')
text(48, 180, "the bead", extra=f'fill="{GREEN}"')
text(108, 318, "the strong ray is bent right,")
text(108, 334, "so the bead is pushed left")

# along the axis
text(330, 18, "bead beyond the focus", extra='font-weight="bold"')
F, C, R = (330, 96), (330, 176), 44
path("M330 34V300", INK, 1, 'stroke-dasharray="2 5"')
bead(C, R)
for sx in (-1, 1):
    st = (F[0] - sx * .42 * 62, F[1] - 62)
    pts, i, e = trace(st, (sx * .42, 1), C, R, 285)
    ray(pts, RED, 2.4, "r")
    q = hit(C, i, C, R, True)
    a, b = pts[1], (F[0] + sx * .42 * 189, 285)
    path(f"M{round(a[0])} {round(a[1])}L{round(b[0])} {round(b[1])}", OCHRE, 1.3, 'stroke-dasharray="4 4"')
o.append(f'<path d="M330 176V122" stroke="{GREEN}" stroke-width="4" marker-end="url(#g)"/>')
o.append(f'<circle cx="330" cy="96" r="4" fill="{INK}"/>')
text(344, 100, "focus", "start")
text(384, 160, "force on", "start", f'fill="{GREEN}"')
text(384, 175, "the bead", "start", f'fill="{GREEN}"')
text(424, 232, "without", extra=f'fill="{OCHRE}" font-size="11"')
text(424, 246, "bead", extra=f'fill="{OCHRE}" font-size="11"')
text(330, 318, "rays leave closer to the axis,")
text(330, 334, "so the bead is pushed back up")

# spectra
KT, G = 4.114e-21, 6 * pi * .89e-3 * .5e-6
X0, X1, Y0, Y1 = 505, 668, 292, 50
fx = lambda f: round(X0 + (log10(f) - 1) / 4 * (X1 - X0))
fy = lambda s: round(Y0 - (log10(s) + 6) / 6 * (Y0 - Y1))
S = lambda f, k: KT / (2 * pi**2 * G * ((k / (2 * pi * G))**2 + f * f)) * 1e18
text(585, 18, "thermal motion of", extra='font-weight="bold"')
text(585, 34, "a trapped bead", extra='font-weight="bold"')
path(f"M{X0} {Y1}V{Y0}H{X1}")
for e in range(1, 6):
    path(f"M{fx(10**e)} {Y0}v5")
    text(fx(10**e), Y0 + 20, "10" + "⁰¹²³⁴⁵⁶"[e])
for e in (0, -2, -4, -6):
    path(f"M{X0} {fy(10**e)}h-5")
    text(X0 - 7, fy(10**e) + 4, "1" if e == 0 else "10⁻" + "⁰¹²³⁴⁵⁶"[-e], "end")
for k, c, d in ((2e-5, BLUE, ""), (2e-4, RED, 'stroke-dasharray="7 4"')):
    path("M" + "L".join(f"{fx(10**(1 + i / 8))} {fy(S(10**(1 + i / 8), k))}" for i in range(33)), c, 2.4, d)
    fc = k / (2 * pi * G)
    o.append(f'<circle cx="{fx(fc)}" cy="{fy(S(fc, k))}" r="4" fill="{c}"/>')
    print("fc", fc, "S0", S(1e-3, k))
text(512, 72, "0.02 pN/nm", "start", f'fill="{BLUE}"')
text(512, 180, "0.2 pN/nm", "start", f'fill="{RED}"')
text(585, 334, "frequency (Hz); dots: corner")
o.append('<text transform="translate(464 172) rotate(-90)" text-anchor="middle">spectrum (nm²/Hz)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
