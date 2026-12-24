"""The parts of a multipolar neuron, and four neuron shapes compared.

Top: dendrites (blue, tapering branches with spines), cell body (ochre), axon (red) with its
initial segment, myelin and terminals; the arrow gives the usual direction of signals.
Bottom: unipolar-type (pseudounipolar), bipolar, multipolar and anaxonic shapes, same colours.
Schematic, not to scale: a real axon can be thousands of times longer than the cell body.
Used by content/neuroscience/neurons-and-synapses/neuron-structure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/neurons-and-synapses/neuron-parts-and-shapes.py
"""
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
W, H = 680, 440
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       'stroke-linecap="round" stroke-linejoin="round">']


def path(d, col, w, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def soma(x, y, r):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F0DDBB" stroke="{OCHRE}" stroke-width="2"/>')
    out.append(f'<circle cx="{x}" cy="{y}" r="{r * 2 // 5}" fill="{OCHRE}"/>')


# ---- large multipolar neuron, cell body at (170, 130)
path("M152 112L112 76M158 104L146 62M150 128L92 124M152 146L108 178M162 154L150 200", BLUE, 6)
path("M112 76L78 66M112 76L100 48M146 62L126 40M146 62L160 38M92 124L56 108M92 124L58 140"
     "M108 178L72 184M108 178L98 206M150 200L132 220M150 200L166 220", BLUE, 3)
# spines on two branches
path("M84 68l2 -7M94 71l2 -7M74 116l3 -7M65 112l3 -7M84 182l-1 7M95 180l1 7", BLUE, 2)
path("M190 130L212 130", RED, 9)
path("M206 130H560", RED, 3)
for x in range(250, 510, 62):                                       # myelin segments
    out.append(f'<rect x="{x}" y="122" width="52" height="16" rx="7" fill="#fff" stroke="{INK}"/>')
path("M256 130H552", RED, 3, ' stroke-dasharray="40 22"')
path("M560 130L596 96M560 130H602M560 130L596 164", RED, 3)
for x, y in ((600, 92), (608, 130), (600, 168)):
    out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{RED}"/>')
soma(170, 130, 25)

path("M205 88V118M228 160V138M369 98V128M407 160V140", INK, 1)       # leader lines
path("M184 176L176 157", INK, 1)
text(100, 30, "dendrites (input)", extra=f' fill="{BLUE}"')
text(36, 88, "spines", extra=f' fill="{BLUE}"')
text(196, 190, "cell body", "start", f' fill="{OCHRE}"')
text(196, 82, "axon hillock", "start")
text(214, 174, "initial segment", "start")
text(369, 92, "node of Ranvier")
text(407, 174, "myelin sheath")
text(612, 72, "axon terminals", extra=f' fill="{RED}"')
text(612, 58, "(output)", extra=f' fill="{RED}"')
path("M330 208H520M512 203L520 208L512 213", INK, 1.5)
text(425, 228, "usual direction of signals along the axon", extra=f' fill="{RED}"')
path("M20 246H660", INK, .6)

# ---- four shapes, cell bodies on the row y = 330
Y = 330
# pseudounipolar: one stalk that splits in two
path(f"M90 {Y - 12}V{Y + 40}M30 {Y + 40}H150", RED, 3)
path(f"M30 {Y + 40}L18 {Y + 30}M30 {Y + 40}L18 {Y + 50}", BLUE, 3)
out.append(f'<circle cx="152" cy="{Y + 40}" r="5" fill="{RED}"/>')
soma(90, Y - 20, 15)
# bipolar
path(f"M250 {Y}H214M214 {Y}L200 {Y - 14}M214 {Y}L200 {Y + 14}", BLUE, 3)
path(f"M250 {Y}H302", RED, 3)
out.append(f'<circle cx="304" cy="{Y}" r="5" fill="{RED}"/>')
soma(250, Y, 15)
# multipolar
path(f"M420 {Y}L388 {Y - 30}M420 {Y}L384 {Y + 4}M420 {Y}L392 {Y + 34}M420 {Y}L422 {Y - 38}", BLUE, 3)
path(f"M420 {Y}H484", RED, 3)
out.append(f'<circle cx="486" cy="{Y}" r="5" fill="{RED}"/>')
soma(420, Y, 15)
# anaxonic: similar processes on every side
path(f"M590 {Y}L556 {Y - 26}M590 {Y}L550 {Y + 10}M590 {Y}L574 {Y + 38}M590 {Y}L626 {Y - 24}"
     f"M590 {Y}L630 {Y + 12}M590 {Y}L604 {Y + 38}M590 {Y}L592 {Y - 38}", INK, 3)
soma(590, Y, 15)
for x, name, note in ((90, "pseudounipolar", "one process, then two"),
                      (252, "bipolar", "one axon, one dendrite"),
                      (425, "multipolar", "one axon, many dendrites"),
                      (590, "anaxonic", "no distinct axon")):
    text(x, 402, name, extra=' font-weight="bold"')
    text(x, 420, note, extra=' font-size="11"')
text(20, 266, "Shapes", "start", ' font-weight="bold"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
