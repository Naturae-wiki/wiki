"""Two responses of the conduction electrons that measure the density of states at eps_F.

Left: C/T against T^2 for copper below 5 K, C = gamma T + A T^3, with the Debye temperature 343 K
and the measured gamma, 0.695 mJ/(mol K^2), or the free-electron one, 0.50. Right: states of the two
spin directions in a magnetic field; the shift 2 mu_B B is exaggerated by a factor of thousands.
Used by content/statistical-mechanics/quantum-statistics/electron-gas-in-metals.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/metal-heat-capacity-and-spin-shift.py
"""
from math import pi, sqrt
from pathlib import Path
from re import sub as replace

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 30                    # pixel rows of the bottom and the top of both plots


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def width(s):
    """Approximate width in pixels of a label at 12 px, without its markup."""
    return 6.9 * len(replace("<[^>]*>|\u200b", "", s))


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    if "<" in s and anchor != "start":  # some viewers misplace anchored text that contains tspans
        x -= width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def axes(xa, xb, fx, fy, xticks, yticks, xlabel, ylabel, yx):
    """Axes of one plot, with ticks, numbers and labels; yx is the column of the vertical label."""
    d = f"M{xa} {Y1 - 8}V{Y0}H{xb}" + "".join(f"M{fx(v):.1f} {Y0}v4" for v in xticks)
    d += "".join(f"M{xa} {fy(v):.1f}h-4" for v in yticks)
    s = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
    s += [text(fx(v), Y0 + 17, f"{v:g}".replace("-", "−"), "middle") for v in xticks]
    s += [text(xa - 8, fy(v) + 4, f"{v:g}".replace("-", "−"), "end") for v in yticks]
    s.append(text((xa + xb) / 2, Y0 + 40, xlabel, "middle"))
    s.append(f'<text transform="translate({yx} {(Y0 + Y1 + width(ylabel)) / 2:.0f}) rotate(-90)">'
             f'{ylabel}</text>')
    return s


def dot(x, y, color, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


XA, XB = 62, 285                    # columns of the left plot
XM = 535                            # column of the vertical axis on the right
R, THETA = 8.314463, 343.0          # gas constant, Debye temperature of copper
A = 12 * pi**4 / 5 * R / THETA**3 * 1e3   # mJ / (mol K^4)
MEASURED, FREE = 0.695, 0.50         # gamma, mJ / (mol K^2)


def lx(t2):
    return XA + t2 / 25 * (XB - XA)


def ly(c):
    return Y0 - c / 2 * (Y0 - Y1)


out += axes(XA, XB, lx, ly, (0, 5, 10, 15, 20, 25), (0, 0.5, 1, 1.5, 2),
            f'{it("T")}² (K²)', f'{it("C")} / {it("T")}  (mJ mol⁻¹ K⁻²)', 18)
out.append(path([(lx(0), ly(0)), (lx(25), ly(25 * A))], GREEN, "2 4"))
out.append(path([(lx(0), ly(FREE)), (lx(25), ly(FREE + 25 * A))], BLUE, "7 4"))
out.append(path([(lx(0), ly(MEASURED)), (lx(25), ly(MEASURED + 25 * A))], RED))
out.append(dot(lx(0), ly(MEASURED), RED))
for start, label, color in ((MEASURED, "0.695, measured", RED), (FREE, "0.50, free", BLUE),
                            (0, "lattice", GREEN)):
    out.append(text(XB + 6, ly(start + 25 * A) + 4, label, "start", color))

# --- Right: the two spin populations; energy upwards, density of states sideways ---
E0, EF, SHIFT, SCALE = 236, 92, 16, 8.6    # rows of zero energy and of eps_F, shift, width scale


def branch(side, shift):
    """Parabola of one spin direction: width proportional to sqrt(E), bottom moved by shift."""
    bottom = E0 + shift
    rows = [bottom - (bottom - 40) * (i / 24) ** 2 for i in range(25)]
    return [(XM + side * SCALE * sqrt(bottom - y), y) for y in rows]


for side, shift, color, dash in ((-1, SHIFT, RED, ""), (1, -SHIFT, BLUE, "7 4")):
    curve = branch(side, shift)
    filled = [p for p in curve if p[1] > EF]
    edge = XM + side * SCALE * sqrt(E0 + shift - EF)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in filled + [(edge, EF), (XM, EF)])
    out.append(f'<polygon points="{pts}" fill="{color}" fill-opacity="0.2"/>')
    out.append(path(curve, color, dash))
out.append(f'<path d="M{XM} 256V26m-3 7l3 -7l3 7" fill="none" stroke="{INK}"/>')
out.append(path([(415, EF), (650, EF)], INK, "2 3", 1.5))
out.append(text(XM + 8, 30, f'energy {it("ε")}'))
out.append(text(655, EF + 4, f'{it("μ")}'))
out.append(text(XM - 46, 118, "moment", "middle", RED))
out.append(text(XM - 46, 133, "along B", "middle", RED))
out.append(text(XM + 40, 118, "moment", "middle", BLUE))
out.append(text(XM + 40, 133, "opposite", "middle", BLUE))
lo, hi = E0 - SHIFT, E0 + SHIFT
out.append(f'<path d="M{XM + 4} {lo}h64M{XM + 4} {hi}h64" stroke="{INK}" stroke-width="0.8"/>')
out.append(f'<path d="M{XM + 60} {lo}V{hi}m-3 -6l3 6l3 -6M{XM + 57} {lo + 6}l3 -6l3 6" fill="none" '
           f'stroke="{INK}"/>')
out.append(text(XM + 74, E0 + 4, f'2{it("μ")}{sub("B")}{it("B")}'))
out.append(text(XM, Y0 + 40, "density of states of each spin direction", "middle"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
