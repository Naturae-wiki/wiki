"""The glial cells and what each touches (schematic, not to scale).

Left, central nervous system: an astrocyte with end-feet on a capillary and a process at
the neuron, one oligodendrocyte myelinating two axons, a branched microglial cell.
Right, peripheral nervous system: a row of Schwann cells, one per myelin segment, and a
cross-section of a Remak bundle, one Schwann cell holding several thin axons.
Used by content/neuroscience/neurons-and-synapses/glial-cells.md
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, END = 'text-anchor="middle"', 'text-anchor="end"'


def svg(w, h):
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    for k, c in (("r", RED), ("b", BLUE), ("g", GREEN), ("o", OCHRE), ("i", INK)):
        o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def arrow(d, k="i", w=1.8, a=""):
    path(d, {"r": RED, "b": BLUE, "g": GREEN, "o": OCHRE, "i": INK}[k], w, f'marker-end="url(#{k})" {a}')


def line(pts, c, w=2.4, a=""):
    o.append(f'<polyline points="{" ".join(f"{round(x)},{round(y)}" for x, y in pts)}" fill="none" '
             f'stroke="{c}" stroke-width="{w}" {a}/>')


o = []
svg(680, 400)
BOLD = ' font-weight="bold"'
nuc = lambda x, y, c, rx=6, ry=5: o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>')
path("M452 10V390", INK, 1, 'stroke-dasharray="3 4"')
text(222, 18, "central nervous system", MID + BOLD)
text(566, 18, "peripheral nervous system", MID + BOLD)
# capillary
o.append(f'<path d="M18 44H52V386H18Z" fill="{RED}" fill-opacity=".2" stroke="{RED}" stroke-width="2.5"/>')
text(0, 0, "blood capillary", f'{MID} transform="translate(39 130) rotate(-90)" fill="{RED}"')
# neuron
for d in ("M150 96L120 62M134 78L112 80", "M160 92L164 52M163 66L182 50", "M146 112L112 118M128 115L108 134"):
    path(d, INK, 4, 'stroke-linecap="round"')
o.append(f'<path d="M144 92Q162 82 178 94L196 106H440V114H196L178 126Q158 136 146 120Q138 106 144 92Z" fill="white" stroke="{INK}" stroke-width="1.8"/>')
nuc(162, 108, INK, 8, 7)
text(192, 78, "neuron")
path("M150 252H440M150 260H440", INK, 1.8)
text(152, 278, "another axon")
# oligodendrocyte
OL = f'fill="{BLUE}" fill-opacity=".45" stroke="{BLUE}" stroke-width="1.5"'
for x, y in ((216, 110), (330, 110), (216, 256), (330, 256)):
    o.append(f'<rect x="{x}" y="{y - 13}" width="96" height="26" rx="10" {OL}/>')
    path(f"M{x - 6} {y - 4}H{x + 102}M{x - 6} {y + 4}H{x + 102}", INK, 1, 'stroke-dasharray="3 2"')
for x, y in ((264, 123), (378, 123), (264, 243), (378, 243)):
    path(f"M321 183L{x} {y}", BLUE, 4)
o.append(f'<circle cx="321" cy="183" r="17" fill="white" stroke="{BLUE}" stroke-width="3"/>')
nuc(321, 183, BLUE)
text(326, 290, "oligodendrocyte", MID + f' fill="{BLUE}"' + BOLD)
text(326, 306, "myelin on several axons", MID + f' fill="{BLUE}"')
# astrocyte
for d in ("M104 200L58 160", "M104 200L58 200", "M104 200L58 244", "M104 200L138 134", "M104 200L148 212",
          "M104 200L142 244", "M104 200L96 158"):
    path(d, GREEN, 4, 'stroke-linecap="round"')
for y in (160, 200, 244):
    o.append(f'<ellipse cx="57" cy="{y}" rx="5" ry="17" fill="{GREEN}"/>')
o.append(f'<circle cx="104" cy="200" r="15" fill="white" stroke="{GREEN}" stroke-width="3"/>')
nuc(104, 200, GREEN)
text(154, 186, "astrocyte", f'fill="{GREEN}"' + BOLD)
text(154, 202, "feet on vessel,", f'fill="{GREEN}"')
text(154, 218, "tips at neuron", f'fill="{GREEN}"')
# microglia
for d in ("M110 336l-28-16m12 7l-4-16", "M110 336l-30 14m14-7l0 16", "M110 336l30-18m-14 8l0-14", "M110 336l32 14m-16-7l4 14", "M110 336l2-24", "M110 336l-2 26"):
    path(d, OCHRE, 3, 'stroke-linecap="round"')
nuc(110, 336, OCHRE, 11, 8)
text(156, 332, "microglial cell", f'fill="{OCHRE}"' + BOLD)
text(156, 348, "moving branches search the tissue", f'fill="{OCHRE}"')
# Schwann cells
text(566, 50, "Schwann cells", MID + f' fill="{BLUE}"' + BOLD)
text(566, 66, "one for each segment", MID + f' fill="{BLUE}"')
path("M466 104H670M466 112H670", INK, 1.8)
for x in (472, 538, 604):
    o.append(f'<rect x="{x}" y="94" width="58" height="28" rx="10" {OL}/>')
    o.append(f'<ellipse cx="{x + 29}" cy="90" rx="13" ry="7" fill="white" stroke="{BLUE}" stroke-width="2"/>')
    nuc(x + 29, 90, BLUE, 6, 3)
    path(f"M{x - 4} 104h66M{x - 4} 112h66", INK, 1, 'stroke-dasharray="3 2"')
arrow("M534 146V126")
text(534, 162, "gap: node of Ranvier", MID)
# Remak
text(566, 212, "Remak bundle, cut across", MID + f' fill="{BLUE}"' + BOLD)
o.append(f'<circle cx="566" cy="284" r="54" {OL}/>')
for x, y in ((524, 262), (544, 240), (574, 233), (601, 250), (612, 278), (602, 311), (574, 331), (542, 324), (522, 298)):
    o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="white" stroke="{INK}" stroke-width="1.8"/>')
o.append(f'<circle cx="566" cy="284" r="17" fill="white" stroke="{BLUE}" stroke-width="2"/>')
nuc(566, 284, BLUE, 11, 9)
text(566, 360, "one Schwann cell holds several", MID)
text(566, 376, "thin axons, without myelin", MID)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
