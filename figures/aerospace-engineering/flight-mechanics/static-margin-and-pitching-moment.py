import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

# Light aircraft: static margin and pitching moment. Lengths in metres from the leading edge of the mean chord.
S, AR, ST, LT, ART = 16.0, 7.5, 3.2, 4.5, 4.0
C = np.sqrt(S / AR)
AW, AT = 2 * np.pi / (1 + 2 / AR), 2 * np.pi / (1 + 2 / ART)
EPS = 2 * AW / (np.pi * AR)
VH = ST * LT / (S * C)
A = AW + AT * ST / S * (1 - EPS)
HN = 0.25 + VH * AT / A * (1 - EPS)
HCG, CLT = 0.35, 0.364
CM0 = (HN - HCG) * CLT


def section(ax, x0, c, y=0.0, t=0.12):
    s = np.linspace(0, 1, 12)**2
    h = 5 * t * (0.2969 * np.sqrt(s) - 0.126 * s - 0.3516 * s**2 + 0.2843 * s**3 - 0.1036 * s**4) * c
    ax.fill(x0 + np.r_[s, s[::-1]] * c, y + np.r_[h, -h[::-1]], facecolor="#d9d4cc", edgecolor=INK, lw=1.2)


if __name__ == "__main__":
    fig, (g, b) = plt.subplots(2, 1, figsize=(6.8, 5.8), layout="constrained", height_ratios=[1, 1.35])
    ct = np.sqrt(ST / ART)
    xt = 0.25 * C + LT
    g.plot([0.6, xt], [0, 0], color=INK, lw=0.8, ls=":")
    section(g, 0, C)
    section(g, xt - 0.25 * ct, ct, t=0.10)
    ac, cg, n = 0.25 * C, HCG * C, HN * C
    arrow(g, (ac, 0.1), (0, 1.0), BLUE)
    g.text(ac - 0.08, 1.05, "wing lift", color=BLUE, ha="right", va="top")
    arrow(g, (cg, 0), (0, -1.0), RED)
    g.plot(cg, 0, "o", color=RED, ms=7, zorder=5)
    g.text(cg - 0.08, -0.75, "weight, at c.g.", color=RED, ha="right", va="center")
    g.plot(n, 0, "D", mfc="white", mec=INK, ms=7, zorder=5)
    g.annotate("neutral point", (n, 0.04), xytext=(n + 0.35, 0.55), ha="left", arrowprops=dict(arrowstyle="-", lw=0.7, color=INK, shrinkB=4))
    g.plot([cg, cg], [-0.05, -0.42], color=INK, lw=0.6)
    g.plot([n, n], [-0.08, -0.42], color=INK, lw=0.6)
    g.annotate("", (cg, -0.36), (n, -0.36), arrowprops=dict(arrowstyle="<->", lw=1, color=INK, shrinkA=0, shrinkB=0))
    g.text(n + 0.08, -0.36, r"static margin $\times\,\bar c$", va="center")
    arrow(g, (xt, 0.06), (0, 0.55), BLUE)
    g.text(xt - 0.1, 0.45, "change of tail lift\nwhen the nose rises", color=BLUE, ha="right", va="center")
    g.set(xlim=(-2.2, 5.9), ylim=(-1.1, 1.2))
    bare(g)
    cl = np.array([0, 1.2])
    for h, c, ls, s, y in [(HCG, INK, "-", "c.g. ahead (stable)", -0.095), (HN, BLUE, "--", "at the neutral point", CM0 + 0.012),
                           (0.65, RED, "-.", "behind (unstable)", 0.185)]:
        b.plot(cl, CM0 - (HN - h) * cl, color=c, ls=ls, lw=2)
        b.text(1.22, CM0 - (HN - h) * 1.2, s, color=c, va="center")
    b.axhline(0, color=INK, lw=0.8)
    b.plot(CLT, 0, "o", color=INK)
    b.annotate("trimmed flight", (CLT, 0), xytext=(0.12, -0.09), arrowprops=dict(arrowstyle="-", lw=0.7, color=INK, shrinkB=4))
    b.set(xlabel=r"lift coefficient $C_L$", ylabel=r"moment coefficient $C_m$", xlim=(0, 1.85), ylim=(-0.18, 0.25),
          xticks=[0, 0.4, 0.8, 1.2], yticks=[-0.1, 0, 0.1, 0.2])
    save(fig)
