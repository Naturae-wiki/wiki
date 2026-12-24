import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw=dict(width_ratios=[1.15, 1]))

# Left: exact buckled shapes of columns of equal length, deflection exaggerated
z = np.linspace(0, 1, 30)
k = 4.493409  # first root of tan x = x
fp = np.sin(k*z) - k*np.cos(k*z) + k*(1 - z)  # clamped at z = 0, pinned at z = 1
shapes = [("pinned\npinned", 1, "1", np.sin(np.pi*z), "pp"),
          ("free\nfixed", 2, "2", 1 - np.cos(np.pi*z/2), "cf"),
          ("fixed\nfixed", 0.5, "0.5", (1 - np.cos(2*np.pi*z))/2, "cc"),
          ("pinned\nfixed", 0.7, "0.699", fp/np.abs(fp).max(), "cp")]
for i, (name, K, Ks, w, sup) in enumerate(shapes):
    x0 = 0.55*i
    a.plot([x0, x0], [0, 1], color=INK, lw=0.9, ls=":")
    a.plot(x0 + 0.16*w, z, color=RED, lw=2.4)
    for end, s in ((0, sup[0]), (1, sup[1])):
        if s == "p":
            a.plot([x0], [end], "o", mfc="white", mec=INK, ms=8, zorder=5)
        elif s == "c":
            a.plot([x0 - 0.1, x0 + 0.1], [end, end], color=INK, lw=5, solid_capstyle="butt")
    top = x0 + 0.16*w[-1]
    arrow(a, (top, 1.24), (0, -0.18), BLUE)
    a.text(x0, -0.09, name, ha="center", va="top", fontsize=10)
    a.text(x0, -0.34, f"$K={Ks}$", ha="center", va="top", fontsize=11)
a.text(-0.05, 1.17, "$P$", color=BLUE, ha="right", fontsize=12)
a.set_xlim(-0.2, 1.95); a.set_ylim(-0.48, 1.28); a.axis("off")

# Right: strength against slenderness
E, fy = 210e3, 235.0
lam1 = np.pi*np.sqrt(E/fy)
lam = np.linspace(lam1, 250, 30)
b.plot([0, lam1], [fy, fy], color=INK, lw=1.8)
b.plot(lam, np.pi**2*E/lam**2, color=BLUE, lw=2, ls="--")
D, d = 60, 52
r = np.sqrt(D**2 + d**2)/4
la = np.linspace(2, 250, 40)
s = np.pi**2*E/la**2
eta = la*(D/2/r)/500
q = (fy + (1 + eta)*s)/2
b.plot(la, fy*s/(q + np.sqrt(q*q - fy*s)), color=RED, lw=2.4)
b.plot([lam1, lam1], [0, fy], color=INK, lw=0.8, ls=":")
L0 = 3000/r
b.plot([L0], [np.pi**2*E/L0**2], "s", color=BLUE, ms=6)
b.plot([L0], [72.31], "o", color=RED, ms=6)
b.text(8, 241, "yield", fontsize=11)
b.text(133, 128, "Euler, straight column", color=BLUE, fontsize=11)
b.text(16, 95, "column with\ninitial bow", color=RED, fontsize=11)
b.text(lam1 + 3, 8, r"$\lambda_1=94$", fontsize=11)
b.set_xlabel(r"slenderness $\lambda=KL/r$"); b.set_ylabel("mean stress at failure (MPa)")
b.set_xlim(0, 250); b.set_ylim(0, 270)
fig.tight_layout()
save(fig)
