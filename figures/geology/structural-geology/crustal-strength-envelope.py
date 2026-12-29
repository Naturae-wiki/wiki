"""Strength envelopes from rock friction and a quartz creep law, computed for extension."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A, N, Q = 1.1e-4, 4, 223e3  # wet quartz aggregate: MPa^-n/s, -, J/mol


def brittle(z):
    """Differential stress (MPa) for normal faulting, pore pressure hydrostatic, 0.85 friction."""
    k = (np.sqrt(1 + .85**2) + .85)**2
    return (2700 - 1000) * 9.81 * z * 1e-3 * (1 - 1 / k)


def ductile(z, rate, grad):
    T = 283.15 + grad * z
    return (rate / A)**(1 / N) * np.exp(Q / (N * 8.314 * T))


fig, axs = plt.subplots(1, 2, figsize=(9, 4.5), sharey=True)
cases = [[(1e-14, 25, RED, "-", "10⁻¹⁴ s⁻¹"), (1e-12, 25, BLUE, "--", "10⁻¹² s⁻¹")],
         [(1e-14, 25, RED, "-", "25 °C/km"), (1e-14, 15, BLUE, "--", "15 °C/km")]]
for ax, cs, title in zip(axs, cases, ("strain rate (25 °C/km)", "thermal gradient (10⁻¹⁴ s⁻¹)")):
    ax.plot(brittle(np.array([0, 30])), [0, 30], color=INK, lw=1.2, ls=":")
    for rate, g, c, ls, lab in cs:
        fine = np.linspace(5, 30, 5001)
        zt = fine[np.argmax(brittle(fine) > ductile(fine, rate, g))]  # depth of the transition
        z = np.linspace(zt, 30, 24)
        ax.plot(np.r_[0, ductile(z, rate, g)], np.r_[0, z], color=c, ls=ls, lw=2)
        ax.plot(brittle(zt), zt, "o", color=c, ms=6)
        ax.text(brittle(zt) + 9, zt - .2, lab, color=c, fontsize=10, va="center")
    ax.set(title=title, xlabel="differential stress (MPa)", xlim=(0, 400), ylim=(30, 0), xticks=[0, 100, 200, 300, 400], yticks=[0, 10, 20, 30])
    ax.text(68, 3.2, "brittle", fontsize=10, va="center")
    ax.text(120 if ax is axs[0] else 200, 25.5, "ductile", fontsize=10)
axs[0].set_ylabel("depth (km)")
fig.tight_layout()
save(fig)
