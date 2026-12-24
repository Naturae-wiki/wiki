import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

G, R, L, T0, P0 = 9.80665, 287.05287, 0.0065, 288.15, 101325.0
H = np.linspace(0, 20000, 61)
T11 = T0 - L * 11000
P11 = P0 * (T11 / T0) ** (G / (R * L))
T = np.where(H <= 11000, T0 - L * H, T11)
P = np.where(H <= 11000, P0 * (T / T0) ** (G / (R * L)), P11 * np.exp(-G * (H - 11000) / (R * T11)))
RHO = P / (R * T)

fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 4.2), sharey=True, layout="constrained")
a.plot(np.interp([0, 11, 20], [0, 11, 20], [T0, T11, T11]), [0, 11, 20], color=INK, lw=2)
a.set(xlabel="temperature (K)", ylabel="geopotential altitude (km)", xlim=(205, 300), ylim=(0, 20), yticks=range(0, 21, 5))
a.text(260, 7.6, "−6.5 K per km", ha="left")
a.text(221, 15.5, "constant 216.65 K", ha="left")
b.plot(P / P0, H / 1000, color=BLUE, lw=2, label="pressure $p/p_0$")
b.plot(RHO / RHO[0], H / 1000, color=RED, lw=2, ls="--", label="density $\\rho/\\rho_0$")
b.set(xlabel="fraction of the sea-level value", xlim=(0, 1))
b.legend(loc="upper right")
for ax in (a, b):
    ax.axhline(11, color=INK, lw=0.8, ls=":")
b.text(0.98, 11.25, "tropopause, 11 km", ha="right")
save(fig)
