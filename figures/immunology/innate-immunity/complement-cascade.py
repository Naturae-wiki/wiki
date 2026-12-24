"""The common core of the complement cascade and its three effects.

Triggers -> C3 convertase -> C3a + C3b; C3b makes more convertase (amplification loop) and, joined to
the convertase, a C5 convertase -> C5a + C5b; C5b with C6, C7, C8 and several C9 -> membrane pore.
Used by content/immunology/innate-immunity/complement-system.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/complement-cascade.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def box(x, y, w, h, c, lines, op=0.13):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')
    y0 = y + h / 2 + 4 - 8 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, round(y0 + 16 * i), s, 'text-anchor="middle"' + (' font-weight="bold"' if i == 0 else ' font-size="11"'))


def arrow(d, c=INK, w=1.6, dash=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#a)"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


text(85, 20, "Triggers", 'text-anchor="middle" font-weight="bold"')
for y, a, b in ((32, "Classical", "antibody on a surface"), (92, "Lectin", "microbial sugars"), (152, "Alternative", "always ticking over")):
    box(10, y, 150, 46, OCHRE, (a, b))
arrow("M160 55H185V108H208")
arrow("M160 115H208")
arrow("M160 175H185V122H208")
box(210, 92, 130, 46, INK, ("C3 convertase", "surface enzyme"), 0.08)
arrow("M340 115H403")
text(364, 107, "cuts C3", 'text-anchor="middle" font-size="11"')
box(405, 92, 70, 46, BLUE, ("C3b", "sticks"))
arrow("M390 115V62H523")
box(525, 40, 165, 44, RED, ("C3a, C5a", "drift away: alarm"))
# amplification loop
arrow("M430 138V170H275V140", GREEN, 2, "7 4")
text(352, 188, "amplification loop: C3b", f'text-anchor="middle" fill="{GREEN}" font-size="11"')
text(352, 202, "builds more C3 convertase", f'text-anchor="middle" fill="{GREEN}" font-size="11"')
# C5 step
arrow("M458 138V218")
box(385, 220, 146, 46, INK, ("C5 convertase", "C3 convertase + C3b"), 0.08)
arrow("M531 243H575V86")
text(583, 170, "cuts C5:", 'font-size="11"')
text(583, 184, "C5a leaves", 'font-size="11"')
arrow("M458 266V298")
box(385, 300, 146, 46, BLUE, ("C5b + C6, C7, C8", "then up to 18 C9"))
# effects
text(10, 268, "Three effects", 'font-weight="bold"')
box(10, 284, 235, 46, BLUE, ("1 Opsonisation", "C3b marks microbe for phagocytes"))
box(10, 338, 235, 46, RED, ("2 Inflammation", "C3a, C5a: vessels widen, cells come"))
box(10, 392, 235, 46, GREEN, ("3 Lysis", "a pore punctures the membrane"))
# membrane with pore
for x in range(300, 680, 12):
    if 440 <= x <= 484:
        continue
    for y, s in ((395, 1), (425, -1)):
        o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="white" stroke="{INK}"/><path d="M{x} {y + 4 * s}v{9 * s}" stroke="{INK}"/>')
for x in (446, 472):
    o.append(f'<rect x="{x}" y="380" width="9" height="54" rx="3" fill="{BLUE}"/>')
arrow("M458 346V374")
text(490, 366, "membrane attack complex:")
text(490, 382, "a pore about 10 nm wide")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
