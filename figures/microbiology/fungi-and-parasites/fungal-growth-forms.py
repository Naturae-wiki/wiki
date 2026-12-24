"""Yeast, hypha and the fungal cell wall.

Top left: a budding yeast. Top right: a septate hypha growing at its tip and branching, and an
undivided (coenocytic) hypha. Bottom left: the wall in cross-section with the sites of three drug
classes. Bottom right: the same volume of fungus as one hypha or as a ball of yeast cells, to one
scale (cells and hypha 4 um across, hypha 1000 um long; the ball packs at 64 %).
Used by content/microbiology/fungi-and-parasites/fungal-structure-and-growth.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/fungi-and-parasites/fungal-growth-forms.py
"""
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 500
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']


def path(d, color=INK, w=1.6, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def circle(x, y, r, color, fill="none", w=2):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>')


B = ' font-weight="bold"'
S = ' font-size="11"'
text(18, 22, "Yeast: round cells that bud", extra=B)
for x, r in ((50, 0), (118, 11), (198, 19)):
    if r:
        circle(x + 20 + r, 80 - r, r, OCHRE, "#fff", 3)
    circle(x, 88, 24, OCHRE, "#fff", 3)
    circle(x - 5, 92, 7, RED, "none", 1.6)
circle(238, 61, 6, RED, "none", 1.6)
text(50, 136, "mother cell", "middle", S)
text(128, 136, "bud grows", "middle", S)
text(216, 136, "nucleus divides", "middle", S)

text(290, 22, "Mould: hyphae that grow at the tip", extra=B)
path("M300 58H470L520 36q12 0 8 14L486 58H640a11 11 0 0 1 0 22H300", OCHRE, 3, "", "#fff")
path("M360 58v7M360 80v-7M430 58v7M430 80v-7M500 58v7M500 80v-7M570 58v7M570 80v-7", OCHRE, 3)
for x in (330, 395, 465, 535, 610):
    circle(x, 69, 5, RED, "none", 1.6)
path("M641 65h0M644 70h0M638 73h0M646 65h0M640 69h0M646 74h0", BLUE, 3)
path("M660 69h20m-6 -5l6 5l-6 5", INK, 1.6)
text(560, 44, "branch", extra=S)
path("M556 41L533 43", INK, 0.8)
text(430, 98, "septum with pore", "middle", S)
path("M430 88V82", INK, 0.8)
text(682, 98, "vesicles at the growing tip", "end", S)
path("M300 116H640a11 11 0 0 1 0 22H300", OCHRE, 3)
for x in (325, 362, 398, 441, 470, 517, 548, 590, 622):
    circle(x, 127, 5, RED, "none", 1.6)
text(470, 157, "some moulds: no septa, many nuclei in one cytoplasm", "middle", S)
path("M18 172H682", INK, 0.6, ' stroke-dasharray="4 4"')

# --- wall ---
text(18, 194, "Cell wall and drug targets", extra=B)
path("".join(f"M{x} 232q5 -7 0 -12t0 -10" for x in range(26, 200, 12)), GREEN, 2.4)
for y in (244, 256, 268, 280):
    path(f"M20 {y}q5 -6 10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0", OCHRE, 1.8)
path("M20 296H200M20 304H200", INK, 4)
path("".join(f"M{x} 322h0M{x} 350h0" for x in range(24, 200, 12)), BLUE, 8)
path("".join(f"M{x} 322v11M{x} 350v-11" for x in range(24, 200, 12)), BLUE, 1.4)
path("".join(f"M{x} 329v14" for x in range(42, 200, 36)), RED, 5)
for y, a, b in ((222, "mannoproteins", ""), (258, "β-glucans: synthesis is", "blocked by echinocandins"),
                (302, "chitin", ""), (326, "membrane with ergosterol (bars):", "azoles stop its synthesis,")):
    path(f"M206 {y - 4}h8", INK, 0.8)
    text(218, y, a, extra=S)
    text(218, y + 14, b, extra=S)
text(218, 354, "polyenes bind it and open pores", extra=S)
text(110, 376, "cytoplasm", "middle", ' font-style="italic"')

# --- same volume, two shapes ---
d, Lh = 4, 1000
n = (pi * d * d / 4 * Lh) / (pi * d**3 / 6)
ball = 2 * (d / 2) * (n / 0.64) ** (1 / 3)
k = 240 / Lh
text(440, 194, "One volume, two shapes (to scale)", extra=B)
path(f"M440 236h{Lh * k:.0f}", OCHRE, round(d * k, 1))
text(440, 222, "one hypha, 1000 µm long", extra=S)
out.append(f'<circle cx="{440 + ball * k / 2:.0f}" cy="272" r="{ball * k / 2:.1f}" fill="{OCHRE}"/>')
text(456, 276, f"{n:.0f} yeast cells in a ball, {ball:.0f} µm across", extra=S)
path(f"M440 306h{100 * k:.0f}m0 -4v8M440 302v8", INK, 1.4)
text(472, 310, "100 µm", extra=S)

# --- dimorphism ---
path("M18 394H682", INK, 0.6, ' stroke-dasharray="4 4"')
text(18, 416, "Thermal dimorphism", extra=B)
path("M70 452q30 -14 60 0t60 0M130 452q10 14 34 18M100 446q8 -12 26 -14", OCHRE, 4)
text(130, 490, "mould in soil, below 37 °C", "middle", S)
path("M250 446H420m-7 -5l7 5l-7 5", INK, 1.6)
path("M420 462H250m7 -5l-7 5l7 5", INK, 1.6)
text(335, 438, "spores inhaled, warmed to 37 °C", "middle", S)
text(335, 482, "cultured at lower temperature", "middle", S)
for x, y in ((500, 446), (536, 458), (572, 444)):
    circle(x, y, 10, OCHRE, "#fff", 3)
circle(513, 437, 5, OCHRE, "#fff", 3)
circle(586, 450, 5, OCHRE, "#fff", 3)
text(540, 490, "yeast in the host", "middle", S)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(round(n), round(ball, 1))
