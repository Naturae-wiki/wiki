"""A uniform rod as a physical pendulum: two pivots with the same period.

Left: a 1 m rod hung from a pivot O, 0.40 m above its centre of mass G; C is the centre of
oscillation, 0.608 m below O. Right: period of the rod against the distance d of the pivot from
G; the pivots at d = 0.400 m and at d = 0.208 m (C itself) give the same period.
Used by content/mechanics/oscillations/physical-pendulum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/physical-pendulum-conjugate-pivots.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def poly(points, color=INK, width=2, dash=""):
    path("M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points), color, width, dash)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

K2 = 1 / 12                                          # radius of gyration squared, m^2
D1 = 0.40
D2 = K2 / D1


def period(d):
    return 2 * pi * sqrt((d + K2 / d) / 9.81)


# --- Left: the rod, tilted by 18 degrees about O ---
OX, OY, S, A = 78, 64, 225, radians(18)              # S = pixels per metre


def at(d, side=0):
    """Point of the rod at distance d below O, shifted sideways by `side` pixels."""
    return OX + S * d * sin(A) + side * cos(A), OY + S * d * cos(A) - side * sin(A)


corners = [at(D1 - 0.5, -8), at(D1 - 0.5, 8), at(D1 + 0.5, 8), at(D1 + 0.5, -8)]
path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in corners) + "Z", INK, 1.4, "", "#efe9df")
path(f"M{OX} {OY}V298", INK, 0.9, "4 3")
r = 190
path(f"M{OX} {OY + r}A{r} {r} 0 0 0 {OX + r * sin(A):.1f} {OY + r * cos(A):.1f}", INK, 1)
text(OX + 30, OY + r + 13, it("θ"), "middle")
for d, name, c in ((0, "O", INK), (D1, "G", RED), (D1 + D2, "C", BLUE)):
    x, y = at(d)
    if name == "C":
        out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{c}"/>')
    else:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}"/>')
    lx, ly = at(d, -20)
    text(lx, ly + 4, name, "middle", c, ' font-size="14"')
gx, gy = at(D1)
path(f"M{gx:.1f} {gy:.1f}v36m-4 -7l4 7l4 -7", RED, 2)
text(gx - 7, gy + 34, it("Mg"), "end", RED)


def measure(da, db, side, label, c):
    (xa, ya), (xb, yb) = at(da, side), at(db, side)
    ticks = "".join(f"M{at(d, side - 4)[0]:.1f} {at(d, side - 4)[1]:.1f}L{at(d, side + 4)[0]:.1f} {at(d, side + 4)[1]:.1f}"
                    for d in (da, db))
    path(f"M{xa:.1f} {ya:.1f}L{xb:.1f} {yb:.1f}" + ticks, c, 1.2)
    x, y = at((da + db) / 2, side + 8)
    text(x, y, label, "start", c)


measure(0, D1, 22, f'{it("d")} = 0.400 m', RED)
measure(D1, D1 + D2, 22, "0.208 m", BLUE)
measure(0, D1 + D2, 108, "O to C: 0.608 m", INK)

# --- Right: period against d ---
X0, X1, Y0, Y1 = 374, 640, 262, 24


def px(d):
    return X0 + d / 0.5 * (X1 - X0)


def py(t):
    return Y0 - (t - 1.4) / 0.8 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(i / 10):.1f} {Y0}v4" for i in range(6))
     + "".join(f"M{X0} {py(1.4 + i / 5):.1f}h-4" for i in range(5)))
poly([(px(d), py(period(d))) for d in (0.0745 + i * 0.4255 / 70 for i in range(71)) if period(d) <= 2.2], INK, 2.2)
path(f"M{X0} {py(period(D1)):.1f}H{px(D1):.1f}", INK, 1, "5 3")
for d, c in ((D1, INK), (D2, BLUE)):
    path(f"M{px(d):.1f} {py(period(d)):.1f}V{Y0}", c, 1, "5 3")
out.append(f'<circle cx="{px(D1):.1f}" cy="{py(period(D1)):.1f}" r="5" fill="{INK}"/>')
out.append(f'<rect x="{px(D2) - 4.5:.1f}" y="{py(period(D2)) - 4.5:.1f}" width="9" height="9" fill="{BLUE}"/>')
km = sqrt(K2)
out.append(f'<path d="M{px(km):.1f} {py(period(km)) - 5:.1f}l5 9h-10z" fill="{GREEN}"/>')
text(px(km), py(period(km)) + 18, "minimum,", "middle", GREEN)
text(px(km), py(period(km)) + 32, f'{it("d")} = {it("k")}', "middle", GREEN)
text(px(D2) + 4, py(period(D2)) - 12, "pivot at C", "start", BLUE)
text(px(D1), py(period(D1)) - 12, "pivot at O", "middle")
text(px(0.31), py(1.70), "same period, 1.565 s", "middle")
for i in range(6):
    text(px(i / 10), Y0 + 18, f"{i / 10:g}", "middle")
for i in range(5):
    text(X0 - 8, py(1.4 + i / 5) + 4, f"{1.4 + i / 5:.1f}", "end")
text((X0 + X1) / 2, Y0 + 38, f'distance {it("d")} of the pivot from G (m)', "middle")
text(0, 0, f'period {it("T")} (s)', "middle", INK, f' transform="translate(334 {(Y0 + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
