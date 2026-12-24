"""Limbic system: the loop of Papez (left) and inputs and outputs of the amygdala (right).

Schematic, not to scale. Used by content/neuroscience/nervous-system-organisation/limbic-system.md
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, BOLD = ' text-anchor="middle"', ' font-weight="bold"'
W, H = 680, 372
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>', '<defs>']
for k, c in (("r", RED), ("b", BLUE), ("g", GREEN), ("o", OCHRE)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
o.append('</defs>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}"{a}>{s}</text>')


def path(d, c, w=2, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{a}/>')


def box(x, y, w, h, c, lines, dash=False, fill="#fff"):
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{c}" stroke-width="2"{d}/>')
    y0 = y + h // 2 + 4 - 8 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 16 * i, s, MID + (BOLD if i == 0 else ""))


# ---------- left: loop of Papez ----------
text(14, 22, "The loop of Papez", BOLD)
text(14, 39, "proposed for emotion, chiefly serves memory")
box(80, 62, 150, 42, GREEN, ["Cingulate cortex"])
box(182, 164, 116, 46, BLUE, ["Hippocampus", "context, events"])
box(14, 164, 116, 46, OCHRE, ["Thalamus", "anterior nucleus"])
box(80, 278, 150, 46, RED, ["Mammillary body", "of hypothalamus"])
path("M206 104L236 158", GREEN, 2, ' marker-end="url(#g)"')
text(230, 128, "cingulum")
path("M240 210L206 272", BLUE, 2, ' marker-end="url(#b)"')
text(230, 252, "fornix")
path("M106 278L74 216", RED, 2, ' marker-end="url(#r)"')
path("M74 164L104 110", OCHRE, 2, ' marker-end="url(#o)"')

path("M318 14V358", INK, 1, ' stroke-dasharray="2 4"')

# ---------- right: amygdala ----------
text(334, 22, "The amygdala", BOLD)
text(334, 39, "gives value to signals and acts on the body")
box(334, 62, 150, 46, BLUE, ["Sensory thalamus", "and sensory cortex"])
box(516, 62, 150, 46, GREEN, ["Prefrontal cortex,", "hippocampus"])
o.append(f'<rect x="376" y="144" width="256" height="106" rx="26" fill="#f6efe3" stroke="{INK}" stroke-width="1.5"/>')
text(436, 242, "AMYGDALA", MID)
box(386, 156, 100, 62, OCHRE, ["Basolateral", "evaluates"])
box(510, 156, 112, 62, RED, ["Central-medial", "acts"])
path("M412 108L430 150", BLUE, 2, ' marker-end="url(#b)"')
text(364, 132, "input")
path("M552 114L482 151", GREEN, 2, ' marker-end="url(#g)" marker-start="url(#g)"')
text(546, 135, "knowledge, safety")
path("M486 187H504", OCHRE, 2, ' marker-end="url(#o)"')
box(400, 282, 200, 30, RED, ["Hypothalamus, brainstem"])
path("M566 218L540 276", RED, 2, ' marker-end="url(#r)"')
path("M500 312V336", RED, 2, ' marker-end="url(#r)"')
text(500, 354, "heart, hormones, startle, posture", MID)
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
