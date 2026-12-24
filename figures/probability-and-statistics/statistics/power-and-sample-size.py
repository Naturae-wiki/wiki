"""Sampling distribution of a difference of means under no effect and under an effect of 5
(sigma = 10), for 20 and 63 per group; the shaded area is the power. Used by
statistical-power-and-sample-size."""
from math import sqrt
from statistics import NormalDist
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

z = NormalDist().inv_cdf(0.975)
d = Diagram(720, 500)
lo, hi, top = -16, 15, 0.25
for k, n in enumerate((20, 63)):
    se = 10 * sqrt(2 / n)
    y0 = 200 + k * 240
    at = d.axes(40, y0, 650, 150, [((v - lo) / (hi - lo), v) for v in (-15, -10, -5, 0, 5, 10, 15)], [],
                xlabel="observed difference of means" if k else "")
    xs = [lo + (hi - lo) * i / 200 for i in range(201)]
    null, alt = NormalDist(0, se), NormalDist(5, se)
    px = lambda f, x: at((x - lo) / (hi - lo), f.pdf(x) / top)
    c = z * se
    pts = [at((c - lo) / (hi - lo), 0)] + [px(alt, x) for x in [c] + [x for x in xs if x > c]] + [at(1, 0)]
    d.lines.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{PALE["blue"]}"/>')
    d.line([px(null, x) for x in xs], color=INK, lw=2, dash="6 4")
    d.line([px(alt, x) for x in xs], color=BLUE, lw=2.2)
    for s in (-1, 1):
        x = at((s * c - lo) / (hi - lo), 0)[0]
        d.line([(x, y0), (x, y0 - 160)], color=RED, lw=1.3)
        d.text(x, y0 - 168, f"{s * c:.2f}".replace("-", "−"), size=12, color=RED)
    power = 1 - alt.cdf(c) + alt.cdf(-c)
    d.text(45, y0 - 125, f"{n} per group", size=15, bold=True, anchor="start")
    d.text(690, y0 - 125, f"power {power:.2f} (shaded)", size=14, color=BLUE, anchor="end")
    d.text(45, y0 - 100, "dashed: no effect", size=13, anchor="start")
    d.text(690, y0 - 100, "solid: true effect 5", size=13, anchor="end")
d.save(__file__)
