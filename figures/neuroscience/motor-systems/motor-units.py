"""Two motor units, recruitment by size, and summation of twitches.

Used by content/neuroscience/motor-systems/motor-units.md.
Middle: maximum tetanic forces of 57 motor units of a rat calf muscle (Raikova et al. 2021, Table 1,
doi 10.1371/journal.pcbi.1008282, CC BY 4.0), added in order of twitch force, smallest or largest first.
Right: linear sum of twitches (t/tau) exp(1 - t/tau) with tau = 28 ms at 5, 15 and 40 impulses/s.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/motor-systems/motor-units.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
# tetanic force (mN), units sorted by twitch force
FORCE = [17.86, 26.19, 32.35, 64.96, 75.03, 67.64, 43.53, 69.35, 48.6, 44.05, 66.67, 45.33, 44.26, 34.69, 50.55,
         38.4, 42.31, 76.56, 50.18, 92.55, 73.99, 46.52, 99.76, 80.4, 81.5, 70.94, 105.3, 75.46, 98.05, 63.37,
         79.87, 75.58, 86.1, 146, 114.7, 103.6, 110.6, 201.1, 97.25, 112, 89.8, 149.6, 191.1, 186.3, 159,
         178.9, 155, 184.1, 275, 322.9, 231, 295.7, 284.7, 220, 456.1, 510.9, 382.4]
W, H = 680, 330
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


# left: anatomy
text(10, 18, "Two motor units", extra=B)
xs = [22 + 25 * i for i in range(8)]
small, big = (1, 5), (0, 2, 3, 4, 6, 7)
for i, x in enumerate(xs):
    c, fill = (BLUE, BLUE) if i in small else (RED, "white")
    o.append(f'<rect x="{x - 8}" y="150" width="16" height="130" rx="7" fill="{fill}" fill-opacity="{.3 if i in small else 1}" stroke="{c}" stroke-width="1.6"/>')
for sx, r, c, idx, d, w in ((60, 9, BLUE, small, ' stroke-dasharray="5 3"', 1.6), (145, 16, RED, big, "", 2.2)):
    o.append(f'<path d="M{sx} {62 + r}V118' + "".join(f"M{sx} 118L{xs[i]} 196" for i in idx) + f'" fill="none" stroke="{c}" stroke-width="{w}"{d}/>')
    o.append(f'<circle cx="{sx}" cy="62" r="{r}" fill="white" stroke="{c}" stroke-width="2.2"/>')
    o.append("".join(f'<circle cx="{xs[i]}" cy="198" r="4" fill="{c}"/>' for i in idx))
text(60, 40, "small neuron", "middle", BLUE)
text(145, 36, "large neuron", "middle", RED)
text(10, 298, "2 shaded fibres and 6 open fibres,", c=INK)
text(10, 313, "mixed together in the muscle")

# middle: recruitment
X0, Y0, SX, SY = 278, 262, 2.8, 2
text(250, 18, "Recruiting 57 units (rat)", extra=B)
o.append(f'<path d="M{X0} 50V{Y0}H{X0 + 57 * SX + 4:.0f}" fill="none" stroke="{INK}"/>')
for v in (0, 50, 100):
    o.append(f'<path d="M{X0} {Y0 - SY * v}h-4" stroke="{INK}"/>')
    text(X0 - 7, Y0 - SY * v + 4, v, "end")
for v in (0, 20, 40, 57):
    o.append(f'<path d="M{X0 + SX * v:.0f} {Y0}v4" stroke="{INK}"/>')
    text(round(X0 + SX * v), Y0 + 17, v, "middle")
tot = sum(FORCE)
for f, c, d in ((FORCE, BLUE, ""), (FORCE[::-1], OCHRE, ' stroke-dasharray="6 4"')):
    s, pts = 0, [f"{X0} {Y0}"]
    for k, v in enumerate(f, 1):
        s += v
        pts.append(f"{X0 + SX * k:.0f} {Y0 - SY * 100 * s / tot:.0f}")
    o.append(f'<path d="M{"L".join(pts)}" fill="none" stroke="{c}" stroke-width="2.4"{d}/>')
text(X0 + 4, 42, "force (% of maximum)", "start")
text(X0 + 44, 104, "largest", "end", OCHRE)
text(X0 + 44, 118, "first", "end", OCHRE)
text(X0 + 112, 208, "smallest", "start", BLUE)
text(X0 + 112, 222, "first", "start", BLUE)
text(X0 + 80, Y0 + 36, "units recruited", "middle")

# right: twitch summation
XR, T, PX = 490, 600, 0.3
text(478, 18, "One unit, three firing rates", extra=B)
tau = 28


def force(t, rate):
    f, k = 0, 0
    while k * 1000 / rate <= t:
        u = (t - k * 1000 / rate) / tau
        f += u * exp(1 - u)
        k += 1
    return f


for rate, y0, c in ((5, 92, GREEN), (15, 168, BLUE), (40, 274, RED)):
    o.append(f'<path d="M{XR} {y0}H{XR + 180}" stroke="{INK}" stroke-opacity=".4"/>')
    o.append('<path d="M' + "L".join(f"{XR + PX * t:.1f} {y0 - 26 * force(t, rate):.1f}" for t in range(0, T + 1, 5)) + f'" fill="none" stroke="{c}" stroke-width="2"/>')
    o.append('<path d="' + "".join(f"M{XR + PX * k * 1000 / rate:.0f} {y0 + 3}v6" for k in range(int(T * rate / 1000) + 1)) + f'" stroke="{INK}"/>')
text(XR, 46, "5 per second: single twitches", c=GREEN)
text(XR, 122, "15 per second: ripple", c=BLUE)
text(XR + 180, 266, "40 per second: nearly smooth", "end", RED)
text(XR, 300, "0")
text(XR + 180, 300, "0.6 s", "end")
text(XR + 90, 317, "ticks: impulses in the axon", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
