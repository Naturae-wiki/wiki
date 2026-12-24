"""Rayleigh-wave amplitudes against depth, and dispersion of Love waves in a layer over a half-space.

Left: horizontal and vertical amplitudes for Poisson's ratio 1/4, relative to the vertical one at
the surface. Right: Love modes for H = 35 km, shear speeds 3.5 and 4.5 km/s, densities 2.7 and
3.3 g/cm^3: phase speed of modes 0 and 1 and group speed of mode 0, all computed from
tan(kappa H) = mu2 q / (mu1 kappa).
Used by content/continuum-mechanics/stress-and-constitutive-laws/surface-waves-rayleigh-and-love.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/rayleigh-depth-and-love-dispersion.py
"""
from math import atan, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 340
C2 = 2 - 2 / sqrt(3)                       # (c / v_S)^2 for nu = 1/4
A, B = sqrt(1 - C2 / 3), sqrt(1 - C2)      # alpha / k, beta / k
D, V1, V2, M1, M2 = 35.0, 3.5, 4.5, 2.7 * 3.5 ** 2, 3.3 * 4.5 ** 2


def ux(d):
    z = 2 * pi * d
    return exp(-A * z) - 2 * A * B / (1 + B * B) * exp(-B * z)


def uz(d):
    z = 2 * pi * d
    return -A * (exp(-A * z) - 2 / (1 + B * B) * exp(-B * z))


def wavenumber(c, n):
    s = sqrt(c * c / V1 ** 2 - 1)
    return (atan(M2 * sqrt(1 - c * c / V2 ** 2) / (M1 * s)) + n * pi) / (s * D)


def curve(n, t_min):
    """(period, phase speed, group speed) along mode n, from slow to fast."""
    out = []
    for i in range(1, 400):
        c = V1 + (V2 - V1) * i / 400
        k0, k1 = wavenumber(c - 1e-5, n), wavenumber(c + 1e-5, n)
        u = ((c + 1e-5) * k1 - (c - 1e-5) * k0) / (k1 - k0)
        t = 2 * pi / (c * wavenumber(c, n))
        if t_min <= t <= 100:
            out.append((t, c, u))
    return out


def X(a):
    return 80 + 170 * a


def Y(d):
    return 60 + 105 * d


def T(t):
    return 375 + 2.6 * t


def V(v):
    return 270 - 150 * (v - 3.2)


def line(pts, c, d="", step=5):
    last, keep = None, []
    for i, p in enumerate(pts):  # thin the curve: at least step px between points
        if last is None or i == len(pts) - 1 or abs(p[0] - last[0]) + abs(p[1] - last[1]) > step:
            keep.append(p)
            last = p
    dash = f' stroke-dasharray="{d}"' if d else ""
    return (f'<polyline fill="none" stroke="{c}" stroke-width="2.5"{dash} points="'
            + " ".join(f"{a:.1f},{b:.1f}" for a, b in keep) + '"/>')


m0, m1 = curve(0, 5), curve(1, 5)
depth = [i / 100 for i in range(201)]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<path fill="none" stroke="{INK}" d="M48 60H270M{X(0)} 60V270'
     + "".join(f"M{X(a):.0f} 60v-5" for a in (0, .5, 1)) + "".join(f"M{X(0)} {Y(d)}h-5" for d in (1, 2))
     + "M375 60V270H635" + "".join(f"M{T(t):.0f} 270v5" for t in range(0, 101, 20))
     + "".join(f"M375 {V(v):.0f}h-5" for v in (3.5, 4, 4.5)) + '"/>',
     f'<path stroke="{INK}" stroke-dasharray="2 3" d="M375 {V(V1):.0f}H635M375 {V(V2):.0f}H635"/>',
     line([(X(uz(d) / uz(0)), Y(d)) for d in depth], BLUE, "", 2),
     line([(X(ux(d) / uz(0)), Y(d)) for d in depth], RED, "8 4", 2),
     line([(T(t), V(c)) for t, c, _ in m0], BLUE), line([(T(t), V(u)) for t, _, u in m0], RED, "8 4"),
     line([(T(t), V(c)) for t, c, _ in m1], GREEN, "2 4")]
for x, y, c, s in ((40, 24, INK, "amplitude (surface vertical = 1)"), (186, 150, BLUE, "vertical"),
                   (98, 208, RED, "horizontal"), (98, 225, RED, "(changes sign)"),
                   (350, 40, INK, "speed of Love waves (km/s)"), (440, 105, BLUE, "phase"),
                   (520, 170, RED, "group"), (412, 92, GREEN, "")):
    if s:
        o.append(f'<text x="{x}" y="{y}" fill="{c}">{s}</text>')
o.append(f'<text x="634" y="{V(V2) - 6:.0f}" text-anchor="end">mantle, 4.5</text>'
         f'<text x="634" y="{V(V1) + 17:.0f}" text-anchor="end">crust, 3.5</text>')
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{X(a):.0f}" y="47">{a:g}</text>' for a in (0, .5, 1))
    + "".join(f'<text x="{T(t):.0f}" y="291">{t}</text>' for t in range(0, 101, 20))
    + '<text x="505" y="317">period (s)</text>'
    + '<text transform="translate(28 165) rotate(-90)">depth / wavelength</text></g>')
o.append('<g text-anchor="end">' + "".join(f'<text x="{X(0) - 26 if d == 1 else 71}" y="{Y(d) + 4.5:.0f}">{d}</text>' for d in (1, 2))
         + "".join(f'<text x="366" y="{V(v) + 4.5:.0f}">{v:.1f}</text>' for v in (3.5, 4, 4.5)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
