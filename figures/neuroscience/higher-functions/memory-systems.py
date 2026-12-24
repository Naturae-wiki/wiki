"""The kinds of memory and what one man lost, and a two-store model of consolidation.

Used by content/neuroscience/higher-functions/memory-systems.md.
Right: H' = -a H, C' = c H - b C with H(0) = 1, C(0) = 0; a = 0.5, c = 0.35, b = 0.01 per year.
The numbers are assumed, chosen to show the shape of graded retrograde amnesia.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/higher-functions/memory-systems.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 366
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def box(x, y, w, h, lines, c, lost=False):
    d = ' stroke-dasharray="5 3"' if lost else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="white" stroke="{c}" stroke-width="1.8"{d}/>')
    y0 = y + h // 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 14 * i, s, "middle", c, ' font-weight="bold"' if i == 0 else "")


def line(d, c=INK, w=1.5, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


text(8, 18, "Kinds of memory", extra=B)
box(8, 34, 116, 58, ["working", "seconds, few items", "KEPT"], GREEN)
box(196, 34, 116, 44, ["long-term", "minutes to years"], INK)
line("M254 78V104M88 104H262M88 104V118M262 104V118M254 104H262")
box(8, 118, 160, 44, ["declarative", "can be told"], INK)
box(184, 118, 156, 44, ["non-declarative", "shown in performance"], INK)
line("M46 162V188M130 162V188M262 162V188")
box(4, 188, 82, 74, ["episodic", "events", "new ones", "LOST"], RED, True)
box(92, 188, 82, 74, ["semantic", "facts", "new ones", "NEARLY LOST"], RED, True)
box(184, 188, 156, 74, ["skills, habits", "conditioning, priming", "new ones", "KEPT"], GREEN)
text(8, 284, "Capitals: outcome in H. M., whose hippocampal")
text(8, 299, "region was removed on both sides in 1953.")
text(8, 320, "Solid green: spared. Dashed red: impaired.")

a, c, b = 0.5, 0.35, 0.01
Hf = lambda t: exp(-a * t)
Cf = lambda t: c / (a - b) * (exp(-b * t) - exp(-a * t))
X0, Y0, SX, SY = 402, 286, 28, 220
X = lambda t: round(X0 + SX * t)
Y = lambda v: round(Y0 - SY * v)
text(366, 18, "One memory held in two stores (model)", extra=B)
line(f"M{X0} {Y(1)}V{Y0}H{X(10) + 6}")
for v in (0, 0.5, 1):
    line(f"M{X0} {Y(v)}h-4")
    text(X0 - 7, Y(v) + 4, v, "end")
for t in range(0, 11, 2):
    line(f"M{X(t)} {Y0}v4")
    text(X(t), Y0 + 17, t, "middle")
text(X(5), Y0 + 34, "age of the memory (years)", "middle")
text(366, 46, "strength", extra=' font-size="11"')
ts = [i / 4 for i in range(41)]
curve = lambda f: "M" + "L".join(f"{X(t)} {Y(f(t))}" for t in ts)
line(curve(Hf), RED, 2.5, ' stroke-dasharray="7 4"')
line(curve(Cf), BLUE, 2.5)
line(curve(lambda t: Hf(t) + Cf(t)), INK, 1.5)
text(X(4.6), Y(0.75) - 4, "sum of both", "start")
text(X(5.2), Y(Cf(5.2)) + 18, "cortex", "start", BLUE)
text(X(3.2), Y(Hf(3.2)) - 6, "hippocampus", "start", RED)
for t in (0.5, 10):
    f = Cf(t) / (Hf(t) + Cf(t))
    o.append(f'<circle cx="{X(t)}" cy="{Y(Cf(t))}" r="4" fill="{BLUE}"/>')
    print(t, Hf(t), Cf(t), f)
f1, f2 = (Cf(t) / (Hf(t) + Cf(t)) for t in (0.5, 10))
text(366, 342, f"If the hippocampus is lost, {round(100 * f1)}% of a memory half a year")
text(366, 357, f"old survives, and {round(100 * f2)}% of one 10 years old (dots).")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
