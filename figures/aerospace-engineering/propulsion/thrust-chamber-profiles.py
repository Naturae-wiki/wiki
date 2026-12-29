import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Ideal gas, gamma = 1.2, conical nozzle of 15 degrees half-angle, exit area 16 times the throat. Lengths in throat radii.
g = 1.2
F = lambda M: ((2 / (g + 1)) * (1 + (g - 1) / 2 * M * M)) ** ((g + 1) / (2 * (g - 1))) / M
sub, sup = np.linspace(0.05, 1, 3000), np.linspace(1, 5, 3000)
wall = lambda x: 1 + np.tan(np.radians(15)) * (np.hypot(x, 0.8) - 0.8)  # rounded throat, then a cone
L = np.sqrt((3 / np.tan(np.radians(15)) + 0.8) ** 2 - 0.8**2)
x = np.r_[-5, -3, np.linspace(-3, 0, 14)[1:], L * np.linspace(0, 1, 26)[1:] ** 1.5]
r = np.where(x < -3, 2.0, np.where(x <= 0, 1.5 + 0.5 * np.cos(np.pi * (x + 3) / 3), wall(x)))
M = np.where(x <= 0, np.interp(r**2, F(sub)[::-1], sub[::-1]), np.interp(r**2, F(sup), sup))
th = 1 + (g - 1) / 2 * M * M
fig, (top, ax) = plt.subplots(2, 1, figsize=(7, 6.4), sharex=True, height_ratios=[1.45, 1.6])
top.fill_between(x, -r, r, color=OCHRE, alpha=0.18, lw=0)
for s in (1, -1):
    top.plot(x, s * r, color=INK, lw=3)
top.plot([-5, -5], [-2, 2], color=INK, lw=5)
for y in (-1.2, 0, 1.2):
    arrow(top, (-6.4, y), (1.3, 0), color=BLUE)
arrow(top, (7.8, 0), (2.8, 0), color=RED)
top.text(-3.3, 0, "chamber\n$p_0,\\ T_0$", ha="center", va="center")
top.text(0, 1.75, "throat $A_t$", ha="center")
top.text(12.2, 0, "exit\n$A_e, p_e$", ha="left", va="center")
top.text(-6.4, 2.3, "propellants", color=BLUE)
top.set_aspect("equal")
top.set_ylim(-4.3, 4.3)
top.axis("off")
ax.plot(x, th ** (-g / (g - 1)), color=BLUE, ls="--")
ax.plot(x, 1 / th, color=RED, ls="-.")
ax.plot(x, np.sqrt(1 - 1 / th), color=INK)
ax.text(1.5, 0.27, "$p/p_0$", color=BLUE)
ax.text(3.6, 0.69, "$v/v_\\mathrm{max}$")
ax.text(9.4, 0.5, "$T/T_0$", color=RED)
ax.axvline(0, color=INK, lw=0.7, ls=":")
ax.set_ylim(0, 1.05)
ax.set_yticks([0, 0.5, 1])
ax.set_xticks([-5, 0, 5, 10])
ax.set_xlim(-6.6, 14)
ax.set_xlabel("distance from the throat (throat radii)")
ax.set_ylabel("fraction")
fig.tight_layout()
save(fig)
