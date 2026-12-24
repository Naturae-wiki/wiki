"""Ion trapping of a weak acid, and the order in which tissues fill with a drug.

Left: a hypothetical acid of pKa 4 at equilibrium across the gut lining; only the
un-ionised form HA crosses, amounts relative to HA = 1 (Henderson-Hasselbalch).
Right: a drug put into 5 L of blood at t = 0 and carried by flow into brain (1.4 kg,
0.7 L/min), muscle (30 kg, 1 L/min) and fat (14 kg, 0.3 L/min, 10 times more soluble
in fat than in blood). Round illustrative values, no elimination, no barrier.
Used by content/pharmacology/pharmacokinetics/drug-absorption-and-distribution.md
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, END = 'text-anchor="middle"', 'text-anchor="end"'


def svg(w, h):
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    for k, c in (("r", RED), ("b", BLUE), ("g", GREEN), ("o", OCHRE), ("i", INK)):
        o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def arrow(d, k="i", w=1.8, a=""):
    path(d, {"r": RED, "b": BLUE, "g": GREEN, "o": OCHRE, "i": INK}[k], w, f'marker-end="url(#{k})" {a}')


def line(pts, c, w=2.4, a=""):
    o.append(f'<polyline points="{" ".join(f"{round(x)},{round(y)}" for x, y in pts)}" fill="none" '
             f'stroke="{c}" stroke-width="{w}" {a}/>')


o = []
svg(680, 340)
for x, w, c, t, s in ((8, 92, OCHRE, "stomach", "pH 2"), (112, 92, GREEN, "intestine", "pH 6.5"), (236, 112, RED, "blood", "pH 7.4")):
    o.append(f'<rect x="{x}" y="50" width="{w}" height="222" fill="{c}" fill-opacity=".13" stroke="{c}"/>')
    text(x + w // 2, 24, t, MID + ' font-weight="bold"')
    text(x + w // 2, 41, s, MID)
o.append(f'<rect x="206" y="50" width="28" height="222" fill="{INK}" fill-opacity=".18"/>')
text(0, 0, "gut lining", f'{MID} transform="translate(224 240) rotate(-90)"')
for x, ph in ((54, 2), (158, 6.5), (292, 7.4)):
    i = 10 ** (ph - 4)
    text(x, 98, "HA: 1", MID + f' fill="{BLUE}" font-weight="bold"')
    arrow(f"M{x - 6} 108V146", "i", 1.4)
    arrow(f"M{x + 6} 146V108", "i", 1.4)
    text(x, 166, "A⁻: " + (f"{i:.2f}" if i < 1 else f"{i:.0f}"), MID + f' fill="{RED}" font-weight="bold"')
    text(x, 206, "share of HA", MID)
    f = 100 / (1 + i)
    text(x, 222, f"{f:.0f} %" if f > 10 else f"{f:.2g} %", MID)
arrow("M186 88H256", "b", 2)
arrow("M256 102H186", "b", 2)
arrow("M196 162H212", "r", 2)
path("M216 154v16", RED, 3)
text(178, 294, "Only un-ionised HA crosses, so it evens out;", MID)
text(178, 310, "the charged form A⁻ gathers where pH is high.", MID)
# tissue model
P0, P1, Q0, Q1 = 420, 664, 270, 60
qx = lambda t: round(P0 + (P1 - P0) * (log10(t) + 1) / 4)
qy = lambda c: round(Q0 - c / 1.05 * (Q0 - Q1))
T = [[1.4, .7, 1, 0], [30, 1, 1, 0], [14, .3, 10, 0]]
b, t, dt, marks, H = 1.0, 0, .01, [10 ** (-1 + i / 15) for i in range(61)], []
while marks and t < 1001:
    if t >= marks[0]:
        H.append((marks.pop(0), b, *[x[3] * x[0] / 5 for x in T]))
    db = 0
    for x in T:
        j = x[1] * (b - x[3] / x[2])
        x[3] += j / x[0] * dt
        db -= j / 5
    b, t = b + db * dt, t + dt
path(f"M{P0} {Q1}V{Q0}H{P1}")
for v, s in ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")):
    path(f"M{qx(v)} {Q0}v5")
    text(qx(v), Q0 + 19, s, MID)
for v in (0, .5, 1):
    path(f"M{P0} {qy(v)}h-5")
    text(P0 - 8, qy(v) + 4, f"{v:g}", END)
for k, c, d in ((1, INK, "2 3"), (2, BLUE, ""), (3, RED, "8 4"), (4, OCHRE, "9 3 2 3")):
    line([(qx(h[0]), qy(h[k])) for h in H], c, 2.4, f'stroke-dasharray="{d}"' if d else "")
text(458, 84, "blood")
text(446, 226, "brain", f'fill="{BLUE}"')
text(540, 118, "muscle", f'fill="{RED}"')
text(638, 104, "fat", f'fill="{OCHRE}"')
text(542, 310, "time after entering the blood (min, log scale)", MID)
text(542, 24, "where the drug is", MID + ' font-weight="bold"')
text(542, 41, "(share of the total amount)", MID)
if __name__ == "__main__":
    for k in (2, 3, 4):
        print("peak", max((h[k], round(h[0], 1)) for h in H))
    print("end", H[-1])
    for h in H[15::8]:
        print([round(x, 2) for x in h])
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
