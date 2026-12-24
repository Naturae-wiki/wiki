"""Three virion plans, and the replication cycle of an enveloped virus in a host cell.

Schematic, not to scale. Used by content/microbiology/viruses/virus-structure-and-replication.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/viruses/virus-replication-cycle.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 540
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">',
       f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>']


def path(d, color=INK, w=1.6, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def arrow(d):
    path(d, INK, 1.6, ' marker-end="url(#a)"')


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def hexagon(x, y, r, fill="#fff"):
    p = " ".join(f"{x + r * sin(pi * k / 3):.0f},{y - r * cos(pi * k / 3):.0f}" for k in range(6))
    out.append(f'<polygon points="{p}" fill="{fill}" stroke="{BLUE}" stroke-width="{max(1.6, r / 8):.1f}"/>')


def genome(x, y, s):
    path(f"M{x - 2 * s} {y}q{s / 2} {-1.6 * s} {s} 0t{s} 0t{s} 0t{s} 0", RED, 1.8)


def envelope(x, y, r, n=12):
    d = "".join(f"M{x + r * cos(2 * pi * k / n):.0f} {y + r * sin(2 * pi * k / n):.0f}"
                f"L{x + (r + max(5, r / 5)) * cos(2 * pi * k / n):.0f} {y + (r + max(5, r / 5)) * sin(2 * pi * k / n):.0f}"
                for k in range(n))
    path(d, GREEN, 2.4)
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{OCHRE}" stroke-width="{max(2, r / 9):.1f}"/>')


def virion(x, y):
    envelope(x, y, 17, 10)
    hexagon(x, y, 11)
    genome(x, y, 4)


# --- top: three plans ---
text(18, 22, "Three common plans of virion", extra=' font-weight="bold"')
hexagon(90, 88, 38)
genome(90, 90, 11)
text(90, 150, "naked, icosahedral", "middle")
helix = "".join(f'<ellipse cx="{212 + 10 * k}" cy="88" rx="5" ry="16" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
                for k in range(13))
out.append(helix)
path("M200 88h144", RED, 1.8)
text(272, 150, "naked, helical", "middle")
envelope(415, 88, 40, 14)
hexagon(415, 88, 25)
genome(415, 90, 8)
text(415, 150, "enveloped", "middle")
for i, (c, s) in enumerate([(RED, "genome (DNA or RNA)"), (BLUE, "capsid (protein)"),
                            (OCHRE, "envelope (lipid membrane)"), (GREEN, "envelope proteins (spikes)")]):
    y = 56 + 22 * i
    path(f"M486 {y}h18", c, 3.4)
    text(511, y + 4, s)
path("M18 166H682", INK, 0.6, ' stroke-dasharray="4 4"')

# --- bottom: the cycle ---
text(18, 188, "One infection cycle (enveloped virus, budding from the surface)", extra=' font-weight="bold"')
path("M18 262H100M160 262H682", BLUE, 3)
text(676, 280, "host cell membrane", "end")
text(676, 298, "cytoplasm", "end", ' font-style="italic"')
virion(60, 224)
path("M60 262v-14M54 246q6 6 12 0", INK, 2)
text(92, 214, "1 attachment")
text(92, 229, "to a receptor")
# entry: fused opening releases capsid
path("M100 262q4 34 30 34t30 -34", OCHRE, 3)
hexagon(130, 318, 14)
genome(130, 319, 5)
text(156, 312, "2 entry (here by")
text(156, 327, "membrane fusion)")
arrow("M130 338V372")
text(142, 362, "3 uncoating")
genome(130, 392, 10)
text(130, 418, "free genome", "middle")
arrow("M160 392H222")
text(232, 380, "4 synthesis, using")
text(232, 395, "the host's ribosomes")
arrow("M290 404L262 440")
arrow("M330 404V440")
for x, y in [(236, 462), (262, 462), (236, 480), (262, 480)]:
    genome(x, y, 5)
text(249, 510, "new genomes", "middle")
for x, y in [(322, 456), (336, 464), (324, 474), (340, 480), (354, 458), (356, 474)]:
    out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{BLUE}"/>')
text(342, 510, "viral proteins", "middle")
text(297, 475, "+", "middle", ' font-size="16"')
arrow("M376 466H440")
hexagon(470, 462, 14)
genome(470, 463, 5)
hexagon(506, 474, 14)
genome(506, 475, 5)
text(488, 510, "5 assembly", "middle")
arrow("M488 438V300")
out.append('<path d="M462 262h52" stroke="#fff" stroke-width="5"/>')
path("M462 262q6 -2 6 -14a20 20 0 1 1 40 0q0 12 6 14", OCHRE, 3)
path("M468 241l-7 -4M474 231l-5 -7M488 227v-8M502 231l5 -7M508 241l7 -4", GREEN, 2.4)
hexagon(488, 246, 12)
genome(488, 247, 4)
text(500, 340, "6 release")
text(500, 355, "by budding")
virion(566, 216)
virion(618, 222)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
