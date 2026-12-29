"""Schematic cross-sections of the three stages of a hypervelocity impact: contact and
compression (projectile, hemispherical shock front), excavation (growing transient cavity,
excavation flow lines, ejecta curtain) and modification (rim collapse, breccia lens, final
crater wider and shallower than the transient one). Not to scale.
Used by planetary-science/surfaces-and-impacts/impact-cratering-mechanics."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

d = Diagram(900, 330)
G = 150  # ground level
panels = [(20, "1. Contact and compression"), (320, "2. Excavation"), (620, "3. Modification")]
for x0, title in panels:
    d.lines.insert(0, f'<rect x="{x0}" y="{G}" width="260" height="130" fill="{PALE["ochre"]}"/>')
    d.line([(x0, G), (x0 + 260, G)], lw=2)
    d.text(x0 + 130, 22, title, size=15, bold=True)

# panel 1
cx = 150
d.node(cx, G - 14, "", r=14, fill=GREY)
d.text(cx + 20, G - 40, "projectile", size=12, anchor="start")
d.text(cx + 20, G - 22, "km/s speeds", size=12, anchor="start")
d.line([(cx - 40, G - 70), (cx - 12, G - 26)], arrow=True)
pts = [(cx + 55 * math.cos(a), G + 55 * math.sin(a)) for a in [i * math.pi / 20 for i in range(21)]]
d.line(pts, color=RED, lw=2, dash="6 4")
d.text(cx, G + 80, "shock front", size=13, color=RED)
d.text(cx, G + 105, "melt and vapour near contact", size=12)

# panel 2
cx = 450
cav = [(cx + 80 * math.cos(a), G + 60 * math.sin(a)) for a in [i * math.pi / 20 for i in range(21)]]
d.lines.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in cav) + ' Z" fill="#ffffff"/>')
d.line(cav, color=INK, lw=2)
for s in (-1, 1):
    d.line([(cx + s * 80, G), (cx + s * 120, G - 70)], color=OCHRE, lw=3)
    d.line([(cx + s * 30, G + 85), (cx + s * 85, G + 62), (cx + s * 105, G + 20)], color=BLUE, lw=1.5, arrow=True)
d.text(cx, G - 95, "ejecta curtain", size=13)
d.text(cx, G + 22, "transient cavity", size=13)
d.text(cx, G + 112, "excavation flow (arrows)", size=12, color=BLUE)

# panel 3
cx = 750
fin = [(cx - 105, G - 12), (cx - 90, G - 14), (cx - 70, G + 10), (cx - 40, G + 30), (cx + 40, G + 30),
       (cx + 70, G + 10), (cx + 90, G - 14), (cx + 105, G - 12)]
lens = [(cx - 70, G + 10), (cx - 45, G + 48), (cx, G + 58), (cx + 45, G + 48), (cx + 70, G + 10)]
d.lines.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in fin) + ' Z" fill="#ffffff"/>')
d.line(lens, color=GREY, lw=1.5, dash="4 3")
d.line(fin, lw=2)
d.line([(cx - 130, G - 2), (cx - 105, G - 12)], lw=2)
d.line([(cx + 105, G - 12), (cx + 130, G - 2)], lw=2)
d.text(cx, G + 42, "breccia lens", size=12)
d.text(cx - 92, G - 30, "raised rim", size=12)
d.text(cx + 40, G - 58, "ejecta blanket", size=12)
d.line([(cx + 40, G - 46), (cx + 115, G - 10)], color=INK, lw=1)
d.text(cx, G + 85, "final crater:", size=13)
d.text(cx, G + 105, "wider and shallower", size=12)
d.save(__file__)
