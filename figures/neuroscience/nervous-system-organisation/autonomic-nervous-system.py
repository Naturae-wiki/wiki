"""Somatic, parasympathetic, sympathetic and adrenal pathways with transmitters and receptors.

Schematic, not to scale. Used by content/neuroscience/nervous-system-organisation/autonomic-nervous-system.md
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, BOLD = ' text-anchor="middle"', ' font-weight="bold"'
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}"{a}>{s}</text>')


def path(d, c, w=2, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{a}/>')


def neuron(x1, x2, y, c, w=2.5, dash=False):
    """cell body at x1, axon to a forked ending at x2"""
    path(f"M{x1} {y}H{x2 - 10}M{x2} {y - 9}L{x2 - 10} {y}L{x2} {y + 9}", c, w, ' stroke-dasharray="7 4"' if dash else "")
    o.append(f'<circle cx="{x1}" cy="{y}" r="8" fill="{c}"/>')


def target(y, c, l1, l2):
    o.append(f'<rect x="528" y="{y - 26}" width="140" height="52" rx="8" fill="#fff" stroke="{c}" stroke-width="2"/>')
    text(598, y - 3, l1, MID + BOLD)
    text(598, y + 14, l2, MID)


o.append(f'<rect x="112" y="34" width="56" height="350" rx="10" fill="#f6efe3"/>')
text(140, 24, "CNS", MID + BOLD)
text(345, 24, "ganglion (dashed ring)", MID)
text(598, 24, "target", MID + BOLD)

rows = [(76, "Somatic", INK), (166, "Para-", BLUE), (256, "Sympathetic", RED), (346, "Adrenal", OCHRE)]
for y, s, c in rows:
    text(10, y + 4, s, BOLD + f' fill="{c}"')
text(10, 186, "sympathetic", BOLD + f' fill="{BLUE}"')
text(10, 366, "(sympathetic)", f' fill="{OCHRE}"')

ring = lambda x, y: o.append(f'<circle cx="{x}" cy="{y}" r="25" fill="none" stroke="{INK}" stroke-dasharray="4 3"/>')
# somatic
neuron(140, 520, 76, INK)
text(330, 64, "one neuron", MID)
text(512, 104, "ACh", MID + BOLD)
target(76, INK, "nicotinic", "skeletal muscle")
# parasympathetic
neuron(140, 420, 166, BLUE)
neuron(434, 520, 166, GREEN, 2, True)
ring(427, 166)
text(427, 206, "ACh, nicotinic", MID)
text(280, 154, "long preganglionic", MID)
text(512, 194, "ACh", MID + BOLD)
target(166, BLUE, "muscarinic", "heart, gut, glands")
# sympathetic
neuron(140, 232, 256, RED)
neuron(246, 520, 256, GREEN, 2, True)
ring(239, 256)
text(239, 296, "ACh, nicotinic", MID)
text(385, 244, "long postganglionic", MID)
text(468, 284, "noradrenaline", MID + BOLD)
target(256, RED, "α or β", "heart, vessels, gut")
# adrenal
neuron(140, 300, 346, OCHRE)
o.append(f'<rect x="304" y="324" width="84" height="44" rx="8" fill="#fff" stroke="{OCHRE}" stroke-width="2"/>')
text(346, 342, "adrenal", MID)
text(346, 358, "medulla", MID)
text(250, 334, "ACh, nicotinic", MID)
path("M394 346H520", RED, 10, ' stroke-opacity="0.3"')
for x in (410, 432, 454, 476, 498):
    o.append(f'<circle cx="{x}" cy="346" r="3" fill="{RED}"/>')
text(456, 334, "adrenaline", MID + BOLD)
text(456, 370, "in the blood", MID)
target(346, OCHRE, "α or β", "whole body")
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
