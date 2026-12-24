"""What three touch receptors report about the same stimulus, and the dorsal column route.

Used by content/neuroscience/sensory-systems/somatosensation.md.
Impulses are computed from a simple rule for each fibre type: Merkel follows the depth of
the skin (with adaptation), Meissner its speed (thresholds 6 mm/s inwards and 20 mm/s
outwards, one impulse per movement), Pacinian its inward
acceleration (threshold 4 m/s2). The rules and thresholds are illustrative, not fitted to data.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/somatosensation.py
"""
from math import cos, exp, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 372
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']
B = ' font-weight="bold"'
S = ' font-size="11"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


RAMP = 0.030  # s, duration of the smooth ramp


def depth(t):
    """Skin indentation in mm: press and hold, flutter at 40 Hz, vibration at 250 Hz."""
    if 0.02 <= t < 0.02 + RAMP:
        return 0.5 * (1 - cos(pi * (t - 0.02) / RAMP))
    if 0.02 + RAMP <= t < 0.2:
        return 1.0
    if 0.2 <= t < 0.2 + RAMP:
        return 0.5 * (1 + cos(pi * (t - 0.2) / RAMP))
    if 0.28 <= t < 0.43:
        return 0.03 * sin(2 * pi * 40 * (t - 0.28))
    if 0.48 <= t < 0.56:
        return 0.003 * sin(2 * pi * 250 * (t - 0.48))
    return 0.0


DT = 1e-5
spikes = {"M": [], "R": [], "P": []}
charge, held = 0.0, 0.0
was = {"R": False, "P": False}
for i in range(2, 57500):
    t = i * DT
    d0, d1, d2 = depth(t - DT), depth(t), depth(t + DT)
    v = (d2 - d0) / (2 * DT)  # mm/s
    acc = (d2 - 2 * d1 + d0) / DT ** 2 / 1000  # m/s2
    edge = any(abs(t - e) < 3 * DT for e in (0.02, 0.05, 0.2, 0.23, 0.28, 0.43, 0.48, 0.56))
    if d1 > 0.3:
        held += DT
        charge += DT * 160 * d1 * (0.4 + 0.6 * exp(-held / 0.04))
        if charge >= 1:
            charge -= 1
            spikes["M"].append(t)
    for k, on, dead in (("R", v > 6 or v < -20, 0.008), ("P", acc > 4 and not edge, 0.003)):
        if on and not was[k] and (not spikes[k] or t - spikes[k][-1] > dead):
            spikes[k].append(t)
        was[k] = on
print({k: len(s) for k, s in spikes.items()})
print({k: [round(1000 * t) for t in s] for k, s in spikes.items()})

X0, PX = 24, 660  # pixels per second


def px(t):
    return round(X0 + PX * t)


text(X0, 18, "A. One stimulus, three reports", extra=B)
for t, s in ((0.125, "press and hold"), (0.355, "flutter 40 Hz"), (0.52, "250 Hz")):
    text(px(t), 40, s, "middle", extra=S)
# stimulus, each part with its own vertical scale
pts = []
for i in range(0, 1151):
    t = i * 0.0005
    g = 34 if t < 0.25 else (400 if t < 0.45 else 3000)
    if t > 0.27 or i % 4 == 0:
        if (t < 0.27 and 0.054 < t < 0.198) or 0.232 < t < 0.279 or 0.432 < t < 0.479:
            continue
        pts.append(f"{X0 + PX * t:.0f} {92 - g * depth(t):.0f}")
o.append(f'<path d="M{"L".join(pts)}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
text(X0, 118, "skin movement (small ones drawn larger)", extra=S)
for k, y, c, n, f in (("M", 170, BLUE, "Merkel", "reports depth, slowly adapting"), ("R", 232, RED, "Meissner", "reports speed, rapidly adapting"), ("P", 294, GREEN, "Pacinian", "reports fast vibration")):
    text(X0, y - 28, f'<tspan{B}>{n}</tspan>: {f}', c=c)
    o.append(f'<path d="M{X0} {y}H{px(0.575)}" stroke="{c}"/>')
    d = "".join(f"M{px(t)} {y}v-20" for t in spikes[k])
    o.append(f'<path d="{d}" stroke="{c}" stroke-width="1.6" stroke-linecap="butt"/>')
o.append(f'<path d="M{X0} 322H{px(0.1)}" stroke="{INK}" stroke-width="2"/>')
text(px(0.1) + 8, 326, "100 ms", extra=S)
text(X0, 350, "impulses computed from simple rules", extra=S)

# right panel: pathway seen from the front of the page as left | right of the body
text(440, 18, "B. The route to the cortex", extra=B)
MID = 560
o.append(f'<path d="M{MID} 52V336" stroke="{INK}" stroke-dasharray="3 5"/>')
text(MID - 10, 40, "left", "end", extra=S)
text(MID + 10, 40, "right", extra=S)
for y, a, b in ((66, "cortex", "S1"), (134, "thalamus", ""), (206, "medulla", ""), (282, "spinal", "cord")):
    text(440, y, a, extra=S)
    if b:
        text(440, y + 14, b, extra=S)
o.append(f'<path d="M440 322H512L538 300V212" fill="none" stroke="{BLUE}" stroke-width="3"/>')
o.append(f'<path d="M538 202C540 184 596 204 596 180V142" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="8 5"/>')
o.append(f'<path d="M596 126V78" stroke="{GREEN}" stroke-width="3" stroke-dasharray="2 5"/>')
for x, y, c in ((538, 206, RED), (596, 134, GREEN)):
    o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>')
o.append(f'<circle cx="500" cy="322" r="7" fill="{BLUE}"/>')
o.append(f'<path d="M578 70Q596 56 614 70" fill="none" stroke="{INK}" stroke-width="5"/>')
text(440, 346, "from left hand", c=BLUE)
text(530, 258, "1st", "end", c=BLUE, extra=B)
text(606, 192, "2nd", c=RED, extra=B)
text(606, 108, "3rd", c=GREEN, extra=B)
for x, y, n in ((538, 280, "A"), (596, 162, "B")):
    o.append(f'<path d="M{x - 9} {y + 5}l18 -10" stroke="{INK}" stroke-width="3"/>')
    text(x + 14 if n == "B" else x - 24, y + 1, n, extra=B)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
