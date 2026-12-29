import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Schematic pressure profiles between the Azores high and the Icelandic low, and their geostrophic wind
Om, a, rho = 7.292e-5, 6.371e6, 1.25
phi = np.linspace(38, 65, 80)
s = (phi - 38) / 27
L = a * np.radians(27)
f = 2 * Om * np.sin(np.radians(phi))
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 3.8), sharey=True)
fig.subplots_adjust(wspace=0.15)
for hi, lo, c, lab in ((1026, 996, RED, "NAO+"), (1018, 1006, BLUE, "NAO$-$")):
    mean, amp = (hi + lo) / 2, (hi - lo) / 2
    p = mean + amp * np.cos(np.pi * s)
    dpdy = -100 * amp * np.pi / L * np.sin(np.pi * s)
    ax.plot(p, phi, color=c)
    bx.plot(-dpdy / (rho * f), phi, color=c, label=lab)
ax.set_xlabel("sea-level pressure (hPa)")
ax.set_ylabel("latitude (°N)")
bx.set_xlabel("westerly geostrophic wind (m/s)")
bx.set_xlim(0, 15)
bx.legend(frameon=False, loc="upper right")
ax.text(1016, 39, "Azores", ha="right")
ax.text(1008, 63.5, "Iceland")
save(fig)
