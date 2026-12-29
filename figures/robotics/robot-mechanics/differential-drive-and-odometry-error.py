import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, c) = plt.subplots(1, 2, figsize=(9.4, 4.8), gridspec_kw=dict(width_ratios=[1, 1.25]))

# Left: b = 0.30 m, wheel arcs 0.60 m and 0.45 m, drawn to scale in the robot's starting frame
b, sr, sl = 0.30, 0.60, 0.45
dth, R = (sr - sl) / b, (sr + sl) / 2 / ((sr - sl) / b)
icr = np.array([0, R])


def at(rad, t):
    return icr + rad * np.array([np.sin(t), -np.cos(t)])


t = np.linspace(0, dth, 12)
for rad, col, ls in ((R + b / 2, RED, "-"), (R, INK, "--"), (R - b / 2, BLUE, "-")):
    p = np.array([at(rad, u) for u in t])
    a.plot(p[:, 0], p[:, 1], color=col, ls=ls, lw=1.6)
for u in (0, dth):
    d = np.array([np.cos(u), np.sin(u)])
    p, q = at(R + b / 2, u), at(R - b / 2, u)
    a.plot([p[0], icr[0]], [p[1], icr[1]], color=INK, lw=0.8, ls=":")
    a.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=2)
    for w, col in ((p, RED), (q, BLUE)):
        a.plot(*np.array([w - 0.05 * d, w + 0.05 * d]).T, color=col, lw=6, solid_capstyle="butt")
    arrow(a, at(R, u), 0.17 * d, color=INK, lw=1.6)
a.plot(*icr, "o", color=INK, ms=6)
a.text(-0.03, R + 0.03, "ICR", ha="right")
a.text(-0.08, -b / 2, "right", color=RED, ha="right", va="center")
a.text(-0.08, b / 2, "left", color=BLUE, ha="right", va="center")
a.text(-0.08, 0, "start", ha="right", va="center")
a.text(0.025, R - 0.32, r"$\Delta\theta$")
a.text(-0.02, 0.36, r"$R$", ha="right", va="center")
m = at(R + b / 2 + 0.03, 0.62 * dth)
a.text(m[0], m[1], "0.60 m", color=RED, ha="left", va="top", fontsize=9)
m = at(R - b / 2 - 0.02, 0.5 * dth)
a.text(m[0], m[1], "0.45 m", color=BLUE, ha="right", va="bottom", fontsize=9)
bare(a); a.set_xlim(-0.25, 0.75); a.set_ylim(-0.24, 1.15)

# Right: straight 10 m run, independent wheel errors of variance k per metre
k, n, N = 1e-5, 200, 50
ds = 10 / n
rng = np.random.default_rng(3)
er, el = rng.normal(0, np.sqrt(k * ds), (2, N, n))
th = np.cumsum((er - el) / b, 1)
thm = th - (er - el) / b / 2
s = ds + (er + el) / 2
x, y = np.cumsum(s * np.cos(thm), 1), np.cumsum(s * np.sin(thm), 1)
for i in range(5):
    c.plot(np.r_[0, x[i, 19::20]], np.r_[0, y[i, 19::20]], color=BLUE, lw=0.8)
c.plot(x[:, -1], y[:, -1], ".", color=RED, ms=3)
u = np.linspace(0, 10, 40)
sig = np.sqrt(2 * k * u**3 / (3 * b**2))
c.plot(u, 2 * sig, color=INK, ls="--", lw=1.4); c.plot(u, -2 * sig, color=INK, ls="--", lw=1.4)
c.plot([0, 10], [0, 0], color=INK, lw=1.4)
c.text(6.3, 0.50, r"$\pm2\sigma_y$", ha="right")
c.set_xlabel("x (m)"); c.set_ylabel("y (m)"); c.set_xlim(0, 10.6); c.set_ylim(-1, 1)
if __name__ == "__main__":
    print("dth", dth, np.degrees(dth), "R", R, "pose", R * np.sin(dth), R * (1 - np.cos(dth)), "chord", 2*R*np.sin(dth/2))
    print("euler step", (sr+sl)/2, "mid", (sr+sl)/2*np.cos(dth/2), (sr+sl)/2*np.sin(dth/2))
    print("sig y th x", sig[-1], np.sqrt(2*k*10)/b, np.sqrt(k*10/2), "MC", y[:, -1].std(), th[:, -1].std(), x[:, -1].std(), x[:,-1].mean(), "in band", (abs(y[:, -1]) < 2*sig[-1]).mean())
fig.tight_layout()
save(fig)
