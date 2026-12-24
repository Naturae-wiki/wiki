"""The systemic and pulmonary circuits in series, with main vessels and typical mean pressures.

The heart is opened out as four boxes. The circuit is one loop: right heart, lungs, left heart, body.
Within the body the organs lie in parallel, except the liver, which receives the portal vein.
Oxygen-rich vessels are solid red, oxygen-poor ones dashed blue.
Used by content/anatomy/cardiorespiratory-system/systemic-and-pulmonary-circulation.md. Schematic.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/cardiorespiratory-system/two-circuits.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 460
AO, VC = 560, 120  # x of the aorta and of the venae cavae
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
B, S = ' font-weight="bold"', ' font-size="11"'


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def red(d):
    out.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="4"/>')


def blue(d):
    out.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="4" stroke-dasharray="9 3"/>')


def head(x, y, way, col):
    dx, dy = {"r": (1, 0), "l": (-1, 0), "u": (0, -1), "d": (0, 1)}[way]
    out.append(f'<path d="M{x + 9 * dx} {y + 9 * dy}L{x - 7 * dy} {y - 7 * dx}L{x + 7 * dy} {y + 7 * dx}Z" fill="{col}"/>')


def box(x, y, w, h, s, col, op=".16", fs=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff"/>'
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" fill-opacity="{op}" stroke="{INK}"/>')
    text(x + w // 2, y + h // 2 + 4, s, extra=fs)


# ---- systemic vessels
red(f"M440 238H{AO}M{AO} 36V430M{AO} 36H410M{AO} 312H460M{AO} 346H250V326M{AO} 382H410M{AO} 430H410")
blue(f"M{VC} 36V430M270 36H{VC}M380 312H290M210 312H{VC}M270 382H{VC}M270 430H{VC}M{VC} 180H240")
# ---- pulmonary vessels
blue("M325 238H340V118")
red("M410 104H432V160")
for a in [(AO, 140, "u", RED), (AO, 280, "d", RED), (500, 36, "l", RED), (505, 312, "l", RED), (505, 382, "l", RED), (505, 430, "l", RED),
          (400, 346, "l", RED), (VC, 100, "d", BLUE), (VC, 240, "u", BLUE), (180, 36, "l", BLUE), (330, 312, "l", BLUE), (170, 312, "l", BLUE),
          (180, 382, "l", BLUE), (180, 430, "l", BLUE), (185, 180, "r", BLUE), (340, 144, "u", BLUE), (432, 134, "d", RED)]:
    head(*a)
# ---- organs and chambers
box(270, 20, 140, 32, "head and arms", INK, ".08")
box(270, 86, 140, 36, "lungs", GREEN, ".3", B)
box(240, 158, 85, 44, "right atrium", BLUE)
box(240, 210, 85, 54, "right ventricle", BLUE, ".3", S)
box(355, 158, 85, 44, "left atrium", RED)
box(355, 210, 85, 54, "left ventricle", RED, ".3", S)
box(380, 296, 80, 32, "gut, spleen", INK, ".08")
box(210, 296, 80, 32, "liver", OCHRE, ".35")
box(270, 366, 140, 32, "kidneys", INK, ".08")
box(270, 414, 140, 32, "trunk wall and legs", INK, ".08")
for x, col in [(282, BLUE), (398, RED)]:
    out.append(f'<path d="M{x - 6} 203H{x + 6}L{x} 211Z" fill="{col}"/>')
# ---- names and mean pressures
for x, y, s, a, col in [(112, 100, "superior", "end", BLUE), (112, 114, "vena cava", "end", BLUE), (112, 340, "inferior", "end", BLUE),
                        (112, 354, "vena cava", "end", BLUE), (570, 100, "arch of aorta", "start", RED), (570, 340, "descending", "start", RED),
                        (570, 354, "aorta", "start", RED), (335, 294, "portal vein", "middle", BLUE), (330, 361, "hepatic artery", "middle", RED),
                        (330, 142, "pulmonary trunk", "end", BLUE), (444, 122, "pulmonary veins", "start", RED)]:
    text(x, y, s, a, f' fill="{col}"' + S)
for x, y, s, a in [(230, 200, "about 3", "end"), (330, 156, "about 14", "end"), (446, 176, "about 8", "start"), (570, 242, "about 93", "start")]:
    text(x, y, s, a, B)
text(570, 257, "mean pressures", "start", S)
text(570, 271, "in mmHg, at rest", "start", S)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
