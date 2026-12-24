"""The NMDA receptor as a coincidence detector, and a spike-timing window.

Used by content/neuroscience/circuits-and-plasticity/synaptic-plasticity.md.
Middle: B(V) = 1 / (1 + ([Mg]/3.57 mM) exp(-V / (1000/62 mV))) with [Mg] = 1 mM.
Right: change after 60 pairings, 2^(exp(-dt/tau)) - 1 or 0.5^(exp(-|dt|/tau)) - 1, tau = 20 ms (assumed).
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/circuits-and-plasticity/synaptic-plasticity.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 316
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{RED}"/></marker></defs>']
B = ' font-weight="bold"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


# left: two receptors
text(10, 18, "NMDA receptor, glutamate bound", extra=B)
for x, head, v, opened in ((72, "at rest", "\u221270 mV", False), (212, "depolarised", "\u221220 mV", True)):
    text(x, 40, head, "middle")
    o.append(f'<path d="M{x - 62} 130H{x - 27}M{x + 27} 130H{x + 62}M{x - 62} 170H{x - 27}M{x + 27} 170H{x + 62}" stroke="{INK}" stroke-width="2.5"/>')
    for s in (-1, 1):
        o.append(f'<path d="M{x + s * 9} 112Q{x + s * 28} 108 {x + s * 28} 150Q{x + s * 28} 192 {x + s * 9} 188Q{x + s * 14} 150 {x + s * 9} 112z" fill="{BLUE}" fill-opacity=".25" stroke="{BLUE}" stroke-width="1.8"/>')
        o.append(f'<path d="M{x + s * 30 - 5} 114l5 -9l5 9z" fill="{GREEN}"/>')
    my = 74 if opened else 142
    mx = x - 40 if opened else x
    o.append(f'<circle cx="{mx}" cy="{my}" r="10" fill="white" stroke="{INK}" stroke-width="1.6"/>')
    text(mx, my + 4, "Mg", "middle", extra=' font-size="11"')
    if opened:
        o.append(f'<path d="M{x} 92V214" fill="none" stroke="{RED}" stroke-width="2.4" marker-end="url(#a)"/>')
        text(x, 84, "Ca\u00b2\u207a, Na\u207a", "middle", RED)
        text(x, 232, "calcium enters", "middle", RED)
    else:
        text(x, 84, "Ca\u00b2\u207a, Na\u207a", "middle", RED)
        text(x, 232, "almost no current", "middle")
    text(x, 210 if not opened else 250, "inside " + v if not opened else "inside " + v, "middle")
o.append(f'<path d="M14 283l5 -9l5 9z" fill="{GREEN}"/>')
text(30, 283, "glutamate (glycine site not drawn)")
text(14, 304, "Mg: magnesium ion plugging the pore")


def axes(x0, x1, y0, y1):
    o.append(f'<path d="M{x0} {y0}V{y1}H{x1}" fill="none" stroke="{INK}"/>')


# middle: unblocked fraction
def unblocked(v, mg=1.0):
    return 1 / (1 + mg / 3.57 * exp(-0.062 * v))


X0, YB, S = 336, 262, 190
text(306, 18, "Pores not plugged", extra=B)
axes(X0, X0 + 130, YB - S - 6, YB)
vx = lambda v: round(X0 + (v + 90) * 1.3)
for f in (0, 0.5, 1):
    y = round(YB - f * S)
    o.append(f'<path d="M{X0} {y}h-4" stroke="{INK}"/>')
    text(X0 - 7, y + 4, f"{f:g}", "end")
for v in (-70, -20, 0):
    o.append(f'<path d="M{vx(v)} {YB}v4" stroke="{INK}"/>')
    text(vx(v), YB + 17, str(v).replace("-", "\u2212"), "middle")
o.append('<path d="M' + "L".join(f"{vx(v)} {round(YB - S * unblocked(v))}" for v in range(-90, 11, 5)) + f'" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
for v, dx, dy, a in ((-70, -4, -10, "middle"), (-20, -9, -4, "end"), (0, -9, -4, "end")):
    y = round(YB - S * unblocked(v))
    o.append(f'<circle cx="{vx(v)}" cy="{y}" r="4" fill="{BLUE}"/>')
    text(vx(v) + dx, y + dy, f"{unblocked(v):.2f}", a, BLUE)
text(X0 + 65, YB + 36, "membrane voltage (mV)", "middle")

# right: timing window
C, YM, SX, SY = 584, 166, 1.05, 1.15
text(496, 18, "Change after 60 pairings", extra=B)
tau = 20
sx = lambda t: round(C + t * SX)
o.append(f'<path d="M{sx(-80)} {YM}H{sx(80)}M{C} 42V{YB}" stroke="{INK}" fill="none"/>')
for p in (100, 50, -50):
    y = round(YM - p * SY)
    o.append(f'<path d="M{C - 3} {y}h6" stroke="{INK}"/>')
    text(C - 7 if p > 0 else C + 7, y + 4, f"{'+' if p > 0 else chr(8722)}{abs(p)}%", "end" if p > 0 else "start")
up = [(t, 100 * (2 ** exp(-t / tau) - 1)) for t in range(0, 81, 5)]
dn = [(-t, 100 * (0.5 ** exp(-t / tau) - 1)) for t in range(0, 81, 5)]
for pts, c, d in ((up, GREEN, ""), (dn, RED, ' stroke-dasharray="6 4"')):
    o.append('<path d="M' + "L".join(f"{sx(t)} {round(YM - p * SY)}" for t, p in pts) + f'" fill="none" stroke="{c}" stroke-width="2.4"{d}/>')
text(C + 26, 84, "pre first:", c=GREEN)
text(C + 26, 98, "stronger", c=GREEN)
text(C - 26, 222, "post first:", "end", RED)
text(C - 26, 236, "weaker", "end", RED)
for t in (-50, 50):
    o.append(f'<path d="M{sx(t)} {YM - 3}v6" stroke="{INK}"/>')
    text(sx(t), YM + (17 if t > 0 else -8), str(t).replace("-", "\u2212"), "middle")
text(C, YB + 17, "time from pre to post", "middle")
text(C, YB + 32, "spike (ms)", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
