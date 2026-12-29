import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# (a) orbits to scale; (b) Planck radiance at 288 K and 220 K; (c) weighting functions tau = tau_s (p/p_s)^2
fig, (a, b, c) = plt.subplots(1, 3, figsize=(10.4, 4), gridspec_kw=dict(width_ratios=[1.15, 1.1, 1]))
bare(a)
R, g = 6378, 42164
th = np.linspace(0, 2 * np.pi, 49)
a.fill(R * np.cos(th), R * np.sin(th), color=BLUE, alpha=0.35, lw=0)
a.plot((R + 850) * np.cos(th), (R + 850) * np.sin(th), color=RED, lw=1.4)
a.plot([-g, g], [0, 0], color=INK, lw=0.9, ls="--")
a.plot(g, 0, "s", color=INK, ms=7)
be = np.arccos(R / g)
for s in (1, -1):
    a.plot([g, R * np.cos(be)], [0, s * R * np.sin(be)], color=INK, lw=1)
a.text(g, 3500, "geostationary\n35 786 km", ha="right", fontsize=9, color=INK)
a.text(0, 9200, "polar orbit\n850 km", ha="center", fontsize=9, color=RED)
a.set_xlim(-g * 0.45, g * 1.05); a.set_ylim(-19000, 19000)
a.set_title("(a) two orbits, to scale", fontsize=11)
hP, cl, kB = 6.62607e-34, 2.998e8, 1.38065e-23
lam = np.linspace(4, 24, 36) * 1e-6
B = lambda T: 2 * hP * cl**2 / lam**5 / (np.exp(hP * cl / (lam * kB * T)) - 1) * 1e-6
b.axvspan(5.7, 7.1, color=BLUE, alpha=0.22, lw=0)
b.axvspan(10.5, 12.0, color=OCHRE, alpha=0.3, lw=0)
b.plot(lam * 1e6, B(288), color=RED, lw=2)
b.plot(lam * 1e6, B(220), color=INK, lw=2, ls="--")
b.text(12.6, 7.7, "ground, 288 K", color=RED, fontsize=9.5)
b.text(13.6, 0.75, "cloud top, 220 K", color=INK, fontsize=9.5)
b.text(6.4, 8.95, "water\nvapour", color=BLUE, fontsize=9, ha="center", va="center")
b.text(11.25, 8.95, "window", color=OCHRE, fontsize=9, ha="center", va="center")
b.set_xlim(4, 24); b.set_ylim(0, 9.5); b.set_xticks([5, 10, 15, 20]); b.set_yticks([0, 4, 8])
b.set_xlabel("wavelength (µm)"); b.set_ylabel("radiance")
b.set_title("(b) thermal emission", fontsize=11)
lp = np.linspace(np.log(30), np.log(1000), 36)
p = np.exp(lp)
for ts, col, ls in ((1, RED, "-"), (4, INK, "--"), (25, BLUE, "-.")):
    tau = ts * (p / 1000) ** 2
    c.plot(2 * tau * np.exp(-tau), p, color=col, lw=2, ls=ls)
    k = 1000 / np.sqrt(ts)
    c.text(0.755, k * (0.93 if ts == 1 else 1), f"$\\tau_s$ = {ts}", color=col, fontsize=9.5, va="center")
c.set_yscale("log"); c.set_ylim(1000, 30); c.set_xlim(0, 1.02)
c.set_yticks([1000, 500, 200, 100, 50], ["1000", "500", "200", "100", "50"]); c.minorticks_off()
c.set_xticks([0, 0.5])
c.set_xlabel("weight"); c.set_ylabel("pressure (hPa)")
c.set_title("(c) what each channel sees", fontsize=11)
fig.tight_layout()
save(fig)
# Two decimals are enough for coordinates: keeps the SVG small.
svg = Path(__file__).with_suffix(".svg")
short = lambda m: re.sub(r"-?\d+\.\d{3,}", lambda k: f"{float(k[0]):.2f}", m[0])
text = re.sub(r' (?:d|x|y)="[^"]*"|translate\([^)]*\)', short, svg.read_text())
svg.write_text(re.sub(r"\n +", "\n", re.sub(r"\n *<!--.*?-->", "", text)))
