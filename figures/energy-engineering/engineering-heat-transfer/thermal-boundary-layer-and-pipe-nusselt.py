import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.9), gridspec_kw={"width_ratios": [1, 1.3]})
# Blasius equation by RK4, then theta' ~ exp(-Pr/2 int f)
h = 0.01; N = 1500; y = np.zeros((N + 1, 3)); y[0] = [0, 0, 0.332057]
F = lambda y: np.array([y[1], y[2], -0.5 * y[0] * y[2]])
for i in range(N):
    k1 = F(y[i]); k2 = F(y[i] + h / 2 * k1); k3 = F(y[i] + h / 2 * k2); k4 = F(y[i] + h * k3)
    y[i + 1] = y[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
s = h * np.arange(N + 1)
I = np.concatenate([[0], np.cumsum((y[1:, 0] + y[:-1, 0]) / 2 * h)])
j = np.arange(0, 701, 20)
a.plot(y[j, 1], s[j], color=INK, lw=2.2)
for Pr, ls, c in ((0.7, "--", RED), (7, "-.", BLUE)):
    g = np.exp(-Pr / 2 * I); th = np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2)]); th /= th[-1]
    a.plot(th[j], s[j], ls, color=c, lw=2)
a.text(0.56, 2.05, "velocity\n(and Pr = 1)", color=INK, fontsize=9, ha="right", va="bottom")
a.text(0.93, 5.6, "Pr = 0.7", color=RED, fontsize=9, ha="right")
a.text(0.72, 0.65, "Pr = 7", color=BLUE, fontsize=9)
a.set(xlabel="fraction of the free-stream value", ylabel=r"$y\,\sqrt{U/\nu x}$", xlim=(0, 1.02), ylim=(0, 7))
a.set_xticks([0, 0.5, 1]); a.set_yticks([0, 2, 4, 6])
def G(Re, Pr):
    f = (0.79 * np.log(Re) - 1.64) ** -2
    return f / 8 * (Re - 1000) * Pr / (1 + 12.7 * np.sqrt(f / 8) * (Pr ** (2 / 3) - 1))
b.loglog([300, 2300], [3.66, 3.66], color=INK, lw=2.2)
b.text(320, 4.3, "laminar, 3.66", fontsize=9)
b.axvspan(2300, 3000, color=INK, alpha=0.12, lw=0)
Re = np.geomspace(3000, 1e6, 25); R2 = np.geomspace(1e4, 1e6, 3)
for Pr, c in ((0.7, RED), (4.3, BLUE)):
    b.loglog(Re, G(Re, Pr), color=c, lw=2)
    b.loglog(R2, 0.023 * R2**0.8 * Pr**0.4, "--", color=c, lw=1.5)
b.text(1.6e4, 190, "Pr = 4.3", color=BLUE, fontsize=9, ha="right")
b.text(5e4, 60, "Pr = 0.7", color=RED, fontsize=9)
b.plot([30390], [159.3], "o", color=INK, ms=5)
b.set(xlabel="Reynolds number", ylabel="Nusselt number", xlim=(300, 1e6), ylim=(2, 4000))
b.minorticks_off()
fig.tight_layout()
save(fig)
