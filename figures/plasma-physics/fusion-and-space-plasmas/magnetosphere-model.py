"""Noon-midnight section of an Earth-like magnetosphere, and predicted magnetopause distances.

Left: field lines traced in a simple vacuum model: the Earth's dipole (31 uT at the equator),
a larger image dipole on the sunward side that compresses it, and a flat current sheet in the tail.
Lines are cut at an empirical-shape magnetopause r = r0 (2 / (1 + cos t))^0.58, r0 = 10.2 radii.
The bow shock is sketched. Right: distance from the pressure balance against the typical one.
Used by content/plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/fusion-and-space-plasmas/magnetosphere-model.py
"""
from math import atan2, cos, hypot, log, log10, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 350
S, EX, EY = 6.9, 154, 184     # left panel: pixels per planetary radius, position of the planet
R0 = 10.2
BE = 31000.0                  # nT
X_IM, M_IM = 40.0, 28.0       # image dipole: position and strength (Earth = 1)
XA, XB, K = -9.0, -70.0, 20.0  # tail sheet: inner and outer edge, lobe field in nT


def dipole(x, z, m):
    """Field in the meridian plane of a dipole pointing south, equatorial field m * BE at r = 1."""
    r2 = x * x + z * z
    r5 = r2 ** 2.5
    return -3 * m * BE * x * z / r5, -m * BE * (3 * z * z - r2) / r5


def field(x, z):
    """x towards the Sun, z north; nT."""
    b1, b2 = dipole(x, z, 1), dipole(x - X_IM, z, M_IM)
    zz = (z * z + 0.6 ** 2) ** 0.5 * (1 if z >= 0 else -1)
    # current strip from XB to XA: field towards the Sun above it, away from it below
    bx = K / pi * (atan2(x - XB, abs(zz)) - atan2(x - XA, abs(zz))) * z / abs(zz)
    bz = K / (2 * pi) * log(((x - XB) ** 2 + zz * zz) / ((x - XA) ** 2 + zz * zz))
    return b1[0] + b2[0] + bx, b1[1] + b2[1] - bz


def inside(x, z):
    r = hypot(x, z)
    c = x / r
    return c < -0.9999 or r < R0 * (2 / (1 + c)) ** 0.58


def trace(lat, day, h=0.05):
    """Trace from the surface at latitude lat (deg), noon or midnight side."""
    a = radians(lat)
    x, z = cos(a) * (1 if day else -1), sin(a)
    pts = [(x, z)]
    bx, bz = field(x, z)
    sg = 1 if bx * x + bz * z > 0 else -1
    for _ in range(4000):
        bx, bz = field(x, z)
        b = hypot(bx, bz) * sg
        st = h * max(1, hypot(x, z) / 3)
        mx, mz = x + st / 2 * bx / b, z + st / 2 * bz / b
        bx, bz = field(mx, mz)
        b = hypot(bx, bz) * sg
        x, z = x + st * bx / b, z + st * bz / b
        if hypot(x, z) < 1 or x < -27 or not inside(x, z):
            break
        pts.append((x, z))
    return pts


def px(x, z):
    return EX - S * x, EY - S * z


def path(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 6:
            out.append(p)
    out.append(pts[-1])
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in out)


def boundary(r0, al, xmin):
    pts = []
    for i in range(-300, 301):
        t = pi * 0.97 * i / 300
        r = r0 * (2 / (1 + cos(t))) ** al
        x, z = r * cos(t), r * sin(t)
        if x > xmin and abs(z) < 22.8:
            pts.append(px(x, z))
    return pts


def head(x, y, dx, dy, col):
    n = hypot(dx, dy)
    u, v = dx / n, dy / n
    return (f'<path d="M{x:.1f} {y:.1f}L{x - 9 * u - 4 * v:.1f} {y - 9 * v + 4 * u:.1f}'
            f'L{x - 9 * u + 4 * v:.1f} {y - 9 * v - 4 * u:.1f}Z" fill="{col}"/>')


def standoff(b_ut, au):
    """Planetary radii, for 5 protons per cm^3 at 1 au falling as 1/r^2, 400 km/s."""
    pd = 5e6 * 1.67262e-27 * 4e5 ** 2 / au ** 2
    return (2 * (b_ut * 1e-6) ** 2 / (4e-7 * pi * pd)) ** (1 / 6)


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
    lines = []
    for lat in (62, 68, 72, 75, 78, 84):
        for day in (True, False):
            lines.append(trace(lat, day))
            if len(lines[-1]) and hypot(*lines[-1][-1]) > 1.2:   # open or cut: draw southern twin
                lines.append([(x, -z) for x, z in lines[-1]])
    o.append(f'<g fill="none" stroke="{BLUE}" stroke-width="1.1">')
    o.append('<path d="' + "".join(path([px(*p) for p in L]) for L in lines) + '"/></g>')
    o.append(f'<path d="{path(boundary(R0, .58, -27))}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    o.append(f'<path d="{path(boundary(13.6, .74, -27))}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-dasharray="8 4"/>')
    o.append(f'<path d="M{px(-10, 0)[0]:.0f} {EY}H{px(-27, 0)[0]:.0f}" stroke="{OCHRE}" stroke-width="6" opacity=".55"/>')
    o.append(f'<circle cx="{EX}" cy="{EY}" r="{S}" fill="{INK}"/>')
    for y in (92, 278):
        o.append(f'<path d="M6 {y}H34" stroke="{OCHRE}" stroke-width="2"/>' + head(42, y, 1, 0, OCHRE))
    o.append(f'<text x="4" y="66" fill="{OCHRE}">solar</text><text x="4" y="81" fill="{OCHRE}">wind</text>')
    o.append(f'<text x="4" y="16">bow shock</text><path d="M80 13L146 28" stroke="{INK}"/>')
    o.append(f'<text x="{EX}" y="{EY}" fill="{RED}" transform="translate(90 -160)">magnetopause</text>')
    o.append(f'<rect x="256" y="116" width="78" height="17" fill="#fff" opacity=".85"/><text x="295" y="129" text-anchor="middle">north lobe</text>')
    o.append(f'<text x="295" y="{EY + 19}" text-anchor="middle">plasma sheet</text>')
    # Right: predicted against typical distance, log-log
    x0, x1, y0, y1 = 420, 645, 295, 70
    V = lambda v: log10(v) / 2
    X = lambda v: x0 + V(v) * (x1 - x0)
    Y = lambda v: y0 - V(v) * (y0 - y1)
    o.append(f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>')
    o.append(f'<path d="M{x0} {y0}L{x1} {y1}" stroke="{INK}" stroke-dasharray="3 4"/>')
    for v in (1, 10, 100):
        o.append(f'<path d="M{X(v):.0f} {y0}v4M{x0} {Y(v):.0f}h-4" stroke="{INK}"/><text x="{X(v):.0f}" y="{y0 + 18}" text-anchor="middle">{v}</text>'
                 f'<text x="{x0 - 7}" y="{Y(v) + 4:.0f}" text-anchor="end">{v}</text>')
    for n, b, au, ob, dx, dy, an in (("Mercury", .2, .387, 1.5, 9, 5, "start"), ("Earth", 31, 1, 10, 9, 5, "start"),
                                     ("Jupiter", 428, 5.2, 70, -9, 0, "end"), ("Saturn", 22, 9.58, 20, -9, 0, "end"),
                                     ("Uranus", 23, 19.2, 18, 9, 14, "start"), ("Neptune", 14, 30.1, 24, 9, 4, "start")):
        c = standoff(b, au)
        print(n, round(c, 1), ob)
        o.append(f'<circle cx="{X(c):.1f}" cy="{Y(ob):.1f}" r="4" fill="{RED}"/>'
                 f'<text x="{X(c) + dx:.0f}" y="{Y(ob) + dy:.0f}" text-anchor="{an}">{n}</text>')
    o.append(f'<text x="{(x0 + x1) / 2}" y="{y0 + 40}" text-anchor="middle">calculated distance (radii)</text>')
    o.append(f'<text x="{x0 - 28}" y="{y1 - 16}">typical distance (radii)</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
