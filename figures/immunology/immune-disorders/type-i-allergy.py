"""Type I hypersensitivity: sensitisation, re-exposure with early and late phase, and persistence of IgE.

The two curves are exponential decays with the half-lives cited on the page: 1.5 days in serum, 14 days in skin.
Used by content/immunology/immune-disorders/type-i-hypersensitivity.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-disorders/type-i-allergy.py
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, c=INK, anchor="start", bold=False, size=11):
    o.append(f'<text x="{x}" y="{y}"' + (f' fill="{c}"' if c != INK else "")
             + (f' text-anchor="{anchor}"' if anchor != "start" else "")
             + (' font-weight="bold"' if bold else "") + (f' font-size="{size}"' if size != 11 else "") + f'>{s}</text>')


def path(d, c=INK, w=1.6, dash="", fill="none", arrow=False):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
             + (' marker-end="url(#a)"' if arrow else "") + "/>")


def box(x, y, w, h, c, op=0.1):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.5"/>')


def cell(x, y, r, c, op=0.18):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')


def ab(x, y, c=BLUE, up=True, s=1):
    """A Y-shaped antibody; (x, y) is the foot of the stem, arms point up (or down)."""
    k = -s if up else s
    path(f"M{x} {y}V{y + 9 * k}M{x} {y + 9 * k}L{x - 7 * s} {y + 17 * k}M{x} {y + 9 * k}L{x + 7 * s} {y + 17 * k}", c, 2.2)


text(8, 20, "1 First exposure: sensitisation (no symptoms)", INK, "start", True, 12)
def node(x, y, r, c, s):
    cell(x, y, r, c)
    text(x, y + 4, s, INK, "middle", True)


node(40, 66, 22, GREEN, "DC")
node(130, 66, 22, BLUE, "T")
node(238, 66, 22, OCHRE, "B")
path("M64 66H104", arrow=True)
path("M154 66H212", arrow=True)
text(183, 58, "IL-4,", INK, "middle")
text(183, 82, "IL-13", INK, "middle")
path("M262 66H302", arrow=True)
text(282, 58, "IgE", BLUE, "middle", True)
cell(350, 66, 32, OCHRE)
for a in (-60, 0, 60, 120, 180, 240):
    p, q = cos(radians(a)), sin(radians(a))
    x, y = 350 + 32 * p, 66 + 32 * q
    path(f"M{x:.0f} {y:.0f}L{x + 7 * p:.0f} {y + 7 * q:.0f}l{6 * p - 4 * q:.0f} {6 * q + 4 * p:.0f}M{x + 7 * p:.0f} {y + 7 * q:.0f}l{6 * p + 4 * q:.0f} {6 * q - 4 * p:.0f}", BLUE, 2)
text(350, 70, "mast", INK, "middle", True)
text(405, 60, "IgE sits on the receptor")
text(405, 75, "Fc epsilon RI, no allergen yet,")
text(405, 90, "for weeks")
text(8, 134, "2 Next exposure: reaction", INK, "start", True, 12)
cell(95, 222, 46, OCHRE)
for a, b in ((70, 210), (84, 238), (108, 246), (120, 224), (95, 218), (104, 200)):
    o.append(f'<circle cx="{a}" cy="{b}" r="5" fill="{OCHRE}"/>')
ab(82, 178)
ab(108, 178)
o.append(f'<rect x="86" y="146" width="18" height="13" fill="{INK}"/>')
text(112, 154, "allergen bridges two IgE")
text(95, 286, "mast cell empties granules", INK, "middle")
box(205, 172, 222, 70, RED, 0.08)
text(214, 189, "Early phase: seconds to minutes", RED, "start", True)
text(214, 204, "histamine, tryptase (stored);")
text(214, 219, "leukotrienes, prostaglandins (new):")
text(214, 234, "itch, swelling, narrowed airways")
path("M143 206H203", arrow=True)
box(205, 262, 222, 56, BLUE, 0.08)
text(214, 279, "Late phase: next 4 to 8 h", BLUE, "start", True)
text(214, 294, "cytokines bring eosinophils and")
text(214, 309, "Th2 cells: congestion that lasts")
path("M312 242V260", arrow=True)
# plot
L, R, T, B = 482, 668, 164, 330
text(440, 134, "3 IgE left after production stops", INK, "start", True, 12)
def px(t):
    return L + (R - L) * t / 28
def py(f):
    return B - (B - T) * f
path(f"M{L} {T - 6}V{B}H{R}")
for t in (0, 7, 14, 21, 28):
    path(f"M{px(t):.0f} {B}v5")
    text(round(px(t)), B + 18, t, INK, "middle")
for f in (0, 0.5, 1):
    path(f"M{L - 5} {py(f):.0f}h5")
    text(L - 8, round(py(f)) + 4, f"{100 * f:.0f} %", INK, "end")
text((L + R) // 2, B + 34, "days", INK, "middle")
for half, c, d in ((14, OCHRE, ""), (1.5, BLUE, "6 3")):
    path("M" + "L".join(f"{px(i / 2):.1f} {py(2 ** (-i / 2 / half)):.1f}" for i in range(57)), c, 2.4, d)
text(560, 200, "in skin", OCHRE, "start", True)
text(560, 214, "half-life 14 d", OCHRE)
text(522, 298, "in serum", BLUE, "start", True)
text(522, 312, "half-life 1.5 d", BLUE)
for half, c in ((14, OCHRE), (1.5, BLUE)):
    o.append(f'<circle cx="{px(7):.0f}" cy="{py(2 ** (-7 / half)):.0f}" r="4" fill="{c}"/>')
text(8, 392, f"After 7 days (dots): skin {100 * 2 ** (-7 / 14):.0f} %, serum {100 * 2 ** (-7 / 1.5):.0f} %. A week without new IgE nearly empties the blood,")
text(8, 408, "not the mast cells. DC: dendritic cell. T: helper T cell. B: B cell.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
