"""Energy of a charged liquid drop on its way to symmetric fission.

Left: change of surface plus Coulomb energy, in units of the surface energy of the sphere, for a
family of shapes (Cassini ovals of fixed volume) that leads from a sphere through a neck to two
separate drops, for three values of the fissility x. The horizontal axis is the distance between
the centres of the two halves in units of the radius of the sphere.
The Coulomb energy uses the identity  int int dV dV'/s = -(1/2) oint oint s dS.dS'.
Right: excitation energy after capture of a slow neutron (from atomic masses, AME2020) against a
fission barrier of about 6 MeV.
Used by content/nuclear-physics/nuclear-reactions/nuclear-fission.md. Needs numpy.

Run: python figures/nuclear-physics/nuclear-reactions/fission-deformation-energy.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 350
Y0, Y1 = 290, 90
GX, GW = np.polynomial.legendre.leggauss(80)


def rho2(z, u):
    """Squared radius at height z of the Cassini oval with foci at +-u and constant 1."""
    return np.sqrt(1 + 4 * u * u * z * z) - u * u - z * z


def shape(u):
    """Distance between half centres (units of R), surface and Coulomb energy relative to the sphere."""
    zhi, zlo = np.sqrt(1 + u * u), np.sqrt(max(u * u - 1, 0))
    # z = mid - half cos(t) removes the square-root behaviour of rho at the ends
    t = (GX + 1) * np.pi / 2
    mid, half = (zhi + zlo) / 2, (zhi - zlo) / 2
    z, dz = mid - half * np.cos(t), half * np.sin(t) * GW * np.pi / 2
    r2 = rho2(z, u)
    r = np.sqrt(r2)
    drr = (4 * u * u * z / np.sqrt(1 + 4 * u * u * z * z) - 2 * z) / 2  # rho d(rho)/dz
    vol = 2 * np.pi * np.sum(r2 * dz)
    dist = 2 * np.sum(z * r2 * dz) / np.sum(r2 * dz)
    area = 2 * 2 * np.pi * np.sum(np.sqrt(r2 + drr ** 2) * dz)
    z, dz, r, drr = (np.concatenate(p) for p in ((-z, z), (dz, dz), (r, r), (-drr, drr)))
    ph = (np.arange(64) + .5) * np.pi / 64
    s = np.sqrt((z[:, None, None] - z[None, :, None]) ** 2 + (r[:, None] ** 2 + r[None, :] ** 2)[:, :, None]
                - 2 * (r[:, None] * r[None, :])[:, :, None] * np.cos(ph))
    dot = (r[:, None] * r[None, :])[:, :, None] * np.cos(ph) + (drr[:, None] * drr[None, :])[:, :, None]
    inner = (s * dot).sum(axis=2) * 2 * np.pi / 64
    coul = -.5 * 2 * np.pi * (inner * dz[:, None] * dz[None, :]).sum()
    big = (3 * vol / (4 * np.pi)) ** (1 / 3)
    return dist / big, area / (4 * np.pi * big ** 2), coul / (32 * np.pi ** 2 / 15 * big ** 5)


US = np.concatenate([np.linspace(1e-3, .9, 28), np.linspace(.92, 1.08, 17), np.linspace(1.1, 1.75, 20)])


def px(d): return 58 + (d - .7) / 2.5 * 350
def py(e): return Y0 - (e + .25) / .35 * (Y0 - Y1)


def outline(u, scale):
    zlo, zhi = np.sqrt(max(u * u - 1, 0)), np.sqrt(1 + u * u)
    z = (zlo + zhi) / 2 - (zhi - zlo) / 2 * np.cos(np.linspace(0, np.pi, 17))
    r = np.sqrt(np.maximum(rho2(z, u), 0))
    if u < 1:
        z, r = np.concatenate([-z[::-1], z]), np.concatenate([r[::-1], r])
    vol = 4 * np.pi * np.sum(rho2(*[(np.linspace(zlo, zhi, 4001)), u])) * (zhi - zlo) / 4001 / 2
    s = scale / (3 * 2 * vol / 2 / (4 * np.pi)) ** (1 / 3)
    halves = [z] if u < 1 else [z, -z]
    d = ""
    for h in halves:
        p = [f"{a * s:.1f} {-b * s:.1f}" for a, b in zip(h, r)]
        p += [f"{a * s:.1f} {b * s:.1f}" for a, b in zip(h[::-1], r[::-1])]
        d += "M" + "L".join(p) + "z"
    return d


if __name__ == "__main__":
    data = [shape(u) for u in US]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    o.append(f'<path d="M58 {Y1 - 8}V{Y0}H412" fill="none" stroke="{INK}"/>')
    t = "".join(f"M{px(d):.1f} {Y0}v5" for d in (1, 1.5, 2, 2.5, 3))
    t += "".join(f"M58 {py(e):.1f}h-5" for e in (-.2, -.1, 0, .1))
    o.append(f'<path d="{t}" stroke="{INK}"/><path d="M58 {py(0):.1f}H408" stroke="{INK}" '
             f'stroke-opacity="0.4" stroke-dasharray="2 3"/>')
    o += [f'<text x="{px(d):.1f}" y="{Y0 + 18}" text-anchor="middle">{d:g}</text>' for d in (1, 1.5, 2, 2.5, 3)]
    o += [f'<text x="49" y="{py(e) + 4:.1f}" text-anchor="end">{str(e).replace("-", "−")}</text>'
          for e in (-.2, -.1, 0, .1)]
    for x, c, dash in ((.6, GREEN, "2 3"), (.7, BLUE, ""), (1.0, RED, "8 4")):
        p = [(d, s - 1 + 2 * x * (k - 1)) for d, s, k in data]
        pts = " ".join(f"{px(d):.1f},{py(e):.1f}" for d, e in p if d <= 3.2 and -.25 <= e)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2"'
                 + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    for u in (.02, .75, .96, 1.07):
        d = shape(u)[0]
        o.append(f'<path transform="translate({px(d):.1f} 46)" d="{outline(u, 17)}" fill="{INK}" '
                 f'fill-opacity="0.15" stroke="{INK}"/>')
    o.append(f'<text x="{px(2.55):.0f}" y="{py(.055):.0f}" fill="{GREEN}">x = 0.6</text>'
             f'<text x="{px(2.62):.0f}" y="{py(-.075):.0f}" fill="{BLUE}">x = 0.7</text>'
             f'<text x="{px(1.12):.0f}" y="{py(-.13):.0f}" fill="{RED}">x = 1</text>'
             f'<text x="235" y="{H - 10}" text-anchor="middle">distance between the halves / radius of the sphere</text>'
             '<text x="10" y="16">change of energy / surface energy of the sphere</text>')
    # right: excitation against barrier
    def ey(e): return Y0 - e / 8 * (Y0 - 40)
    o.append(f'<path d="M490 34V{Y0}H712" fill="none" stroke="{INK}"/>')
    o.append('<path d="' + "".join(f"M490 {ey(e):.1f}h-5" for e in range(0, 9, 2)) + f'" stroke="{INK}"/>')
    o += [f'<text x="481" y="{ey(e) + 4:.1f}" text-anchor="end">{e}</text>' for e in range(0, 9, 2)]
    for xc, e, n, c, op in ((548, 6.55, "²³⁵U + n", BLUE, .55), (650, 4.81, "²³⁸U + n", RED, .2)):
        o.append(f'<rect x="{xc - 28}" y="{ey(e):.1f}" width="56" height="{Y0 - ey(e):.1f}" fill="{c}" '
                 f'fill-opacity="{op}" stroke="{c}"/>'
                 f'<text x="{xc}" y="{Y0 + 18}" text-anchor="middle">{n}</text>'
                 f'<text x="{xc}" y="{ey(e) + 50:.1f}" text-anchor="middle">{e}</text>')
    o.append(f'<path d="M490 {ey(6):.1f}H712" stroke="{INK}" stroke-width="2" stroke-dasharray="7 4"/>'
             f'<text x="712" y="{ey(6) - 7:.1f}" text-anchor="end">barrier, about 6</text>'
             '<text x="712" y="16" text-anchor="end">excitation after slow capture, MeV</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
    for x in (.6, .7, .8, 1.0):
        v = [s - 1 + 2 * x * (k - 1) for _, s, k in data]
        print(x, "max", round(max(v), 4), "at", round(data[int(np.argmax(v))][0], 2), "last", round(v[-1], 3), data[-1][0])
    print(data[0], data[int(np.argmin(abs(US - 1)))])
