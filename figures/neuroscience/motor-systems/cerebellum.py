"""Basic circuit of the cerebellum and trial-by-trial learning from errors.

Right: e_n = r_n - c_n, c_(n+1) = c_n + k e_n with k = 0.1 and a rotation r of 30 degrees on trials 11 to 50
(model values chosen for illustration, not data).
Used by content/neuroscience/motor-systems/cerebellum.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/motor-systems/cerebellum.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 340
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra="", fill="none"):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def fork(x, y, c, up=False):  # excitatory ending pointing down (or up)
    s = 7 if up else -7
    path(f"M{x - 6} {y + s}L{x} {y}L{x + 6} {y + s}", c)


B = ' font-weight="bold" font-size="12"'
text(10, 18, "The circuit", extra=B)
o.append('<rect x="10" y="34" width="330" height="148" fill="#f4efe6"/>')
text(92, 174, "cerebellar cortex", c="#6b645a")
# granule cell and parallel fibre
path("M80 134V62M20 62H330", GREEN, 2.2)
o.append(f'<circle cx="80" cy="140" r="6" fill="{GREEN}"/>')
text(92, 144, "granule cell", c=GREEN)
text(24, 54, "parallel fibre", c=GREEN)
# Purkinje cell
path("M210 116V92M210 100L186 72V48M210 100L234 72V48M198 86L204 48M222 86L216 48M186 72L176 50M234 72L244 50", RED, 2.2)
o.append(f'<ellipse cx="210" cy="126" rx="11" ry="13" fill="{RED}"/>')
text(196, 130, "Purkinje", "end", RED)
path("M210 139V213", RED, 2.4)
path("M201 215H219", RED, 3.6)
# nucleus
o.append(f'<circle cx="210" cy="230" r="13" fill="white" stroke="{INK}" stroke-width="2.4"/>')
text(210, 234, "N", "middle")
text(190, 214, "cerebellar", "end")
text(190, 227, "nucleus", "end")
path("M210 243V286", INK, 2.4)
fork(210, 288, INK)
text(200, 304, "output: thalamus,", "middle")
text(200, 317, "brainstem", "middle")
# mossy fibre
path("M80 288V150M80 256C120 256 160 252 192 238", BLUE, 2.4)
fork(80, 148, BLUE, True)
path("M182 236L193 237L187 246", BLUE)
text(80, 304, "mossy fibre", "middle", BLUE)
# climbing fibre
path("M300 288V150C300 120 250 118 232 92", OCHRE, 2.4, ' stroke-dasharray="6 4"')
path("M231 101L231 91L241 94", OCHRE)
text(306, 304, "climbing fibre", "middle", OCHRE)
text(306, 317, "(inferior olive)", "middle", OCHRE)
text(10, 334, "Forks excite, the bar inhibits.")
# learning curve
k, X, Y, SX, SY = 0.1, 420, 180, 4, 3.4
text(384, 18, "Learning from errors (model)", extra=B)
path(f"M{X} 64V296M{X} {Y}H{X + 60 * SX}", INK, 1.2)
for v in (30, 0, -30):
    path(f"M{X - 4} {Y - round(SY * v)}H{X}", INK, 1.2)
    text(X - 7, Y - round(SY * v) + 4, str(v).replace("-", "−"), "end")
for v in (10, 50):
    path(f"M{X + SX * v} 64V296", "#8b8378", 1, ' stroke-dasharray="2 4"')
c, pts = 0.0, []
for n in range(1, 71):
    r = 30 if 11 <= n <= 50 else 0
    e = r - c
    if n <= 60:
        pts.append((X + SX * n - 2, round(Y - SY * e)))
    c += k * e
for x, y in pts:
    o.append(f'<circle cx="{x}" cy="{y}" r="2" fill="{BLUE}"/>')
text(384, 40, "error in degrees")
text(X + SX * 30, 57, "rotation on", "middle")
text(X + SX * 13, 84, "30° at first", c=BLUE)
text(X + SX * 22, 122, "shrinks by a tenth", c=BLUE)
text(X + SX * 22, 135, "at each trial", c=BLUE)
text(X + SX * 48, 262, "aftereffect:", "end", RED)
text(X + SX * 48, 275, "the opposite way", "end", RED)
for v in (10, 50, 60):
    text(X + SX * v, 310, v, "middle")
text(X + SX * 30, 326, "trial", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
print(30 * .9 ** 10, 30 * .9 ** 20, 30 * .9 ** 39, 30 * (1 - .9 ** 40))
