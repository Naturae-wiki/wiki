"""A myelinated multipolar neuron, a cross-section of its sheath, and three neuron shapes.

Schematic, not to scale: a real axon may be thousands of times longer than the cell body is wide,
and the segments of myelin are much longer than drawn.
Used by content/anatomy/tissues/nervous-tissue.md.
Run: python figures/anatomy/tissues/neuron-and-myelin.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
SOMA, MY = "#d5e1ea", "#ecd9b8"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 420" width="680" height="420" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
       f'<path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>', '<g fill="none" stroke-linecap="round">']
# main neuron
out.append(f'<path d="M100 96L64 62L34 52M64 62L58 34M96 112L48 112L20 100M48 112L24 134M102 128L70 164L38 172M70 164L72 192'
           f'M118 88L122 54L104 30M122 54L146 34" stroke="{BLUE}" stroke-width="4"/>'
           f'<path d="M140 112H508" stroke="{BLUE}" stroke-width="5"/>'
           f'<path d="M508 112L540 92M508 112L546 112M508 112L540 134" stroke="{BLUE}" stroke-width="3"/>')
out.append('</g>')
out.append(f'<path d="M92 112q0 -28 28 -28q20 0 40 26v4q-20 26 -40 26q-28 0 -28 -28z" fill="{SOMA}" stroke="{BLUE}" stroke-width="2"/>'
           f'<circle cx="116" cy="112" r="10" fill="{BLUE}"/>')
out += [f'<circle cx="{x}" cy="{y}" r="5" fill="{BLUE}"/>' for x, y in ((544, 90), (551, 112), (544, 136))]
for x in (196, 270, 344, 418):
    out.append(f'<rect x="{x}" y="102" width="64" height="8" rx="4" fill="{MY}" stroke="{OCHRE}" stroke-width="1.5"/>'
               f'<rect x="{x}" y="114" width="64" height="8" rx="4" fill="{MY}" stroke="{OCHRE}" stroke-width="1.5"/>')
# labels
LEAD = f'stroke="{INK}" stroke-width=".8" fill="none"'
out.append(f'<text x="84" y="186">dendrites</text><text x="128" y="160">cell body</text><path d="M150 146L134 132" {LEAD}/>'
           f'<text x="168" y="72" text-anchor="start">axon hillock</text><path d="M178 76L162 106" {LEAD}/>'
           f'<text x="302" y="72" text-anchor="middle">myelin segments</text><path d="M302 76V100M302 76L236 100" {LEAD}/>'
           f'<text x="340" y="160" text-anchor="middle">nodes of Ranvier (bare gaps)</text><path d="M339 146V118M339 146L265 118M339 146L413 118" {LEAD}/>'
           f'<text x="470" y="72" text-anchor="middle">axon</text><path d="M480 76L494 108" {LEAD}/>'
           f'<text x="548" y="160" text-anchor="middle">axon terminals</text>'
           f'<path d="M190 38H480" stroke="{INK}" stroke-width="1.5" marker-end="url(#a)"/><text x="335" y="30" text-anchor="middle">direction of the signal</text>')
# cross-section with spiral
cx, cy = 624, 92
pts = []
for k in range(0, 4 * 24 + 1):
    a = 2 * math.pi * k / 24
    r = 13 + 4.2 * a / (2 * math.pi)
    pts.append(f"{round(cx + r * math.cos(a), 1):g},{round(cy + r * math.sin(a), 1):g}")
out.append(f'<circle cx="{cx}" cy="{cy}" r="32" fill="{MY}"/><circle cx="{cx}" cy="{cy}" r="11" fill="{SOMA}" stroke="{BLUE}" stroke-width="2"/>'
           f'<polyline points="{" ".join(pts)}" fill="none" stroke="{OCHRE}" stroke-width="2"/>'
           f'<ellipse cx="{cx + 6}" cy="{cy - 38}" rx="14" ry="7" fill="{MY}" stroke="{OCHRE}" stroke-width="2"/><ellipse cx="{cx + 6}" cy="{cy - 38}" rx="7" ry="3" fill="{INK}"/>'
           f'<text x="{cx}" y="20" text-anchor="middle">Schwann cell</text><text x="{cx}" y="35" text-anchor="middle">nucleus</text>'
           f'<text x="{cx}" y="{cy + 50}" text-anchor="middle">cut across</text>')
out.append(f'<path d="M14 212H666" stroke="{INK}" opacity=".3"/>')


# three shapes: soma at (x, 300); signals run from top to bottom
def soma(x, y=300):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="{SOMA}" stroke="{BLUE}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="5" fill="{BLUE}"/>'


out.append(f'<g fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round">'
           '<path d="M110 300L80 270L62 268M80 270L78 250M110 300L110 250M110 262L124 246M110 300L142 272L160 272M142 272L146 252M110 300L72 308M110 300L148 310"/>'
           '<path d="M330 285V262L314 246M330 262L346 246"/>'
           '<path d="M548 262L532 246M548 262L564 246M548 262V300"/><path d="M548 300H575"/></g>'
           f'<g fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 4"><path d="M110 315V372"/><path d="M330 315V372"/><path d="M548 304V372"/></g>')
out += [soma(110), soma(330), soma(590)]
out.append('<g text-anchor="middle"><text x="110" y="396" font-weight="bold">Multipolar</text><text x="110" y="412" font-size="11">motor neurons, interneurons</text>'
           '<text x="330" y="396" font-weight="bold">Bipolar</text><text x="330" y="412" font-size="11">some sense organs</text>'
           '<text x="560" y="396" font-weight="bold">Pseudounipolar</text><text x="560" y="412" font-size="11">sensory neurons of the body</text></g>')
out.append(f'<path d="M190 238h30" stroke="{BLUE}" stroke-width="3"/><text x="226" y="242" font-size="11">input side</text>'
           f'<path d="M400 238h30" stroke="{RED}" stroke-width="3" stroke-dasharray="7 4"/><text x="436" y="242" font-size="11">output side</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
