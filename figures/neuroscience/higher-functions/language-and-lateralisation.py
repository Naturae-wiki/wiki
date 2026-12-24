"""Language network on the left hemisphere (left) and language organisation by handedness (right).

Bars computed from the counts of Mazoyer et al. 2014: right-handers 130, 14, 0 of 144;
left-handers 120, 23, 10 of 153. Brain outline schematic.
Used by content/neuroscience/higher-functions/language-and-lateralisation.md
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, BOLD = ' text-anchor="middle"', ' font-weight="bold"'
W, H = 680, 350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>', '<defs>']
for k, c in (("r", RED), ("g", GREEN)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
o.append(f'<pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#fff"/><path d="M0 6L6 0" stroke="{OCHRE}" stroke-width="2"/></pattern></defs>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}"{a}>{s}</text>')


def path(d, c, w=2, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{a}/>')


# ---------- left: hemisphere ----------
text(14, 22, "The network, left hemisphere", BOLD)
path("M40 176C28 120 70 62 160 54C250 44 336 84 350 150C358 192 340 216 306 220C286 222 268 224 252 236"
     "C214 262 150 270 116 250C92 236 92 218 104 206C76 208 46 200 40 176Z", INK, 1.5, f="#f6efe3")
path("M104 206C150 192 200 176 254 150", INK, 1.5)            # lateral sulcus
path("M196 53C204 90 184 130 172 180", INK, 1, ' stroke-dasharray="3 3"')  # central sulcus
text(198, 46, "central sulcus")
o.append(f'<ellipse cx="122" cy="168" rx="30" ry="20" fill="{RED}" fill-opacity="0.25" stroke="{RED}" stroke-width="2"/>')
o.append(f'<ellipse cx="258" cy="186" rx="39" ry="18" fill="{BLUE}" fill-opacity="0.25" stroke="{BLUE}" stroke-width="2"/>')
text(122, 172, "Broca", MID + BOLD)
text(258, 190, "Wernicke", MID + BOLD)
path("M262 164C250 100 150 92 126 142", RED, 3, ' marker-end="url(#r)"')
path("M232 199C200 224 160 236 126 234", GREEN, 3, ' stroke-dasharray="8 4" marker-end="url(#g)"')
text(14, 284, "front", BOLD)
text(330, 284, "back", BOLD)
path("M14 306H46", RED, 3, ' marker-end="url(#r)"')
text(54, 310, "dorsal: sound to speech, strongly left")
path("M14 330H46", GREEN, 3, ' stroke-dasharray="8 4" marker-end="url(#g)"')
text(54, 334, "ventral: sound to meaning, both sides")

# ---------- right: bars ----------
data = [("Right-handers", (130, 14, 0)), ("Left-handers", (120, 23, 10))]
fill = [BLUE, "url(#h)", RED]
text(400, 22, "Where language is, by hand", BOLD)
y0, h = 262, 200
for i, (name, n) in enumerate(data):
    x, y, tot = 420 + 128 * i, y0, sum(n)
    for v, f in zip(n, fill):
        p = 100 * v / tot
        d = round(h * p / 100)
        if d:
            o.append(f'<rect x="{x}" y="{y - d}" width="64" height="{d}" fill="{f}" stroke="{INK}"/>')
        text(x + 70, y - d // 2 + 4 if d else y - d - 6, f"{p:.0f} %")
        y -= d
    text(x + 32, y0 + 18, name, MID)
    text(x + 32, y0 + 33, f"n = {tot}", MID)
for x, y, f, s in ((400, 319, BLUE, "typical, left"), (520, 319, "url(#h)", "both sides"), (400, 339, RED, "strongly right")):
    o.append(f'<rect x="{x}" y="{y - 10}" width="14" height="12" fill="{f}" stroke="{INK}"/>')
    text(x + 20, y, s)
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
