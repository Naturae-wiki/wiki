import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout="constrained")
t = np.linspace(0, 200, 150)
a.plot(t, np.exp(-t / 11.8), color=RED); a.text(24, .17, "CH$_4$", color=RED)
a.plot(t, np.exp(-t / 109), color=GREEN); a.text(62, .63, "N$_2$O", color=GREEN)
a.plot(t, .37 + .63 * np.exp(-t / 15), color=INK); a.text(160, .40, "CO$_2$ (fit)", color=INK)
a.set(xlabel="years after the pulse", ylabel="fraction remaining", xlim=(0, 200), ylim=(0, 1))
H = np.geomspace(5, 500, 120)
ratio = 5.7e-4 / 1.37e-5 * 44 / 16
g = ratio * 11.8 * (1 - np.exp(-H / 11.8)) / (.37 * H + .63 * 15 * (1 - np.exp(-H / 15)))
b.plot(H, g, color=RED)
for h, v in ((20, 80.8), (100, 27.0), (500, 7.3)):
    b.plot(h, v, "o", color=INK, ms=5, clip_on=False)
    b.annotate(f"{v:g}", (h, v), xytext=(-4 if h == 500 else 6, 8), textcoords="offset points", ha="right" if h == 500 else "left")
b.set_xscale("log"); b.set_xticks([5, 20, 100, 500], ["5", "20", "100", "500"]); b.minorticks_off()
b.set(xlabel="time horizon (years)", ylabel="GWP of methane", xlim=(5, 500), ylim=(0, 125))
save(fig)
