"""Circuit of the knee-jerk reflex and measured delays of three responses.

Used by content/neuroscience/motor-systems/spinal-reflexes.md.
Right: tap on the patellar tendon to vastus medialis, 28.2 ms (Botter et al. 2020, doi 10.1038/s41598-020-59122-z);
withdrawal reflex of tibialis anterior, mean 91 ms, range 65-137 ms, and button press to pain, 259 ms
(Thorell et al. 2024, doi 10.1371/journal.pone.0309048). Both CC BY 4.0.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/motor-systems/spinal-reflexes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 320
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


def excite(x, y, c):  # open fork: excitatory ending
    path(f"M{x - 7} {y - 7}L{x} {y}L{x + 7} {y - 7}", c)


B = ' font-weight="bold" font-size="12"'
text(10, 18, "Knee jerk: one stretch, two effects", extra=B)
# left half of the cord with grey matter, dorsal at the top
o.append(f'<path d="M396 56A136 112 0 0 0 396 280" fill="#f4efe6" stroke="{INK}"/>')
path("M396 56V280", INK, 1.2, ' stroke-dasharray="2 4"')
o.append('<path d="M300 84Q322 80 334 118Q340 150 396 150V186Q356 190 350 238Q322 262 290 236Q272 206 294 170Q306 130 300 84Z" fill="#ddd5c6"/>')
text(396, 48, "left half of the cord", "end")
text(390, 80, "back", "end")
text(390, 268, "front", "end")
# muscles
for y, c, s in ((112, BLUE, "quadriceps (extends the knee)"), (246, OCHRE, "hamstrings (bend the knee)")):
    o.append(f'<path d="M12 {y}Q100 {y - 34} 188 {y}Q100 {y + 34} 12 {y}Z" fill="{c}" fill-opacity=".18" stroke="{c}"/>')
    text(12, y + 34, s)
# spindle
o.append(f'<ellipse cx="100" cy="106" rx="26" ry="6" fill="white" stroke="{BLUE}" stroke-width="1.6"/>')
text(94, 74, "spindle", "end", BLUE)
path("M100 100V46H226Q262 46 270 84L296 96L310 176", BLUE, 2.4)
o.append(f'<circle cx="222" cy="46" r="7" fill="white" stroke="{BLUE}" stroke-width="2"/>')
text(172, 38, "Ia fibre", "middle", BLUE)
excite(310, 178, BLUE)
path("M300 122L330 134", BLUE, 2.4)
# interneuron
o.append(f'<circle cx="338" cy="138" r="8" fill="{RED}"/>')
path("M340 146L332 216", RED, 2.4)
path("M323 215L341 218", RED, 3.4)
# motor neurons and axons
for x, y, c, d in ((306, 190, BLUE, "M294 190H236Q206 190 206 160Q206 112 190 112"), (328, 230, OCHRE, "M316 230H236Q214 230 190 246")):
    path(d, c, 2.4, ' stroke-dasharray="6 4"')
    o.append(f'<circle cx="{x}" cy="{y}" r="11" fill="white" stroke="{c}" stroke-width="2.4"/>')
    text(x, y + 4, "M", "middle", c)
text(200, 184, "excited", "end", BLUE)
text(200, 218, "inhibited", "end", OCHRE)
text(12, 306, "M motor neuron; red disc: inhibitory interneuron; fork excites, bar inhibits")
# delays
X, S, Y = 456, 0.7, 236
text(446, 18, "Delay after the stimulus", extra=B)
path(f"M{X} 60V{Y}H{X + int(300 * S)}", INK, 1.2)
for t in (0, 100, 200, 300):
    x = round(X + S * t)
    path(f"M{x} {Y}v5", INK, 1.2)
    text(x, Y + 18, t, "middle")
text(X + 105, Y + 36, "time (ms)", "middle")
p = lambda t: round(X + S * t)
text(X + 6, 66, "tendon tap, thigh muscle: 28 ms", c=BLUE)
o.append(f'<circle cx="{p(28.2)}" cy="82" r="5" fill="{BLUE}"/>')
text(X + 6, 120, "withdrawal, shin muscle:", c=RED)
text(X + 6, 134, "mean 91 ms", c=RED)
path(f"M{p(65)} 152H{p(137)}M{p(65)} 147v10M{p(137)} 147v10", RED, 2)
o.append(f'<path d="M{p(91)} 145l7 7l-7 7l-7 -7z" fill="{RED}"/>')
text(X + 6, 188, "button pressed on feeling", c=GREEN)
text(X + 6, 202, "pain: 259 ms", c=GREEN)
o.append(f'<rect x="{p(259) - 5}" y="212" width="10" height="10" fill="{GREEN}"/>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
