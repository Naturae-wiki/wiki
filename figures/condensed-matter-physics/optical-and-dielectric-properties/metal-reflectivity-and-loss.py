"""Reflectivity and energy-loss function of aluminium and silver.

Measured n and kappa: Al, A. D. Rakic, Appl. Opt. 34, 4755 (1995); Ag, Johnson and Christy, Phys. Rev. B 6,
4370 (1972); both as tabulated by refractiveindex.info (CC0). Dotted: free-electron gas without collisions
and with three electrons per Al atom, eps = 1 - (15.8 eV / E)^2.
Used by content/condensed-matter-physics/optical-and-dielectric-properties/plasmons.md.

Run: python figures/condensed-matter-physics/optical-and-dielectric-properties/metal-reflectivity-and-loss.py
"""
from cmath import sqrt
from pathlib import Path

W, H, Y0, Y1 = 700, 330, 280, 40
EP = 15.8
# photon energy (eV), n, kappa
AL = [
    (1, 1.316, 12.24), (1.1, 1.328, 10.97), (1.2, 1.4, 9.891), (1.24, 1.436, 9.494),
    (1.28, 1.487, 9.066), (1.32, 1.678, 8.597), (1.36, 1.974, 8.306), (1.4, 2.28, 8.113),
    (1.48, 2.695, 8.188), (1.52, 2.767, 8.257), (1.56, 2.768, 8.387), (1.6, 2.615, 8.491),
    (1.7, 2.161, 8.357), (1.8, 1.83, 8.06), (1.901, 1.572, 7.735), (2, 1.366, 7.405),
    (2.2, 1.073, 6.784), (2.4, 0.8734, 6.242), (2.6, 0.7278, 5.778), (2.8, 0.6079, 5.368),
    (3, 0.5213, 5.001), (3.4, 0.3988, 4.396), (3.8, 0.3147, 3.917), (4, 0.28, 3.708),
    (5, 0.1814, 2.903), (6, 0.1268, 2.356), (7, 0.09424, 1.952), (8, 0.07251, 1.637),
    (9, 0.05717, 1.377), (10, 0.0463, 1.155), (11, 0.03847, 0.9568), (12, 0.03575, 0.7716),
    (13, 0.03644, 0.5909), (14, 0.04417, 0.3911), (14.4, 0.05486, 0.2929), (14.6, 0.06704, 0.2342),
    (14.8, 0.09452, 0.1659), (15, 0.1507, 0.1104), (15.1, 0.1794, 0.09422), (15.2, 0.2057, 0.07996),
    (15.3, 0.2334, 0.06835), (15.4, 0.2594, 0.06141), (15.5, 0.2827, 0.0567), (15.6, 0.3037, 0.05335),
    (15.8, 0.3403, 0.04832), (16, 0.372, 0.0442), (17, 0.4913, 0.03241), (18, 0.5725, 0.02768),
    (19, 0.6324, 0.02477), (20, 0.6791, 0.02234),
]
AG = [
    (1.02, 0.09, 8.828), (1.14, 0.04, 7.795), (1.26, 0.04, 6.992), (1.39, 0.04, 6.312),
    (1.51, 0.04, 5.727), (1.64, 0.03, 5.242), (1.76, 0.04, 4.838), (1.88, 0.05, 4.483),
    (2.01, 0.06, 4.152), (2.13, 0.05, 3.858), (2.26, 0.06, 3.586), (2.38, 0.05, 3.324),
    (2.5, 0.05, 3.093), (2.63, 0.05, 2.869), (2.75, 0.04, 2.657), (2.88, 0.04, 2.462),
    (3, 0.05, 2.275), (3.12, 0.05, 2.07), (3.25, 0.05, 1.864), (3.37, 0.07, 1.657),
    (3.5, 0.1, 1.419), (3.62, 0.14, 1.142), (3.74, 0.17, 0.829), (3.87, 0.81, 0.392),
    (3.99, 1.13, 0.616), (4.12, 1.34, 0.964), (4.24, 1.39, 1.161), (4.36, 1.41, 1.264),
    (4.491, 1.41, 1.331), (4.611, 1.38, 1.372), (4.739, 1.35, 1.387), (4.86, 1.33, 1.393),
    (4.979, 1.31, 1.389), (5.111, 1.3, 1.378), (5.229, 1.28, 1.367), (5.36, 1.28, 1.357),
    (5.481, 1.26, 1.344), (5.6, 1.25, 1.342), (5.729, 1.22, 1.336), (5.851, 1.2, 1.325),
    (5.981, 1.18, 1.312), (6.099, 1.15, 1.296), (6.221, 1.14, 1.277), (6.348, 1.12, 1.255),
    (6.471, 1.1, 1.232), (6.598, 1.07, 1.212),
]

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    return text(0, 0, s, extra=f' transform="translate({x} {y}) rotate(-90)"')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def ax(E):
    return 55 + E / 20 * 275


def bx(E):
    return 405 + E / 20 * 280


def ry(r):
    return Y0 - r / 1.05 * (Y0 - Y1)


def ly(v):
    return Y0 - v / 30 * (Y0 - Y1)


def refl(n):
    return abs((n - 1) / (n + 1)) ** 2


out.append(f'<path d="M55 {Y1}V{Y0}H330M405 {Y1}V{Y0}H685' + "".join(f"M{f(E):.1f} {Y0}v4" for f in (ax, bx) for E in range(0, 21, 5))
           + "".join(f"M55 {ry(r / 5):.1f}h-4" for r in range(6)) + "".join(f"M405 {ly(v):.1f}h-4" for v in range(0, 31, 10))
           + f'" fill="none" stroke="{INK}"/>')
out += [text(f(E), Y0 + 18, E) for f in (ax, bx) for E in range(0, 21, 5)]
out += [text(47, ry(r / 5) + 4, f"{r / 5:.1f}", anchor="end") for r in range(6)]
out += [text(397, ly(v) + 4, v, anchor="end") for v in range(0, 31, 10)]
al = [t for t in AL if t[0] <= 20]
ideal = [(E, refl(sqrt(1 - (EP / E) ** 2))) for E in (0.5, 15.8, 15.82, 15.85, 15.9, 16, 16.2, 16.5, 17, 18, 19, 20)]
out.append(line([(ax(E), ry(r)) for E, r in ideal], INK, 1.5, "2 3"))
out.append(line([(ax(E), ry(refl(complex(n, k)))) for E, n, k in al], BLUE))
out.append(line([(ax(E), ry(refl(complex(n, k)))) for E, n, k in AG], RED, 2, "7 3"))
out.append(line([(bx(E), ly((-1 / complex(n, k) ** 2).imag)) for E, n, k in al], BLUE))
out.append(line([(bx(E), ly(10 * (-1 / complex(n, k) ** 2).imag)) for E, n, k in AG], RED, 2, "7 3"))
out += [text(192, 22, "reflectivity"), text(545, 22, "energy-loss function"),
        text(192, 318, "photon energy (eV)"), text(545, 318, "energy lost (eV)"),
        text(ax(11), ry(0.82), "aluminium", BLUE), text(ax(7), ry(0.42), "silver", RED, "start"),
        text(ax(16.1), ry(0.9), "free", anchor="start"), text(ax(16.1), ry(0.9) + 14, "electrons", anchor="start"),
        text(bx(14.3), ly(25), "aluminium", BLUE, "end"), text(bx(14.3), ly(25) + 15, "peak at 15.0 eV", BLUE, "end"),
        text(bx(3.9), ly(12.2), "silver × 10", RED), text(bx(3.9), ly(12.2) + 14, "3.9 eV", RED)]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
