"""Stroke: oxygen use against blood flow, and simplified arterial territories.

Oxygen use = min(need, F * Ca * Emax) with need = 50 * 0.20 * 0.30 = 3, Ca = 0.20, Emax = 0.80.
Territories are schematic, drawn for this page.
Used by content/neuroscience/neurological-disorders/stroke-and-cerebral-ischaemia.md

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>')


def path(d, c=INK, w=1.4, extra="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {extra}/>')


B = 'font-weight="bold"'
S = 'font-size="11"'
# ---- left: oxygen use against flow
CA, E0, EMAX, F0 = 0.20, 0.30, 0.80, 50
NEED = F0 * CA * E0
FC = NEED / (CA * EMAX)
X0, Y0, KX, KY = 56, 280, 6, 60
fx = lambda f: round(X0 + KX * f)
fy = lambda v: round(Y0 - KY * v)
text(190, 18, "oxygen use when flow falls", extra=B)
for a, b, col in ((0, 10, "#e3c4bd"), (10, 20, "#f0dfc0"), (20, 52, "#e9efe2")):
    o.append(f'<rect x="{fx(a)}" y="40" width="{KX * (b - a)}" height="{Y0 - 40}" fill="{col}"/>')
text(fx(5), 56, "core", extra=S)
text(fx(15), 72, "penumbra", extra=S)
text(fx(37), 56, "signals work", extra=S)
path(f"M{X0} 40V{Y0}H{fx(52)}", INK, 1.5)
for f in range(0, 51, 10):
    path(f"M{fx(f)} {Y0}v5")
    text(fx(f), Y0 + 18, f, extra=S)
for v in range(0, 4):
    path(f"M{X0} {fy(v)}h-5")
    text(X0 - 9, fy(v) + 4, v, "end", S)
path(f"M{fx(0)} {fy(0)}L{fx(FC)} {fy(NEED)}H{fx(52)}", BLUE, 3)
path(f"M{fx(FC)} {fy(NEED)}V{Y0}", INK, 1.2, 'stroke-dasharray="4 3"')
o.append(f'<circle cx="{fx(F0)}" cy="{fy(NEED)}" r="5" fill="{BLUE}"/>')
text(fx(F0) - 4, fy(NEED) + 20, "normal", extra=S)
text(fx(FC) + 10, 170, f"supply just meets", "start", S)
text(fx(FC) + 10, 184, f"need at {FC:.0f}", "start", S)
text(190, 318, "blood flow (mL per 100 g per min)", extra=S)
text(0, 0, "oxygen used (mL per 100 g per min)", extra=S + ' transform="translate(18 160) rotate(-90)"')

# ---- right: territories
text(520, 18, "which artery feeds what", extra=B)
AF, MF, PF = "#cddbe5", "#ecd0c9", "#d9e4cb"
CLIP = "M392 104C390 62 432 34 494 34C560 34 606 62 610 104C611 124 596 134 576 132C556 150 500 154 462 146C446 142 440 134 436 126C416 126 394 122 392 104Z"
o.append(f'<clipPath id="c"><path d="{CLIP}"/></clipPath>')


def hemi(dx, dy, sx, base, shapes):
    o.append(f'<g transform="translate({dx} {dy}) scale({sx} 1)"><g clip-path="url(#c)">'
             f'<path d="{CLIP}" fill="{base}"/>{shapes}</g><path d="{CLIP}" fill="none" stroke="{INK}" stroke-width="2"/></g>')


rim = lambda d, f: f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="1" stroke-dasharray="4 3"/>'
# side view, front on the left
hemi(0, 0, 1, MF, rim("M380 110L402 98C408 66 446 50 494 48C536 48 562 56 578 66L590 20H380Z", AF)
     + rim("M620 40L578 66C572 90 568 110 540 132C510 140 480 138 450 140L440 170H620Z", PF))
path("M494 34C490 60 482 84 470 102", INK, 1.4)
path("M436 126C460 112 500 108 540 92", INK, 1.8)
text(522, 84, "middle", extra=B)
text(446, 84, "face", extra=S)
text(592, 40, "anterior", "start", S)
path("M589 38L556 52", INK, 1)
text(584, 104, "post.", extra=S)
text(382, 58, "front", "start", S)
text(500, 172, "left hemisphere from the side", extra=S)
# inner view: mirrored, front on the right
hemi(1002, 160, -1, AF, rim("M620 60L560 50L552 86C530 74 480 68 456 96L432 122L430 170H620Z", PF)
     + rim("M436 118L462 126L458 150H430Z", MF))
path("M438 262C444 234 480 224 510 228C540 232 554 246 552 262C540 250 520 244 500 244C470 244 456 252 452 266Z", INK, 1.2, f="white")
text(530, 216, "anterior", extra=B)
text(500, 268, "posterior", extra=S)
text(622, 220, "front", "start", S)
text(500, 332, "the same hemisphere from the midline", extra=S)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
