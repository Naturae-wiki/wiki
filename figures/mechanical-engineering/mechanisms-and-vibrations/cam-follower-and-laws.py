import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: cam (prime radius 30 mm, lift 10 mm in 60 deg, dwell 20 deg, return 60 deg) with a roller follower,
# drawn 28 degrees after the start of the rise. Right: three rise laws in normalised form.
Rp, rr, h, b = 30.0, 8.0, 10.0, np.pi/3
def lift(t):
    u = np.clip(t/b, 0, 1); w = np.clip((t-b-np.radians(20))/b, 0, 1)
    f = lambda x: 10*x**3-15*x**4+6*x**5; g = lambda x: (30*x**2-60*x**3+30*x**4)/b
    return h*(f(u)-f(w)), h*(g(u)-g(w))
fig = plt.figure(figsize=(9, 4.9)); gs = fig.add_gridspec(3, 2, width_ratios=[1.1, 1], hspace=0.2, wspace=0.22)
a = fig.add_subplot(gs[:, 0])
t0 = np.radians(28)
t = np.concatenate([np.linspace(0, np.radians(140), 31), np.linspace(np.radians(145), 2*np.pi, 28)])
s, ds = lift(t); R = Rp+s
# the cam turns clockwise by t0, so profile point t sits at the angle psi = 90 deg + t - t0
def pt(t, R, ds):
    psi = np.pi/2 + (t - t0)
    er = np.array([np.cos(psi), np.sin(psi)]); et = np.array([-np.sin(psi), np.cos(psi)])
    n = (R*er - ds*et)/np.hypot(R, ds)
    return R*er, n
P, n = pt(t, R, ds); cam = P - rr*n
a.fill(cam[0], cam[1], fc="#ddd6cc", ec=INK, lw=1.5); a.plot(P[0], P[1], color=INK, lw=0.8, ls=":")
s0, d0 = lift(t0); C, n0 = pt(t0, Rp+s0, d0); K = C - rr*n0
q = np.linspace(0, 2*np.pi, 25); a.fill(C[0]+rr*np.cos(q), C[1]+rr*np.sin(q), fc="white", ec=INK, lw=1.3)
a.plot([0, 0], [C[1], 68], color=INK, lw=5, solid_capstyle="butt")
for x in (-5, 5): a.plot([x, x], [60, 68], color=INK, lw=2.5)
a.plot([0, 0], [0, C[1]], color=INK, lw=0.7, ls="-.")
arrow(a, K, 34*n0, color=RED)
al = np.arctan2(n0[0], n0[1]); q = np.linspace(0, al, 10); a.plot(C[0]+14*np.sin(q), C[1]+14*np.cos(q), color=INK, lw=1)
a.text(K[0]+34*n0[0]+(3 if al > 0 else -3), K[1]+34*n0[1], "contact force", color=RED, ha="left" if al > 0 else "right", va="center")
a.text(C[0]+4.6, C[1]+16, r"$\alpha$", ha="center")
a.plot(0, 0, "o", color=INK, ms=5); a.text(-4, -5, "$O$", ha="right")
q = np.linspace(np.radians(-60), np.radians(-130), 15); a.plot(14*np.cos(q), 14*np.sin(q), color=BLUE, lw=1.5)
arrow(a, (14*np.cos(q[-2]), 14*np.sin(q[-2])), (14*(np.cos(q[-1])-np.cos(q[-2])), 14*(np.sin(q[-1])-np.sin(q[-2]))), color=BLUE); a.text(0, -11, r"$\omega$", color=BLUE, ha="center")
a.text(29, -20, "pitch\ncurve", fontsize=9)
a.set_xlim(-45, 48); a.set_ylim(-42, 70); bare(a)
u = np.linspace(0, 1, 31); one = np.ones_like(u)
L = [("parabolic", OCHRE, "--", np.where(u < .5, 2*u*u, 1-2*(1-u)**2), np.where(u < .5, 4*u, 4*(1-u)), None),
     ("cycloidal", BLUE, "-.", u-np.sin(2*np.pi*u)/(2*np.pi), 1-np.cos(2*np.pi*u), 2*np.pi*np.sin(2*np.pi*u)),
     ("3-4-5", INK, "-", 10*u**3-15*u**4+6*u**5, 30*u**2-60*u**3+30*u**4, 60*u-180*u**2+120*u**3)]
ax = [fig.add_subplot(gs[i, 1]) for i in range(3)]
for n_, col, ls, y, v, ac in L:
    ax[0].plot(u, y, color=col, ls=ls, label=n_); ax[1].plot(u, v, color=col, ls=ls)
    if ac is None: ax[2].plot([0, 0, .5, .5, 1, 1], [0, 4, 4, -4, -4, 0], color=col, ls=ls)
    else: ax[2].plot(u, ac, color=col, ls=ls)
ax[0].legend(fontsize=8, frameon=False, loc="upper left")
for z, y in zip(ax, ["lift $y$", "$y'$", "$y''$"]): z.set_ylabel(y); z.set_xlim(0, 1); z.set_xticks([0, 1])
for z in ax[:2]: z.tick_params(labelbottom=False)
ax[0].set_yticks([0, 1]); ax[1].set_yticks([0, 2]); ax[2].axhline(0, color=INK, lw=0.6); ax[2].set_yticks([-6, 0, 6]); ax[2].set_xlabel(r"$u$")
save(fig)
print("alpha", np.degrees(al), "lift", s0)
