"""Angular resolution of telescopes, and the paths of four messengers.

Left: smallest resolvable angle 1.22 lambda / D against wavelength, computed for mirrors, a radio
dish and radio networks of separation D; the dashed line is a typical blur of 0.7 arcseconds due to
the air. Right: sketch of what happens to light, cosmic rays, neutrinos and gravitational waves
between a source and the Earth.
Used by content/astrophysics/observational-foundations/telescopes-and-multi-messenger-astronomy.md.
Run: python figures/astrophysics/observational-foundations/resolution-and-messengers.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, OCHRE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A", "#5B7F3A"
W, H = 660, 350
X0, X1, Y0, Y1 = 75, 330, 285, 45
ARCSEC = 206265.0
# separation D (m), wavelength range (m), colour, dash pattern
TOOLS = [(2.4, 1.2e-7, 2e-6, RED, ""), (8.0, 1e-6, 2e-5, BLUE, "7 4"), (100.0, 3e-3, 1.0, OCHRE, ""),
         (3.6e4, 7e-3, 1.0, GREEN, "7 4"), (1.2e7, 1.3e-3, 0.3, INK, "")]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def px(lam):
    return X0 + (log10(lam) + 7) / 7.5 * (X1 - X0)


def py(angle):
    return Y0 - (log10(angle) + 5) / 8.3 * (Y0 - Y1)


for d, l1, l2, color, dash in TOOLS:
    p = [(px(l), py(1.22 * l / d * ARCSEC)) for l in (l1, l2)]
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}" stroke="{color}" '
               f'stroke-width="2.5"{extra}/>')
text(px(1.2e-7) + 4, py(0.004), "2.4 m, space", "start", RED)
text(px(2.2e-5) + 5, py(0.35), "8 m mirror", "start", BLUE)
text(px(0.012), py(110), "100 m dish", "end", OCHRE)
text(px(1.0), py(0.35), "36 km", "middle", GREEN)
text(px(1.0) + 4, py(0.0009), "Earth", "middle", INK)
text(px(1.0) + 4, py(0.0009) + 15, "size", "middle", INK)
out.append(f'<path d="M{px(3e-7):.1f} {py(0.7):.1f}H{px(2e-5):.1f}" stroke="{INK}" stroke-dasharray="3 3"/>')
text(px(3e-7), py(0.7) - 7, "blur of the air", "start")
ticks = "".join(f"M{px(10.0**d):.1f} {Y0}v5" for d in range(-7, 1))
ticks += "".join(f"M{X0} {py(10.0**d):.1f}h-5" for d in range(-5, 4))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for d, s in ((-6, "1 μm"), (-3, "1 mm"), (0, "1 m")):
    text(px(10.0**d), Y0 + 20, s)
for d, s in ((-5, "0.00001"), (-3, "0.001"), (-1, "0.1"), (1, "10"), (3, "1000")):
    text(X0 - 8, py(10.0**d) + 5, s, "end")
text((X0 + X1) / 2, Y0 + 42, "wavelength")
text(12, 24, "smallest angle (arcseconds)", "start")

# --- Right: messengers ---
SX, EX = 385, 632
text(SX + 4, 24, "source")
text(EX - 10, 24, "Earth")


def head(x, y, angle=0, color=INK):
    out.append(f'<path d="M0 0l-10 -5v10z" transform="translate({x} {y}) rotate({angle})" fill="{color}"/>')


for y in (70, 140, 215, 285):
    out.append(f'<circle cx="{SX}" cy="{y}" r="6" fill="{RED}"/><circle cx="{EX}" cy="{y}" r="7" '
               f'fill="{BLUE}"/>')
y = 70
out.append(f'<ellipse cx="505" cy="{y}" rx="26" ry="17" fill="{INK}" fill-opacity="0.25"/>')
out.append(f'<path d="M{SX + 10} {y - 5}H494M{SX + 10} {y + 5}H494" stroke="{OCHRE}" stroke-width="2"/>')
out.append(f'<path d="M526 {y}H{EX - 20}" stroke="{OCHRE}" stroke-width="1" stroke-dasharray="4 3"/>')
head(EX - 12, y, 0, OCHRE)
text(505, y + 33, "light: dust and gas may absorb it")
y = 140
out.append(f'<path d="M{SX + 10} {y}c40 -30 60 30 90 5s40 -40 62 -10s25 40 70 14" fill="none" '
           f'stroke="{RED}" stroke-width="2"/>')
head(EX - 7, y + 2, -38, RED)
text(505, y + 36, "cosmic rays: magnetic fields bend them")
y = 215
out.append(f'<path d="M{SX + 10} {y}H{EX - 20}" stroke="{GREEN}" stroke-width="2"/>')
head(EX - 11, y, 0, GREEN)
text(505, y + 27, "neutrinos: straight, rarely caught")
y = 285
wave = "".join("q5 -8 10 0t10 0" for _ in range(11))
out.append(f'<path d="M{SX + 8} {y}{wave}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
head(EX - 10, y, 0, BLUE)
text(505, y + 27, "gravitational waves: straight, faint")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
