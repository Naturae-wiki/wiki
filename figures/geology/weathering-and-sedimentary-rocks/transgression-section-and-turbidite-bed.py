import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: transgression computed for a sea floor profile that moves landward as the sea rises.
beta, r = 1.0, 2.0          # m per km, m per ka; the shore moves r/beta km per ka
v = r / beta
f = lambda s: 22 * (1 - np.exp(-s / 30))   # water depth (m) at s km from the shore
T = 30.0
X = np.arange(-62, 48, 5.0)
ramp = -beta * X            # old land surface; at t = 0 the shore is at x = 0
def floor(X, t):
    s = X + v * t
    return np.where(s > 0, r * t - f(np.maximum(s, 0)), np.nan)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.6, 4.9), gridspec_kw=dict(width_ratios=[1.9, 1]))
line = lambda s: beta * (s - X) - f(s)   # path of the belt boundary that stays s km from the shore
top = np.where(X >= -v * T, floor(X, T), ramp)
L1, L2 = np.clip(line(15.0), ramp, top), np.clip(line(40.0), ramp, top)
ax.fill_between(X, -45, ramp, color="#d8cfc0", lw=0)
ax.fill_between(X, ramp, L1, color="#ead9a8", lw=0)
ax.fill_between(X, L1, L2, color="#b9c0bf", lw=0)
ax.fill_between(X, L2, top, color="#a9c6da", lw=0)
for y in (ramp, L1, L2, top):
    ax.plot(X, y, color=INK, lw=1.8 if y is ramp else 1)
for t in (0, 10, 20):
    ax.plot(X, floor(X, t), color=RED, lw=1.6, ls="--")
ax.plot([-v * T, 43], [r * T] * 2, color=BLUE, lw=1.5)
ax.text(20, 61, "sea level", color=BLUE, ha="center", va="bottom", fontsize=10)
for x, y, s in ((-38, -10, "old rock"), (0, 18, "mud"), (24, 28, "lime mud")):
    ax.text(x, y, s, ha="center", va="center", fontsize=10)
ax.annotate("sand", xy=(20, -17), xytext=(4, -33), ha="center", fontsize=10,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
ax.set_xlim(-62, 43)
ax.set_ylim(-45, 70)
ax.set_xticks([-60, -40, -20, 0, 20, 40])
ax.set_yticks([-40, 0, 40])
ax.set_xlabel("distance (km)")
ax.set_ylabel("height (m)")

# Right: idealised turbidite bed (Bouma sequence), widths show relative grain size
layers = [("E", 0.0, 1.0, 0.9, "mud"), ("D", 0, 0.7, 1.2, "silt"), ("C", 0, 0.9, 1.7, "rippled sand"),
          ("B", 0, 1.1, 2.1, "flat sand"), ("A", 0, 1.7, 2.8, "graded sand")]
y = 5.4
for n, _, h, wd, lab in layers:
    y -= h
    w2 = {"A": 2.4, "B": 2.1, "C": 1.7, "D": 1.3, "E": 1.0}[n]
    w1 = 3.0 if n == "A" else w2
    col = "#b9c0bf" if n == "E" else "#ead9a8"
    bx.fill([0, w1, w2, 0], [y, y, y + h, y + h], facecolor=col, edgecolor=INK, lw=1.2)
    bx.text(3.2, y + h / 2, f"{n}  {lab}", va="center", fontsize=10)
    if n in "BD":
        for q in np.linspace(y + 0.2, y + h - 0.2, 3 if n == "B" else 2):
            bx.plot([0.1, w2 - 0.1], [q, q], color=INK, lw=0.8)
    if n == "C":
        for c in (0.1, 0.62, 1.14):
            for q in (0.3,):
                bx.plot([c, c + 0.2, c + 0.42], [y + q + 0.25, y + q + 0.08, y + q], color=INK, lw=0.8)
    if n == "A":
        rng = np.random.default_rng(4)
        qy = np.linspace(0.12, 1.55, 12)
        gx = rng.uniform(0.15, 2.25, 12)
        for i in range(0, 12, 4):
            bx.plot(gx[i:i + 4], y + qy[i:i + 4], ls="", marker="o", color=INK, mew=0, ms=8 - i / 1.6)
bx.fill([0, 1, 1, 0], [-0.7, -0.7, 0, 0], facecolor="#b9c0bf", edgecolor=INK, lw=1.2)
bx.plot([0, 0.4, 0.7, 1.2, 1.5, 2.1, 2.5, 3.0], [0, -0.05, -0.16, 0, -0.03, -0.16, 0, 0], color=RED, lw=1.8)
bx.set_xlim(-0.1, 7.4)
bx.set_ylim(-0.8, 5.5)
bx.axis("off")
fig.tight_layout()
save(fig)
