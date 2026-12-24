"""Energy, velocity and inverse effective mass along the band E = -2 t cos(ka).

Left: the band with the parabolas that touch it at the bottom and at the top. Right: the velocity
sin(ka) in units of 2ta/hbar, and the inverse mass cos(ka) in units of 2ta^2/hbar^2.
Used by content/condensed-matter-physics/electrons-in-solids/effective-mass.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/band-curvature-and-mass.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1, XL, XR = 700, 310, 250, 40, 55, 410


def px(x0, s):
    """s = ka / pi from -1 to 1."""
    return x0 + (s + 1) / 2 * 270


def py(v, top):
    """v from -top to top."""
    return (Y0 + Y1) / 2 - v / top * (Y0 - Y1) / 2


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(f, x0, top, color, dash="", lo=-1.0, hi=1.0, width=2.2):
    pts = " ".join(f"{px(x0, s):.1f},{py(f(s), top):.1f}" for s in (lo + (hi - lo) * i / 60 for i in range(61)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">', '<g fill="none">']
out.append(line(lambda s: -2 * cos(pi * s), XL, 2.4, INK))
out.append(line(lambda s: -2 + (pi * s) ** 2, XL, 2.4, BLUE, "7 4", -0.62, 0.62))
out.append(line(lambda s: 2 - (pi * (s - 1)) ** 2, XL, 2.4, RED, "2 3", 0.38, 1))
out.append(line(lambda s: 2 - (pi * (s + 1)) ** 2, XL, 2.4, RED, "2 3", -1, -0.38))
out.append(line(lambda s: 0, XR, 1.2, INK, "", -1, 1, 0.8))
out.append(line(lambda s: sin(pi * s), XR, 1.2, GREEN, "7 4"))
out.append(line(lambda s: cos(pi * s), XR, 1.2, BLUE))
axes = "".join(f"M{x} {Y1}V{Y0}H{x + 270}" + "".join(f"M{px(x, s):.1f} {Y0}v4" for s in (-1, -0.5, 0, 0.5, 1)) for x in (XL, XR))
axes += "".join(f"M{XL} {py(v, 2.4):.1f}h-4" for v in (-2, 0, 2)) + "".join(f"M{XR} {py(v, 1.2):.1f}h-4" for v in (-1, 0, 1))
out += [f'<path d="{axes}" stroke="{INK}"/>', "</g>"]
for x in (XL, XR):
    out += [text(px(x, s), Y0 + 18, t) for s, t in ((-1, "−π/a"), (-0.5, "−π/2a"), (0, "0"), (0.5, "π/2a"), (1, "π/a"))]
    out.append(text(x + 135, Y0 + 40, "wave number k"))
out += [text(XL - 7, py(v, 2.4) + 4, t, anchor="end") for v, t in ((-2, "−2t"), (0, "0"), (2, "2t"))]
out += [text(XR - 7, py(v, 1.2) + 4, t, anchor="end") for v, t in ((-1, "−1"), (0, "0"), (1, "1"))]
out += [text(XL + 135, 18, "energy and touching parabolas"), text(XR + 135, 18, "velocity and inverse mass"),
        text(px(XL, 0), py(0.35, 2.4), "m* &gt; 0", BLUE), text(px(XL, 0.73), py(-1.0, 2.4), "m* &lt; 0", RED),
        text(px(XL, -0.73), py(-1.0, 2.4), "m* &lt; 0", RED), text(px(XR, 0.56), py(1.07, 1.2), "v", GREEN, "start"),
        text(px(XR, -0.2), py(0.98, 1.2), "1/m*", BLUE, "end"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
