"""A radiosonde ascent at 5 m/s to scale, and a sketch of what each upper-air system samples in a day."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw=dict(width_ratios=[1, 1.25]))
# standard atmosphere, height in km -> pressure in hPa, temperature in K
def atm(z):
    if z <= 11:
        T = 288.15 - 6.5 * z
        return 1013.25 * (T / 288.15) ** 5.2559, T
    if z <= 20:
        return 226.32 * np.exp(-(z - 11) / 6.3416), 216.65
    T = 216.65 + (z - 20)
    return 54.75 * (T / 216.65) ** -34.163, T
a.plot([-60, 50], [0, 33], color=INK, lw=1.2)
for z in (0, 8, 16, 24, 32):
    p, T = atm(z)
    ratio = (1013.25 / p * T / 288.15) ** (1 / 3)
    print(z, round(p, 1), round(T, 1), round(ratio, 2))
    a.plot(-60 + z / .3, z, "o", ms=8 * ratio, mfc="white", mec=RED, mew=1.4)
    side = 1 if z > 20 else -1
    a.text(-60 + z / .3 + side * (8 + 4 * ratio), z, f"{p:.0f} hPa", ha="left" if z > 20 else "right", va="center", fontsize=9)
a.axvline(0, color=INK, lw=1, ls=":")
a.text(3, 2, "nominal time", fontsize=9)
a.set(xlim=(-115, 120), ylim=(-2, 37), xticks=[-60, 0, 60], yticks=[0, 10, 20, 30],
      xlabel="minutes from nominal time", ylabel="height (km)", title="One ascent")
b.fill_between([0, 24], .5, 15, color=OCHRE, alpha=.25, lw=0)
b.text(1.2, 16, "wind profiler, all day", fontsize=9)
for h in (-1, 11, 23):
    b.plot([h, h + 1.83], [0, 33], color=INK, lw=2)
b.text(13.4, 29, "radiosondes", fontsize=9)
for h, w in ((2.5, 6), (14.5, 7)):
    b.plot([h, h + .5, h + w - .5, h + w], [0, 11, 11, 0], "--", color=BLUE, lw=1.6)
b.text(17.9, 8.6, "aircraft", color=BLUE, fontsize=9, ha="center")
b.set(xlim=(0, 24), ylim=(-2, 37), xticks=[0, 6, 12, 18, 24], yticks=[0, 10, 20, 30],
      xlabel="hour (UTC)", title="One day (sketch)")
fig.tight_layout()
save(fig)
