"""Left: Joule's paddle-wheel experiment. Right: three routes that warm 1 kg of water by 1 K.
Used by content/thermodynamics/temperature-and-heat/heat.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/joule-paddle-wheel.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def rect(x, y, w, h, fill, color="none", opacity=1):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'fill-opacity="{opacity}" stroke="{color}"/>')


C_WATER = 4186  # J to warm 1 kg of water by 1 K

# --- Left: the apparatus ---
rect(100, 130, 110, 120, "#ffffff", INK)
rect(106, 160, 98, 84, BLUE, opacity=0.22)
rect(94, 124, 122, 132, "none", INK)
path("M155 60V232", INK, 3)                       # axle
for y in (180, 200, 220):
    path(f"M132 {y}H178", RED, 5)                 # paddles
rect(143, 52, 24, 26, "#e8e2d9", INK)             # drum
path("M143 62H36M167 62H274", INK, 1.2)           # cords
for x in (36, 274):
    out.append(f'<circle cx="{x}" cy="68" r="6" fill="#ffffff" stroke="{INK}"/>')
path("M30 68V130M280 68V130", INK, 1.2)
for x in (30, 280):
    rect(x - 13, 130, 26, 30, OCHRE, INK, 0.6)
    path(f"M{x} 170V208M{x - 5} 200L{x} 208L{x + 5} 200", INK, 1.8)
path("M190 100V190", RED, 3)                      # thermometer
out.append(f'<circle cx="190" cy="192" r="5" fill="{RED}"/>')
text(196, 108, "thermometer")
text(155, 42, "drum and axle", "middle")
text(30, 226, "weights", "middle")
text(30, 241, "fall", "middle")
text(280, 226, "weights", "middle")
text(280, 241, "fall", "middle")
text(155, 276, "paddles stir insulated water", "middle")
text(155, 16, "Joule's apparatus", "middle", INK, ' font-weight="bold"')

# --- Right: energy delivered by heating and by stirring on three routes ---
Y0, SCALE = 240, 170 / 4200
path(f"M370 60V{Y0}H640", INK, 1.2)
for e in range(0, 5000, 1000):
    y = Y0 - e * SCALE
    path(f"M370 {y:.1f}h-4", INK, 1.2)
    text(362, y + 4, str(e), "end")
text(0, 0, "energy delivered (J)", "middle", INK, ' transform="translate(322 150) rotate(-90)"')
for x, name, share in ((390, "stirring only", 0), (475, "half and half", 0.5), (560, "heating only", 1)):
    heat = share * C_WATER * SCALE
    work = (1 - share) * C_WATER * SCALE
    if heat:
        rect(x, Y0 - heat, 60, heat, RED, RED, 0.8)
        text(x + 30, Y0 - heat / 2 + 4, "heat", "middle", "#ffffff")
    if work:
        rect(x, Y0 - heat - work, 60, work, "#ffffff", BLUE)
        n = int(work // 8)
        path("".join(f"M{x} {Y0 - heat - 8 * i:.1f}l60 -8" for i in range(n)), BLUE, 0.8)
        rect(x + 11, Y0 - heat - work / 2 - 9, 38, 18, "#ffffff")
        text(x + 30, Y0 - heat - work / 2 + 4, "work", "middle", BLUE)
    text(x + 30, Y0 + 17, name, "middle", INK, ' font-size="11"')
top = Y0 - C_WATER * SCALE
path(f"M370 {top:.1f}H640", INK, 1.2, "5 3")
text(640, top - 7, "4186 J", "end")
text(505, 276, "same final state: 1 kg of water, 1 K warmer", "middle")
text(490, 16, "Three routes, one change of state", "middle", INK, ' font-weight="bold"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
