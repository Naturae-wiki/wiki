"""Divisions of the nervous system as a tree, and the wiring that separates somatic from autonomic.

Left: central and peripheral nervous systems; afferent and efferent sides; somatic, sympathetic,
parasympathetic and enteric parts. Right: number of neurons between the central nervous system and
the effector: one in the somatic motor pathway, two in the autonomic ones, meeting in a ganglion
that classically lies near the cord (sympathetic) or near or in the organ (parasympathetic).
Used by content/anatomy/nervous-and-endocrine-systems/nervous-system-divisions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/nervous-and-endocrine-systems/nervous-system-divisions.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 392
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def box(x, y, w, lines, col, h=38):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{col}" '
               f'fill-opacity=".14" stroke="{col}" stroke-width="1.5"/>')
    y0 = y + h // 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, extra=' font-weight="bold"' if i == 0 else ' font-size="11"')


# ---- tree
out.append(f'<path d="M180 48V62M80 76V62H270V76M270 118V132M204 146V132H334V146M334 188V204'
           f'M150 218V204H334V218M320 260V280M62 300V280H338V300M200 280V300" fill="none" stroke="{INK}"/>')
box(105, 10, 150, ["nervous system"], INK)
box(10, 76, 140, ["central (CNS)", "brain, spinal cord"], BLUE, 42)
box(190, 76, 160, ["peripheral (PNS)", "nerves, ganglia"], INK, 42)
box(148, 146, 112, ["afferent", "sensory"], OCHRE, 42)
box(278, 146, 112, ["efferent", "motor"], RED, 42)
box(90, 218, 120, ["somatic", "skeletal muscle"], RED, 42)
box(236, 218, 158, ["autonomic", "organs, vessels, glands"], GREEN, 42)
box(6, 300, 112, ["sympathetic", "thoracolumbar"], GREEN, 42)
box(126, 300, 144, ["parasympathetic", "cranial and sacral"], BLUE, 42)
box(280, 300, 114, ["enteric", "gut wall"], OCHRE, 42)

# ---- wiring
out.append(f'<path d="M409 10V390" stroke="{INK}" stroke-width=".6"/>')
text(545, 24, "neurons from CNS to effector", extra=' font-weight="bold"')
rows = [(80, "somatic: one neuron", "skeletal muscle", RED, None),
        (190, "sympathetic: two neurons", "gland, vessel, heart", GREEN, 500),
        (300, "parasympathetic: two neurons", "gland, gut, heart", BLUE, 590)]
out.append(f'<rect x="424" y="46" width="34" height="320" rx="6" fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}"/>')
text(441, 382, "CNS", extra=f' fill="{BLUE}"')
for y, name, eff, col, gx in rows:
    text(466, y - 20, name, "start", f' fill="{col}"')
    out.append(f'<circle cx="441" cy="{y}" r="7" fill="{col}"/>')
    if gx is None:
        out.append(f'<path d="M448 {y}H628" stroke="{col}" stroke-width="2.5"/>')
    else:
        out.append(f'<path d="M448 {y}H{gx - 8}" stroke="{col}" stroke-width="2.5"/>')
        out.append(f'<path d="M{gx} {y}H628" stroke="{col}" stroke-width="2.5" stroke-dasharray="6 4"/>')
        out.append(f'<circle cx="{gx}" cy="{y}" r="13" fill="#fff" stroke="{INK}"/>')
        out.append(f'<circle cx="{gx + 2}" cy="{y}" r="6" fill="{col}"/>')
        text(gx, y + 28, "ganglion", extra=' font-size="11"')
    out.append(f'<rect x="628" y="{y - 13}" width="34" height="26" rx="4" fill="{OCHRE}" fill-opacity=".3" stroke="{INK}"/>')
    text(668, y + (44 if gx == 590 else 28), eff, "end", ' font-size="11"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
