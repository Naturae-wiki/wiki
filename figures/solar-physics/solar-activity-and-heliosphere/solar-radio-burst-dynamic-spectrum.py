"""Schematic dynamic spectrum of solar radio bursts. The tracks of types III and II are computed:
plasma frequency of an isothermal hydrostatic corona (1.5 MK, mean mass 0.6 proton masses,
150 MHz at 1.5 solar radii) met by a beam at 0.2 c and by a shock at 1500 km/s.
Types IV and V are drawn by hand to show their appearance.
Used by content/solar-physics/solar-activity-and-heliosphere/solar-radio-bursts.md"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

R = 6.96e8                                                    # m
H0 = 1.381e-23 * 1.5e6 / (0.6 * 1.6726e-27 * 274)             # scale height at the surface, m
fp = lambda x: 150 * math.exp(R / 2 / H0 * (1 / x - 1 / 1.5))  # MHz at x solar radii
FLO, FHI = 20, 500
d = Diagram(760, 440)
yb, ht = 370, 310
Y = lambda f: yb - ht * math.log(f / FLO) / math.log(FHI / FLO)


def frame(x, w, ticks, label, tmax):
    d.line([(x, yb - ht), (x, yb), (x + w, yb)])
    for t in ticks:
        d.line([(x + w * t / tmax, yb), (x + w * t / tmax, yb + 5)])
        d.text(x + w * t / tmax, yb + 17, t, size=13)
    for f in (20, 50, 100, 200, 500):
        d.line([(x - 5, Y(f)), (x, Y(f))])
        d.text(x - 9, Y(f), f, size=13, anchor="end")
    d.text(x + w / 2, yb + 40, label, size=13)


def track(x0, w, tmax, v, r0, h, t0=0.0, unit=1.0):
    pts, r = [], r0
    while r < 6:
        f = h * fp(r)
        if FLO <= f <= FHI and t0 + (r - r0) * R / v / unit <= tmax:
            pts.append((x0 + w * (t0 + (r - r0) * R / v / unit) / tmax, Y(f)))
        r += 0.03
    return pts


d.text(14, 16, "frequency (MHz)", size=13, anchor="start")
# (a) first minute
ax, aw = 60, 190
frame(ax, aw, (0, 20, 40, 60), "time (s)", 60)
d.text(ax + aw / 2, 38, "(a) type III, enlarged", bold=True)
F, Hm = track(ax, aw, 60, 6e7, 1.1, 1), track(ax, aw, 60, 6e7, 1.1, 2)
d.line(F, color=RED, lw=5)
d.line(Hm, color=RED, lw=3, dash="8 4")
d.text(ax + 26, Y(33), "F", bold=True, color=RED)
d.text(ax + 88, Y(78), "H", bold=True, color=RED)
# (b) thirty minutes
bx, bw = 330, 415
X = lambda t: bx + bw * t / 30
frame(bx, bw, (0, 5, 10, 15, 20, 25, 30), "time (min)", 30)
d.text(bx + bw / 2, 38, "(b) after a large flare", bold=True)
for t0 in (1.6, 2.1, 2.8):
    d.line(track(bx, bw, 30, 6e7, 1.1, 1, t0, 60), color=RED, lw=3)
d.shapes.append(f'<path d="M{X(3.6):.0f} {Y(130):.0f} L{X(4.9):.0f} {Y(110):.0f} L{X(5.6):.0f} {Y(24):.0f} L{X(3.7):.0f} {Y(24):.0f} Z" '
                f'fill="{PALE["red"]}" stroke="{RED}" stroke-width="1" stroke-dasharray="2 3"/>')
d.line(track(bx, bw, 30, 1.5e6, 1.5, 1, 5, 60), color=BLUE, lw=6)
d.line(track(bx, bw, 30, 1.5e6, 1.5, 2, 5, 60), color=BLUE, lw=3, dash="9 4")
d.shapes.append(f'<path d="M{X(12):.0f} {Y(470):.0f} L{X(30):.0f} {Y(470):.0f} L{X(30):.0f} {Y(75):.0f} L{X(22):.0f} {Y(110):.0f} L{X(14.5):.0f} {Y(210):.0f} Z" '
                f'fill="{PALE["ochre"]}" stroke="{OCHRE}" stroke-width="1"/>')
d.text(X(2.2), Y(470) - 12, "III", bold=True, color=RED)
d.text(X(4.5), Y(32), "V", bold=True, color=RED)
d.text(X(7.6), Y(42), "II  F", bold=True, color=BLUE)
d.text(X(10.4), Y(195), "II  H", bold=True, color=BLUE)
d.text(X(21), Y(270), "IV (continuum)", bold=True, color="#7a5210")
d.text(380, 430, "F: at the plasma frequency (solid). H: at twice that frequency (dashed).", size=13)
d.save(__file__)
