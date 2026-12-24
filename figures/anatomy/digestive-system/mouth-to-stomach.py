"""Midline schematic of mouth, pharynx and oesophagus, and a swallow in space and time.

Figure for anatomy/digestive-system/mouth-pharynx-and-oesophagus.
Right panel: position of the contraction ring along a 25 cm oesophagus for speeds of
3.0 and 3.6 cm/s (Besanko et al. 2014, young adults).
Run: python3 mouth-to-stomach.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, col=INK, w=1, fill="none", extra=""):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}"{extra}/>')


text(10, 18, "Side view, face to the left", "start", ' font-weight="bold"')
# air space: nose and nasopharynx; food space: mouth; shared pharynx
path("M62 74Q100 52 160 58Q190 62 196 88L196 128L176 128Q170 104 150 102L66 100Z", BLUE, 1.5, BLUE,
     ' fill-opacity="0.18"')
text(118, 84, "nasal cavity")
path("M66 108H146Q166 112 172 134L166 146L150 122L66 118Z", INK, 1, "#d9cfc4")
path("M64 134Q104 118 146 132Q170 152 168 186Q130 196 92 178L74 160Z", RED, 1.5, RED,
     ' fill-opacity="0.22"')
text(122, 164, "tongue")
path("M60 118h8v13h-8zM60 146h8v13h-8z", INK, 1, "#fff")
# pharynx, shared column
path("M176 128H196V252H176L172 214Q178 170 176 128Z", OCHRE, 1.5, OCHRE, ' fill-opacity="0.35"')
# larynx and trachea
path("M150 214L172 214L176 252L170 262V322H146V262Q142 236 150 214Z", BLUE, 1.5, BLUE,
     ' fill-opacity="0.18"')
path("M168 190Q180 196 172 214", INK, 4)
for y in range(270, 318, 16):
    path(f"M147 {y}V{y + 9}", BLUE, 4)
# oesophagus
path("M176 252H194V410H176Z", "none", 0, OCHRE, ' fill-opacity="0.2"')
path("M194 252V410M176 252V410", OCHRE, 2)
path("M172 255H198", RED, 5)
path("M172 392H198", RED, 5)
path("M112 398Q146 386 172 396M200 396Q216 392 230 400", INK, 3)
text(108, 402, "diaphragm", "end")
text(185, 426, "to the stomach")
# labels right
for y, lab, tx, ty in ((66, "nasopharynx", 192, 84), (112, "soft palate", 160, 118),
                       (152, "oropharynx", 188, 152), (196, "epiglottis", 177, 200),
                       (228, "laryngopharynx", 187, 228), (258, "upper sphincter", 199, 256),
                       (322, "oesophagus", 188, 318), (376, "lower sphincter", 199, 390)):
    text(236, y + 4, lab, "start")
    path(f"M232 {y}L{tx} {ty}")
text(76, 214, "salivary glands open")
text(76, 229, "into the mouth")
path("M76 202L74 170", GREEN, 1.5)
text(130, 254, "larynx", "end")
path("M133 250H147")
text(130, 300, "trachea", "end")
path("M133 296H146")
text(158, 340, "to the lungs", "end")

# right panel
X0, X1, Y0, Y1, L, T = 420, 660, 50, 350, 25, 10
text(372, 18, "Travel of the contraction ring", "start", ' font-weight="bold"')


def X(t):
    return round(X0 + (X1 - X0) * t / T)


def Y(z):
    return round(Y0 + (Y1 - Y0) * z / L)


out.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="none" stroke="{INK}"/>')
for z in range(0, 26, 5):
    path(f"M{X0 - 5} {Y(z)}H{X0}")
    text(X0 - 9, Y(z) + 4, z, "end")
for t in range(0, 11, 2):
    path(f"M{X(t)} {Y1}v5")
    text(X(t), Y1 + 19, t)
text(540, Y1 + 38, "time after start / s")
out.append(f'<text x="384" y="200" text-anchor="middle" transform="rotate(-90 384 200)">'
           f'distance below upper sphincter / cm</text>')
path(f"M{X0} {Y0}L{X(L / 3.6)} {Y1}", BLUE, 2.5)
path(f"M{X0} {Y0}L{X(L / 3.0)} {Y1}", RED, 2.5, extra=' stroke-dasharray="7 4"')
text(X(4.9), Y(11.8), "solid food,", "start", f' fill="{RED}"')
text(X(4.9), Y(13.1), "3.0 cm/s: %.1f s" % (L / 3.0), "start", f' fill="{RED}"')
text(X(0.3), Y(19), "liquid, upright,", "start", f' fill="{BLUE}"')
text(X(0.3), Y(20.3), "3.6 cm/s: %.1f s" % (L / 3.6), "start", f' fill="{BLUE}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
