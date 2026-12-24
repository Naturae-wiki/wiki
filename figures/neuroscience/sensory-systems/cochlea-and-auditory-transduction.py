"""Place code of the uncoiled human cochlea, and the ion flow through a hair cell.

Used by content/neuroscience/sensory-systems/cochlea-and-auditory-transduction.md.
Positions of the frequencies are computed from F = A(10^(a x) - K), x = fraction of the
length from the apex, with A = 165.4 Hz, a = 2.1, K = 0.88 and a length of 34.6 mm.
The shapes of the wave envelopes are schematic.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/cochlea-and-auditory-transduction.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
A, a, K, L = 165.4, 2.1, 0.88, 34.6
W, H = 680, 372
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, an="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{an}" fill="{c}"{extra}>{s}</text>')


def arrow(x, y0, y1, c, w=3):
    s = 1 if y1 > y0 else -1
    o.append(f'<path d="M{x} {y0}V{y1 - 7 * s}" stroke="{c}" stroke-width="{w}"/><path d="M{x} {y1}l-6 {-10 * s}h12z" fill="{c}"/>')


def from_base(f):
    """Distance from the base in mm of the place tuned to f (Hz)."""
    return L * (1 - log10(f / A + K) / a)


B = ' font-weight="bold"'
X0, PX = 24, 10.6  # left end and pixels per mm


def px(mm):
    return round(X0 + PX * mm)


# left panel: envelopes
text(X0, 18, "A. Each frequency has its place", extra=B)
BASE = 190
for f, c, d, name in ((8000, RED, "", "8 kHz"), (1000, BLUE, ' stroke-dasharray="8 4"', "1 kHz"), (125, GREEN, ' stroke-dasharray="2 4"', "125 Hz")):
    p = from_base(f)
    pts = []
    for i in range(0, 70):
        s = i * L / 69
        y = exp((s - p) / (0.25 * p + 1.5)) if s < p else exp(-((s - p) / 1.3) ** 2)
        pts.append(f"{px(s)} {round(BASE - 100 * y)}")
        if s > p + 3.5:
            break
    o.append(f'<path d="M{"L".join(pts)}" fill="none" stroke="{c}" stroke-width="2.5"{d}/>')
    text(px(p), BASE - 108, name, "middle", c, B)
text(X0, 48, "size of the travelling wave (shape schematic)", extra=' font-size="11"')
# membrane: narrow at the base, wide at the apex
o.append(f'<path d="M{px(0)} 206L{px(L)} 198V230L{px(0)} 222Z" fill="{OCHRE}" fill-opacity=".3" stroke="{OCHRE}" stroke-width="1.5"/>')
for f, s in ((16000, "16"), (8000, "8"), (4000, "4"), (2000, "2"), (1000, "1"), (500, "0.5"), (250, ""), (125, "0.125")):
    x = px(from_base(f))
    print(f, round(from_base(f), 1))
    o.append(f'<path d="M{x} 199V236" stroke="{INK}"/>')
    if s:
        text(x, 250, s, "middle", extra=' font-size="11"')
text(px(L / 2), 267, "best frequency (kHz)", "middle")
o.append(f'<path d="M{px(0)} 296H{px(L)}" stroke="{INK}" stroke-width="1.5"/>')
for mm in (0, 10, 20, 30):
    o.append(f'<path d="M{px(mm)} 291v10" stroke="{INK}" stroke-width="1.5"/>')
    text(px(mm), 315, mm, "middle", extra=' font-size="11"')
text(px(L / 2), 331, "distance from the base (mm)", "middle")
text(X0 - 6, 354, "BASE: narrow, stiff", extra=B)
text(px(L), 354, "APEX: wide, floppy", "end", extra=B)

# right panel: inner hair cell
text(430, 18, "B. An inner hair cell", extra=B)
o.append(f'<path d="M430 34H666V132H430Z" fill="{BLUE}" fill-opacity=".16"/>')
o.append(f'<path d="M430 132H666V350H430Z" fill="{OCHRE}" fill-opacity=".14"/>')
text(436, 50, "endolymph", c=BLUE, extra=B)
text(436, 66, "about +90 mV", c=BLUE)
text(436, 82, "high K⁺", c=BLUE)
o.append(f'<path d="M430 132H666" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M520 132V240Q520 284 552 284Q584 284 584 240V132Z" fill="#fff" stroke="{INK}" stroke-width="2"/>')
for i, h in enumerate((26, 40, 54)):
    x = 534 + 14 * i
    o.append(f'<path d="M{x} 130V{130 - h}" stroke="{INK}" stroke-width="7"/>')
    if i < 2:
        o.append(f'<path d="M{x} {126 - h}L{x + 10} {116 - h}" stroke="{RED}" stroke-width="2"/>')
text(582, 80, "tip links", c=RED)
arrow(552, 142, 176, RED)
text(560, 164, "K⁺", c=RED, extra=B)
text(552, 200, "about", "middle")
text(552, 215, "−60 mV", "middle", extra=B)
o.append(f'<path d="M570 226H608" stroke="{RED}" stroke-width="3"/><path d="M618 226l-10 -6v12z" fill="{RED}"/>')
text(622, 230, "K⁺", c=RED, extra=B)
text(436, 156, "perilymph", c=OCHRE, extra=B)
text(436, 172, "0 mV", c=OCHRE)
text(436, 188, "low K⁺", c=OCHRE)
for x in (538, 566):
    o.append(f'<circle cx="{x}" cy="268" r="5" fill="{GREEN}"/>')
    o.append(f'<path d="M{x} 294V322" stroke="{GREEN}" stroke-width="4"/><circle cx="{x}" cy="293" r="5" fill="none" stroke="{GREEN}" stroke-width="2"/>')
text(594, 272, "ribbon", c=GREEN)
text(594, 287, "synapses", c=GREEN)
text(552, 341, "auditory nerve fibres", "middle", c=GREEN)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
