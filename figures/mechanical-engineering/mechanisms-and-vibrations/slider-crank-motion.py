import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Slider-crank to scale (r = 45 mm, l = 150 mm) at 60 degrees, and exact velocity and acceleration.
r, l, lam = 45, 150, 0.3
fig = plt.figure(figsize=(9, 4.4)); gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1], hspace=0.18, wspace=0.2)
a = fig.add_subplot(gs[:, 0]); v = fig.add_subplot(gs[0, 1]); c = fig.add_subplot(gs[1, 1])
t = np.radians(60); A = r*np.array([np.cos(t), np.sin(t)]); xp = A[0]+np.sqrt(l*l-A[1]**2)
p = np.linspace(0, 2*np.pi, 37); a.plot(r*np.cos(p), r*np.sin(p), color=INK, lw=0.8, ls=":")
a.plot([-55, 235], [0, 0], color=INK, lw=0.7, ls="-.")
for y in (27, -27): a.plot([90, 222], [y, y], color=INK, lw=3)
a.fill([xp-16, xp+16, xp+16, xp-16], [-25, -25, 25, 25], fc="#ddd6cc", ec=INK, lw=1.3)
a.plot([0, A[0]], [0, A[1]], color=RED, lw=4); a.plot([A[0], xp], [A[1], 0], color=BLUE, lw=4)
for q in ((0, 0), A, (xp, 0)): a.plot(*q, "o", mfc="white", mec=INK, ms=7)
a.text(-4, -13, "$O$", ha="right"); a.text(A[0]-1, A[1]+7, "$A$", ha="center"); a.text(xp+3, -15, "$B$")
a.text(1, 22, "$r$", color=RED); a.text(75, 31, "$l$", color=BLUE)
q = np.linspace(0, t, 12); a.plot(17*np.cos(q), 17*np.sin(q), color=INK, lw=1); a.text(19, 6, r"$\theta$")
be = np.arcsin(lam*np.sin(t)); q = np.linspace(np.pi-be, np.pi, 8); a.plot(xp+48*np.cos(q), 48*np.sin(q), color=INK, lw=1); a.text(xp-58, 4, r"$\beta$")
for x in (105, 195): a.plot([x, x], [-46, -29], color=INK, lw=0.8)
a.annotate("", (105, -43), (195, -43), arrowprops=dict(arrowstyle="<->", color=INK)); a.text(150, -57, "$2r$", ha="center")
a.text(195, 32, "TDC", ha="center"); a.text(105, 32, "BDC", ha="center")
a.plot([195, 195], [-29, 29], color=INK, lw=0.7, ls=":"); a.plot([105, 105], [-29, 29], color=INK, lw=0.7, ls=":")
a.set_xlim(-55, 235); a.set_ylim(-75, 75); bare(a)
D = np.linspace(0, 360, 49); T = np.radians(D); s, co = np.sin(T), np.cos(T); Q = np.sqrt(1-lam**2*s**2)
v.plot(D, -s-lam*s*co/Q, color=INK); v.plot(D, -s, color=OCHRE, ls="--", lw=1.2)
v.set_ylabel(r"$\dot x/(r\omega)$"); v.tick_params(labelbottom=False)
v.plot([74.5], [-1.0443], "o", color=INK, ms=4); v.set_yticks([-1, 0, 1])
c.plot(D, -(co+lam*(np.cos(2*T)+lam**2*s**4)/Q**3), color=INK, label="exact"); c.plot(D, -co, color=OCHRE, ls="--", lw=1.2, label="infinite rod")
c.set_ylabel(r"$\ddot x/(r\omega^2)$"); c.set_xlabel(r"crank angle $\theta$ (deg)"); c.set_yticks([-1, 0, 1]); c.legend(fontsize=8, loc="lower center", frameon=False)
for z in (v, c): z.set_xlim(0, 360); z.set_xticks([0, 180, 360]); z.axhline(0, color=INK, lw=0.6)
save(fig)
