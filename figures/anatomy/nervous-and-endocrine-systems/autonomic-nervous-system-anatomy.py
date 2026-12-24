"""Overview of the sympathetic and parasympathetic pathways, drawn as a scheme (not to scale).

After Wikipedia, "Autonomic nervous system" (CC BY-SA 4.0), Rusu et al. 2025 (doi 10.3390/diagnostics15222911)
and Kostov et al. 2023 (doi 10.3390/diagnostics14010083). Each side of the body has both divisions.
Used by content/anatomy/nervous-and-endocrine-systems/autonomic-nervous-system-anatomy.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


def dot(x, y, c, r=5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="2"/>')


B = ' font-weight="bold" font-size="12"'
SB = ' font-weight="bold"'
POST = ' stroke-dasharray="4 4"'
CX, TX, PX = 330, 268, 200  # cord, sympathetic trunk, prevertebral ganglia
text(10, 18, "Sympathetic (thoracolumbar)", c=RED, extra=B)
text(670, 18, "Parasympathetic (craniosacral)", "end", BLUE, B)
# central nervous system
o.append(f'<path d="M{CX - 22} 34H{CX + 22}V128H{CX - 22}Z" fill="#f4efe6" stroke="{INK}"/>')
text(CX, 28, "brainstem", "middle")
o.append(f'<path d="M{CX - 10} 128H{CX + 10}V440H{CX - 10}Z" fill="#f4efe6" stroke="{INK}"/>')
o.append(f'<path d="M{CX - 10} 216H{CX}V356H{CX - 10}Z" fill="{RED}" fill-opacity="0.45"/>')
o.append(f'<path d="M{CX} 400H{CX + 10}V430H{CX}Z" fill="{BLUE}" fill-opacity="0.45"/>')
text(CX + 16, 222, "T1")
text(CX + 16, 356, "L2")
text(CX + 16, 160, "C1–C8:")
text(CX + 16, 174, "none")
text(CX, 456, "spinal cord", "middle")
# trunk
path(f"M{TX} 86V430", RED, 2)
for y in (216, 236, 256, 276, 296, 316, 336, 356):
    path(f"M{CX - 10} {y}L{TX} {y + 8}", RED, 1.4)
for y in (380, 405, 430):
    dot(TX, y, RED, 4)
for y in (244, 264, 284, 304, 324, 344, 364):
    dot(TX, y, RED, 4)


def left(y, head, organ):
    text(166, y - 2, head, "end", extra=SB)
    text(166, y + 12, organ, "end")


for y, head, organ in ((86, "superior cervical", "eye, glands of the head"), (134, "middle cervical", "heart"),
                       (224, "cervicothoracic (stellate)", "heart, arm")):
    path(f"M{TX} {y}H172", RED, 1.6, POST)
    dot(TX, y, RED, 6)
    left(y, head, organ)
for y0, y, head, organ in ((264, 270, "coeliac", "stomach, liver, spleen"), (304, 336, "superior mesenteric", "small bowel, first colon"),
                           (364, 384, "inferior mesenteric", "last part of the colon")):
    path(f"M{TX} {y0}L{PX + 6} {y}", RED, 1.6)
    path(f"M{PX} {y}H172", RED, 1.6, POST)
    dot(PX, y, RED, 6)
    left(y, head, organ)
path(f"M{TX} 284L176 304", RED, 1.6)
left(304, "adrenal medulla", "reached without a ganglion")
path(f"M{TX} 430H172", RED, 1.6, POST)
left(430, "lumbar and sacral trunk", "leg, pelvis")
text(TX, 474, "sympathetic trunk", "middle", RED)
path(f"M{TX} 462V438", RED, 1)
# parasympathetic
for y, n, g, organ in ((44, "III", "ciliary", "eye: pupil, lens"), (72, "VII", "pterygopalatine, submandibular", "tear gland, two salivary glands"),
                       (100, "IX", "otic", "parotid gland")):
    path(f"M{CX + 22} {y}H440", BLUE, 1.6)
    text(CX + 28, y - 4, n, c=BLUE, extra=SB)
    path(f"M440 {y}H464", BLUE, 1.6, POST)
    dot(440, y, BLUE, 6)
    text(470, y - 2, g, extra=SB)
    text(470, y + 12, organ)
path(f"M{CX + 22} 122H400V310", BLUE, 2)
text(CX + 28, 118, "X", c=BLUE, extra=SB)
for y, a in ((150, "heart"), (190, "lungs, airways"), (230, "stomach, liver, pancreas"), (270, "small bowel"), (310, "first part of the colon")):
    path(f"M400 {y}H440", BLUE, 1.6)
    dot(446, y, BLUE, 5)
    text(470, y + 4, a)
text(470, 340, "ganglia in or near the walls", extra=' font-style="italic"')
path(f"M{CX + 10} 415H440", BLUE, 2)
text(CX + 16, 408, "S2–S4", c=BLUE, extra=SB)
dot(446, 415, BLUE, 6)
text(470, 406, "pelvic plexus and walls", extra=SB)
text(470, 420, "last part of the colon, bladder,")
text(470, 434, "genital organs")
path("M440 470H470", INK, 1.8)
text(476, 474, "before the synapse")
path("M440 488H470", INK, 1.8, POST)
text(476, 492, "after it")
dot(620, 479, INK, 5)
text(630, 483, "ganglion")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
