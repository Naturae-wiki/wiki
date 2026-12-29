import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Wing section with plunge and twist, steady aerodynamics, per metre of span.
m, r, e, c, a, rho = 60.0, 0.5, 0.3, 2.0, 5.5, 1.225
I, Kh = m * r * r, m * (2 * np.pi * 3) ** 2
Ka = I * (2 * np.pi * 8) ** 2


def modes(V, x):
    """Frequencies (Hz) of the two modes and the largest growth rate (1/s)."""
    Q, Sa = 0.5 * rho * V * V * c * a, m * x
    l2 = np.roots([m * I - Sa**2, m * (Ka - Q * e) + Kh * I - Sa * Q, Kh * (Ka - Q * e)])
    lam = np.sqrt(l2 + 0j)
    return np.sort(np.abs(lam.imag)) / (2 * np.pi), np.abs(lam.real).max()


VF, VF2 = 91.32597, 111.17542
fig, (ax, bx) = plt.subplots(2, 1, figsize=(7, 6), sharex=True, height_ratios=[1.3, 1])
V = np.r_[np.linspace(0, 80, 17), np.linspace(83, VF, 12)]
f = np.array([modes(v, 0.1)[0] for v in V])
ax.plot(V, f[:, 1], color=RED)
ax.plot(V, f[:, 0], color=BLUE, ls="--")
V = np.linspace(VF + 0.01, 125, 14)
ax.plot(V, [modes(v, 0.1)[0][0] for v in V], color=INK, lw=3)
ax.text(30, 8.15, "mostly twist", color=RED)
ax.text(30, 3.35, "mostly bending", color=BLUE)
ax.text(108, 4.05, "one frequency,\ntwo modes", ha="center", va="bottom")
ax.plot([VF], [4.272], "o", color=INK)
ax.set_ylim(0, 9.5)
ax.set_ylabel("frequency (Hz)")
for x, v0, st, col in ((0.1, VF, "-", INK), (0.02, VF2, "-.", OCHRE)):
    V = np.r_[0, v0, v0 + 1.2 * np.linspace(0.2, 1, 4) ** 2, np.linspace(v0 + 2, 125, 14)]
    bx.plot(V, [0 if v <= v0 else modes(v, x)[1] for v in V], color=col, ls=st)
bx.text(90, 6, "10 cm offset", ha="right")
bx.text(114.5, 0.8, "2 cm offset", color=OCHRE)
bx.set_ylabel("growth rate (1/s)")
bx.set_xlabel("airspeed (m/s)")
bx.set_xlim(0, 138)
bx.set_ylim(-0.4, 12)
save(fig)
