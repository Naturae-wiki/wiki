import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Simply supported beam: span 6 m, uniform load 10 kN/m, point load 12 kN at 2 m
L, w, P, a = 6.0, 10.0, 12.0, 2.0
RA = w * L / 2 + P * (L - a) / L
RB = w * L + P - RA
x0 = (RA - P) / w  # zero of the shear, to the right of the point load


def moment(x):
    return RA * x - w * x**2 / 2 - P * np.clip(x - a, 0, None)


fig, (b, v, m) = plt.subplots(3, 1, figsize=(7, 7.6), sharex=True,
                              gridspec_kw=dict(height_ratios=[1.15, 1.2, 1.2], hspace=0.16))
b.fill_between([0, L], 0, 0.3, color=INK, alpha=0.25, lw=0)
b.plot([0, L, L, 0, 0], [0, 0, 0.3, 0.3, 0], color=INK, lw=1.2)
for x in np.linspace(0, L, 13):
    arrow(b, (x, 0.85), (0, -0.55), color=BLUE, lw=1)
b.plot([0, L], [0.85, 0.85], color=BLUE, lw=1)
b.text(4.5, 0.95, "10 kN/m", color=BLUE, ha="center", va="bottom")
arrow(b, (a, 1.6), (0, -1.3), color=RED, lw=2.4)
b.text(a + 0.1, 1.4, "12 kN", color=RED, va="center")
for x, R in ((0, RA), (L, RB)):
    arrow(b, (x, -0.95), (0, 0.95), color=INK, lw=2.4)
    b.text(x + (0.12 if x == 0 else -0.12), -0.6, f"{R:.0f} kN", ha="left" if x == 0 else "right", va="center")
b.set_ylim(-1.05, 1.75)
b.axis("off")

v.fill_between([0, a], [RA, RA - w * a], color=BLUE, alpha=0.18, lw=0)
v.fill_between([a, L], [RA - w * a - P, -RB], color=BLUE, alpha=0.18, lw=0)
v.plot([0, 0, a, a, L, L], [0, RA, RA - w * a, RA - w * a - P, -RB, 0], color=BLUE)
v.text(0.1, RA + 1, "38", va="bottom")
v.text(a + 0.08, 19, "18", va="bottom")
v.text(a - 0.08, 5, "6", ha="right", va="center")
v.text(L - 0.12, -RB - 1, "−34", ha="right", va="top")
v.set_ylabel("shear $V$ (kN)")
v.set_ylim(-52, 50)

x = np.unique(np.r_[np.linspace(0, L, 61), a, x0])
m.fill_between(x, moment(x), color=RED, alpha=0.18, lw=0)
m.plot(x, moment(x), color=RED)
m.plot([a, x0], [moment(a), moment(x0)], "o", color=INK, ms=4)
m.text(a - 0.12, moment(a) + 2, "56", ha="right", va="bottom")
m.text(x0 + 0.05, moment(x0) + 3, "57.8 at $x$ = 2.6 m", va="bottom")
m.set_ylabel("moment $M$ (kN m)")
m.set_xlabel("$x$ (m)")
m.set_ylim(0, 74)
for ax in (v, m):
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(x0, color=INK, lw=0.9, ls="--")
    ax.set_xlim(-0.15, L + 0.15)
fig.align_ylabels()
save(fig)
