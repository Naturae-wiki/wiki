"""Physiology — regulation of blood glucose.

Top: the two hormonal responses. Bottom: a minimal model of a 50 g glucose
meal, with and without an insulin response (all parameters assumed, see below).
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H = 494
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 {H}" width="680" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs>' + "".join(
         f'<marker id="{n}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
         f'orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="{c}"/></marker>'
         for n, c in (("a", INK), ("r", RED), ("b", BLUE), ("g", GREEN))) + '</defs>',
     f'<rect width="680" height="{H}" fill="#fff"/>']


def t(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{anchor}" fill="{c}" {extra}>{s}</text>')


def p(d, c=INK, w=1.5, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>')


def ar(d, m="a", w=2, extra=""):
    col = {"a": INK, "r": RED, "b": BLUE, "g": GREEN}[m]
    p(d, col, w, f'marker-end="url(#{m})" {extra}')


def box(x, y, w, h, c, lines, fill="#fff"):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    for i, s in enumerate(lines):
        t(x + w / 2, y + h / 2 + 4 + 16 * (i - (len(lines) - 1) / 2), s, "middle", INK,
          'font-weight="bold"' if i == 0 else "")


B = 'font-weight="bold"'
S = 'font-size="11"'
t(20, 22, "Two opposite responses around the same level", extra=B)
for y, c, m, items in (
        (36, BLUE, "b", (["Glucose rises", "after a meal"], ["Beta cells", "more insulin"],
                         ["Liver, muscle, fat", "store glucose"], ["Glucose", "comes down"])),
        (100, RED, "r", (["Glucose falls", "between meals"], ["Alpha cells", "more glucagon"],
                         ["Liver", "releases glucose"], ["Glucose", "is held up"]))):
    for i, it in enumerate(items):
        box(20 + 166 * i, y, 140, 48, c, it)
        if i < 3:
            ar(f"M{162 + 166 * i} {y + 24} h20", m)

# model: dG/dt = Ra/V - p1 (G - Gb) - X G,  dX/dt = p2 (q (G - Gb) - X)
Gb, V, p1, p2 = 5.0, 14.0, 0.02, 0.05          # mmol/L, L, per min, per min (assumed)
MEAL = 50 / 0.180                              # mmol in 50 g
TAU = 25.0                                     # min, absorption rate ~ t exp(-t/TAU)
import math


def run(q, dt=0.1, end=300):
    G, Xx, out = Gb, 0.0, []
    for n in range(int(end / dt) + 1):
        m = n * dt
        if n % 50 == 0:
            out.append((m, G))
        ra = MEAL * m / TAU ** 2 * math.exp(-m / TAU)
        G, Xx = (G + dt * (ra / V - p1 * (G - Gb) - Xx * G),
                 Xx + dt * p2 * (q * max(G - Gb, 0) - Xx))
    return out


X = lambda m: 70 + 1.5 * m
Y = lambda g: 450 - 16 * g
t(20, 190, "A 50 g glucose meal in a simple model", extra=B)
o.append(f'<rect x="70" y="{Y(5.5):.0f}" width="450" height="{Y(3.9) - Y(5.5):.0f}" fill="{GREEN}" opacity="0.18"/>')
ar("M70 450 H540", w=1.5)
ar("M70 450 V206", w=1.5)
t(80, 212, "mmol/L in blood", extra=S)
for g in (0, 5, 10, 15):
    p(f"M65 {Y(g):.0f} h5")
    t(60, Y(g) + 4, g, "end")
for m in (0, 60, 120, 180, 240, 300):
    p(f"M{X(m):.0f} 450 v5")
    t(X(m), 468, m, "middle")
t(520, 486, "minutes after the start of the meal", "end")
for q, c, dash in ((0, RED, 'stroke-dasharray="7 4"'), (0.022, BLUE, "")):
    r = run(q)
    p("M" + " L".join(f"{X(m):.0f} {Y(g):.0f}" for m, g in r), c, 2.5, dash)
    pk = max(r, key=lambda a: a[1])
    print(q, "peak", pk, [(m, round(g, 2)) for m, g in r if m % 60 == 0], "min", min(r, key=lambda a: a[1]))
t(250, 262, "insulin stays at its fasting level", c=RED)
t(150, 344, "insulin follows glucose", c=BLUE)
t(526, Y(4.7) + 4, "fasting range", c=GREEN)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
