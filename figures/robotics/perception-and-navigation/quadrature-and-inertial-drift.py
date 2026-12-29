"""Quadrature signals of an encoder, and growth of inertial position errors."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4))
# phase in quarter cycles: forward for 8 quarters, then backwards
edges = np.arange(0, 17)
phase = np.where(edges <= 8, edges, 16 - edges)      # state index after each edge
A = [int(((p % 4) in (0, 1))) for p in phase]
B = [int(((p % 4) in (1, 2))) for p in phase]
a.step(edges, np.array(A) * 0.8 + 3.6, where="post", color=INK)
a.step(edges, np.array(B) * 0.8 + 2.3, where="post", color=BLUE)
a.step(edges, phase * 0.2, where="post", color=RED)
for y, t, c in ((4.0, "A", INK), (2.7, "B", BLUE), (0.8, "count", RED)):
    a.text(-0.4, y, t, ha="right", va="center", color=c)
a.axvline(8.5, color=INK, lw=1, ls=":")
a.text(4.2, 4.75, "forward", ha="center")
a.text(12.7, 4.75, "backward", ha="center")
a.set(xlim=(-2.4, 16.2), ylim=(-0.2, 5.1), xticks=[], yticks=[], xlabel="time")
for s in ("left", "top", "right"):
    a.spines[s].set_visible(False)

g = 9.81
ba, bg, N = 2e-3 * g, np.radians(10 / 3600), 100e-6 * g
t = np.logspace(0, 3, 13)
b.loglog(t, ba * t**2 / 2, color=INK, label="accelerometer bias 2 mg")
b.loglog(t, g * bg * t**3 / 6, color=RED, ls="--", label="gyroscope bias 10°/h")
b.loglog(t, N * np.sqrt(t**3 / 3), color=BLUE, ls=":", label="accelerometer noise (rms)")
b.set(xlabel="time (s)", ylabel="position error (m)", xlim=(1, 1000), ylim=(1e-4, 1e6))
b.legend(fontsize=9, loc="upper left")
b.minorticks_off()
b.set_yticks([1e-4, 1e-2, 1, 1e2, 1e4, 1e6])
fig.tight_layout()
save(fig)
