"""Four routes of a preganglionic sympathetic fibre once it has entered the trunk (scheme, not to scale).

After Wikipedia, "Autonomic nervous system" (CC BY-SA 4.0), and Verlinden et al. 2024 (doi 10.1007/s10286-024-01023-6)
for the rami communicantes.
Used by content/anatomy/nervous-and-endocrine-systems/autonomic-nervous-system-anatomy.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 370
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
text(10, 18, "One entrance, four ways on", extra=B)
# cord section (right half), roots and spinal nerve
o.append(f'<path d="M20 110A64 64 0 0 1 20 238Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
o.append(f'<path d="M20 162H30L58 134L62 142L42 168L58 174L42 180L56 204L44 214L30 188H20Z" fill="#e4dccd" stroke="{INK}"/>')
text(12, 100, "spinal cord")
path("M62 138C100 128 128 140 160 172", "#cdbf9f", 9)
path("M54 206C100 214 128 200 160 172", "#cdbf9f", 9)
path("M160 172H330", "#cdbf9f", 12)
o.append(f'<ellipse cx="112" cy="138" rx="13" ry="9" fill="#e4dccd" stroke="{INK}"/>')
text(112, 120, "dorsal root", "middle")
text(104, 228, "ventral root", "middle")
text(342, 168, "spinal nerve: to skin and")
text(342, 182, "vessels of trunk and limbs")
# trunk
TX = 230
path(f"M{TX} 44V334", "#d9b9b0", 12)
for y in (70, 250, 312):
    o.append(f'<ellipse cx="{TX}" cy="{y}" rx="13" ry="16" fill="#fff" stroke="{RED}" stroke-width="2"/>')
text(TX, 354, "sympathetic trunk", "middle", RED)
# rami
path("M54 174C48 200 60 209 84 208C116 207 142 190 162 173C186 170 184 206 222 246", RED, 2.2)
path("M238 240C250 220 254 196 262 176H326", RED, 2.2, POST)
text(178, 226, "white", "end", c=RED)
text(178, 240, "ramus", "end", c=RED)
text(270, 194, "grey ramus", c=RED)
# routes
for x, y in ((230, 250), (230, 70), (230, 312)):
    o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>')
path("M224 246C214 200 216 120 228 76", RED, 1.8)
path("M226 254V304", RED, 1.8)
path("M238 66C262 50 300 50 330 54", RED, 2.2, POST)
path("M238 316C262 330 300 330 330 324", RED, 2.2, POST)
path("M236 256C270 268 330 256 412 250", RED, 2.2)
o.append(f'<circle cx="420" cy="250" r="11" fill="#fff" stroke="{RED}" stroke-width="2"/><circle cx="420" cy="250" r="4" fill="{RED}"/>')
path("M431 250H470", RED, 2.2, POST)
text(262, 284, "splanchnic nerve", c=RED)
path("M330 260C380 262 400 288 470 288", RED, 2.2)
text(336, 58, "2a. Up the trunk, synapse in a higher ganglion:", extra=SB)
text(336, 72, "head, neck, arm")
text(270, 208, "1. Synapse at the same level", extra=SB)
text(336, 328, "2b. Down the trunk, lower ganglion:", extra=SB)
text(336, 342, "leg, pelvis")
text(462, 214, "3. Through, without synapse,", extra=SB)
text(462, 228, "to a prevertebral ganglion")
text(476, 254, "abdominal organs")
text(476, 286, "4. Adrenal medulla:", extra=SB)
text(476, 300, "no ganglion on the way")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
