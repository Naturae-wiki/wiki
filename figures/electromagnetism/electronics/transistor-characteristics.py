"""Transistor stage, bipolar output characteristics with a load line, and MOSFET characteristics.

Centre: Ebers-Moll (transport) model with forward gain 150, reverse gain 2, VT = 25.85 mV; for each
base current the equations are solved for IC(VCE). Load line: 10 V supply, 2 kilohm.
Right: square-law MOSFET, k = 1.73 mA/V^2, threshold 0.7 V, and the limit VDS = VGS - Vth.
Used by content/electromagnetism/electronics/transistors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electronics/transistor-characteristics.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 760, 320
VT, IS, BF, BR = 0.025852, 1e-14, 150.0, 2.0
K, VTH = 1.727, 0.7             # mA/V^2, V


def collector(ib, vce):
    """Collector current in A: X = exp(VBE/VT) follows from the base current."""
    r = exp(-vce / VT)
    x = (ib / IS + 1 / BF + 1 / BR) / (1 / BF + r / BR)
    return IS * (x - x * r - (x * r - 1) / BR)


def drain(vgs, vds):
    u = vgs - VTH
    return K * (u * vds - vds ** 2 / 2) if vds < u else K * u * u / 2


def line(pts, color, dash="", width=1.8):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def sym(a, sub):
    return f'<tspan font-style="italic">{a}</tspan><tspan font-size="10" dy="3">{sub}</tspan><tspan dy="-3"> </tspan>'


def pc(v, i):
    return 228 + 19 * v, 265 - 33 * i


def pm(v, i):
    return 545 + 40 * v, 265 - 55 * i


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# Circuit: supply, RC, transistor, ground
out.append(f'<g fill="none" stroke="{INK}" stroke-width="1.6">'
           '<path d="M100 55V75M92 75h16v45h-16zM100 120V158L78 174M78 190L100 206V255M86 255h28M92 260h16M97 265h6"/>'
           '<path d="M78 162V202" stroke-width="3.5"/><path d="M78 182H28M100 140H130"/>'
           '<circle cx="86" cy="182" r="29"/><circle cx="100" cy="52" r="3"/><circle cx="25" cy="182" r="3"/>'
           '<circle cx="133" cy="140" r="3"/></g>')
out.append(f'<polygon points="99,205 88,203 93,196" fill="{INK}"/><circle cx="100" cy="140" r="3"/>')
out.append(f'<polygon points="56,182 46,177 46,187" fill="{BLUE}"/><polygon points="100,138 95,128 105,128" fill="{BLUE}"/>')
out.append(text(100, 40, sym("V", "CC")) + text(116, 102, sym("R", "C"), "start") + text(36, 170, sym("I", "B"), "start", BLUE))
out.append(text(72, 137, sym("I", "C"), "start", BLUE) + text(142, 145, "output", "start"))
out.append(text(109, 162, "C", "start") + text(108, 217, "E", "start") + text(44, 202, "B"))
# Bipolar characteristics
out.append(f'<path d="M228 50V265H430M545 50V265H714" fill="none" stroke="{INK}"/>')
for v in (0, 5, 10):
    out.append(f'<path d="M{pc(v, 0)[0]:.0f} 265v4" stroke="{INK}"/>' + text(pc(v, 0)[0], 284, v))
for i in (2, 4, 6):
    out.append(f'<path d="M224 {pc(0, i)[1]:.0f}h4" stroke="{INK}"/>' + text(220, pc(0, i)[1] + 5, i, "end"))
vs = [0, 0.03, 0.05, 0.07, 0.09, 0.11, 0.13, 0.16, 0.2, 0.25, 0.35, 10]
for ub in (8, 14, 20, 26, 32):
    out.append(line([pc(v, collector(ub * 1e-6, v) * 1e3) for v in vs], BLUE))
    out.append(text(424, pc(0, ub * 0.15)[1] + 5, f"{ub} μA", "start", BLUE))
out.append(line([pc(0, 5), pc(10, 0)], RED, "7 4"))
out.append('<circle cx="%.1f" cy="%.1f" r="4.5"/>' % pc(4, 3))
out.append(text(228, 36, sym("I", "C"), "start") + text(248, 36, "(mA)", "start") + text(300, 306, sym("V", "CE"), "start") + text(330, 306, "(V)", "start"))
out.append(text(424, 78, sym("I", "B"), "start", BLUE))
# MOSFET characteristics
for v in (0, 1, 2, 3, 4):
    out.append(f'<path d="M{pm(v, 0)[0]:.0f} 265v4" stroke="{INK}"/>' + text(pm(v, 0)[0], 284, v))
for i in (1, 2, 3):
    out.append(f'<path d="M541 {pm(0, i)[1]:.0f}h4" stroke="{INK}"/>' + text(537, pm(0, i)[1] + 5, i, "end"))
for vg in (1.0, 1.5, 2.0, 2.5):
    u = vg - VTH
    out.append(line([pm(u * j / 10, drain(vg, u * j / 10)) for j in range(11)] + [pm(4.2, drain(vg, 4.2))], BLUE))
    out.append(text(718, pm(0, drain(vg, 4))[1] + 4, f"{vg:.1f} V", "start", BLUE))
out.append(line([pm(j / 10, K * (j / 10) ** 2 / 2) for j in range(20)], RED, "7 4"))
out.append(text(545, 36, sym("I", "D"), "start") + text(565, 36, "(mA)", "start") + text(605, 306, sym("V", "DS"), "start") + text(637, 306, "(V)", "start"))
out.append(text(718, 82, sym("V", "GS"), "start", BLUE))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
