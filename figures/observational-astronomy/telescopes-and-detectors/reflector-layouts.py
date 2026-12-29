"""Ray paths in three reflecting telescope layouts, computed from the mirror shapes: a Newtonian
(parabolic primary, flat diagonal), a Cassegrain (parabolic primary, convex hyperbolic secondary
sharing its focus) and a Schmidt camera (spherical mirror, corrector plate at its centre of curvature,
curved focal surface). Used by observational-astronomy/telescopes-and-detectors/telescope-optical-designs."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

d = Diagram(660, 580)
H = 50                         # half-aperture in pixels
def mirror_par(x0, y0, f):     # parabola opening to the left, vertex at (x0, y0): x = x0 - h^2/(4f)
    pts = [(x0 - h * h / (4 * f), y0 + h) for h in range(-H - 4, H + 5, 2)]
    d.line(pts, color=INK, lw=3)
hs = (-40, -20, 20, 40)
# Newtonian
y0, x0, f = 90, 520, 300
mirror_par(x0, y0, f); xf = x0 - f; xd = xf + 60
d.line([(xd - 14, y0 - 14), (xd + 14, y0 + 14)], color=INK, lw=3)
for h in hs:
    xm = x0 - h * h / (4 * f)
    t = ((xm - xd) - h) / ((xm - xf) - h)   # X = P + t(F - P) on the diagonal x - xd = y - y0
    X = (xm + t * (xf - xm), y0 + h - t * h)
    d.line([(150, y0 + h), (xm, y0 + h), X, (xd, y0 - 60)], color=BLUE, lw=1)
d.node(xd, y0 - 60, "", r=3.5, fill=RED)
d.text(xd, y0 - 74, "focus", size=12, color=RED)
d.text(30, y0 - 10, "Newtonian", size=15, bold=True, anchor="start")
d.text(30, y0 + 12, "flat diagonal", size=12, anchor="start")
d.text(30, y0 + 28, "sends light sideways", size=12, anchor="start")
# Cassegrain
y0, x0, f = 285, 520, 160
mirror_par(x0, y0, f)
F1 = (x0 - f, y0); F2 = (x0 + 50, y0)
xs = x0 - 115                            # secondary vertex position
c = math.dist((xs, y0), F2) - math.dist((xs, y0), F1)
for h in hs:
    xm = x0 - h * h / (4 * f); P = (xm, y0 + h)
    lo, hi = 0.0, 1.0                    # find X on P->F1 with |XF2| - |XF1| = c
    for _ in range(60):
        m = (lo + hi) / 2; X = (P[0] + m * (F1[0] - P[0]), P[1] + m * (F1[1] - P[1]))
        if math.dist(X, F2) - math.dist(X, F1) > c: hi = m
        else: lo = m
    d.line([(150, y0 + h), P, X, F2], color=BLUE, lw=1)
sec = []
for yy in range(-16, 17, 2):            # draw secondary: points with the same constant
    lo, hi = F1[0], x0
    for _ in range(60):
        m = (lo + hi) / 2
        if math.dist((m, y0 + yy), F2) - math.dist((m, y0 + yy), F1) > c: lo = m
        else: hi = m
    sec.append((m, y0 + yy))
d.line(sec, color=INK, lw=3)
d.box(x0 - 14, y0 - 8, 22, 16, fill="#ffffff", stroke="#ffffff", lw=0)  # hole in the primary
d.node(*F2, "", r=3.5, fill=RED); d.text(F2[0] + 8, y0 - 14, "focus", size=12, color=RED, anchor="start")
d.text(30, y0 - 10, "Cassegrain", size=15, bold=True, anchor="start")
d.text(30, y0 + 12, "convex secondary,", size=12, anchor="start")
d.text(30, y0 + 28, "focus behind primary", size=12, anchor="start")
# Schmidt: spherical mirror radius Rc, corrector at centre of curvature
y0, Rc = 470, 300; xc = 540 - Rc
arc = [(xc + Rc * math.cos(a), y0 + Rc * math.sin(a)) for a in [math.radians(t / 2) for t in range(-22, 37)]]
d.line(arc, color=INK, lw=3)
d.line([(xc, y0 - 58), (xc, y0 + 58)], color=GREY, lw=4)
fs = [(xc + Rc / 2 * math.cos(a), y0 + Rc / 2 * math.sin(a)) for a in [math.radians(t) for t in range(-6, 7)]]
d.line(fs, color=RED, lw=2)
for ang in (0, 6):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a)
    fx, fy = xc + Rc / 2 * ux, y0 + Rc / 2 * uy          # focus on the curved surface for this field
    for h in (-40, 0, 40):
        x1, y1 = xc, y0 + h                               # crossing the corrector plate
        b = (x1 - xc) * ux + (y1 - y0) * uy; cc = (x1 - xc) ** 2 + (y1 - y0) ** 2 - Rc * Rc
        tt = -b + math.sqrt(b * b - cc)
        mx, my = x1 + tt * ux, y1 + tt * uy
        col, dash = (BLUE, None) if ang == 0 else (GREEN, "4 3")
        d.line([(x1 - 60 * ux, y1 - 60 * uy), (x1, y1), (mx, my), (fx, fy)], color=col, lw=1, dash=dash)
d.text(xc, y0 - 72, "corrector plate", size=12)
d.text(xc + Rc / 2 - 10, y0 - 52, "curved focal surface", size=12, color=RED)
d.text(30, y0 - 10, "Schmidt", size=15, bold=True, anchor="start")
d.text(30, y0 + 12, "spherical mirror,", size=12, anchor="start")
d.text(30, y0 + 28, "wide field", size=12, anchor="start")
d.save(__file__)
