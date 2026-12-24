"""Pressure-volume loops of a normal, a weakened and a compensated left ventricle, and the vicious circle.

Model as in cardiac-output.py: SV = E (EDV - V0) / (E + Ea), end-systolic pressure Ea SV,
relaxed ventricle P = A (exp(K V) - 1). Normal E = 2.8, weak E = 0.9 mmHg/mL, compensated EDV = 190 mL.
Used by content/pathology/systemic-disease-mechanisms/heart-failure-pathophysiology.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp
from pathlib import Path

EA, V0, A, K = 1.3, 7, 0.6628, 0.018
fill = lambda v: A * (exp(K * v) - 1)
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto">'
     f'<path d="M0 0L8 4L0 8Z" fill="{INK}"/></marker></defs>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, e="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{e}/>')


B = ' font-weight="bold"'
sx = lambda v: 48 + 270 * v / 200
sy = lambda q: 300 - 240 * q / 150
t(20, 20, "Three loops of the left ventricle", w=B)
t(20, 44, "pressure (mmHg)")
p("M48 54V300H326", INK, 1)
for q in (0, 50, 100, 150):
    t(43, sy(q) + 4, q, "end")
for v in (0, 50, 100, 150, 200):
    t(sx(v), 316, v, "middle")
t(sx(100), 334, "volume (mL)", "middle")
for e, top, c in ((2.8, 140, BLUE), (0.9, 115, RED)):
    p(f"M{sx(V0):.0f} {sy(0):.0f}L{sx(V0+top/e):.0f} {sy(top):.0f}", c, 1, ' stroke-dasharray="2 3"')
t(sx(62), sy(137), "strong", c=BLUE)
t(sx(140), sy(121), "weak", c=RED)

rows = []
for name, ed, e, c, w, d in (("1 normal", 138, 2.8, BLUE, 2, ""), ("2 weak", 138, 0.9, OCHRE, 2, ' stroke-dasharray="6 3"'),
                             ("3 weak, overfilled", 190, 0.9, RED, 2.5, "")):
    s = e * (ed - V0) / (e + EA)
    es, pe = ed - s, EA * s
    pts = [(es + s * i / 8, fill(es + s * i / 8)) for i in range(9)] + [(ed, 0.7 * pe)]
    pts += [(ed - s * u, pe * (0.7 + 0.84 * u - 0.54 * u * u)) for u in (0.2, 0.4, 0.6, 0.8, 1)]
    p("M" + "L".join(f"{sx(a):.0f} {sy(b):.0f}" for a, b in pts) + "Z", c, w, d)
    rows.append((name, s, s / ed, fill(ed), c))
    print(name, round(s, 1), round(s / ed, 2), round(fill(ed), 1))
t(sx(93), sy(84), "1", "middle", BLUE, B)
t(sx(105), sy(28), "2", "middle", OCHRE, B)
t(sx(168), sy(50), "3", "middle", RED, B)
for i, (n, s, ef, f, c) in enumerate(rows):
    t(20, 354 + 17 * i, f"{n}: {s:.1f} mL per beat, EF {ef:.2f}, filling {f:.0f} mmHg", c=c)

t(360, 20, "The vicious circle", w=B)
box = [(40, "The ventricle pumps less", "at a given filling", RED),
       (108, "Arteries are underfilled,", "kidneys poorly perfused", OCHRE),
       (176, "Sympathetic nerves and renin–", "angiotensin–aldosterone act", BLUE),
       (244, "Faster beat, narrow arteries,", "salt and water retained", BLUE),
       (312, "Stretch and load: the wall", "dilates, scars, loses cells", RED)]
for y, a, b, c in box:
    o.append(f'<rect x="384" y="{y}" width="210" height="44" rx="5" fill="#fff" stroke="{c}" stroke-width="1.5"/>')
    t(489, y + 18, a, "middle")
    t(489, y + 35, b, "middle")
    if y < 312:
        p(f"M489 {y+44}V{y+66}", e=' marker-end="url(#a)"')
p("M384 334H364V62H382", RED, 2, ' marker-end="url(#a)"')
p("M594 266H616V130H596", GREEN, 2, ' stroke-dasharray="6 3" marker-end="url(#a)"')
t(622, 186, "helps", c=GREEN)
t(622, 202, "at first", c=GREEN)
t(384, 376, "Solid return line: harms in the long run.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
