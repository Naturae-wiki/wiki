import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

s, beta, Te, tau = 3.0, 0.3, 14.0, 0.39
g = beta + s / (Te * np.log(2))
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8))
T = np.linspace(-8, 8, 80)
a.plot(T, 2**(T / s * g), color=GREEN)
for V in (1, 2):
    x = s / g * np.log2(V)
    a.axhline(V, color=INK, ls="--", lw=1)
    a.plot(x, V, "o", color=RED)
    a.text(-7.8, V + 0.07, f"outgassing V = {V}", fontsize=10)
a.text(1.0, 0.55, "weathering W", color=GREEN, fontsize=10)
a.set(xlabel="temperature change (K)", ylabel="flux relative to reference", xlim=(-8, 8), ylim=(0, 3.2))
a.text(0.0, 1.03, "a", transform=a.transAxes, weight="bold")

dt, n = 0.001, 2001
m, P = 1.0, []
for i in range(n):
    P.append(m**2)
    m += dt / tau * (2 - m**(2 * g))
P = np.array(P)[::20]
t = np.arange(n)[::20] * dt
b.plot(t, P, color=BLUE)
b.plot(t, s * np.log2(P), color=RED)
b.axhline(2**(1 / g), color=BLUE, ls=":", lw=1)
b.axhline(s / g, color=RED, ls=":", lw=1)
b.text(1.05, 2.5, "CO$_2$ (relative)", color=BLUE, fontsize=10)
b.text(0.62, 3.65, "warming (K)", color=RED, fontsize=10)
b.set(xlabel="time (million years)", ylabel="response", xlim=(0, 2), ylim=(0, 5.5))
b.text(0.0, 1.03, "b", transform=b.transAxes, weight="bold")
print(P[-1], 2**(1 / g), s / g)
fig.tight_layout()
save(fig)
