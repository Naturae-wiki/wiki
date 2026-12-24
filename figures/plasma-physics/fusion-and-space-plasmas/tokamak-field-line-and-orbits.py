"""A helical field line on a torus, and two guiding-centre orbits in a tokamak-like field.

Left: field line with safety factor q = 3 on a torus of aspect ratio 3, in perspective-free
projection. Right: guiding-centre orbits of a passing and a trapped ion in the poloidal section,
integrated for B = B0 R0 / R with constant q = 2 and a vertical drift. The Larmor radius
m v / (e B0) is set to R0 / 75, far larger than in a real machine, so that the shifts can be seen.
Used by content/plasma-physics/fusion-and-space-plasmas/magnetic-confinement-and-tokamaks.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/fusion-and-space-plasmas/tokamak-field-line-and-orbits.py
"""
from math import atan2, cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 340
R0, A = 3.0, 1.0
ELEV = radians(48)          # elevation of the viewpoint
SC, CX, CY = 44, 184, 168   # left panel: pixels per unit, centre
SO, OX, OY = 118, 512, 168  # right panel


def proj(phi, th, r=A):
    x = (R0 + r * cos(th)) * cos(phi)
    y = (R0 + r * cos(th)) * sin(phi)
    return CX + SC * x, CY - SC * (y * sin(ELEV) + r * sin(th) * cos(ELEV))


def facing(phi, th):
    """Is the outward normal turned towards the viewer?"""
    return -cos(th) * sin(phi) * cos(ELEV) + sin(th) * sin(ELEV) > 0


def path(pts, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")


def rhs(s, mu, q, rho):
    """Guiding centre: x = R - R0, z, parallel speed w (total speed 1, B0 = 1)."""
    x, z, w = s
    R = R0 + x
    B = R0 / R
    vd = rho / (B * R) * (w * w + mu * B)
    return (-w * z / (q * R), w * x / (q * R) + vd, -mu * B * z / (q * R * R))


def orbit(x0, pitch, q=2.0, rho=0.04, dt=0.05):
    """Integrate (Runge-Kutta) from the outer midplane until the orbit closes."""
    w = pitch
    mu = (1 - w * w) * (R0 + x0) / R0 / 2
    s, pts, crossings = (x0, 1e-9, w), [], 0
    for _ in range(20000):
        pts.append(s)
        k1 = rhs(s, mu, q, rho)
        k2 = rhs([a + dt / 2 * b for a, b in zip(s, k1)], mu, q, rho)
        k3 = rhs([a + dt / 2 * b for a, b in zip(s, k2)], mu, q, rho)
        k4 = rhs([a + dt * b for a, b in zip(s, k3)], mu, q, rho)
        n = tuple(a + dt / 6 * (b + 2 * c + 2 * d + e)
                  for a, b, c, d, e in zip(s, k1, k2, k3, k4))
        if s[1] < 0 <= n[1] and n[2] > 0 and len(pts) > 20:
            break
        s = n
    return pts


def head(x, y, ang, color, size=9):
    """Arrowhead with its tip at (x, y), pointing along ang (radians, y up)."""
    p = [(x, y)] + [(x - size * cos(ang + d), y + size * sin(ang + d)) for d in (0.45, -0.45)]
    return f'<path d="{path(p, True)}" fill="{color}"/>'


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
    # Left: silhouette, a few poloidal circles, field line
    o.append(f'<g fill="none" stroke="{INK}">')
    for k in range(2):
        sil = []
        for i in range(73):
            ph = 2 * pi * i / 72
            sil.append(proj(ph, atan2(sin(ph) * cos(ELEV), sin(ELEV)) + k * pi))
        o.append(f'<path d="{path(sil)}" stroke-width="1.3"/>')
    for i in range(12):
        ph = 2 * pi * i / 12
        arc = [t for t in (2 * pi * j / 48 for j in range(97)) if facing(ph, t)]
        # keep one contiguous run of facing angles
        run = [arc[0]]
        best = run
        for t in arc[1:]:
            run = run + [t] if t - run[-1] < 0.2 else [t]
            best = run if len(run) > len(best) else best
        o.append(f'<path d="{path([proj(ph, t) for t in best[:49]])}" stroke-width=".6" opacity=".45"/>')
    o.append("</g>")
    N, runs = 270, []
    for i in range(N + 1):
        ph = 6 * pi * i / N - pi / 2
        th = 2 * pi * i / N + 0.9
        f = facing(ph, th)
        if not runs or runs[-1][0] != f:
            if runs:
                runs[-1][1].append(proj(ph, th))
            runs.append((f, []))
        runs[-1][1].append(proj(ph, th))
    for f, pts in runs:
        st = 'stroke-width="2.4"' if f else 'stroke-width="1.3" stroke-dasharray="2 4"'
        o.append(f'<path d="{path(pts)}" fill="none" stroke="{RED}" {st}/>')
    p0, p1 = proj(-pi / 2 + .45, .9 + .15), proj(-pi / 2 + .5, .9 + .5 / 3)
    o.append(head(*p1, atan2(p0[1] - p1[1], p1[0] - p0[0]), RED, 12))
    o.append(f'<text x="{CX}" y="18" text-anchor="middle">one field line, q = 3 (dotted: underside)</text>')
    o.append(f'<path d="M{CX} {CY - 40}V{CY + 34}" stroke="{INK}" stroke-dasharray="7 3 2 3"/>')
    o.append(f'<text x="{CX + 7}" y="{CY + 6}">axis</text>')

    # Right: surfaces and orbits
    X = lambda x: OX + SO * x
    Y = lambda z: OY - SO * z
    for r, w in ((1.0, 1.5), (0.6, 0.8)):
        d = "" if r == 1 else ' stroke-dasharray="1 4"'
        o.append(f'<circle cx="{OX}" cy="{OY}" r="{SO * r:.0f}" fill="none" stroke="{INK}" stroke-width="{w}"{d}/>')
    o.append(f'<path d="M{OX - 4} {OY}h8M{OX} {OY - 4}v8" stroke="{INK}"/>')
    for pitch, col, dash, at in ((0.95, BLUE, "", 0.3), (0.28, RED, "8 4", 0.07)):
        pts = orbit(0.6, pitch)
        q = [(X(a), Y(b)) for a, b, _ in pts]
        step = max(1, len(q) // 70)
        o.append(f'<path d="{path(q[::step], True)}" fill="none" stroke="{col}" stroke-width="2.2" stroke-dasharray="{dash}"/>')
        i = int(at * len(q))
        o.append(head(*q[i], atan2(q[i - 3][1] - q[i][1], q[i][0] - q[i - 3][0]), col, 11))
    o.append(f'<circle cx="{X(.6):.0f}" cy="{OY}" r="3.5"/>')
    o.append(f'<text x="{OX}" y="18" text-anchor="middle">ion orbits in the section</text>')
    o.append(f'<text x="{OX - 34}" y="{OY - 26}" fill="{BLUE}" text-anchor="middle">passing</text>')
    o.append(f'<text x="{OX + 16}" y="{OY + 40}" fill="{RED}" text-anchor="middle">trapped</text>')
    o.append(f'<path d="M{OX - 120} 316H{OX + 96}" stroke="{INK}"/>' + head(OX + 104, 316, 0, INK))
    o.append(f'<text x="{OX - 8}" y="334" text-anchor="middle">away from the axis, weaker B</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
