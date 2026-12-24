"""The Galilean transformation for a passenger walking in a moving train, drawn to scale.

Ground frame S (origin O, axis x) and train frame S' (origin O', fixed to the carriage), with
the origins coinciding at t = 0. The train moves at u = 20 m/s and the passenger walks forward
at v' = 1.5 m/s in the train. After t = 10 s the origin O' is at u t = 200 m, the passenger at
x' = v' t = 15 m in the train and at x = x' + u t = 215 m on the ground.
Used by content/mechanics/kinematics/reference-frames.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/galilean-train.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
U, V_REL, T = 20.0, 1.5, 10.0        # train speed (m/s), walking speed in the train (m/s), time (s)
CAR = (-10.0, 30.0)                  # the carriage, from x' = -10 m to x' = 30 m
X_MIN, X_MAX = -12.0, 245.0          # stretch of ground shown (m)
ROWS = [(0.0, 110), (T, 252)]        # (time, pixel row of the ground)
CAR_H = 34


def px(x):
    """Ground coordinate in metres -> pixel column."""
    return round(74 + 2.2 * x)


def arrows(xa, xb, y):
    """Path data of a horizontal line from xa to xb with an arrowhead at each end."""
    return f"M{xa} {y}H{xb}M{xa + 6} {y - 3}L{xa} {y}l6 3M{xb - 6} {y - 3}L{xb} {y}l-6 3"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


x_origin = U * T                      # position of O' on the ground at time T
x_rel = V_REL * T                     # passenger in the train frame
x_ground = x_rel + x_origin           # passenger in the ground frame (Galilean transformation)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
for t, y in ROWS:
    o, p = px(U * t), px(U * t + V_REL * t)
    ticks = "".join(f"M{px(x)} {y}v5" for x in range(0, 201, 50))
    out.append(f'<path d="M{px(X_MIN)} {y}H{px(X_MAX)}{ticks}" fill="none" stroke="{INK}"/>')
    out.append(f'<rect x="{px(U * t + CAR[0])}" y="{y - CAR_H - 1}" '
               f'width="{px(CAR[1]) - px(CAR[0])}" height="{CAR_H}" rx="4" fill="{BLUE}" '
               f'fill-opacity="0.12" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<path d="M{o} {y - CAR_H - 38}V{y}" fill="none" stroke="{BLUE}" '
               f'stroke-dasharray="4 3"/>')
    out.append(f'<text x="{o - 5}" y="{y - CAR_H - 6}" text-anchor="end" fill="{BLUE}">O′</text>')
    out.append(f'<circle cx="{p}" cy="{y - CAR_H // 2 - 1}" r="5" fill="{RED}"/>')
    out.append('<g text-anchor="middle">')
    for x in range(0, 201, 50):
        out.append(f'<text x="{px(x)}" y="{y + 18}">{"O" if x == 0 else x}</text>')
    out.append("</g>")
    label = "0" if t == 0 else f"{t:g} s"
    out.append(f'<text x="8" y="{y - CAR_H - 30}" font-weight="bold">{it("t")} = {label}</text>')
    out.append(f'<text x="{px(X_MAX) - 34}" y="{y + 18}">{it("x")} (m)</text>')

# first row: velocities
y0 = ROWS[0][1] - CAR_H // 2 - 1
xa = px(CAR[1]) + 10
out.append(f'<path d="M{xa} {y0}h44m-7 -4l7 4l-7 4" fill="none" stroke="{BLUE}" '
           f'stroke-width="2"/>')
out.append(f'<text x="{xa + 52}" y="{y0 + 4}" fill="{BLUE}">train (frame S′): '
           f'{it("u")} = {U:g} m/s</text>')
out.append(f'<circle cx="{xa + 250}" cy="{y0 - 28}" r="5" fill="{RED}"/>')
out.append(f'<text x="{xa + 262}" y="{y0 - 24}" fill="{RED}">passenger: {it("v")}′ = {V_REL:g} m/s '
           f'in the train,</text>')
out.append(f'<text x="{xa + 262}" y="{y0 - 8}" fill="{RED}">{it("v")} = {it("v")}′ + {it("u")} = '
           f'{V_REL + U:g} m/s on the ground</text>')

# second row: the three lengths of the Galilean transformation
y1 = ROWS[1][1] - CAR_H - 1
o, p = px(x_origin), px(x_ground)
out.append(f'<path d="{arrows(px(0), p, y1 - 62)}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="{arrows(px(0), o, y1 - 30)}" fill="none" stroke="{BLUE}" '
           f'stroke-dasharray="6 3"/>')
out.append(f'<path d="M{px(0)} {y1 - 70}V{ROWS[1][1]}M{p} {y1 - 70}V{y1 + 8}" fill="none" '
           f'stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<path d="{arrows(o, p, y1 - 30)}" fill="none" stroke="{RED}" stroke-width="2"/>')
out.append(f'<text x="{(px(0) + p) // 2}" y="{y1 - 68}" text-anchor="middle">passenger in S: '
           f'x = x′ + ut = {x_ground:g} m</text>')
out.append(f'<text x="{(px(0) + o) // 2}" y="{y1 - 36}" text-anchor="middle" fill="{BLUE}">'
           f'origin of S′: ut = {x_origin:g} m</text>')
out.append(f'<text x="{p + 10}" y="{y1 - 26}" fill="{RED}">{it("x")}′ = {x_rel:g} m</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
