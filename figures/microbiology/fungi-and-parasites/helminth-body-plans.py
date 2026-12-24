"""Body plans of nematodes, cestodes and trematodes, each with one life cycle.

Schematic, not to scale. Rounded blue boxes: human host. Green boxes: another animal host.
Dashed ochre boxes: soil or water. Used by content/microbiology/fungi-and-parasites/helminths.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/fungi-and-parasites/helminth-body-plans.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 530
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">',
       f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>']


def path(d, color=INK, w=1.6, extra="", fill="none"):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


STYLE = {"human": (BLUE, ""), "animal": (GREEN, ""), "outside": (OCHRE, ' stroke-dasharray="5 4"')}


def stage(x, y, w, kind, head, lines):
    color, dash = STYLE[kind]
    h = 70
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{color}" fill-opacity="0.07" '
               f'stroke="{color}" stroke-width="1.6"{dash}/>')
    text(x + w // 2, y + 17, head, extra=f' font-weight="bold" fill="{color}"')
    for i, s in enumerate(lines):
        text(x + w // 2, y + 34 + 14 * i, s)


def arrow(d):
    path(d, INK, 1.6, ' marker-end="url(#a)"')


def title(y, a, b):
    out.append(f'<text x="18" y="{y}" font-size="13"><tspan font-weight="bold">{a}</tspan> <tspan font-style="italic">{b}</tspan></text>')


# --- nematode ---
title(24, "Nematode (roundworm):", "Ascaris lumbricoides")
path("M22 84Q40 56 80 72T150 74Q184 66 196 84Q184 94 150 92T80 92Q42 90 22 84Z", INK, 2, "", "#fff")
path("M24 84Q50 74 84 82T150 83T186 82", RED, 3)
text(26, 60, "mouth")
text(186, 60, "anus")
path("M26 64L24 80M184 64L186 78", INK, 0.8)
text(110, 122, "round in section, complete")
text(110, 136, "gut, body cavity, two sexes")
stage(240, 50, 140, "human", "human", ["adults in intestine,", "eggs in faeces"])
stage(410, 50, 110, "outside", "soil", ["larva develops", "inside the egg"])
stage(550, 50, 152, "human", "same or new human", ["swallowed; larva passes", "liver, lungs, throat, gut"])
arrow("M382 85H408")
arrow("M522 85H548")
path("M626 122V142H310V126", INK, 1.6, ' marker-end="url(#a)"')
text(468, 157, "larva becomes an adult")
path("M16 170H704", INK, 0.6, ' stroke-dasharray="4 4"')

# --- cestode ---
title(192, "Cestode (tapeworm):", "Taenia solium")
out.append(f'<circle cx="30" cy="246" r="10" fill="#fff" stroke="{INK}" stroke-width="2"/>')
path("M26 242h0M34 242h0M26 250h0M34 250h0", RED, 5)
path("M40 246h12", INK, 5)
x = 52
for k in range(9):
    w, h = 9 + 2 * k, 8 + 3 * k
    out.append(f'<rect x="{x}" y="{246 - h // 2}" width="{w}" height="{h}" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    if k > 5:
        path("".join(f"M{x + 5 + 5 * j} {246 + 6 * i}h0" for j in range((w - 4) // 5) for i in (-1, 0, 1)), OCHRE, 3)
    x += w
text(36, 224, "scolex")
text(172, 222, "ripe segments")
text(110, 290, "flat chain of segments, no gut,")
text(110, 304, "both sexes in each segment")
stage(240, 216, 140, "human", "human", ["adult in intestine,", "eggs in faeces"])
stage(410, 216, 110, "animal", "pig", ["swallows eggs;", "cysts in muscle"])
stage(550, 216, 152, "human", "human eats pork", ["undercooked: the cyst", "opens in the intestine"])
arrow("M382 251H408")
arrow("M522 251H548")
path("M626 288V304H310V292", INK, 1.6, ' marker-end="url(#a)"')
text(468, 319, "cyst becomes an adult")
path("M16 340H704", INK, 0.6, ' stroke-dasharray="4 4"')

# --- trematode ---
title(362, "Trematode (fluke):", "Schistosoma mansoni")
path("M34 418Q40 398 78 400Q132 396 182 418Q132 442 78 436Q40 438 34 418Z", INK, 2, "", "#fff")
out.append(f'<circle cx="44" cy="418" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>'
           f'<circle cx="80" cy="418" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
path("M50 418H60M60 418Q66 404 92 408H146M60 418Q66 432 92 428H146", RED, 3)
text(44, 388, "oral sucker")
text(132, 388, "ventral sucker")
path("M44 392V410M122 392L86 411", INK, 0.8)
text(110, 462, "general plan: flat, unsegmented,")
text(110, 476, "gut with one opening. Schistosomes")
text(110, 490, "are slender and have two sexes")
stage(240, 386, 140, "human", "human", ["pairs in gut veins,", "eggs in faeces"])
stage(410, 386, 110, "animal", "water snail", ["hatched larva", "multiplies in it"])
stage(550, 386, 152, "outside", "fresh water", ["thousands of", "free-swimming larvae"])
arrow("M382 421H408")
arrow("M522 421H548")
path("M626 458V478H310V462", INK, 1.6, ' marker-end="url(#a)"')
text(468, 493, "larvae enter through the skin")

out.append(f'<text x="18" y="522">Boxes: <tspan fill="{BLUE}" font-weight="bold">solid blue</tspan> human host, '
           f'<tspan fill="{GREEN}" font-weight="bold">solid green</tspan> animal host, '
           f'<tspan fill="{OCHRE}" font-weight="bold">dashed</tspan> soil or water. Not to scale.</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
