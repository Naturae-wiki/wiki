"""Green-Ampt infiltration under steady rain of 30 mm/h: capacity, ponding and excess.
Used by hydrology/surface-water/infiltration."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

K, B, R = 10.0, 37.5, 30.0  # mm/h, mm, mm/h
Fp = K * B / (R - K)
tp = Fp / R
F = np.concatenate([np.linspace(8, Fp, 30), np.linspace(Fp, 65, 70)])
t = np.where(F <= Fp, F / R, tp + (F - Fp - B * np.log((B + F) / (B + Fp))) / K)
f = K * (1 + B / F)
fig, ax = plt.subplots(figsize=(6.6, 4))
ax.plot(t, f, color=BLUE, lw=2.4)
ax.plot([0, 3], [R, R], color=INK, lw=2, ls="--")
ax.axhline(K, color=OCHRE, lw=1.6, ls=":")
q = t >= tp
ax.fill_between(t[q], f[q], R, color=RED, alpha=0.25, lw=0)
ax.plot([tp], [R], "o", color=RED)
ax.annotate("ponding", (tp, R), (0.95, 40), color=RED, arrowprops=dict(arrowstyle="-", color=RED))
ax.text(1.9, 23.5, "rainfall excess", color=RED, ha="center")
ax.text(2.95, 31, "rain intensity", ha="right")
ax.text(0.45, 47, "infiltration capacity", color=BLUE)
ax.text(2.95, 6.6, "saturated conductivity $K$", color=OCHRE, ha="right")
ax.set_xlabel("time from start of rain (h)")
ax.set_ylabel("rate (mm/h)")
ax.set_xlim(0, 3)
ax.set_ylim(0, 60)
save(fig)
