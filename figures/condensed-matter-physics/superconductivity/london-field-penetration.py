"""Magnetic field inside a superconductor according to London theory.

Left: a half-space x > 0 cooled in a field B0. The superconductor keeps only B0 exp(-x/L), with L
the penetration depth (solid); a perfect conductor would keep the field it was cooled in (dashed).
Right: slabs -d < x < d with B0 parallel to both faces, B = B0 cosh(x/L)/cosh(d/L).
Used by content/condensed-matter-physics/superconductivity/london-theory.md.

Run: python figures/condensed-matter-physics/superconductivity/london-field-penetration.py
"""
from math import cosh, exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 310, 250, 50
XL, XR = 60, 410


def px(x):
    return XL + (x + 1.2) / 6.2 * 270


def sx(u):
    return XR + (u + 1) / 2 * 260


def py(b):
    return Y0 - b * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color, width=2.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<rect x="{px(0):.1f}" y="{Y1 - 14}" width="{px(5) - px(0):.1f}" height="{Y0 - Y1 + 14}" fill-opacity="0.08"/>',
       f'<rect x="{XR}" y="{Y1 - 14}" width="260" height="{Y0 - Y1 + 14}" fill-opacity="0.08"/>',
       '<g fill="none">']
out.append(line([(px(0), py(1)), (px(5), py(1))], RED, 2.2, "7 4"))
out.append(line([(px(-1.2), py(1)), (px(0), py(1))] + [(px(i / 12), py(exp(-i / 12))) for i in range(1, 61)], BLUE))
out.append(f'<path d="M{px(1):.1f} {Y0}V{py(exp(-1)):.1f}H{XL}" stroke="{INK}" stroke-dasharray="2 3"/>')
CURVES = ((0.5, GREEN, "2 3"), (2, RED, "7 4"), (10, BLUE, ""))
for d, color, dash in CURVES:
    out.append(line([(sx(i / 40), py(cosh(d * i / 40) / cosh(d))) for i in range(-40, 41)], color, 2.2, dash))
axes = f"M{XL} {Y1 - 14}V{Y0}H{px(5):.1f}M{XR} {Y1 - 14}V{Y0}H{XR + 260}V{Y1 - 14}"
axes += "".join(f"M{x} {py(b):.1f}h-4" for x in (XL, XR) for b in (0, 0.5, 1))
axes += "".join(f"M{px(x)} {Y0}v4" for x in range(6)) + "".join(f"M{sx(u):.1f} {Y0}v4" for u in (-1, 0, 1))
out += [f'<path d="{axes}" stroke="{INK}"/>', "</g>"]
for x in (XL, XR):
    out += [text(x - 7, py(b) + 4, f"{b:g}", anchor="end") for b in (0, 0.5, 1)]
out += [text(px(x), Y0 + 18, x) for x in range(6)]
out += [text(sx(u), Y0 + 18, s) for u, s in ((-1, "−d"), (0, "0"), (1, "d"))]
out += [text(px(1.9), Y0 + 40, "depth x / λ"), text(sx(0), Y0 + 40, "position x across the slab"),
        text(0, 0, "field B / B₀", extra=' transform="translate(18 150) rotate(-90)"'),
        text((XL + px(5)) / 2, 18, "cooled in a field B₀"), text(sx(0), 18, "superconducting slabs of half-width d"),
        text(px(-0.6), py(0.62), "outside"), text(px(0.95), py(0.88), "perfect conductor", RED, "start"),
        text(px(1.25), py(0.42), "superconductor", BLUE, "start"), text(px(1.25), py(0.33), "exp(−x/λ)", BLUE, "start"),
        text(sx(0), py(0.94), "d = 0.5 λ", GREEN), text(sx(0), py(0.35), "d = 2 λ", RED),
        text(sx(0), py(0.06), "d = 10 λ", BLUE), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
