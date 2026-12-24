"""Ionotropic and metabotropic receptors, and a voltage ladder of reversal potentials.

Used by content/neuroscience/neurons-and-synapses/neurotransmitters-and-receptors.md.
Reversal potentials are computed at 37 degrees C from the concentrations below.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/neurons-and-synapses/neurotransmitters-and-receptors.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
RTF = 26.7  # mV at 37 C
E_K = RTF * log(4 / 140)
E_CAT = RTF * log((4 + 145) / (140 + 12))  # equal Na and K permeability
E_CL_LOW = RTF * log(7 / 120)
E_CL_HIGH = RTF * log(20 / 120)
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     f'<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def arrow(x1, y1, x2, y2):
    o.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="2" marker-end="url(#k)"/>')


def dot(x, y):
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{OCHRE}"/>')


B = ' font-weight="bold"'
# ionotropic
text(10, 20, "Ionotropic: the receptor is the channel", extra=B)
o.append(f'<path d="M10 90H120M164 90H380" stroke="{INK}" stroke-width="3"/>')
o.append(f'<rect x="122" y="66" width="14" height="48" rx="6" fill="{GREEN}"/><rect x="148" y="66" width="14" height="48" rx="6" fill="{GREEN}"/>')
dot(118, 64)
dot(166, 64)
arrow(142, 46, 142, 136)
text(180, 54, "transmitter bound (dots)", c=OCHRE)
text(152, 134, "ions flow at once")
text(10, 160, "one step; time: milliseconds")
# metabotropic
text(10, 206, "Metabotropic: the receptor starts a relay", extra=B)
o.append(f'<path d="M10 276H34M82 276H270M306 276H380" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M37 296V262M44 262V296M51 296V262M58 262V296M65 296V262M72 262V296M79 296V262" stroke="{BLUE}" stroke-width="4"/>')
dot(58, 250)
text(74, 246, "receptor", c=BLUE)
o.append(f'<ellipse cx="135" cy="294" rx="30" ry="14" fill="#fff" stroke="{RED}" stroke-width="2"/>')
text(135, 298, "G protein", "middle", RED, ' font-size="11"')
arrow(86, 294, 102, 294)
o.append(f'<rect x="272" y="256" width="12" height="42" rx="5" fill="{GREEN}"/><rect x="292" y="256" width="12" height="42" rx="5" fill="{GREEN}"/>')
arrow(168, 290, 264, 290)
text(196, 308, "direct")
o.append(f'<path d="M135 310V332H172" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#k)"/>')
text(178, 336, "enzymes, second messengers")
o.append(f'<path d="M288 322V304" stroke="{INK}" stroke-width="2" marker-end="url(#k)"/>')
text(314, 262, "a separate", c=GREEN)
text(314, 296, "channel", c=GREEN)
text(10, 366, "several steps; time: tens of milliseconds")
text(10, 382, "to seconds or longer; effects can spread")
# ladder
X = 488


def y(v):
    return round(60 + (20 - v) * 2.45)


text(540, 20, "Which way does it push?", "middle", extra=B)
text(540, 38, "reversal potentials, computed (mV)", "middle")
o.append(f'<path d="M{X} {y(15)}V{y(-105)}" stroke="{INK}" stroke-width="2"/>')
for v in (0, -20, -40, -60, -80, -100):
    o.append(f'<path d="M{X - 5} {y(v)}H{X}" stroke="{INK}"/>')
    text(X - 9, y(v) + 4, str(v).replace("-", "−"), "end", extra=' font-size="11"')
for v, s, c, dash in ((-55, "threshold −55", INK, "6 4"), (-70, "rest −70", INK, "1 4")):
    o.append(f'<path d="M{X} {y(v)}H{X + 60}" stroke="{c}" stroke-width="2" stroke-dasharray="{dash}"/>')
    text(X + 66, y(v) + 4, s)
for v, s, c in ((E_CAT, "Na⁺ and K⁺ channel", RED), (E_CL_HIGH, "Cl⁻, 20 mmol/L inside", OCHRE), (E_CL_LOW, "Cl⁻, 7 mmol/L inside", BLUE), (E_K, "K⁺", BLUE)):
    n = round(v)
    o.append(f'<path d="M{X} {y(v)}l12 -6v12z" fill="{c}"/>')
    dy = 8 if s.endswith("7 mmol/L inside") else 4
    text(X + 16, y(v) + dy, f"{s}: {str(n).replace('-', '−')}", c=c)
text(540, 392, "current pulls V towards the triangle", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
