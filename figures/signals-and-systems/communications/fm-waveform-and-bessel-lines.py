"""FM by a tone with index 5, and line spectra |J_n(beta)| for three indices."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

def jn(n, b):
    """Bessel function J_n(b) from its integral over one period."""
    th = 2 * np.pi * np.arange(400) / 400
    return np.mean(np.cos(b * np.sin(th) - n * th))


fig = plt.figure(figsize=(8, 6))
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.15])
a = fig.add_subplot(gs[0, :])
g = np.linspace(0, 1.5, 2001)  # message periods; carrier at 12 f_m
t = np.interp(np.arange(18 * 14 + 1) / 14, 12 * g + 5 * np.sin(2 * np.pi * g) / (2 * np.pi), g)  # equal steps of phase
a.plot(t, np.cos(24 * np.pi * t + 5 * np.sin(2 * np.pi * t)), color=INK, lw=0.9)
u = np.linspace(0, 1.5, 37)
a.plot(u, 2.3 + 0.7 * np.cos(2 * np.pi * u), "--", color=BLUE, lw=1.8)
a.text(0.5, 2.35, "message", color=BLUE, ha="center")
a.text(-0.02, 1.15, "modulated carrier", color=INK, ha="left", fontsize=11)
a.set(xlim=(-0.03, 1.53), ylim=(-1.2, 3.2), yticks=[-1, 1], xticks=[0, 0.5, 1, 1.5],
      xlabel="message periods", ylabel="$s/A_c$")
first = None
for i, b in enumerate((0.5, 2.405, 5)):
    x = fig.add_subplot(gs[1, i], sharey=first)
    first = first or x
    n = np.arange(-9, 10)
    A = np.array([abs(jn(k, b)) for k in n])
    m = A > 0.004
    x.vlines(n[m], 0, A[m], color=INK, lw=2.6)
    x.axvspan(-(b + 1), b + 1, color=BLUE, alpha=0.15, lw=0)
    x.axhline(0, color=INK, lw=0.6)
    x.set_title(rf"$\beta = {b}$", loc="left")
    x.set(xlim=(-9.8, 9.8), ylim=(0, 1.02), xticks=[-5, 0, 5], yticks=[0, 1])
    if i == 0:
        x.set_ylabel("height $/A_c$")
    else:
        x.tick_params(labelleft=False)
    if i == 1:
        x.set_xlabel("$(f-f_c)/f_m$")
fig.tight_layout()
save(fig)
