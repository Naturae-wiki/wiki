"""Left: drift distance of a pollen grain released at 2 m in a 3 m/s wind, against diameter (Stokes
law, density 1000 kg/m3, no turbulence). Right: share of arriving pollen accepted under gametophytic
self-incompatibility, 1 - 2/n, for n equally common S alleles.
Used by botany/plant-reproduction-and-diversity/pollination."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE


def drift(d_um):
    v = (d_um * 1e-6) ** 2 * 1000 * 9.81 / (18 * 1.8e-5)
    return 3.0 * 2.0 / v


fig = Svg(660, 350, font=13)
X = lambda d: 65 + (d - 15) / 85 * 245
Y = lambda s: 285 - s / 1000 * 225
fig.text(187, 24, "Drift in the wind", 15, weight="bold")
fig.line(65, 285, 310, 285)
fig.line(65, 285, 65, 60)
for d in (20, 40, 60, 80, 100):
    fig.line(X(d), 285, X(d), 290)
    fig.text(X(d), 306, str(d))
for s in range(0, 1001, 250):
    fig.line(60, Y(s), 65, Y(s))
    fig.text(56, Y(s) + 4, str(s), anchor="end")
fig.text(187, 332, "grain diameter (µm)")
fig.text(70, 50, "distance (m)", anchor="start")
fig.path([(X(16 + 84 * k / 70), Y(drift(16 + 84 * k / 70))) for k in range(71)], BLUE, 2.4)
for d in (30, 60):
    fig.circle(X(d), Y(drift(d)), 4, fill=BLUE, stroke=BLUE)
    fig.text(X(d) + 9, Y(drift(d)) - 9, f"{d} µm: {drift(d):.0f} m", anchor="start")

X2 = lambda n: 400 + n / 30 * 235
Y2 = lambda f: 285 - f * 225
fig.text(517, 24, "Pollen accepted by a stigma", 15, weight="bold")
fig.line(400, 285, 635, 285)
fig.line(400, 285, 400, 60)
for n in range(0, 31, 5):
    fig.line(X2(n), 285, X2(n), 290)
    fig.text(X2(n), 306, str(n))
for p in range(0, 101, 25):
    fig.line(395, Y2(p / 100), 400, Y2(p / 100))
    fig.text(391, Y2(p / 100) + 4, str(p), anchor="end")
fig.text(517, 332, "number of S alleles")
fig.text(405, 50, "accepted (%)", anchor="start")
for n in range(3, 31):
    fig.circle(X2(n), Y2(1 - 2 / n), 3, fill=RED, stroke=RED)
fig.text(X2(3) + 9, Y2(1 / 3) + 5, "3 alleles: 33%", anchor="start")
fig.text(X2(20), Y2(0.9) + 26, "20 alleles: 90%")
fig.save(__file__)
