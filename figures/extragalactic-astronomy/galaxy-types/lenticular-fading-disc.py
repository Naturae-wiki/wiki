"""Two computed panels for the page extragalactic-astronomy/galaxy-types/lenticular-galaxies.

Left: fading in magnitudes of a disc that formed stars steadily for 10 Gyr and then stopped, and of the whole
galaxy when a constant bulge gave 20 percent of the light (populations fade as age^-0.8, constant before 3 Myr).
Right: surface brightness of bulge (de Vaucouleurs, half-light radius 1 kpc) plus disc (scale length 3 kpc) before
star formation stops and 2 Gyr after. The disc centre is set to 21 mag per square arcsecond for illustration.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
T, T0, BT = 10, 0.003, 0.2
L0 = 5 * (T**0.2 - T0**0.2) + T0**0.2
fade = lambda t: 5 * ((T + t)**0.2 - t**0.2) / L0

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9))
t = np.concatenate([[0.003, 0.02, 0.05], np.linspace(0.1, 5, 40)])
a.plot(t, -2.5 * np.log10(fade(t)), color=BLUE)
a.plot(t, -2.5 * np.log10(BT + (1 - BT) * fade(t)), color=RED, ls="--")
a.text(4.9, 1.62, "disc", color=BLUE, fontsize=12, ha="right", va="center")
a.text(4.9, 0.8, "whole galaxy", color=RED, fontsize=12, ha="right", va="center")
a.set(xlim=(0, 5), ylim=(1.8, 0), xticks=range(6), yticks=[0, 0.5, 1, 1.5],
      xlabel="time since star formation stopped (Gyr)", ylabel="fading (magnitudes)")

R = np.linspace(0.1, 14, 50)
disc = np.exp(-R / 3)
Ie = BT / (1 - BT) * 2 * np.pi * 9 / 22.665          # same total light as the assumed bulge share
bulge = Ie * np.exp(-7.669 * (R**0.25 - 1))
mu = lambda x: 21 - 2.5 * np.log10(x)
b.plot(R, mu(bulge + disc), color=BLUE)
b.plot(R, mu(bulge + fade(2) * disc), color=RED, ls="--")
b.plot(R, mu(bulge), color=INK, ls=":", lw=1.6)
b.text(8.6, 22.9, "spiral", color=BLUE, fontsize=12)
b.text(13.9, 27.65, "after 2 Gyr", color=RED, fontsize=12, ha="right")
b.text(4.6, 26.0, "bulge", color=INK, fontsize=12, ha="right")
b.set(xlim=(0, 14), ylim=(28, 17), xticks=[0, 4, 8, 12], yticks=[18, 20, 22, 24, 26, 28],
      xlabel="radius (kpc)", ylabel="mag per square arcsecond")
fig.tight_layout(w_pad=3)
save(fig)
