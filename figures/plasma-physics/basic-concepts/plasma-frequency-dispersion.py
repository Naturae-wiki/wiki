"""Waves in an unmagnetized plasma, in units of the electron plasma frequency omega_p.

Left: dispersion relations. Light in vacuum, omega = c k; light in the plasma,
omega^2 = omega_p^2 + c^2 k^2; and electron plasma (Langmuir) waves with the Bohm-Gross thermal
correction, omega^2 = omega_p^2 + 3 k^2 v_th^2, drawn for v_th = 0.1 c (k_B T_e about 5 keV).
Right: refractive index of the plasma for light, n = sqrt(1 - omega_p^2 / omega^2), which is also
the group velocity in units of c. Below omega_p the index is imaginary and the wave cannot travel.
Used by content/plasma-physics/basic-concepts/plasma-frequency.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/basic-concepts/plasma-frequency-dispersion.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H, TOP, BOT, WIDE = 660, 300, 24, 240, 230
VTH = 0.1  # thermal speed over c for the Langmuir branch
KMAX, WMAX = 3.0, 3.5     # left panel ranges (c k / omega_p, omega / omega_p)
FMAX = 4.0                # right panel: omega / omega_p from 0 to FMAX


def axes(left, xmax, ymax, xticks, yticks, xlabel, ylabel):
    def at(x, y):
        return left + x / xmax * WIDE, BOT - y / ymax * (BOT - TOP)
    out = [f'<path d="M{left} {TOP}V{BOT}H{left + WIDE}" fill="none" stroke="{INK}"/>']
    for x in xticks:
        px = round(at(x, 0)[0])
        out.append(f'<path d="M{px} {BOT}v4" stroke="{INK}"/>'
                   f'<text x="{px}" y="{BOT + 17}" text-anchor="middle">{x:g}</text>')
    for y in yticks:
        py = round(at(0, y)[1])
        out.append(f'<path d="M{left} {py}h-4" stroke="{INK}"/>'
                   f'<text x="{left - 7}" y="{py + 4}" text-anchor="end">{y:g}</text>')
    out.append(f'<text x="{left + WIDE // 2}" y="{BOT + 38}" text-anchor="middle">{xlabel}</text>'
               f'<text transform="translate({left - 34} {(TOP + BOT) // 2}) rotate(-90)" '
               f'text-anchor="middle">{ylabel}</text>')
    return out, at


def poly(at, pts, col, dash="", width=2):
    s = " ".join(f"{round(at(x, y)[0])},{round(at(x, y)[1])}" for x, y in pts)
    st = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="{width}"{st}/>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# ---- left: dispersion ----
L1 = 64
ax, at = axes(L1, KMAX, WMAX, [0, 1, 2, 3], [0, 1, 2, 3], "c k / ωₚ", "ω / ωₚ")
out += ax
ks = [i * KMAX / 60 for i in range(61)]
out.append(poly(at, [(k, k) for k in ks if k <= WMAX], INK, "5 3", 1.5))
out.append(poly(at, [(k, sqrt(1 + k * k)) for k in ks if sqrt(1 + k * k) <= WMAX], RED))
out.append(poly(at, [(k, sqrt(1 + 3 * VTH**2 * k * k)) for k in ks], BLUE, "2 3"))
y1 = round(at(0, 1)[1])
out.append(f'<path d="M{L1} {y1}h{WIDE}" stroke="{INK}" stroke-width="0.7" stroke-dasharray="1 3"/>')
x, y = at(1.55, sqrt(1 + 1.55**2))
out.append(f'<text x="{round(x) - 8}" y="{round(y) - 6}" text-anchor="end" fill="{RED}">light in plasma</text>')
x, y = at(2.55, 2.55)
out.append(f'<text x="{round(x) + 8}" y="{round(y) + 14}">vacuum</text>')
x, y = at(2.25, 1.0)
out.append(f'<text x="{round(x)}" y="{round(y) - 14}" fill="{BLUE}" text-anchor="middle">'
           f'Langmuir wave</text>')

# ---- right: refractive index ----
L2 = 400
ax, at = axes(L2, FMAX, 1.0, [0, 1, 2, 3, 4], [0, 0.5, 1], "ω / ωₚ", "refractive index n")
out += ax
x0, x1 = round(at(0, 0)[0]), round(at(1, 0)[0])
out.append(f'<rect x="{x0 + 1}" y="{TOP}" width="{x1 - x0 - 1}" height="{BOT - TOP}" fill="{OCHRE}" '
           f'fill-opacity="0.18"/>')
out.append(f'<text x="{(x0 + x1) // 2}" y="{TOP + 60}" text-anchor="middle" font-size="11">no</text>'
           f'<text x="{(x0 + x1) // 2}" y="{TOP + 74}" text-anchor="middle" font-size="11">propagation</text>')
ws = [1 + (FMAX - 1) * (i / 80) ** 2 for i in range(81)]
out.append(poly(at, [(w, sqrt(1 - 1 / (w * w))) for w in ws], RED))
yv = round(at(0, 1)[1])
out.append(f'<path d="M{L2} {yv}h{WIDE}" stroke="{INK}" stroke-dasharray="5 3" stroke-width="1.5"/>')
out.append(f'<text x="{L2 + WIDE - 4}" y="{yv - 6}" text-anchor="end">vacuum, n = 1</text>')
x, y = at(2.1, sqrt(1 - 1 / 2.1**2))
out.append(f'<text x="{round(x) + 8}" y="{round(y) + 18}" fill="{RED}">n = √(1 − ωₚ²/ω²)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
