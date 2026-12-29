import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Ideal thrust coefficient, gamma = 1.2, chamber pressure 7 MPa.
g, p0 = 1.2, 7e6
G = np.sqrt(g) * (2 / (g + 1)) ** ((g + 1) / (2 * (g - 1)))
M = np.r_[np.linspace(1, 3, 25)[1:], np.linspace(3.1, 5.2, 22)]
th = 1 + (g - 1) / 2 * M * M
eps = (2 * th / (g + 1)) ** ((g + 1) / (2 * (g - 1))) / M
pr = th ** (-g / (g - 1))
cm = G * np.sqrt(2 * g / (g - 1) * (1 - 1 / th))
fig, ax = plt.subplots(figsize=(7, 4.5))
for pa, st, col, lab, yl in ((0, "-", INK, "vacuum", 1.985), (26.5e3, "-.", OCHRE, "10 km", 1.6), (101325, "--", BLUE, "sea level", 1.12)):
    cf = cm + (pr - pa / p0) * eps
    k = eps <= 80
    ax.plot(eps[k], cf[k], color=col, ls=st)
    ax.text(56, yl, lab, color=col)
    if pa:
        i = np.argmax(cf)
        ax.plot(np.interp(-pa / p0, -pr, eps), np.interp(-pa / p0, -pr, cf), "o", color=col)
        print(lab, np.interp(-pa / p0, -pr, eps), np.interp(-pa / p0, -pr, cf), eps[i])
ax.axvline(16, color=INK, lw=0.7, ls=":")
ax.text(16.7, 0.86, "$A_e/A_t=16$")
ax.set_xlim(0, 80)
ax.set_ylim(0.8, 2.1)
ax.set_xlabel("area ratio $A_e/A_t$")
ax.set_ylabel("thrust coefficient $C_F$")
save(fig)
