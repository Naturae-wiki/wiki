import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

pos = dict(O=(0, 0), J1=(0, 1.2), J2=(-.3, 2.4), J3=(1.2, 2.0), J4=(-1.2, 3.2), J5=(.2, 3.5), J6=(1.5, 3.0),
           a=(-2, 3.9), b=(-1.2, 4.3), c=(-.2, 4.7), d=(.7, 4.6), e=(2.4, 2.4), f=(1.3, 4.1), g=(2.2, 3.8))
down = dict(J1="O", J2="J1", J3="J1", J4="J2", J5="J2", J6="J3", a="J4", b="J4", c="J5", d="J5",
            e="J3", f="J6", g="J6")


def order(n):
    up = sorted((order(k) for k in down if down[k] == n), reverse=True)
    if not up:
        return 1
    return up[0] + (len(up) > 1 and up[1] == up[0])


fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 3.7), gridspec_kw=dict(width_ratios=[1, 1.35]))
col = {1: GREEN, 2: BLUE, 3: RED}
for n, m in down.items():
    w = order(n)
    (x0, y0), (x1, y1) = pos[n], pos[m]
    ax.plot([x0, x1], [y0, y1], color=col[w], lw=1.4 * w, solid_capstyle="round")
    L = np.hypot(x1 - x0, y1 - y0)
    ax.text((x0 + x1) / 2 + .2 * (y0 - y1) / L, (y0 + y1) / 2 - .2 * (x0 - x1) / L, str(w),
            color=col[w], ha="center", va="center", fontsize=10)
ax.plot(0, 0, "o", color=INK, ms=6)
ax.text(.2, 0, "outlet", va="center")
bare(ax)


def shares(a, b, n=900):
    X, Y = np.meshgrid(np.linspace(0, 2 * a, n), np.linspace(-b, b, n))
    m = ((X - a) / a) ** 2 + (Y / b) ** 2 <= 1
    h, _ = np.histogram(np.hypot(X, Y)[m] / 3.6, bins=np.arange(0, 9))
    return 100 * h / m.sum()


r = np.sqrt(100 / np.pi)
t = np.arange(9)
for (a, b), c, ls, lab in (((r, r), RED, "-", "round"), ((2 * r, r / 2), BLUE, "--", "elongated")):
    bx.stairs(shares(a, b), t, color=c, lw=2, ls=ls, label=lab)
bx.set(xlabel="travel time to the outlet (h)", ylabel="share of basin area (%)", xlim=(0, 8), ylim=(0, 46))
bx.legend()
fig.tight_layout()
save(fig)
