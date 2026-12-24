"""Open, closed and isolated thermodynamic systems, told apart by what their walls let through.

Each panel shows a system and its boundary. On the left of each system an arrow for matter,
on the right an arrow for energy (heat and work): a double-headed arrow through the wall when
the wall lets it pass, an arrow stopped at the wall and crossed out when it does not.
The three cases are the rows of the table in the page.
Used by content/thermodynamics/temperature-and-heat/thermodynamic-systems-and-states.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/system-types.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 250
TOP, BOTTOM, HALF = 78, 168, 52      # pixel rows of the system's box and its half-width
# name, what the wall is, does matter cross, does energy cross
SYSTEMS = [("open", "no wall", True, True),
           ("closed", "impermeable, diathermal wall", False, True),
           ("isolated", "impermeable, adiabatic, rigid wall", False, False)]


def crossing(x_wall, y, side, passes, color, dashes):
    """Arrow across the wall at x_wall (side = -1 left wall, +1 right wall), or stopped at it."""
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out_x, in_x = x_wall + side * 44, x_wall - side * 30
    if passes:
        d = (f"M{out_x} {y}H{in_x}M{out_x - side * 7} {y - 4}L{out_x} {y}l{-side * 7} 4"
             f"M{in_x + side * 7} {y - 4}L{in_x} {y}l{side * 7} 4")
        return f'<path d="{d}" stroke="{color}" stroke-width="2"{style}/>'
    tip, mid = x_wall + side * 6, x_wall + side * 28
    d = f"M{out_x} {y}H{tip}M{tip + side * 7} {y - 4}L{tip} {y}l{side * 7} 4"
    cross = f"M{mid - 5} {y - 7}l10 14m0 -14l-10 14"
    return (f'<path d="{d}" stroke="{color}" stroke-width="2"{style}/>'
            f'<path d="{cross}" stroke="{INK}" stroke-width="2"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       '<g fill="none">']
centres = [W * (2 * i + 1) // (2 * len(SYSTEMS)) for i in range(len(SYSTEMS))]
for cx, (name, wall, matter, energy) in zip(centres, SYSTEMS):
    box = f'x="{cx - HALF}" y="{TOP}" width="{2 * HALF}" height="{BOTTOM - TOP}"'
    if matter:                       # an imaginary boundary: dashed
        out.append(f'<rect {box} stroke="{INK}" stroke-dasharray="5 4"/>')
    elif energy:                     # a thin wall that conducts heat
        out.append(f'<rect {box} stroke="{INK}" stroke-width="2"/>')
    else:                            # a thick insulating wall: two lines
        out.append(f'<rect {box} stroke="{INK}" stroke-width="2"/>')
        out.append(f'<rect x="{cx - HALF - 6}" y="{TOP - 6}" width="{2 * HALF + 12}" '
                   f'height="{BOTTOM - TOP + 12}" stroke="{INK}" stroke-width="2"/>')
    shift = 0 if matter or energy else 6
    out.append(crossing(cx - HALF - shift, 102, -1, matter, BLUE, ""))
    out.append(crossing(cx + HALF + shift, 144, 1, energy, RED, "6 3"))
# legend
out.append(f'<path d="M150 228h34" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M330 228h34" stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"/>')
out.append("</g>")

out.append('<g text-anchor="middle">')
for cx, (name, wall, matter, energy) in zip(centres, SYSTEMS):
    out.append(f'<text x="{cx}" y="22" font-size="14" font-weight="bold">{name} system</text>')
    out.append(f'<text x="{cx}" y="42" font-size="11">{wall}</text>')
    out.append(f'<text x="{cx}" y="{(TOP + BOTTOM) // 2 + 4}">system</text>')
    lets = [w for w, ok in (("matter", matter), ("energy", energy)) if ok]
    out.append(f'<text x="{cx}" y="198">lets through: {" and ".join(lets) or "nothing"}</text>')
out.append("</g>")
out.append('<text x="190" y="232">matter</text>')
out.append('<text x="370" y="232">energy (heat and work)</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
