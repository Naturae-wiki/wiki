"""Doppler factor against angle, and aberration of the light of a moving source.

Left: f_obs/f_source for a source at 0.6 c, against the angle theta (in the observer's frame)
between the velocity of the source and the direction in which the light travels: relativistic
1/(gamma (1 - beta cos theta)) and, dashed, the same without gamma. Right: 16 rays equally spaced
in the rest frame of the source, and the same rays when the source moves at 0.6 c to the right.
Used by content/relativity/special-relativity/relativistic-doppler-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/doppler-angle-and-aberration.py
"""
from math import acos, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 384
B = 0.6
G = 1 / sqrt(1 - B * B)
X0, Y0 = 56, 318


def px(deg):
    return X0 + deg * 1.55


def py(r):
    return Y0 - 108 * r


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def ray(cx, cy, a, r0, r1, color, dash):
    c, s = cos(a), -sin(a)
    x, y = cx + r1 * c, cy + r1 * s
    extra = ' stroke-dasharray="5 3"' if dash else ""
    return (f'<path d="M{cx + r0 * c:.1f} {cy + r0 * s:.1f}L{x - 6 * c:.1f} {y - 6 * s:.1f}" stroke="{color}" '
            f'stroke-width="1.8"{extra}/><polygon points="{x:.1f},{y:.1f} {x - 9 * c - 4 * s:.1f},'
            f'{y - 9 * s + 4 * c:.1f} {x - 9 * c + 4 * s:.1f},{y - 9 * s - 4 * c:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
d = f"M{X0} 24V{Y0}H{px(184):.1f}" + "".join(f"M{px(a):.1f} {Y0}v5" for a in range(0, 181, 45))
d += "".join(f"M{X0} {py(r / 2):.1f}h-5" for r in range(6))
out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(1):.1f}H{px(180):.1f}" stroke="{INK}" stroke-dasharray="2 4"/>')
for k, color, dash in ((1 / G, BLUE, ""), (1, RED, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{px(a):.1f},{py(k / (1 - B * cos(a * pi / 180))):.1f}" for a in range(0, 181, 5))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
out.append(f'<circle cx="{px(90):.1f}" cy="{py(1 / G):.1f}" r="5" fill="{INK}"/>')
out.append(text(px(90) - 8, py(1 / G) + 24, f"1/γ = {1 / G:.1f}", anchor="end"))
out.append(text(px(38), py(2.05), "without time dilation", RED, "start"))
out.append(text(px(7), py(1.1), "relativistic", BLUE, "start"))
for a in range(0, 181, 45):
    out.append(text(px(a), Y0 + 20, f"{a}°"))
for r in range(6):
    out.append(text(X0 - 9, py(r / 2) + 5, f"{r / 2:g}", anchor="end"))
out.append(text(px(90), Y0 + 44, "angle θ, observer's frame"))
out.append(f'<text transform="translate(16 {py(1.3):.1f}) rotate(-90)" text-anchor="middle">'
           f"observed / emitted frequency</text>")
CX = 520
for cy, beta, title in ((106, 0, "Rest frame of the source"), (278, B, "Source moving at 0.6 c")):
    out.append(text(CX, cy - 84, title))
    for i in range(16):
        a = (i + .5) * pi / 8
        c = (cos(a) + beta) / (1 + beta * cos(a))
        b = acos(c) * (1 if a < pi else -1)
        front = cos(a) > 0                      # emitted in the forward half, source frame
        out.append(ray(CX, cy, b, 9, 68, OCHRE if front else INK, not front))
    out.append(f'<circle cx="{CX}" cy="{cy}" r="6" fill="{RED}"/>')
out.append(ray(CX - 34, 364, 0, 0, 56, BLUE, False))
out.append(text(CX + 34, 369, "v", BLUE))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
