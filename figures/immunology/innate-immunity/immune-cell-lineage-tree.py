"""Simplified family tree of the immune cells, from the haematopoietic stem cell.

Two classical branches (myeloid, lymphoid); every leaf is tagged as innate (I) or adaptive (A).
Real development is a continuum and some tissue macrophages have an embryonic origin.
Used by content/immunology/innate-immunity/immune-cell-lineages.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/immune-cell-lineage-tree.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 490
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def box(x, y, w, h, c, a, b=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="0.13" stroke="{c}" stroke-width="1.6"/>')
    text(x + w // 2, y + (19 if b else h // 2 + 4), a, 'text-anchor="middle" font-weight="bold"')
    if b:
        text(x + w // 2, y + 35, b, 'text-anchor="middle" font-size="11"')


def link(d):
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.3"/>')


box(10, 225, 118, 44, INK, "Stem cell", "bone marrow")
box(165, 130, 118, 44, OCHRE, "Myeloid", "progenitor")
box(165, 372, 118, 44, BLUE, "Lymphoid", "progenitor")
link("M128 247H146M146 152V394M146 152H165M146 394H165")

LEAVES = [  # y, colour, tag, name, note
    (22, OCHRE, "", "Red cells, platelets", "not immune cells proper"),
    (62, OCHRE, "I", "Neutrophil", "granules; engulfs microbes"),
    (102, OCHRE, "I", "Eosinophil", "granules; attacks large parasites"),
    (142, OCHRE, "I", "Basophil", "granules; histamine, in blood"),
    (182, OCHRE, "I", "Mast cell", "granules; matures in tissues"),
    (222, OCHRE, "I", "Monocyte", "in tissue becomes a macrophage"),
    (262, OCHRE, "I", "Dendritic cell", "shows antigen to T cells"),
    (330, BLUE, "I", "NK and other ILCs", "no antigen-specific receptor"),
    (380, BLUE, "A", "T cell", "matures in the thymus"),
    (430, BLUE, "A", "B cell", "matures into plasma cells"),
]
X = 325
for lo, hi, y in ((22, 262, 152), (330, 430, 394)):
    link(f"M283 {y}H304M304 {lo}V{hi}")
for y, c, tag, name, note in LEAVES:
    link(f"M304 {y}H{X}")
    o.append(f'<circle cx="{X + 11}" cy="{y}" r="11" fill="{c}" fill-opacity="0.2" stroke="{c}" stroke-width="1.6"/>')
    if tag:
        text(X + 11, y + 4, tag, 'text-anchor="middle" font-weight="bold"')
    text(X + 30, y + 4, name, 'font-weight="bold"')
    text(X + 168, y + 4, note, 'font-size="11"')
text(20, 465, "I = innate cell; A = adaptive cell, with a receptor of its own for one antigen", 'font-size="12"')
text(20, 482, "Upper branch (ochre): myeloid. Lower branch (blue): lymphoid. ILC = innate lymphoid cell.", 'font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
