import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Light aircraft: 1100 kg, 16 m2, C_Lmax 1.5 upright and -1.0 inverted, limits +3.8 and -1.5, sea level.
W, S, rho = 1100 * 9.80665, 16.0, 1.225
Vs, Vi = np.sqrt(2 * W / (rho * S * 1.5)), np.sqrt(2 * W / (rho * S * 1.0))
VA, VB, VD = Vs * np.sqrt(3.8), Vi * np.sqrt(1.5), 80.0
fig, ax = plt.subplots(figsize=(7, 4.6))
v, u = np.linspace(0, VA, 25), np.linspace(0, VB, 20)
ax.fill(np.r_[v, VD, VD, u[::-1]], np.r_[(v / Vs) ** 2, 3.8, -1.5, -(u[::-1] / Vi) ** 2], color=BLUE, alpha=0.13, lw=0)
ax.plot(v, (v / Vs) ** 2, color=RED)
ax.plot(u, -(u / Vi) ** 2, color=RED)
ax.plot([VA, VD, VD, VB], [3.8, 3.8, -1.5, -1.5], color=INK)
ax.axhline(0, color=INK, lw=0.7)
ax.plot([0, VD], [1, 1], color=INK, lw=0.8, ls=":")
s = rho * 7.5 * 4.7 / (2 * W / S)
for k in (1, -1):
    ax.plot([0, 55], [1, 1 + k * s * 55], color=GREEN, ls="--")
ax.plot([Vs, VA], [1, 3.8], "o", color=INK, ms=5)
ax.text(Vs + 1.2, 0.62, "stall, $V_s$")
ax.text(VA, 3.98, "$V_A$", ha="center")
ax.text(22, 2.75, "stall limit", color=RED, ha="center")
ax.text(66, 3.98, "limit +3.8", ha="center")
ax.text(62, -1.95, "limit $-1.5$", ha="center")
ax.text(56, 2.7, "7.5 m/s upgust", color=GREEN, va="center")
ax.text(56, -0.72, "7.5 m/s downgust", color=GREEN, va="center")
ax.text(81, 1.0, "speed\nlimit", va="center")
ax.set_xlim(0, 90)
ax.set_ylim(-2.3, 4.5)
ax.set_yticks([-1, 0, 1, 2, 3, 4])
ax.set_xlabel("airspeed $V$ (m/s)")
ax.set_ylabel("load factor $n$")
save(fig)
