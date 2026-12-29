"""Quadrotor seen from above, forces when tilted, and a 2 m sideways move with nested loops."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = 9.81


def move(wo, wi=10.0, xd=2.0, dt=1e-3, tmax=6.0, lim=np.radians(30)):
    """Height is held by T = mg/cos(theta); both loops critically damped."""
    x = v = th = w = 0.0
    out = []
    for n in range(int(tmax / dt) + 1):
        out.append((n * dt, x, np.degrees(th)))
        a = wo**2 * (xd - x) - 2 * wo * v
        thd = np.clip(np.arctan(a / g), -lim, lim)
        w += dt * (wi**2 * (thd - th) - 2 * wi * w)
        th += dt * w
        v += dt * g * np.tan(np.clip(th, -1.3, 1.3))
        x += dt * v
    return np.array(out)


if __name__ == "__main__":
    fig = plt.figure(figsize=(9.4, 6.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1])
    a, b, c, d = (fig.add_subplot(gs[i]) for i in range(4))
    q, r = 0.18 / np.sqrt(2), 0.127
    # top view: x forward is drawn upwards, y (left) to the left; one length unit = 1 m
    for n, (X, Y, ccw) in enumerate(((q, q, 0), (-q, q, 1), (-q, -q, 0), (q, -q, 1)), 1):
        a.plot([0, -Y], [0, X], color=INK, lw=3)
        col = BLUE if ccw else RED
        a.add_patch(plt.Circle((-Y, X), 0.95 * r, fill=False, color=col, ls="--" if ccw else "-", lw=1.5))
        ang = np.radians(-40 if ccw else 220)
        sg = 1 if ccw else -1
        a.annotate("", xy=(-Y + .075*np.cos(ang + sg*2.6), X + .075*np.sin(ang + sg*2.6)),
                   xytext=(-Y + .075*np.cos(ang), X + .075*np.sin(ang)),
                   arrowprops=dict(arrowstyle="-|>", color=col, lw=1.5, connectionstyle=f"arc3,rad={sg*0.75}"))
        a.text(-Y + (-.03 if Y > 0 else .03), X, str(n), ha="center", va="center", fontsize=13,
               bbox=dict(fc="white", ec="none", pad=1))
    arrow(a, (0, 0), (0, 0.2), GREEN)
    a.text(0, 0.215, "$x$", color=GREEN, ha="center")
    arrow(a, (0, 0), (-0.2, 0), GREEN)
    a.text(-0.21, 0, "$y$", color=GREEN, ha="right", va="center")
    a.set(xlim=(-0.3, 0.3), ylim=(-0.27, 0.27))
    bare(a)
    th = np.radians(25)
    ux, uz = np.cos(th), -np.sin(th)
    b.plot([-0.7 * ux, 0.7 * ux], [-0.7 * uz, 0.7 * uz], color=INK, lw=5)
    for e in (-1, 1):
        P = np.array([e * 0.7 * ux, e * 0.7 * uz]) + 0.1 * np.array([np.sin(th), np.cos(th)])
        b.plot([P[0] - .33*ux, P[0] + .33*ux], [P[1] - .33*uz, P[1] + .33*uz], color=BLUE, lw=2)
    arrow(b, (0, 0), (np.tan(th), 1), RED)
    b.text(np.tan(th) + 0.04, 0.98, "$T$", color=RED)
    arrow(b, (0, 0), (0, -1), INK)
    b.text(0.05, -0.95, "$mg$")
    arrow(b, (0, 0), (0, 1), RED, lw=1)
    b.text(-0.05, 0.9, r"$T\cos\theta$", color=RED, ha="right")
    arrow(b, (0, 1), (np.tan(th), 0), RED, lw=1)
    b.text(0.23, 1.05, r"$T\sin\theta$", color=RED, ha="center")
    b.text(0.06, 0.42, r"$\theta$")
    b.set(xlim=(-1.15, 1.25), ylim=(-1.1, 1.2))
    bare(b)
    for wo, col, ls in ((2.0, INK, "-"), (5.0, RED, "--")):
        s = move(wo)
        x = s[:, 1]
        out = np.where(np.abs(x - 2) > 0.1)[0].max() * 1e-3
        print(wo, "max x", x.max(), "settle 5%", out, "tilt max/min", s[:, 2].max(), s[:, 2].min(), "end", x[-1])
        c.plot(s[::120, 0], s[::120, 1], color=col, ls=ls, label=f"{wo:.0f} rad/s")
        d.plot(s[::120, 0], s[::120, 2], color=col, ls=ls)
    c.set(xlabel="time (s)", ylabel="$x$ (m)", xlim=(0, 6), ylim=(0, 4), xticks=(0, 3, 6), yticks=(0, 2, 4))
    c.legend(fontsize=9, loc="upper right")
    d.set(xlabel="time (s)", ylabel=r"$\theta$ (degrees)", xlim=(0, 6), ylim=(-45, 45), xticks=(0, 3, 6), yticks=(-30, 0, 30))
    fig.tight_layout()
    save(fig)
