"""Renormalization group of phi^4 theory: running coupling and flow in theory space.

Left: coupling with value 5 at mu0, evolved with the one-loop equation (solid) and with the first
one and two logarithms of its expansion (dotted, dashed). Right: flow of the dimensionless phi^4
and phi^6 couplings u and g in d = 4 as the cutoff is lowered, from Wilson's one-loop equations with
the mass set to zero; the starting values of g are forgotten.
Used by content/quantum-field-theory/renormalization/renormalization-group.md.

Run: python figures/quantum-field-theory/renormalization/running-and-flow.py
"""
from math import log, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def txt(x, y, s, anchor="middle", size=12, fill=INK, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    left = {"middle": x - box / 2, "start": x - 2, "end": x - box + 2}[anchor]
    rect = (f'<rect x="{left:.1f}" y="{y - size:.1f}" width="{box}" height="{size + 4}" '
            f'fill="#fff"/>' if box else "")
    return (f'{rect}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'fill="{fill}">{s}</text>')


def sup(n):
    """Superscript digit."""
    return "⁰¹²³⁴⁵⁶⁷⁸⁹"[n]


def line(pts, color, dash="", width=2):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}"{extra}/>'


def save(w, h, lines, text):
    out = "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
                     f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
                     '<g fill="none" stroke-linejoin="round">', *lines, "</g>", *text, "</svg>"])
    Path(__file__).with_suffix(".svg").write_text(out + "\n", encoding="utf-8")


N = 16 * pi ** 2
W, H, Y0, Y1 = 690, 340, 280, 34
L, T = [], []

# --- Left: running coupling ---
B = 3 / N * 5.0          # beta coefficient times lambda(mu0)


def px(e):               # log10(Q/mu0), 0 to 4
    return 52 + e / 4 * 262


def py(v):               # coupling, 0 to 30
    return Y0 - v / 30 * (Y0 - Y1)


L.append(f'<path d="M{px(0)} {Y1}V{Y0}H{px(4)}" stroke="{INK}"/>')
ticks = "".join(f"M{px(e):.1f} {Y0}v5" for e in range(5))
ticks += "".join(f"M{px(0)} {py(v):.1f}h-5" for v in range(0, 31, 5))
L.append(f'<path d="{ticks}" stroke="{INK}"/>')
grid = [i / 15 for i in range(61)]
full = [(px(e), py(5 / (1 - B * e * log(10)))) for e in grid if 5 / (1 - B * e * log(10)) < 30]
L.append(line(full, BLUE))
L.append(line([(px(e), py(5 * (1 + B * e * log(10)))) for e in (0, 4)], RED, "2 3"))
L.append(line([(px(e), py(5 * (1 + B * e * log(10) + (B * e * log(10)) ** 2))) for e in grid], GREEN,
              "7 4"))
for e in range(5):
    T.append(txt(px(e), Y0 + 18, f"10{sup(e)}"))
for v in range(0, 31, 5):
    T.append(txt(px(0) - 9, py(v) + 4, v, "end"))
T.append(txt(px(2), Y0 + 40, "Q / μ₀"))
T.append(txt(px(0) - 40, 18, "coupling λ", "start"))
for i, (s, c, dash) in enumerate((("solution of the flow", BLUE, ""), ("two logarithms", GREEN, "7 4"),
                                  ("one logarithm", RED, "2 3"))):
    L.append(line([(66, 52 + 20 * i), (96, 52 + 20 * i)], c, dash))
    T.append(txt(103, 56 + 20 * i, s, "start"))

# --- Right: flow in the (u, g) plane ---


def qx(u):               # 0 to 12
    return 410 + u / 12 * 265


def qy(g):               # -200 to 400
    return Y0 - (g + 200) / 600 * (Y0 - Y1)


def rhs(u, g):
    return (-3 * u * u + g) / N, -2 * g + (30 * u ** 3 - 15 * u * g) / N


def flow(u, g, ell, n=400):
    """Midpoint integration over ell = ln(initial cutoff / cutoff)."""
    h, pts = ell / n, [(u, g)]
    for _ in range(n):
        a, b = rhs(u, g)
        a, b = rhs(u + h * a / 2, g + h * b / 2)
        u, g = u + h * a, g + h * b
        pts.append((u, g))
    return pts


L.append(f'<path d="M{qx(0)} {Y1}V{Y0}H{qx(12)}" stroke="{INK}"/>')
ticks = "".join(f"M{qx(u):.1f} {Y0}v5" for u in range(0, 13, 2))
ticks += "".join(f"M{qx(0)} {qy(g):.1f}h-5" for g in range(-200, 401, 100))
L.append(f'<path d="{ticks}" stroke="{INK}"/>')
L.append(line([(qx(0), qy(0)), (qx(12), qy(0))], INK, "2 4", 1))


def arrow(p, q, color):
    (x1, y1), (x2, y2) = p, q
    r = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    a, b = (x2 - x1) / r, (y2 - y1) / r
    return (f'<path d="M{x2 + 5 * a:.1f} {y2 + 5 * b:.1f}L{x2 - 5 * a - 4 * b:.1f} '
            f'{y2 - 5 * b + 4 * a:.1f}L{x2 - 5 * a + 4 * b:.1f} {y2 - 5 * b - 4 * a:.1f}z" fill="{color}"/>')


for u0, g0, color in ((10, 380, RED), (11, -180, RED), (6.5, 380, RED), (8, -180, RED),
                      (3, 380, RED), (5, -180, RED)):
    pts = [(qx(u), qy(g)) for u, g in flow(u0, g0, 5)]
    L.append(line(pts[::12], color, "", 1.6))
    L.append(arrow(pts[30], pts[34], color))
    L.append(f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="3" fill="{color}"/>')
common = [(qx(u), qy(g)) for u, g in flow(14, 180, 400, 20000) if u < 11.8]
L.append(line(common[:600:20] + common[600::400], BLUE, "", 3.2))
L.append(arrow(common[200], common[215], BLUE))
L.append(f'<circle cx="{qx(0)}" cy="{qy(0):.1f}" r="5" fill="{INK}"/>')
for u in range(0, 13, 2):
    T.append(txt(qx(u), Y0 + 18, u))
for g in range(-200, 401, 100):
    T.append(txt(qx(0) - 9, qy(g) + 4, str(g).replace("-", "−"), "end"))
T.append(txt(qx(6), Y0 + 40, "φ⁴ coupling u"))
T.append(txt(qx(0) - 40, 18, "φ⁶ coupling g", "start"))
T.append(txt(qx(0.2), qy(28), "common line", "start", 11, BLUE))
T.append(txt(qx(0) + 8, qy(-120), "free massless", "start", 11))
T.append(txt(qx(0) + 8, qy(-120) + 13, "theory", "start", 11))
save(W, H, L, T)
