import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

g, L, rl, rv, sg, cl, mu, Pr, kl = 9.81, 2.257e6, 957.9, 0.5956, 0.0589, 4217, 2.79e-4, 1.76, 0.68
beta, nu = 7.5e-4, 2.91e-7
al = kl / rl / cl
nat = lambda d: 0.15 * kl * (g * beta / nu / al) ** (1 / 3) * d ** (4 / 3)
roh = lambda d: mu * L * np.sqrt(g * (rl - rv) / sg) * (cl * d / (0.013 * L * Pr)) ** 3
qm = 0.149 * L * rv**0.5 * (sg * g * (rl - rv)) ** 0.25
qmin = 0.09 * rv * L * (g * sg * (rl - rv) / (rl + rv) ** 2) ** 0.25
lc = np.sqrt(sg / g / (rl - rv))
def film(d):
    Tf = 373 + d / 2; kv = 0.0248 * (Tf / 373) ** 1.25; mv = 1.23e-5 * (Tf / 373) ** 1.05; r = rv * 373 / Tf
    hc = 0.425 * (kv**3 * r * (rl - r) * g * (L + 0.4 * 2000 * d) / (mv * d * lc)) ** 0.25
    hr = 5.67e-8 * 0.8 * ((373 + d) ** 4 - 373**4) / d
    return (hc + 0.75 * hr) * d
d1 = 5.0; dc = (qm / roh(1)) ** (1 / 3)
from scipy.optimize import brentq
dm = brentq(lambda d: film(d) - qmin, 20, 300)
db = brentq(lambda d: film(d) - qm, 300, 4000)
d1 = brentq(lambda d: nat(d) - roh(d), 0.5, 20)
print("onset", d1, "CHF", dc, qm, "min", dm, qmin, "burnout", db)
fig, ax = plt.subplots(figsize=(8, 4.7))
x = np.geomspace(1, d1, 8); ax.loglog(x, nat(x) / 1e3, color=INK, lw=2.2)
x = np.geomspace(d1, dc, 10); ax.loglog(x, roh(x) / 1e3, color=BLUE, lw=2.6)
ax.loglog([dc, dm], [qm / 1e3, qmin / 1e3], ":", color=OCHRE, lw=2.4)
x = np.geomspace(dm, db, 20); ax.loglog(x, film(x) / 1e3, "--", color=RED, lw=2.4)
ax.annotate("", xy=(db, qm / 1e3), xytext=(dc * 1.08, qm / 1e3), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
ax.plot([dc, dm], [qm / 1e3, qmin / 1e3], "o", color=INK, ms=6)
ax.text(1.15, 4.2, "natural\nconvection", fontsize=9)
ax.text(9.3, 180, "nucleate\nboiling", color=BLUE, fontsize=9, ha="right")
ax.text(52, 260, "transition", color=OCHRE, fontsize=9)
ax.text(480, 60, "film boiling", color=RED, fontsize=9)
ax.text(dc, qm / 1e3 * 1.25, "critical heat flux", fontsize=9, ha="center")
ax.text(dm, qmin / 1e3 * 0.6, "minimum", fontsize=9, ha="center")
ax.text(200, qm / 1e3 * 1.25, "jump at fixed heat flux", fontsize=9, ha="center")
ax.set(xlabel="excess temperature (K)", ylabel="heat flux (kW/m²)", xlim=(1, 4000), ylim=(1, 4000))
ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"]); ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"]); ax.minorticks_off()
fig.tight_layout()
save(fig)
