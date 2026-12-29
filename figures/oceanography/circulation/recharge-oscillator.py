"""Linear recharge oscillator, exact solution (el-nino-and-la-nina)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

R, e, F1, F2 = -1.08, 0.13, 0.19, 16.7
w, V = np.linalg.eig(np.array([[R, F1], [-F2, -e]]))
c = np.linalg.solve(V, np.array([0, 20.0]))
t = np.linspace(0, 6, 151)
T, h = ((V * c) @ np.exp(np.outer(w, t))).real

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.7), gridspec_kw={"width_ratios": [1.5, 1]})
a.axhline(0, color=INK, lw=0.7)
a.plot(t, T, color=RED, lw=2.2)
a.plot(t, h / 10, color=BLUE, lw=2, ls="--")
a.set(xlim=(0, 6), ylim=(-1.5, 2.1), xlabel="time, years", ylabel="anomaly")
a.text(1.35, 1.0, "$T$, K", color=RED)
a.text(0.35, 1.75, "$h$, tens of metres", color=BLUE)
b.axhline(0, color=INK, lw=0.7)
b.axvline(0, color=INK, lw=0.7)
b.plot(T, h, color=INK, lw=1.8)
for i in (12, 45, 78):
    b.annotate("", xy=(T[i + 1], h[i + 1]), xytext=(T[i], h[i]),
               arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5))
b.set(xlim=(-1.3, 2.2), ylim=(-14, 22), xlabel="$T$, K", ylabel="$h$, m")
b.text(1.68, 1, "El Niño", color=RED, ha="center")
b.text(-0.85, 1, "La Niña", color=BLUE, ha="center")
b.text(-1.2, 17, "recharged")
b.text(0.45, -11.5, "discharged")
fig.tight_layout()
save(fig)
print(T.max(), t[T.argmax()], h.min(), t[h.argmin()], T.min())
