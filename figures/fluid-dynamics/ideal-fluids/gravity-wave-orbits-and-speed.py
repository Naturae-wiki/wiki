"""Surface gravity waves: motion of the water, and speed against wavelength.

Left: closed orbits of water parcels under a small wave, in water deeper than the wavelength
(circles that shrink with depth) and in shallow water (flat ellipses reaching the bottom); all
parcels are shown at the same instant. Right: phase and group speed in units of sqrt(g h)
against wavelength in units of the depth h, with the long-wave limit.
Used by content/fluid-dynamics/ideal-fluids/gravity-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, cosh, pi, sin, sinh, sqrt, tanh
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none">']

# --- Left: orbits. The amplitude is exaggerated so that the orbits can be seen. ---
X0, LAM = 14, 280
K = 2 * pi / LAM


def panel(y0, h, depths, bottom, A):
    """Wave of amplitude A with mean level at pixel row y0 in water of depth h (pixels), crest at LAM/2."""
    def phase(x):
        return K * (x - X0 - LAM / 2)
    top = " ".join(f"{X0 + i * 5},{y0 - A * cos(phase(X0 + i * 5)):.1f}" for i in range(57))
    s = [f'<polygon points="{top} {X0 + LAM},{y0 + bottom} {X0},{y0 + bottom}" fill="{BLUE}" '
         f'fill-opacity=".1"/>', f'<polyline points="{top}" stroke="{BLUE}" stroke-width="2.2"/>']
    for d in depths:
        a = A * cosh(K * (h - d)) / sinh(K * h)
        b = A * sinh(K * (h - d)) / sinh(K * h)
        for i in range(4):
            x = X0 + LAM * (1 + 2 * i) / 8
            px, py = x - a * sin(phase(x)), y0 + d - b * cos(phase(x))
            s.append(f'<ellipse cx="{x:.1f}" cy="{y0 + d}" rx="{a:.1f}" ry="{b:.1f}" stroke="{INK}"/>'
                     f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="{RED}"/>')
    return "".join(s)


out.append(text(154, 18, "Deep water"))
out.append(panel(52, 400, (24, 54, 84, 114), 132, 13))
out.append(f'<path d="M196 28h50l-7 -4m7 4l-7 4" stroke="{INK}" stroke-width="1.5"/>')
out.append(text(154, 222, "Shallow water"))
out.append(panel(258, 30, (12, 23), 30, 6))
out.append(f'<path d="M{X0} 288h{LAM}" stroke="{INK}" stroke-width="3"/>')
out.append(text(154, 310, "bottom"))

# --- Right: speeds ---
XL, XR, YB, YT, XM = 366, 640, 262, 40, 30


def px(u):
    return XL + u / XM * (XR - XL)


def py(v):
    return YB - v / 1.1 * (YB - YT)


def phase_speed(u):
    q = 2 * pi / u
    return sqrt(tanh(q) / q)


def group_speed(u):
    q = 2 * pi / u
    return phase_speed(u) * .5 * (1 + 2 * q / sinh(2 * q))


out.append(f'<path d="M{XL} {YT - 6}V{YB}H{XR}' + "".join(f"M{px(u):.0f} {YB}v4" for u in (0, 10, 20, 30))
           + "".join(f"M{XL} {py(v):.1f}h-4" for v in (0, .5, 1)) + f'" stroke="{INK}"/>')
us = [.05, .1, .2, .35] + [i * .5 for i in range(1, 20)] + list(range(10, 31))
for fn, col, dash in ((phase_speed, RED, ""), (group_speed, BLUE, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{px(u):.1f},{py(fn(u)):.1f}" for u in us)
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2.2"{dash}/>')
out.append(f'<path d="M{XL} {py(1):.1f}H{XR}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(text(px(20), py(1) - 7, "long waves: √(gh)"))
out.append(text(px(3.2), py(.86), "phase", RED) + text(px(9), py(.66), "group", BLUE, "start"))
for u in (0, 10, 20, 30):
    out.append(text(px(u), YB + 19, u))
for v in ("0", "0.5", "1"):
    out.append(text(XL - 8, py(float(v)) + 5, v, INK, "end"))
out.append(text((XL + XR) / 2, YB + 42, "wavelength / depth"))
out.append(f'<text transform="translate(328 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle" '
           f'font-size="13" fill="{INK}">speed / √(gh)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
