"""Imprinting of chromosome region 15q11-q13: same region, two diseases.

Schematic. Each column shows the two copies of the region in one person, labelled M (inherited from
the mother) and P (from the father). Upper box on each chromosome: the genes read only from the
paternal copy. Lower box: UBE3A, read in brain only from the maternal copy. Filled box with a tick:
expressed; empty box with a cross: silenced; dashed gap: deleted. The verdict under each column is
derived from the state of the boxes by the script.
Used by content/pathology/genetic-and-developmental-disease/non-mendelian-inheritance-in-disease.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/genetic-and-developmental-disease/imprinting-15q.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 370
# each case: heading and list of (parental origin, deleted?)
CASES = [(("Typical", ""), [("M", False), ("P", False)]),
         (("Paternal", "deletion"), [("M", False), ("P", True)]),
         (("Two maternal", "copies (UPD)"), [("M", False), ("M", False)]),
         (("Maternal", "deletion"), [("M", True), ("P", False)])]
CX = (195, 325, 455, 585)
ROWS = [("P", 125, BLUE), ("M", 195, OCHRE)]     # origin that is expressed, top of box, colour


def verdict(copies):
    active = [any(o == want and not d for o, d in copies) for want, _, _ in ROWS]
    if all(active):
        return "both gene sets", "expressed", GREEN
    return ("Angelman", "syndrome", RED) if active[0] else ("Prader–Willi", "syndrome", RED)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<text x="12" y="141">Paternally</text><text x="12" y="157">expressed genes</text>',
       f'<text x="12" y="211"><tspan font-style="italic">UBE3A</tspan> (maternally</text>',
       '<text x="12" y="227">expressed in brain)</text>']
for cx, ((h1, h2), copies) in zip(CX, CASES):
    out.append(f'<g text-anchor="middle"><text x="{cx}" y="24" font-weight="bold">{h1}</text>'
               f'<text x="{cx}" y="40" font-weight="bold">{h2}</text>')
    for k, (origin, deleted) in enumerate(copies):
        x = cx - 26 + 52 * k
        col = OCHRE if origin == "M" else BLUE
        out.append(f'<text x="{x}" y="66" fill="{col}" font-weight="bold">{origin}</text>')
        out.append(f'<rect x="{x - 11}" y="74" width="22" height="196" rx="11" fill="#fff" '
                   f'stroke="{col}" stroke-width="2"/>')
        if deleted:
            out.append(f'<rect x="{x - 15}" y="116" width="30" height="124" fill="#fff"/>'
                       f'<path d="M{x - 11} 116h22M{x - 11} 240h22" stroke="{col}" '
                       f'stroke-width="2"/><path d="M{x} 120v116" stroke="{col}" '
                       'stroke-dasharray="4 4"/>')
            continue
        for want, y, c in ROWS:
            on = origin == want
            out.append(f'<rect x="{x - 16}" y="{y}" width="32" height="36" rx="3" stroke="{c}" '
                       f'stroke-width="2" fill="{c if on else "#fff"}"/>')
            mark = (f"M{x - 7} {y + 18}l5 6l9 -12" if on
                    else f"M{x - 6} {y + 12}l12 12M{x + 6} {y + 12}l-12 12")
            out.append(f'<path d="{mark}" fill="none" stroke="{"#fff" if on else INK}" '
                       'stroke-width="2"/>')
    a, b, c = verdict(copies)
    out.append(f'<text x="{cx}" y="296" fill="{c}" font-weight="bold">{a}</text>'
               f'<text x="{cx}" y="312" fill="{c}" font-weight="bold">{b}</text></g>')
# key
out.append(f'<g stroke-width="2"><rect x="60" y="334" width="20" height="20" rx="3" fill="{INK}"/>'
           '<path d="M65 344l4 5l7 -10" fill="none" stroke="#fff"/>'
           f'<rect x="190" y="334" width="20" height="20" rx="3" fill="#fff" stroke="{INK}"/>'
           f'<path d="M195 339l10 10M205 339l-10 10" stroke="{INK}"/>'
           f'<path d="M370 334v20" stroke="{INK}" stroke-dasharray="4 4"/></g>')
for x, s in ((88, "expressed"), (218, "silenced by imprint"), (380, "deleted"),
             (460, "M maternal, P paternal copy")):
    out.append(f'<text x="{x}" y="348">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
