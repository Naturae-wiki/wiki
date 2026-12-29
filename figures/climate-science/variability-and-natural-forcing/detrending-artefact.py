import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# A purely forced, oscillation-free warming (quadratic) and what linear detrending leaves of it
T, A = 150.0, 1.0
t = np.linspace(0, T, 100)
y = A * (t / T)**2
b, c0 = A / T, -A / 6                 # least-squares line of A(t/T)^2 on [0, T]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.8, 3.6))
fig.subplots_adjust(wspace=0.32)
ax.plot(t, y, color=INK)
ax.plot(t, b * t + c0, color=OCHRE, ls="--")
ax.text(88, 0.2, "forced signal", color=INK)
ax.text(18, 0.36, "linear fit", color=OCHRE)
ax.set_ylabel("temperature (K)")
r = y - (b * t + c0)
bx.plot(t, r, color=INK, lw=0.8)
bx.axhline(0, color=INK, lw=0.6)
bx.fill_between(t, r, 0, where=r >= 0, color=RED, alpha=0.5, lw=0, interpolate=True)
bx.fill_between(t, r, 0, where=r <= 0, color=BLUE, alpha=0.5, lw=0, interpolate=True)
bx.set_ylabel("residual (K)")
bx.text(75, -0.03, "false cold phase", ha="center", fontsize=9, color=INK)
for x in (ax, bx):
    x.set_xlabel("time (years)")
    x.set_xlim(0, 150)
    x.set_xticks([0, 50, 100, 150])
save(fig)
