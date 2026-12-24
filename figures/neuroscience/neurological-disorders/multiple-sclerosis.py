"""An impulse crossing a plaque in four states of the axon, and the main clinical courses.

Left: transit time of a 10 mm stretch at the speeds of the page on axonal conduction (1 micrometre axon:
2.6 m/s with myelin, 0.6 m/s bare with channels); 1.3 m/s after remyelination is assumed. Not to scale.
Right: schematic courses after the definitions in the text; no data.
Used by content/neuroscience/neurological-disorders/multiple-sclerosis.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 380
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


B = ' font-weight="bold" font-size="12"'
SB = ' font-weight="bold"'
text(10, 18, "One axon, four states of a 10 mm stretch", extra=B)
o.append(f'<rect x="118" y="34" width="136" height="282" fill="#f3e3dc"/>')
text(186, 48, "stretch affected", "middle", RED)


def sheath(x, y, w, h):
    o.append(f'<rect x="{x}" y="{y - h // 2}" width="{w}" height="{h}" rx="5" fill="{BLUE}" fill-opacity="0.35" stroke="{BLUE}"/>')


def row(y, title, kind, result, col):
    text(10, y - 24, title, extra=SB)
    path(f"M10 {y}H{118 if kind == 'lost' else 330}", INK, 3)
    if kind == "lost":
        path(f"M262 {y}H330", INK, 1.4, ' stroke-dasharray="2 5"')
    for x in (12, 48, 84):
        sheath(x, y, 32, 14)
    if kind != "lost":
        for x in (258, 294):
            sheath(x, y, 32, 14)
    if kind == "healthy":
        for x in range(120, 250, 36):
            sheath(x, y, 28, 14)
    if kind == "thin":
        for x in range(120, 250, 19):
            sheath(x, y, 14, 7)
    if kind == "chan":
        for x in range(122, 254, 11):
            path(f"M{x} {y - 5}V{y + 5}", OCHRE, 2.2)
    if kind == "block":
        path(f"M128 {y - 8}L144 {y + 8}M144 {y - 8}L128 {y + 8}", RED, 3)
    text(10, y + 24, result, c=col)


v = dict(healthy=2.6, chan=0.6, thin=1.3)
t = {k: 10 / s for k, s in v.items()}
print({k: round(x, 2) for k, x in t.items()}, {k: round(x - t["healthy"], 2) for k, x in t.items()}, "7 internodes:", 7 * .14, "mm")
row(88, "Healthy", "healthy", f"crosses in {t['healthy']:.1f} ms", INK)
row(158, "Freshly bared", "block", "stops: block", RED)
row(228, "Bare, with new sodium channels", "chan", f"crosses in {t['chan']:.1f} ms", OCHRE)
row(298, "Remyelinated, thin and short", "thin", f"crosses in {t['thin']:.1f} ms", BLUE)
text(10, 346, "If the axon is cut, the signal is")
text(10, 360, "lost for good.")
# --- courses ---
X0, PW = 400, 250
text(386, 18, "Courses of the disease (schematic)", extra=B)


def axes(y, title):
    path(f"M{X0} {y - 78}V{y}H{X0 + PW}", INK, 1.2)
    text(X0 + 8, y - 80, title, extra=SB)


axes(136, "Relapsing-remitting")
path("M400 132H424L430 90L446 124H486L492 84L508 116H560L566 72L584 108H650", BLUE)
text(438, 82, "relapse", "middle", BLUE)
axes(244, "then secondary progressive")
path("M400 240H420L426 204L440 234H474L480 194L496 226H530L650 172", RED)
axes(352, "Primary progressive")
path("M400 348L650 282", OCHRE)
text(X0 + PW, 370, "years →", "end")
o.append(f'<text x="390" y="190" text-anchor="middle" transform="rotate(-90 390 190)">disability →</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
