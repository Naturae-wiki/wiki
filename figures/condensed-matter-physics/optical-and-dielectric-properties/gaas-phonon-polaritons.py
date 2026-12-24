"""Phonon polaritons of gallium arsenide at 300 K.

Left: the two solutions of (c k)^2 = w^2 eps(w) with eps = eps_inf (wL^2 - w^2)/(wT^2 - w^2), wT = 268.1 and
wL = 291.5 cm^-1, eps_inf = 10.95. Right: normal-incidence reflectivity, from the optical constants of
D. Franta et al., J. Appl. Phys. 139, 175704 (2026), as tabulated by refractiveindex.info (CC0).
Used by content/condensed-matter-physics/optical-and-dielectric-properties/polaritons.md.

Run: python figures/condensed-matter-physics/optical-and-dielectric-properties/gaas-phonon-polaritons.py
"""
from math import sqrt
from pathlib import Path

W, H, Y0, Y1 = 700, 350, 295, 36
WT, WL, EINF = 268.1, 291.5, 10.95
# wave number (cm^-1), reflectivity
DATA = [
    (100.0, 0.323), (115.0, 0.324), (130.1, 0.327), (145.0, 0.330), (160.1, 0.334), (175.0, 0.338), (190.0, 0.345),
    (204.9, 0.355), (220.1, 0.370), (234.9, 0.396), (250.1, 0.454), (252.0, 0.467), (254.0, 0.481), (255.9, 0.498),
    (257.9, 0.518), (259.9, 0.545), (261.9, 0.581), (263.9, 0.630), (266.0, 0.702), (268.0, 0.815), (270.1, 0.895),
    (271.9, 0.916), (274.0, 0.921), (276.1, 0.917), (278.0, 0.911), (279.9, 0.898), (282.0, 0.875), (283.9, 0.848),
    (286.1, 0.793), (288.1, 0.699), (290.0, 0.490), (292.0, 0.093), (293.9, 0.010), (295.9, 0.028), (297.9, 0.054),
    (299.9, 0.077), (302.0, 0.097), (304.0, 0.114), (306.0, 0.128), (308.1, 0.139), (309.9, 0.147), (319.9, 0.182),
    (329.9, 0.204), (339.9, 0.218), (350.1, 0.229), (360.1, 0.237), (369.9, 0.243), (380.0, 0.248), (390.0, 0.252),
    (399.8, 0.256), (410.0, 0.258), (419.9, 0.261), (430.2, 0.263),
]

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def label(x, y, s, w, color=INK):
    """Text centred on x, on a white background of width w."""
    return f'<rect x="{x - w / 2:.1f}" y="{y - 11:.1f}" width="{w}" height="15" fill="#fff"/>' + text(x, y, s, color)


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    return text(0, 0, s, extra=f' transform="translate({x} {y}) rotate(-90)"')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def px(q):
    """q = c k / (sqrt(eps_inf) wT)."""
    return 60 + q / 2 * 330


def py(w):
    return Y0 - w / 430 * (Y0 - Y1)


def rx(r):
    return 455 + r * 225


def branches(q):
    s = WL ** 2 + (q * WT) ** 2
    d = sqrt(s * s - 4 * WT ** 4 * q * q)
    return sqrt((s - d) / 2), sqrt((s + d) / 2)


for a, b in ((60, 390), (455, 680)):
    out.append(f'<rect x="{a}" y="{py(WL):.1f}" width="{b - a}" height="{py(WT) - py(WL):.1f}" fill="{INK}" fill-opacity="0.13"/>')
out.append(f'<path d="M60 {Y1}V{Y0}H390M455 {Y1}V{Y0}H680' + "".join(f"M{x} {py(w):.1f}h-4" for x in (60, 455) for w in range(0, 401, 100))
           + "".join(f"M{px(q / 2):.1f} {Y0}v4" for q in range(5)) + "".join(f"M{rx(r / 2):.1f} {Y0}v4" for r in range(3))
           + f'" fill="none" stroke="{INK}"/>')
out += [text(x - 8, py(w) + 4, w, anchor="end") for x in (60, 455) for w in range(0, 401, 100)]
out += [text(px(q / 2), Y0 + 18, f"{q / 2:g}") for q in range(5)] + [text(rx(r / 2), Y0 + 18, f"{r / 2:g}") for r in range(3)]
out.append(line([(px(0), py(0)), (px(1.6), py(1.6 * WT))], INK, 1.2, "2 3"))
out.append(line([(px(0), py(WT)), (px(2), py(WT))], INK, 1.2, "2 3"))
qs = [i / 40 for i in range(81)]
out.append(line([(px(q), py(branches(q)[0])) for q in qs], BLUE, 2.4))
out.append(line([(px(q), py(branches(q)[1])) for q in qs if branches(q)[1] <= 430], RED, 2.4, "8 3"))
lo, hi = branches(1)
out.append(f'<path d="M{px(1)} {py(lo) - 3:.1f}V{py(hi) + 3:.1f}M{px(1) - 3} {py(lo) - 9:.1f}l3 6l3 -6M{px(1) - 3} {py(hi) + 9:.1f}l3 -6l3 6" '
           f'fill="none" stroke="{GREEN}" stroke-width="1.6"/>')
out += [label(px(1) + 40, py(310), "114 cm⁻¹", 62, GREEN),
        text(px(0.42), py(312), "upper branch", RED), text(px(1.5), py(222), "lower branch", BLUE),
        text(px(1.5), py(372), "light alone", anchor="start"),
        text(386, py(WL) - 5, "LO frequency", anchor="end"), text(386, py(WT) - 5, "TO frequency", anchor="end")]
out.append(line([(rx(r), py(w)) for w, r in DATA], INK, 2))
out += [text(225, 22, "two mixed branches (calculated)"), text(567, 22, "GaAs crystal (measured)"),
        text(225, Y0 + 40, "wave number k / k₀"), text(567, Y0 + 40, "reflectivity"),
        vtext(16, 166, "frequency ω / 2πc (cm⁻¹)")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
