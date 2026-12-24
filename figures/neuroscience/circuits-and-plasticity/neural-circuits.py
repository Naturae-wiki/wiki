"""Four wiring motifs, and lateral inhibition acting on a step of light.

Used by content/neuroscience/circuits-and-plasticity/neural-circuits.md.
Right: r_i = I_i - k (I_(i-1) + I_(i+1)) for twelve channels with k = 0.2 and a step from 10 to 20.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/circuits-and-plasticity/neural-circuits.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 372
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     f'<defs><marker id="e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker>'
     f'<marker id="i" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto"><circle cx="5" cy="5" r="4" fill="{RED}"/></marker></defs>']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def exc(d):
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.6" marker-end="url(#e)"/>')


def inh(d):
    o.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#i)"/>')


def cell(x, y, s="", inhib=False):
    if inhib:
        o.append(f'<rect x="{x - 11}" y="{y - 11}" width="22" height="22" fill="white" stroke="{RED}" stroke-width="2"/>')
    else:
        o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="white" stroke="{BLUE}" stroke-width="2"/>')
    if s:
        text(x, y + 4, s, "middle", RED if inhib else BLUE, ' font-weight="bold"')


B = ' font-weight="bold"'
# 1 convergence, divergence
text(14, 20, "Divergence and convergence", extra=B)
for y in (50, 85, 120):
    exc(f"M44 85L{96} {y}" if y == 85 else f"M42 {80 if y < 85 else 90}L{98} {y + (4 if y < 85 else -4)}")
    exc(f"M122 {y}L{186} {85 if y == 85 else (80 if y < 85 else 90)}")
    cell(110, y)
cell(32, 85)
cell(200, 85)
# 2 feedforward
text(14, 166, "Feedforward inhibition", extra=B)
exc("M14 200H186")
exc("M60 200V232")
cell(200, 200, "E")
cell(60, 245, "I", True)
inh("M72 245H140Q196 245 199 219")
# 3 feedback
text(14, 290, "Feedback inhibition", extra=B)
exc("M14 324H86")
cell(100, 324, "E")
exc("M112 324H224")
exc("M160 324V340")
cell(160, 352, "I", True)
inh("M148 352H112Q102 352 101 343")
# 4 lateral
text(232, 20, "Lateral inhibition", extra=B)
for k, x in enumerate((250, 300, 350)):
    exc(f"M{x} 40V62")
    cell(x, 76)
    exc(f"M{x} 88V150")
for a, b in ((250, 300), (300, 350)):
    m = (a + b) // 2
    inh(f"M{a} 100L{b - 14} 129")
    inh(f"M{b} 100L{a + 14} 129")
for x in (250, 300, 350):
    o.append(f'<circle cx="{x}" cy="134" r="12" fill="white" stroke="{BLUE}" stroke-width="2"/>')
    exc(f"M{x} 146V168")
text(232, 192, "each channel inhibits its")
text(232, 208, "neighbours (inhibitory")
text(232, 224, "cells not drawn)")
# key
cell(246, 250)
text(266, 254, "excitatory cell")
cell(246, 282, "", True)
text(266, 286, "inhibitory cell")
exc("M234 312H258")
text(266, 316, "excites")
inh("M234 340H256")
text(266, 344, "inhibits")
# plot
K = 0.2
I = [10] * 6 + [20] * 6
r = [I[i] - K * (I[max(i - 1, 0)] + I[min(i + 1, 11)]) for i in range(12)]
X0, Y0, DX, S = 432, 322, 19, 12
o.append(f'<path d="M{X0} {Y0 - 22 * S}V{Y0}H{X0 + 12 * DX + 6}" fill="none" stroke="{INK}"/>')
for v in (0, 5, 10, 15, 20):
    o.append(f'<path d="M{X0} {Y0 - v * S}h-5" stroke="{INK}"/>')
    text(X0 - 8, Y0 - v * S + 4, str(v), "end", extra=' font-size="11"')
xs = [X0 + 10 + i * DX for i in range(12)]
o.append(f'<polyline points="{" ".join(f"{x},{Y0 - v * S}" for x, v in zip(xs, I))}" fill="none" stroke="{OCHRE}" stroke-width="2" stroke-dasharray="6 4"/>')
o.append(f'<polyline points="{" ".join(f"{x},{round(Y0 - v * S)}" for x, v in zip(xs, r))}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
for x, v in zip(xs, r):
    o.append(f'<circle cx="{x}" cy="{round(Y0 - v * S)}" r="3.5" fill="{BLUE}"/>')
text(550, 20, "Lateral inhibition at an edge", "middle", extra=B)
text(400, 48, "signal", extra=' font-size="11"')
text(xs[0], Y0 - 10 * S - 8, "input", c=OCHRE)
text(xs[0], Y0 - 6 * S - 9, "output", c=BLUE)
text(xs[5] + 4, Y0 - 4 * S + 18, f"{r[5]:.0f}", "middle", BLUE)
text(xs[6] + 10, Y0 - 14 * S - 2, f"{r[6]:.0f}", "start", BLUE)
text(xs[10], Y0 - 12 * S + 20, "12", "middle", BLUE)
text(xs[1], Y0 - 6 * S + 20, "6", "middle", BLUE)
text(550, Y0 + 22, "position (channel)", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
