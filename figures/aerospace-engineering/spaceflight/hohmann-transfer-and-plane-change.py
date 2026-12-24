"""Left: Hohmann transfer from low orbit to geostationary radius. Right: velocity triangle of the apogee burn."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save

mu = 398600.44  # km^3/s^2
r1, r2 = 6678.0, 42164.0
a = (r1 + r2) / 2
e = (r2 - r1) / (r2 + r1)
v2 = np.sqrt(mu / r2)
va = np.sqrt(mu * (2 / r2 - 1 / a))
lead = np.pi - np.sqrt(mu / r2**3) * np.pi * np.sqrt(a**3 / mu)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.9), width_ratios=[1, 1.05])
t = np.linspace(0, 2 * np.pi, 90)
k = 1e-3
ax.fill(6.378 * np.cos(t), 6.378 * np.sin(t), color=INK, alpha=0.18, lw=0)
ax.plot(r1 * k * np.cos(t), r1 * k * np.sin(t), color=BLUE, lw=1.6)
ax.plot(r2 * k * np.cos(t), r2 * k * np.sin(t), color=BLUE, lw=1.6)
s = np.linspace(0, np.pi, 70)
r = a * (1 - e * e) / (1 + e * np.cos(s)) * k
ax.plot(r * np.cos(s), r * np.sin(s), color=RED, lw=2.2)
ax.plot(r * np.cos(s), -r * np.sin(s), color=RED, lw=1, ls=":")
ax.plot(r1 * k, 0, "o", color=RED, ms=6)
ax.plot(-r2 * k, 0, "o", color=RED, ms=6)
arrow(ax, (r1 * k, 0), (0, 13), color=RED)
arrow(ax, (-r2 * k, 0), (0, -13), color=RED)
ax.text(r1 * k + 2, 6, r"$\Delta v_1$", color=RED, fontsize=13)
ax.text(-r2 * k - 9, -9, r"$\Delta v_2$", color=RED, fontsize=13)
T = r2 * k * np.array([np.cos(lead), np.sin(lead)])
ax.plot([0, T[0]], [0, T[1]], color=INK, lw=1, ls="--")
ax.plot([0, 26], [0, 0], color=INK, lw=1, ls="--")
ax.plot(*T, "s", color=GREEN, ms=8)
ax.text(T[0], T[1] + 3.5, "target at departure", color=GREEN, ha="center")
s = np.linspace(0, lead, 30)
ax.plot(20 * np.cos(s), 20 * np.sin(s), color=INK, lw=1.2)
ax.text(17.5, 17.5, r"$\alpha$", fontsize=14)
ax.set_ylim(-46, 51)
bare(ax)
ax.set_title("Hohmann transfer")

d = np.radians(28.5)
A = va * np.array([np.cos(d), -np.sin(d)])
arrow(bx, (0, 0), (v2, 0), color=BLUE)
arrow(bx, (0, 0), A, color=INK)
arrow(bx, A, np.array([v2, 0]) - A, color=RED)
bx.text(v2 / 2, 0.1, "$v_2 = 3.07$ km/s", color=BLUE, ha="center")
bx.text(0.4, -0.72, "$v_a = 1.61$ km/s", ha="center")
bx.text(2.4, -0.68, r"$\Delta v = 1.83$ km/s", color=RED, ha="center")
s = np.linspace(0, -d, 15)
bx.plot(0.75 * np.cos(s), 0.75 * np.sin(s), color=INK, lw=1.2)
bx.text(0.8, -0.24, r"$28.5^\circ$")
bx.set_xlim(-0.1, 3.3)
bx.set_ylim(-1.5, 0.9)
bare(bx)
bx.set_title("Apogee burn with plane change")
save(fig)
