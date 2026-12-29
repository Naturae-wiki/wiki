"""How a grand minimum shows up in radiocarbon: invented solar activity, the production of
carbon-14 it implies, and the response of a one-box atmosphere with exchange time 7 years.

Activity: average 11-year cycles (Hathaway 2015 shape, peak about 100) with 70 years of almost
no spots. Production is assumed to fall linearly with the sunspot number, by 30 percent from 0 to 100.
Box: dx/dt = q - x/tau, x in units of the final response to a steady 1 percent change of production.
Used by content/solar-physics/solar-magnetism/grand-minima-and-long-term-solar-activity.md.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "sans-serif"
TAU, dt = 7.0, 0.1
t = np.arange(-110, 270, dt)
R = np.zeros_like(t)
for k in range(-11, 26):
    s = np.clip((t - 11 * k) * 12 / 56, 1e-6, 30)
    quiet = 100 <= 11 * k + 5 <= 172
    R += (0.05 if quiet else 1) * 195 * s**3 / (np.exp(np.minimum(s**2, 600)) - 0.8)
mean = R[(t >= 0) & (t < 88)].mean()
q = 30 * (mean - R) / 100
x = np.zeros_like(t)
for i in range(1, t.size):
    x[i] = x[i - 1] + dt * (q[i - 1] - x[i - 1] / TAU)
x /= TAU
if __name__ == "__main__":
    w = (t > 40) & (t < 88)
    print("mean R %.1f, q swing %.1f to %.1f, x swing %.2f to %.2f, x in minimum %.2f"
          % (mean, q[w].min(), q[w].max(), x[w].min(), x[w].max(), x[(t > 110) & (t < 165)].max()))
fig, ax = plt.subplots(3, 1, figsize=(7.2, 6.4), sharex=True)
v = (t >= 0) & (t <= 260)
n = slice(None, None, 9)
for a, y, c, lab, lim, tk in (
        (ax[0], R, INK, "sunspot\nnumber", (0, 135), [0, 50, 100]),
        (ax[1], q, RED, "production\nchange (%)", (-20, 22), [-15, 0, 15]),
        (ax[2], x, BLUE, "response of the\natmosphere (%)", (-20, 22), [-15, 0, 15])):
    a.axvspan(99, 177, color="#e9e5df", lw=0)
    a.plot(t[v][n], y[v][n], color=c, lw=1.7)
    a.set(ylabel=lab, ylim=lim, yticks=tk)
    if c != INK:
        a.axhline(0, color=INK, lw=0.7, ls=":")
ax[0].text(138, 118, "grand minimum", ha="center", va="center")
ax[2].set(xlim=(0, 260), xticks=[0, 50, 100, 150, 200, 250], xlabel="time (years)")
fig.align_ylabels()
fig.subplots_adjust(hspace=0.15)
save(fig)
out = Path(__file__).with_suffix(".svg")
out.write_text(re.sub(r"-?\d+\.\d{3,}", lambda m: f"{float(m[0]):.1f}", out.read_text()))
