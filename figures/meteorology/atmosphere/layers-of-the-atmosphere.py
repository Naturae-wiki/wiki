"""Temperature and overlying mass against height, to 85 km, from the piecewise linear profile of the
US Standard Atmosphere 1976 (geopotential heights; breakpoints below). Above 85 km only a dotted arrow.
Used by content/meteorology/atmosphere/vertical-structure-of-the-atmosphere.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

R, G0 = 287.053, 9.80665
B = [(0, 288.15), (11, 216.65), (20, 216.65), (32, 228.65), (47, 270.65), (51, 270.65), (71, 214.65),
     (84.852, 186.95)]


def pressure(h):
    p = 101325.0
    for (h0, t0), (h1, t1) in zip(B, B[1:]):
        top, lapse = min(h, h1), (t1 - t0) / (h1 - h0)
        if lapse == 0:
            p *= np.exp(-G0 * (top - h0) * 1000 / (R * t0))
        else:
            p *= (1 + lapse * (top - h0) / t0) ** (-G0 * 1000 / (R * lapse))
        if h <= h1:
            break
    return p


fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 5.0), sharey=True, gridspec_kw={"width_ratios": [1.35, 1]})
for ax in (a, b):
    for h in (11, 49, 85):
        ax.axhline(h, color=INK, lw=0.8, ls=(0, (4, 3)))
a.plot([t for _, t in B], [h for h, _ in B], color=RED, lw=2.4)
a.annotate("", xy=(232, 99), xytext=(187, 86), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2, ls=":"))
for y, s in ((4.5, "troposphere"), (28, "stratosphere"), (66, "mesosphere"), (94.5, "thermosphere")):
    a.text(173 if y < 80 else 304, y, s, va="center", ha="left" if y < 80 else "right")
for y, s in ((11, "tropopause"), (49, "stratopause"), (85, "mesopause")):
    a.text(305, y + (-0.8 if y == 49 else 0.8), s, ha="right", va="top" if y == 49 else "bottom")
a.set(xlim=(172, 306), ylim=(0, 100), xlabel="temperature (K)", ylabel="height (km)",
      xticks=[180, 210, 240, 270], yticks=[0, 20, 40, 60, 80, 100])
h = np.concatenate([np.arange(0, 85, 6), [84.85]])
b.semilogx([pressure(x) / 1013.25 for x in h], h, color=BLUE)
for x in (5.5, 11, 49):
    f = pressure(x) / 1013.25
    b.plot([f], [x], "o", color=BLUE, ms=5)
    b.text(f * 1.7, x + (1.2 if x > 6 else -0.5), f"{f:.0f}%" if f > 1 else f"{f:.2f}%", va="bottom" if x > 6 else "center")
b.set(xlim=(2e-4, 600), xlabel="share of the air's mass above (%)", xticks=[1e-3, 0.1, 10])
b.set_xticklabels(["0.001", "0.1", "10"])
b.minorticks_off()
fig.tight_layout(w_pad=1.5)
save(fig)
