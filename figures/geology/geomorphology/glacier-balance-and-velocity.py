import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.5), gridspec_kw=dict(width_ratios=[1.45, 1]))

# Left: longitudinal section (sketch)
x = np.linspace(0, 10, 30)
bed = 4.6 - 0.44 * x
thick = 1.25 * np.sqrt(np.clip(x / 10, 0, 1)) * np.sqrt(np.clip(1 - x / 10, 0, 1)) * 2
surf = bed + thick
a.fill_between(x, bed, surf, color=BLUE, alpha=0.18, lw=0)
a.plot(x, surf, color=BLUE, lw=1.8)
a.fill_between([0, 10, 12], [4.6, 0.2, -0.3], -0.8, color=OCHRE, alpha=0.25, lw=0)
a.plot([0, 10, 12], [4.6, 0.2, -0.3], color=INK, lw=1.5)
f = lambda q: np.interp(q, x, surf)
g = lambda q: np.interp(q, x, bed)
xe = 6.2
a.plot([xe, xe], [g(xe), f(xe) + 1.5], color=INK, lw=1.2, ls="--")
a.text(xe, f(xe) + 1.6, "equilibrium line", ha="center", va="bottom", fontsize=9)
for q in (1.2, 2.6, 4.0, 5.3):
    arrow(a, (q, f(q) + 0.95), (0, -0.75), color=INK, lw=1.4)
for q in (7.3, 8.3, 9.2):
    arrow(a, (q, f(q) + 0.12), (0, 0.8), color=RED, lw=1.4)
a.text(2.9, 6.55, "accumulation", ha="center", fontsize=9)
a.text(9.3, 3.35, "ablation", ha="center", fontsize=9, color=RED)
# flow lines: down into the ice above the line, up to the surface below it
for s, e, d in ((1.3, 9.4, 0.18), (2.9, 8.7, 0.40), (4.6, 7.8, 0.68)):
    q = np.linspace(s, e, 15)
    u = (q - s) / (e - s)
    rel = 1 - (1 - d) * (4 * u * (1 - u)) ** 0.6
    y = g(q) + rel * (f(q) - g(q))
    a.plot(q, y, color=BLUE, lw=1)
    arrow(a, (q[8], y[8]), (q[9] - q[8], y[9] - y[8]), color=BLUE, lw=1)
a.text(3.2, 1.3, "bedrock", fontsize=9)
a.set_xlim(0, 12); a.set_ylim(-0.8, 7.1); a.axis("off")

# Right: velocity profile of the worked example
z = np.linspace(0, 200, 25)
us, ub = 29.2, 3.9
n3 = us * (1 - (1 - z / 200) ** 4)
n1 = us * (1 - (1 - z / 200) ** 2)
b.plot(ub + n3, z, color=BLUE, lw=2.2, label="ice, $n=3$")
b.plot(ub + n1, z, color=INK, lw=1.3, ls="--", label="Newtonian fluid, $n=1$")
b.plot([ub, ub], [0, 200], color=RED, lw=1.2, ls=":")
b.text(ub + 0.6, 185, "sliding", color=RED, fontsize=9, va="center")
b.set_xlabel("speed (m per year)"); b.set_ylabel("height above bed (m)")
b.set_xlim(0, 36); b.set_ylim(0, 200)
b.set_xticks([0, 10, 20, 30]); b.set_yticks([0, 100, 200])
b.legend(fontsize=8, loc="center left", bbox_to_anchor=(0.12, 0.62), frameon=False)
fig.tight_layout()
save(fig)
