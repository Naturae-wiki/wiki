"""ABO sugars, red cell compatibility, and antigen spacing on the red cell.

Used by content/immunology/transplant-immunology/abo-blood-group-antigens.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/transplant-immunology/abo-antigens-and-compatibility.py
"""
from math import sqrt
from pathlib import Path

W, H = 690, 470
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{x}" y="{y}"{a}{f}{b}>{s}</text>')


def raw(s):
    o.append(s)


def chain(x, name, extra):
    """Sugar chain rising from the membrane at y = 190."""
    raw(f'<path d="M{x} 190V108" stroke="{INK}" stroke-width="2"/>')
    raw(f'<path d="M{x} 118H{x - 32}" stroke="{INK}" stroke-width="2"/>')
    raw(f'<rect x="{x - 9}" y="146" width="18" height="18" fill="#ddd6c8" stroke="{INK}"/>')
    raw(f'<circle cx="{x}" cy="118" r="10" fill="#f3ead9" stroke="{INK}" stroke-width="1.5"/>')
    raw(f'<path d="M{x - 43} 127L{x - 32} 108L{x - 21} 127Z" fill="{GREEN}"/>')
    if extra:
        raw(f'<path d="M{x} 108V88" stroke="{INK}" stroke-width="2"/>')
    if extra == "A":
        raw(f'<rect x="{x - 10}" y="68" width="20" height="20" fill="{RED}"/>')
    if extra == "B":
        raw(f'<circle cx="{x}" cy="78" r="10" fill="{BLUE}"/>')
    text(x, 46, name, "middle", bold=True)


text(20, 20, "The last sugar decides the group", bold=True)
chain(90, "O: H antigen", "")
chain(220, "A antigen", "A")
chain(350, "B antigen", "B")
raw(f'<path d="M30 191H400" stroke="{OCHRE}" stroke-width="6"/>')
text(215, 212, "red cell membrane", "middle")
raw(f'<path d="M440 98L450 80L460 98Z" fill="{GREEN}"/>')
text(470, 95, "fucose: completes H")
raw(f'<circle cx="450" cy="120" r="9" fill="#f3ead9" stroke="{INK}"/>')
text(470, 124, "galactose of the chain")
raw(f'<rect x="441" y="136" width="18" height="18" fill="{RED}"/>')
text(470, 150, "N-acetylgalactosamine")
raw(f'<circle cx="450" cy="171" r="9" fill="{BLUE}"/>')
text(470, 175, "extra galactose")
raw(f'<rect x="441" y="187" width="18" height="18" fill="#ddd6c8" stroke="{INK}"/>')
text(470, 201, "N-acetylglucosamine of the chain")
text(441, 62, "Group AB carries both A and B.")

# compatibility grid
text(20, 246, "Red cells: who can receive whose?", bold=True)
groups = ["O", "A", "B", "AB"]
ags = {"O": "", "A": "A", "B": "B", "AB": "AB"}
x0, y0, cw, ch = 150, 288, 46, 32
text(x0 + 2 * cw, y0 - 24, "donor red cells", "middle")
for j, d in enumerate(groups):
    text(x0 + j * cw + cw // 2, y0 - 7, d, "middle", bold=True)
for i, r in enumerate(groups):
    y = y0 + i * ch
    anti = " + ".join("anti-" + a for a in "AB" if a not in ags[r]) or "neither"
    text(20, y + 14, r, bold=True)
    text(20, y + 27, anti)
    for j, d in enumerate(groups):
        ok = all(a in ags[r] for a in ags[d])
        x = x0 + j * cw
        raw(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{"#e6ecdd" if ok else "#ecdcd8"}" stroke="{INK}"/>')
        cx, cy = x + cw // 2, y + ch // 2
        if ok:
            raw(f'<path d="M{cx - 7} {cy}l5 6l9 -12" fill="none" stroke="{GREEN}" stroke-width="3"/>')
        else:
            raw(f'<path d="M{cx - 6} {cy - 6}l12 12m0 -12l-12 12" stroke="{RED}" stroke-width="3"/>')
text(20, y0 + 4 * ch + 20, "Row: recipient and the antibodies in the plasma.")
text(20, y0 + 4 * ch + 36, "Tick: no ABO reaction. Cross: ABO antibody binds.")

# spacing panels, 1 px = 1 nm
text(385, 246, "Room between antigens (same scale)", bold=True)
AREA = 140e6  # nm^2


def panel(x, n, c, name, l2):
    s = sqrt(AREA / n)
    raw(f'<rect x="{x}" y="278" width="136" height="136" fill="none" stroke="{INK}"/>')
    d = ""
    cx, cy = x + 68, 346
    k = int(66 // s) + 1
    for a in range(-k, k + 1):
        for b in range(-k, k + 1):
            px, py = cx + a * s, cy + b * s
            if x + 3 < px < x + 133 and 281 < py < 411:
                d += f"M{round(px)} {round(py)}h0"
    raw(f'<path d="{d}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')
    raw(f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    text(x + 68, 270, name, "middle", bold=True)
    text(x + 68, 430, l2 + f"{s:.0f} nm", "middle")
    print(name, s)


panel(385, 1_000_000, RED, "A or B", "spacing ")
panel(537, 20_000, BLUE, "D", "spacing ")
text(385, 450, "Dashed circle: 30 nm, the most that two IgG")
text(385, 465, "can be apart and still hold one C1q.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
