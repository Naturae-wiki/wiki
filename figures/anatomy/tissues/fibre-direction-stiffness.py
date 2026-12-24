"""Why the direction of collagen fibres matters.

Left: dense regular (parallel) and dense irregular (many directions in a plane) fibres.
Right: stiffness from the fibres alone, relative to parallel fibres pulled lengthwise, against the
angle between the pull and the tissue's axis: cos^4 for parallel fibres, 3/8 for an even spread
of directions in the plane. Straight fibres, small strain, width change ignored.
Used by content/anatomy/tissues/connective-tissue.md.
Run: python figures/anatomy/tissues/fibre-direction-stiffness.py
"""
import math
import random
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
X0, X1, Y0, Y1 = 380, 650, 290, 60
MEAN = sum(math.cos(math.radians(i + .5)) ** 4 for i in range(180)) / 180      # 3/8
CROSS = math.degrees(math.acos(MEAN ** .25))


def px(a):
    return round(X0 + a / 90 * (X1 - X0))


def py(s):
    return round(Y0 - s * (Y0 - Y1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 345" width="680" height="345" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# left drawings
out.append(f'<g fill="none"><rect x="20" y="40" width="250" height="100" fill="#f7f1ea" stroke="{INK}"/>'
           f'<rect x="20" y="190" width="250" height="100" fill="#f7f1ea" stroke="{INK}"/>')
out.append('<path d="' + "".join(f"M22 {50 + 9 * i}h246" for i in range(10)) + f'" stroke="{RED}" stroke-width="3"/>')
random.seed(4)
seg = ""
for i in range(54):
    a = math.pi * (i + .5) / 54
    c, s = math.cos(a), math.sin(a)
    h = 24
    x = random.uniform(24 + h * abs(c), 266 - h * abs(c))
    y = random.uniform(194 + h * s, 286 - h * s)
    seg += f"M{round(x - h * c)} {round(y - h * s)}L{round(x + h * c)} {round(y + h * s)}"
out.append(f'<path d="{seg}" stroke="{BLUE}" stroke-width="3"/></g>')
for x, y in ((70, 81), (190, 99), (110, 117)):
    out.append(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="3" fill="{INK}"/>')
for x, y in ((80, 220), (200, 262), (150, 236)):
    out.append(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4" fill="{INK}" stroke="#f7f1ea"/>')
out.append(f'<text x="20" y="30"><tspan font-weight="bold">Dense regular</tspan> (tendon): parallel</text>'
           f'<text x="20" y="180"><tspan font-weight="bold">Dense irregular</tspan> (deep dermis): many ways</text>'
           '<text x="20" y="312" font-size="11">dark ovals: nuclei of fibroblasts</text>')
# axes
ticks = "".join(f"M{px(a)} {Y0}v4" for a in (0, 15, 30, 45, 60, 75, 90))
ticks += "".join(f"M{X0} {py(s / 4)}h-4" for s in range(5))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
pts = " ".join(f"{px(a)},{py(math.cos(math.radians(a)) ** 4)}" for a in range(0, 91, 3))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.5"/>'
           f'<path d="M{X0} {py(MEAN)}H{X1}" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="7 4"/>'
           f'<path d="M{px(CROSS)} {py(MEAN)}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>'
           f'<circle cx="{px(45)}" cy="{py(.25)}" r="4" fill="{RED}"/>')
for a in (0, 15, 30, 45, 60, 75, 90):
    out.append(f'<text x="{px(a)}" y="{Y0 + 18}" text-anchor="middle">{a}°</text>')
for s in range(5):
    out.append(f'<text x="{X0 - 8}" y="{py(s / 4) + 4}" text-anchor="end">{s / 4:g}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}" text-anchor="middle">angle between pull and tissue axis</text>'
           f'<text transform="translate(330 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">relative stiffness</text>'
           f'<text x="{px(27)}" y="{py(.74)}" fill="{RED}">parallel: cos⁴ of the angle</text>'
           f'<text x="{X1}" y="{py(MEAN) - 8}" text-anchor="end" fill="{BLUE}">all directions: {MEAN:.3f}</text>'
           f'<text x="{px(45) + 9}" y="{py(.25) + 1}" fill="{RED}">0.25</text>'
           f'<text x="{px(CROSS) - 5}" y="{Y0 - 8}" text-anchor="end">{CROSS:.1f}°</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
