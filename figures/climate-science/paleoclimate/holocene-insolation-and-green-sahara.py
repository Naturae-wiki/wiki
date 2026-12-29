import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def Q(lat, tilt, ar2, S=1361.0):
    p, d = np.radians(lat), np.radians(tilt)
    H = np.arccos(np.clip(-np.tan(p) * np.tan(d), -1, 1))
    return S / np.pi * ar2 * (H * np.sin(p) * np.sin(d) + np.cos(p) * np.cos(d) * np.sin(H))

e = 0.0167
lat = np.linspace(-66, 89.9, 120)
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8))
a.plot(lat, Q(lat, 24.0, (1 - e)**-2), color=RED)
a.plot(lat, Q(lat, 23.44, (1 + e)**-2), color=BLUE)
a.text(-50, 420, "early Holocene", color=RED, fontsize=10)
a.text(5, 330, "today", color=BLUE, fontsize=10)
a.set(xlabel="latitude (degrees north)", ylabel=r"June solstice insolation (W/m$^2$)",
      xlim=(-66, 90), ylim=(0, 600), xticks=[-60, -30, 0, 30, 60, 90])
a.text(0.0, 1.03, "a", transform=a.transAxes, weight="bold")

P1, P2 = 100.0, 300.0
g = 0.75
b.plot([20, 100, 150, 180], [20, 100, 300, 330], color=OCHRE)
bb = 240.0
b.plot([20, 100], [20, 100], color=GREEN, ls=(0, (3, 2)))
b.plot([60, 100], [300, 100], color=GREEN, ls="--", lw=1.2)
b.plot([60, 180], [300, 420], color=GREEN)
b.annotate("", (60, 66), (60, 294), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
b.text(98, 372, "b = 240", color=GREEN, fontsize=10, ha="right")
b.text(140, 225, "b = 150", color=OCHRE, fontsize=10)
b.text(56, 180, "collapse", fontsize=9, ha="right")
b.set(xlabel=r"background rainfall $P_b$ (mm/yr)", ylabel="steady rainfall P (mm/yr)", xlim=(20, 180), ylim=(0, 440))
b.text(0.0, 1.03, "b", transform=b.transAxes, weight="bold")
fig.tight_layout()
save(fig)
