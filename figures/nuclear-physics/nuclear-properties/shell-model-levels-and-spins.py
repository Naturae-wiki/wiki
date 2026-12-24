"""Single-particle levels of the nuclear shell model up to 50, and three ground-state spins.

The levels are drawn in the usual order with spin-orbit splitting (schematic, not to scale):
each line is labelled n l j, with its parity (-1)^l, its capacity 2j + 1 and the running
total; wider gaps mark the magic numbers 2, 8, 20, 28 and 50. Arrows point to the level that
fixes the ground-state spin and parity of three odd-A nuclei:
O-17 (ninth neutron in 1d5/2: 5/2+), N-15 (a proton missing from 1p1/2: 1/2-) and
Ca-41 (21st neutron in 1f7/2: 7/2-).
Used by content/nuclear-physics/nuclear-properties/nuclear-spin.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/nuclear-properties/shell-model-levels-and-spins.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


# (label, l, 2j) in filling order; a wider gap follows each magic number
LEVELS = [("1s1/2", 0, 1), ("1p3/2", 1, 3), ("1p1/2", 1, 1), ("1d5/2", 2, 5), ("2s1/2", 0, 1),
          ("1d3/2", 2, 3), ("1f7/2", 3, 7), ("2p3/2", 1, 3), ("1f5/2", 3, 5), ("2p1/2", 1, 1),
          ("1g9/2", 4, 9)]
MAGIC = {2, 8, 20, 28, 50}
x0, x1 = 170, 330
y = 370
total = 0
ypos = {}
text(250, 24, "single-particle levels (schematic)", size=13)
for name, l, twoj in LEVELS:
    total += twoj + 1
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="2"/>')
    parity = "+" if l % 2 == 0 else "\u2212"
    text(x0 - 8, y + 4, f"{name}  ({parity})", anchor="end")
    text(x1 + 8, y + 4, f"{twoj + 1}", anchor="start")
    text(x1 + 40, y + 4, f"{total}", BLUE if total in MAGIC else INK, 12 if total not in MAGIC else 13,
         "start", ' font-weight="bold"' if total in MAGIC else "")
    ypos[name] = y
    y -= 44 if total in MAGIC else 20
text(x1 + 8, 52, "2j+1", size=11, anchor="start")
text(x1 + 40, 52, "total", size=11, anchor="start")
text(x0 - 8, 52, "level (parity)", size=11, anchor="end")

# examples on the right
ex = [("1d5/2", "O-17: 9th neutron here", "ground state 5/2+", RED, None),
      ("1p1/2", "N-15: one proton missing here", "ground state 1/2\u2212", GREEN, "5 3"),
      ("1f7/2", "Ca-41: 21st neutron here", "ground state 7/2\u2212", OCHRE, "2 3")]
for name, l1, l2, colour, dash in ex:
    yy = ypos[name]
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{x1 + 75}" y1="{yy}" x2="{x1 + 140}" y2="{yy}" stroke="{colour}" stroke-width="2"{da}/>')
    out.append(f'<path d="M {x1 + 75} {yy} L {x1 + 84} {yy - 4} L {x1 + 84} {yy + 4} Z" fill="{colour}"/>')
    text(x1 + 148, yy, l1, colour, 12, "start")
    text(x1 + 148, yy + 15, l2, colour, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
