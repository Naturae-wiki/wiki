"""Where adrenoceptor subtypes sit, and how a selective blocker loses its selectivity.

Used by content/pharmacology/autonomic-and-cardiovascular-drugs/adrenergic-drugs.md
Left: the main subtype and response in five places. Right: occupancy of beta-1 and beta-2
receptors c/(1 + c) and c/(14 + c), c = concentration / K(beta-1), for a blocker whose
affinity is 14 times higher for beta-1 (bisoprolol in intact CHO cells, Baker 2005).
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 392
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="white"/>', '<defs>']
for n, c in (("k", INK), ("r", RED), ("b", BLUE), ("g", GREEN)):
    o.append(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
             f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
o.append('</defs>')
HEAD = {INK: "k", RED: "r", BLUE: "b", GREEN: "g"}


def text(x, y, s, anchor="start", c=INK, bold=False, size=12):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    z = "" if size == 12 else f' font-size="{size}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{b}{z}>{s}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{q}/>')


def arrow(d, c=INK, w=1.5, dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{q} marker-end="url(#{HEAD[c]})"/>')


def box(x, y, w, h, c=INK, fill="none", dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.5"{q}/>')


def curve(pts, c, w=2.2, dash=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", dash)


from math import log10
text(12, 22, "Main subtype and response", bold=True, size=13)
rows = [("Vessel wall", "α1", RED, "narrows"), ("Sympathetic ending", "α2", OCHRE, "releases less"),
        ("Heart", "β1", BLUE, "faster, stronger"), ("Airway muscle", "β2", GREEN, "relaxes"),
        ("Bladder muscle", "β3", INK, "relaxes")]
for i, (org, r, c, eff) in enumerate(rows):
    y = 40 + 58 * i
    box(12, y, 312, 46, c)
    text(22, y + 20, org, bold=True)
    text(22, y + 37, ("noradrenaline: " if i < 3 else "agonist: ") + eff)
    o.append(f'<circle cx="294" cy="{y + 23}" r="17" fill="white" stroke="{c}" stroke-width="2"/>')
    text(294, y + 28, r, "middle", c, True, 14)
text(12, 350, "Kidney: β1 releases renin. Some vessels", size=11)
text(12, 365, "also carry β2, which widens them.", size=11)
X = lambda c: 404 + 252 * (log10(c) + 2) / 5
Y = lambda s: 300 - 2.4 * s
text(352, 22, "Receptors held by the blocker (%)", bold=True, size=13)
path("M404 60V300H656")
for s in range(0, 101, 25):
    path(f"M400 {round(Y(s))}H404")
    text(396, Y(s) + 4, s, "end", size=11)
for k, l in zip(range(-2, 4), ("0.01", "0.1", "1", "10", "100", "1000")):
    path(f"M{round(X(10**k))} 300V304")
    text(X(10**k), 318, l, "middle", size=11)
text(530, 338, "concentration / K at β1", "middle")
P = [10 ** (-2 + i / 10) for i in range(51)]
curve([(X(c), Y(100 * c / (1 + c))) for c in P], BLUE)
curve([(X(c), Y(100 * c / (14 + c))) for c in P], GREEN, 2.2, "8 4")
text(452, 150, "β1", "middle", BLUE, True, 14)
text(586, 200, "β2", "middle", GREEN, True, 14)
for c in (1, 100):
    a, b = 100 * c / (1 + c), 100 * c / (14 + c)
    path(f"M{round(X(c))} {round(Y(a))}V{round(Y(b))}", INK, 1, "none", "2 3")
    for v, q in ((a, BLUE), (b, GREEN)):
        o.append(f'<circle cx="{round(X(c))}" cy="{round(Y(v))}" r="4" fill="{q}"/>')
text(497, 178, "50", "end", BLUE)
text(496, 279, f"{100 / 15:.0f}", "end")
text(X(100), 52, "99", "middle", BLUE)
text(X(100) + 8, Y(100 * 100 / 114) + 16, f"{10000 / 114:.0f}")
text(352, 365, "K at β2 is 14 times K at β1 (intact cells)", size=11)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
