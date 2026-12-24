"""Course of the corticospinal tract from one hemisphere, and three routes from motor cortex to a motor neuron.

Schematic, seen from behind, not to scale. Shares of crossed and uncrossed axons: about 90 % and 10 %
(Wikipedia, Corticospinal tract). Routes after Isa et al. 2013, doi 10.3389/fneur.2013.00191.
Used by content/neuroscience/motor-systems/motor-cortex-and-descending-pathways.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/motor-systems/motor-cortex-and-descending-pathways.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 410
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra="", fill="none"):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


B = ' font-weight="bold" font-size="12"'
DASH = ' stroke-dasharray="6 4"'
text(10, 18, "One tract, seen from behind", extra=B)
# brain and cord outline, midline x = 150
path("M150 44C120 26 40 40 34 92C30 128 78 142 116 140L122 176Q104 196 122 214L130 250V376H170V250L178 214Q196 196 178 176L184 140C222 142 270 128 266 92C260 40 180 26 150 44Z", "#8b8378", 1.2, "", "#f4efe6")
path("M150 44V376", "#8b8378", 1, ' stroke-dasharray="2 4"')
text(24, 50, "left", "middle")
text(276, 50, "right", "middle")
# crossed fibres
path("M92 52C100 96 128 104 130 140V222L138 236L162 268V318H176", BLUE, 3)
# uncrossed fibres
path("M100 50C108 92 136 100 138 140V222L143 240V338L157 346", OCHRE, 2.2, DASH)
o.append(f'<path d="M92 40l9 15h-18z" fill="{BLUE}"/>')
# motor neurons in the cord and nerve to the hand
path("M176 318H212", RED, 2.4)
text(216, 322, "to the right hand", c=RED)
for y, s in ((104, "internal capsule"), (160, "midbrain: cerebral peduncle"), (197, "pons"), (232, "medulla: pyramid"), (262, "crossing of the pyramids")):
    x = 274 if y == 104 else 212
    text(x, y + 4, s)
    path(f"M{x - 4} {y}H{ {104: 122, 160: 142, 197: 142, 232: 142, 262: 164}[y]}", "#8b8378", 1)
text(216, 290, "about 90 %: lateral tract", c=BLUE)
path("M212 286H166", BLUE, 1)
text(216, 354, "about 10 %: anterior tract", c=OCHRE)
path("M212 350H160", OCHRE, 1)
text(10, 398, "Blue solid: crosses in the medulla. Ochre dashed: crosses, if at all, in the cord.")
# right: three routes
text(420, 18, "Three routes to a motor neuron", extra=B)
o.append(f'<rect x="420" y="36" width="250" height="24" rx="6" fill="#f4efe6" stroke="{INK}"/>')
text(545, 52, "motor cortex, layer V", "middle")


def arrow(x, y, c):
    path(f"M{x - 6} {y - 7}L{x} {y}L{x + 6} {y - 7}", c)


def node(x, y, s, c, sub):
    o.append(f'<circle cx="{x}" cy="{y}" r="11" fill="white" stroke="{c}" stroke-width="2.2"/>')
    text(x, y + 4, s, "middle", c)
    text(x + 16, y + 4, sub, c=c)


path("M450 60V302", BLUE, 3)
arrow(450, 303, BLUE)
path("M520 60V238M520 262C520 284 482 280 466 304", GREEN, 2.4)
arrow(520, 238, GREEN)
path("M466 295V305H476", GREEN)
path("M600 60V130M600 154V270C600 300 520 306 472 314", RED, 2.4)
arrow(600, 130, RED)
path("M479 306L470 314L481 320", RED)
node(520, 250, "I", GREEN, "")
node(600, 142, "R", RED, "")
text(616, 139, "brainstem", c=RED)
text(616, 153, "neuron", c=RED)
text(536, 247, "neuron in", c=GREEN)
text(536, 260, "the cord", c=GREEN)
o.append(f'<circle cx="453" cy="318" r="14" fill="white" stroke="{INK}" stroke-width="2.4"/>')
text(453, 322, "M", "middle")
text(474, 338, "motor neuron")
path("M453 332V356", INK, 2.4)
text(453, 372, "muscle", "middle")
text(456, 90, "1 direct", c=BLUE)
text(526, 90, "2 cord", c=GREEN)
text(606, 90, "3 brainstem", c=RED)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
