"""Thermoregulation: control loop (left) and heat flows of a three-zone model (right).

Right: core 37 C, resting production 100 W, dry conductance limited to 5 ... 14.3 W/K
(illustrative values). Production, dry loss and evaporation against surrounding temperature.
Used by content/physiology/homeostasis/thermoregulation.md.
Writes a small hand-built SVG next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
END = 'text-anchor="end"'
BOLD = ' font-weight="bold"'
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 390" width="720" height="390" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linecap="round" stroke-linejoin="round">',
     '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def box(x, y, w, h, col, *lines):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="white" stroke="{col}" stroke-width="2"/>')
    for i, s in enumerate(lines):
        text(x + w // 2, y + h // 2 + 4 + 16 * i - 8 * (len(lines) - 1), s, MID)


def arrow(d):
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.5" marker-end="url(#a)"/>')


text(165, 20, "The control loop", MID + BOLD)
box(75, 38, 180, 34, INK, "core temperature")
box(75, 98, 180, 44, GREEN, "sensors: skin,", "spinal cord, brain")
box(75, 168, 180, 44, GREEN, "preoptic area", "of the hypothalamus")
arrow("M165 72V94")
arrow("M165 142V164")
arrow("M130 212L84 246")
arrow("M200 212L246 246")
text(80, 230, "too warm", END + f' fill="{BLUE}"')
text(250, 230, "too cold", f'fill="{RED}"')
box(12, 250, 142, 62, BLUE, "skin vessels widen,", "sweat glands", "secrete")
box(176, 250, 142, 62, RED, "skin vessels narrow,", "shivering,", "brown fat")
text(83, 332, "more heat lost", MID)
text(247, 332, "less lost, more made", MID)
o.append(f'<path d="M83 338V356H336M247 338V356" fill="none" stroke="{INK}" stroke-width="1.5"/>')
arrow("M336 356V55H259")

TC, M0, H0, H1 = 37.0, 100.0, 5.0, 100 / 7
TL, TH = TC - M0 / H0, TC - M0 / H1


def flows(T):
    prod = max(M0, H0 * (TC - T))
    dry = prod if T <= TH else H1 * (TC - T)
    return prod, dry, prod - dry


print(f"zone {TL:.1f} to {TH:.1f} C; at 0 C production {flows(0)[0]:.0f} W; at 45 C dry {flows(45)[1]:.0f} W, evaporation {flows(45)[2]:.0f} W")
X0, X1, Y0, Y1 = 410, 705, 325, 60
px = lambda T: round(X0 + T / 45 * (X1 - X0))
py = lambda p: round(Y0 - (p + 125) / 375 * (Y0 - Y1))
text(557, 20, "Heat flows at rest (model)", MID + BOLD)
o.append(f'<rect x="{px(TL)}" y="{Y1}" width="{px(TH) - px(TL)}" height="{Y0 - Y1}" fill="{OCHRE}" fill-opacity="0.18"/>')
t = "".join(f"M{px(T)} {Y0}v5" for T in range(0, 41, 10)) + "".join(f"M{X0} {py(p)}h-5" for p in (-100, 0, 100, 200))
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{X0} {py(0)}H{X1}" stroke="{INK}" stroke-width="0.9" stroke-dasharray="3 3"/>')
for T in range(0, 41, 10):
    text(px(T), Y0 + 19, str(T), MID)
for p in (-100, 0, 100, 200):
    text(X0 - 9, py(p) + 4, str(p).replace("-", "−"), END)
text(557, 366, "temperature of surroundings (°C)", MID)
text(366, 192, "heat flow (W)", MID + ' transform="rotate(-90 366 192)"')
for i, col, dash, w in ((0, RED, "", 5), (1, BLUE, "8 5", 2.4), (2, GREEN, "2 5", 2.8)):
    pts = " ".join(f"{px(T)},{py(flows(T)[i])}" for T in (0, TL, TH, 45))
    op = ' stroke-opacity="0.45"' if i == 0 else ""
    o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"{op}/>')
text((px(TL) + px(TH)) // 2, 78, "blood flow", MID)
text((px(TL) + px(TH)) // 2, 94, "is enough", MID)
text(px(8), 78, "shivering", MID)
text(px(38), 78, "sweating", MID)
text(px(3), py(100), "production", f'fill="{RED}"')
text(px(24), py(118), "= dry loss", MID + f' fill="{BLUE}"')
text(px(31), py(-70), "dry loss", END + f' fill="{BLUE}"')
text(px(30), py(30), "evaporation", END + f' fill="{GREEN}"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
