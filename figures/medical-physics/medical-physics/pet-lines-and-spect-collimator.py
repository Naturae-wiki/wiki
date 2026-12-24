"""How PET and SPECT know the direction of a photon.

Left: a PET ring, one annihilation, two back-to-back 511 keV photons detected in coincidence; the
path lengths in the body d1 and d2 add up to the full chord whatever the position on the line.
Right: a parallel-hole collimator in front of a gamma camera: photons along the holes pass, oblique
ones stop in the lead septa; the triangle shows the blur R = d (l + z) / l at distance z.
Used by content/medical-physics/medical-physics/pet-and-spect.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Not to scale.
Run: python figures/medical-physics/medical-physics/pet-lines-and-spect-collimator.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 370
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(x1, y1, x2, y2, col, w=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="{w}"{d}/>')


# ---- PET: ring of 28 blocks, chord at height 165 (horizontal line through y = 165)
text(165, 20, "PET: two detectors define a line", extra=' font-weight="bold"')
cx, cy, r0, r1 = 165, 195, 128, 146
hit = set()
for k in range(28):
    a = 2 * pi * k / 28
    pts = []
    for r, da in ((r0, -.1), (r1, -.1), (r1, .1), (r0, .1)):
        pts.append(f"{round(cx + r * cos(a + da))},{round(cy + r * sin(a + da))}")
    on = abs(cy + 137 * sin(a) - 165) < 6
    out.append(f'<polygon points="{" ".join(pts)}" fill="{RED if on else BLUE}" '
               f'fill-opacity="{.85 if on else .2}" stroke="{INK}" stroke-width=".7"/>')
out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="88" ry="66" fill="{OCHRE}" fill-opacity=".14" stroke="{OCHRE}"/>')
yl = 165                                              # line of response
half = round(88 * (1 - ((yl - cy) / 66) ** 2) ** .5)  # half chord of the body on that line
line(cx - 125, yl, cx + 125, yl, RED)
ex = 205
out.append(f'<circle cx="{ex}" cy="{yl}" r="5" fill="{RED}"/>')
for a, b, s in ((cx - half, ex, "d₁"), (ex, cx + half, "d₂")):
    out.append(f'<path d="M{a} {yl + 9}v8M{b} {yl + 9}v8M{a} {yl + 13}H{b}" stroke="{INK}" fill="none"/>')
    text((a + b) // 2, yl + 30, s, extra=' font-style="italic"')
for tx, ty in ((145, 156), (248, 142)):  # right label outside the body outline
    text(tx, ty, "511 keV", extra=f' fill="{RED}" font-size="11"')
text(cx, 232, "body", extra=f' fill="{OCHRE}"')
text(cx, 362, "survival depends on d₁ + d₂ only")

out.append(f'<path d="M340 10V360" stroke="{INK}" stroke-width=".6"/>')
# ---- SPECT: vertical holes, crystal at the bottom
text(512, 20, "SPECT: holes select a direction", extra=' font-weight="bold"')
sx, sy, top, bot = 512, 70, 220, 290
pitch, wall = 24, 7
left = sx - pitch // 2 - 5 * pitch
for i in range(12):
    out.append(f'<rect x="{left + i * pitch - wall // 2}" y="{top}" width="{wall}" height="{bot - top}" fill="{INK}"/>')
right = left + 11 * pitch
out.append(f'<rect x="{left - 4}" y="{bot + 6}" width="{right - left + 8}" height="22" fill="{BLUE}" '
           f'fill-opacity=".3" stroke="{BLUE}"/>')
text(sx, bot + 21, "NaI(Tl) crystal", extra=f' fill="{INK}" font-size="11"')
line(sx, sy, sx, bot + 6, RED)
line(sx, sy, sx + 100, 233, RED, 2, "5 4")
out.append(f'<path d="M{sx + 95} 228l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2"/>')
line(sx, sy, sx - 62, top + 14, RED, 2, "5 4")
out.append(f'<path d="M{sx - 67} {top + 9}l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2"/>')
out.append(f'<circle cx="{sx}" cy="{sy}" r="5" fill="{RED}"/>')
text(sx + 12, sy, "source, 140 keV", "start", f' fill="{RED}"')
out.append(f'<path d="M372 {sy}h8M372 {top}h8M372 {bot}h8M376 {sy}V{bot}" stroke="{INK}" fill="none"/>')
text(368, (sy + top) // 2, "z", "end", ' font-style="italic"')
text(368, (top + bot) // 2 + 4, "l", "end", ' font-style="italic"')
text(sx, 340, "holes of width d, lead walls between them")
text(sx, 362, "blur R = d (l + z) / l grows with z")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
