"""A free index picks a row, a dummy index runs along it: y_i = M_ij A_j with numbers.

Used by content/geometry/vector-and-tensor-calculus/index-notation.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/index-notation-sum.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, alpha=1):
    """Polyline through pixel points."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += f' fill-opacity="{alpha}"' if alpha < 1 else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{extra}/>')


def arrow(p, q, color=INK, width=1.8, head=8, dash=""):
    """Straight arrow from pixel point p to q."""
    a = atan2(q[1] - p[1], q[0] - p[0])
    bx, by = q[0] - head * cos(a), q[1] - head * sin(a)
    sx, sy = 0.42 * head * sin(a), 0.42 * head * cos(a)
    line([p, (bx, by)], color, width, dash)
    line([q, (bx + sx, by - sy), (bx - sx, by + sy)], color, 0.5, fill=color, close=True)


def text(x, y, s, color=INK, anchor="middle", size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
               f'fill="{color}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i, up=False):
    """Italic symbol with a subscript (or superscript)."""
    d = -5 if up else 4
    return f'{it(s)}<tspan dy="{d}" font-size="10">{i}</tspan><tspan dy="{-d}"> </tspan>'


def write(w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


M = [[2, 0, 1], [1, 3, -1], [0, 4, 2]]
A = [2, 1, 3]
Y = [sum(M[i][j] * A[j] for j in range(3)) for i in range(3)]
ROW = 1                                   # the row picked by i = 2
C = 42                                    # cell size
num = lambda n: str(n).replace("-", "−")


def grid(x, y, rows):
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            line([(x + c * C, y + r * C), (x + c * C + C, y + r * C), (x + c * C + C, y + r * C + C),
                  (x + c * C, y + r * C + C)], INK, 0.7, close=True)
            text(x + c * C + C / 2, y + r * C + C / 2 + 5, num(v), size=15)


def frame(x, y, w, h, color, dash=""):
    line([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color, 3, dash, close=True)


# --- Top: the formula with its indices named ---
out.append(f'<g font-size="26"><text x="330" y="62" text-anchor="middle" font-size="30" fill="{INK}">'
           f'{it("y")}<tspan dy="8" font-size="20" fill="{RED}" font-weight="bold">i</tspan>'
           f'<tspan dy="-8"> = {it("M")}</tspan><tspan dy="8" font-size="20" fill="{RED}" font-weight="bold">i</tspan>'
           f'<tspan font-size="20" fill="{BLUE}">j</tspan>'
           f'<tspan dy="-8"> {it("A")}</tspan><tspan dy="8" font-size="20" fill="{BLUE}">j</tspan></text></g>')
text(120, 52, "free index " + it("i") + ":", RED, size=13)
text(120, 70, "once in every term", RED, size=13)
text(545, 52, "dummy index " + it("j") + ":", BLUE, size=13)
text(545, 70, "twice in one term, summed", BLUE, size=13)

# --- Bottom: the same with numbers ---
TOP, XY, XM, XA = 130, 90, 205, 405
grid(XY, TOP, [[v] for v in Y])
grid(XM, TOP, M)
grid(XA, TOP, [[v] for v in A])
frame(XY, TOP + ROW * C, C, C, RED)
frame(XM, TOP + ROW * C, 3 * C, C, RED)
frame(XA, TOP, C, 3 * C, BLUE, "7 4")
mid = TOP + 1.5 * C + 6
text((XY + C + XM) / 2, mid, "=", size=20)
for x, s in ((XY + C / 2, sub("y", "i")), (XM + 1.5 * C, sub("M", "ij")), (XA + C / 2, sub("A", "j"))):
    text(x, TOP + 3 * C + 24, s, size=15)
for k in range(3):
    text(XM - 12, TOP + k * C + C / 2 + 5, k + 1, RED, size=11)
    text(XM + k * C + C / 2, TOP - 20, k + 1, BLUE, size=11)
text(XM - 12, TOP - 20, it("i") + " \\ " + it("j"), size=11)
arrow((XM + 8, TOP - 10), (XM + 3 * C - 6, TOP - 10), BLUE, 1.6, 7)
arrow((XA + C + 12, TOP + 6), (XA + C + 12, TOP + 3 * C - 4), BLUE, 1.6, 7)
row = " + ".join(f"({num(M[ROW][j])})({A[j]})" if M[ROW][j] < 0 else f"{M[ROW][j]}·{A[j]}" for j in range(3))
text(555, TOP + 1.5 * C - 14, it("i") + " = 2:", RED, size=13)
text(555, TOP + 1.5 * C + 6, row, size=13)
text(555, TOP + 1.5 * C + 26, f"= {num(Y[ROW])}", size=13)
write(660, 295)
