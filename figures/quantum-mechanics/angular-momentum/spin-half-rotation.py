"""Rotation of a spin one-half state that starts as spin up along z, about the y axis.

Solid: amplitude cos(theta/2) of finding "up" along z, which returns to +1 only after 720 degrees.
Dashed: probability cos^2(theta/2), which already repeats after 360 degrees. Markers show the
60 degree case worked in the text (squares) and the full turn (circles).
Used by content/quantum-mechanics/angular-momentum/spin.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/angular-momentum/spin-half-rotation.py
"""
from math import cos, radians
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def px(deg):
    return 66 + deg / 720 * 570


def py(v):
    return 162 - v * 100


def amp(deg):
    return cos(radians(deg) / 2)


def curve(f):
    return " ".join(f"{px(d):.1f},{py(f(d)):.1f}" for d in range(0, 721, 8))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{px(0):.1f} {py(1.1):.1f}V{py(-1.1):.1f}H{px(720):.1f}"/>',
       f'<path d="M{px(0):.1f} {py(0):.1f}H{px(720):.1f}" stroke-width="0.6"/>',
       f'<path d="M{px(360):.1f} {py(1.1):.1f}V{py(-1.1):.1f}" stroke-width="0.8" stroke-dasharray="2 4"/>',
       '<path d="' + "".join(f"M{px(d):.1f} {py(-1.1):.1f}v4" for d in range(0, 721, 60))
       + "".join(f"M{px(0):.1f} {py(v):.1f}h-4" for v in (-1, -.5, 0, .5, 1)) + '"/>',
       f'<polyline points="{curve(amp)}" stroke="{BLUE}" stroke-width="2.2"/>',
       f'<polyline points="{curve(lambda d: amp(d) ** 2)}" stroke="{RED}" stroke-width="2.2" '
       f'stroke-dasharray="7 4"/>',
       f'<path d="M210 20h28" stroke="{BLUE}" stroke-width="2.2"/>',
       f'<path d="M430 20h28" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 4"/>', "</g>"]
out.append('<text x="244" y="24">amplitude cos(θ/2)</text>')
out.append('<text x="464" y="24">probability cos²(θ/2)</text>')
for f, c in ((amp, BLUE), (lambda d: amp(d) ** 2, RED)):
    out.append(f'<rect x="{px(60) - 4:.1f}" y="{py(f(60)) - 4:.1f}" width="8" height="8" fill="{c}"/>')
    out.append(f'<circle cx="{px(360):.1f}" cy="{py(f(360)):.1f}" r="5" fill="{c}"/>')
out.append(f'<text x="{px(60) + 9:.1f}" y="{py(amp(60)) - 3:.1f}" fill="{BLUE}">0.866</text>')
out.append(f'<text x="{px(60) - 9:.1f}" y="{py(0.75) + 16:.1f}" fill="{RED}" text-anchor="end">0.75</text>')
out.append(f'<rect x="{px(360) - 54:.1f}" y="{py(-0.72) - 12:.1f}" width="108" height="17" fill="#fff"/>')
out.append(f'<text x="{px(360):.1f}" y="{py(-0.72):.1f}" fill="{BLUE}" text-anchor="middle">'
           f'one full turn: −1</text>')
out.append(f'<text x="{px(720) - 4:.1f}" y="{py(0.2):.1f}" fill="{BLUE}" text-anchor="end">'
           f'two turns: +1</text>')
for d in range(0, 721, 120):
    out.append(f'<text x="{px(d):.1f}" y="{py(-1.1) + 18:.1f}" text-anchor="middle">{d}°</text>')
for v, s in ((-1, "−1"), (-.5, "−0.5"), (0, "0"), (.5, "0.5"), (1, "1")):
    out.append(f'<text x="{px(0) - 8:.1f}" y="{py(v) + 4:.1f}" text-anchor="end">{s}</text>')
out.append(f'<text x="{px(360):.1f}" y="{H - 14}" text-anchor="middle">rotation angle θ about the y axis</text>')
out.append(f'<text transform="translate(16 {py(0):.0f}) rotate(-90)" text-anchor="middle">'
           f'for the outcome “up along z”</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
