"""Exponential transistor curve with its tangent at the operating point, and the hybrid-pi circuit."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

VT, IC = 25.852, 1.2863        # mV, mA
gm = IC / VT                   # A/V
fig, (a, c) = plt.subplots(1, 2, figsize=(10, 4.0), layout="constrained", gridspec_kw=dict(width_ratios=[1, 1.25]))
v = np.linspace(-60, 28, 40)
a.plot(v, IC * np.exp(v / VT), color=BLUE, lw=2, label="exponential")
t = np.array([-VT, 32])
a.plot(t, IC + gm * t, "--", color=RED, lw=1.6, label="tangent, slope $g_m$")
a.plot(0, IC, "o", color=INK, ms=6)
a.annotate("$Q$", (0, IC), xytext=(4, IC - 0.35), fontsize=11)
a.plot([-VT, 0], [0, 0], color=INK, lw=3, solid_capstyle="butt")
a.text(-VT / 2, 0.12, "$V_T$", ha="center", fontsize=10)
a.plot([0, 0], [0, IC], ":", color=INK, lw=1)
a.plot([-60, 0], [IC, IC], ":", color=INK, lw=1)
a.text(-59, IC + 0.08, "$I_C$ = 1.29 mA", fontsize=9)
a.set(xlabel="$v_{be}$ (mV)", ylabel="collector current (mA)", xlim=(-60, 34), ylim=(0, 4), xticks=[-60, -30, 0, 30], yticks=[0, 2, 4])
a.legend(loc="upper left", frameon=False, fontsize=9)


seg = []                       # all wires become one path


def wire(*p):
    seg.extend([*p, (np.nan, np.nan)])


def res(x, label):
    wire((x, 3), (x, 2)); wire((x, 1), (x, 0))
    c.add_patch(plt.Rectangle((x - 0.15, 1), 0.3, 1, fill=False, ec=INK, lw=1.4))
    c.text(x + 0.27, 1.5, label, va="center", fontsize=11)


wire((0, 3), (1.4, 3)); wire((3.2, 3), (6.2, 3)); wire((0, 0), (6.2, 0))
res(1.4, r"$r_\pi$"); res(5, "$r_o$")
wire((3.2, 3), (3.2, 1.95)); wire((3.2, 1.05), (3.2, 0))
c.plot([3.2, 3.65, 3.2, 2.75, 3.2], [1.95, 1.5, 1.05, 1.5, 1.95], color=INK, lw=1.4)
c.annotate("", xy=(3.2, 1.2), xytext=(3.2, 1.8), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6, shrinkA=0, shrinkB=0))
c.text(3.72, 1.5, "$g_mv_{be}$", va="center", fontsize=11)
for x, y, s, ha in ((0, 3, "B", "right"), (6.2, 3, "C", "left")):
    c.plot(x, y, "o", mfc="white", mec=INK, ms=6)
    c.text(x + (0.15 if ha == "left" else -0.15), y, s, ha=ha, va="center", fontsize=11)
for x in (0, 6.2):
    c.plot(x, 0, "o", mfc="white", mec=INK, ms=6)
    c.text(x + (0.15 if x else -0.15), 0, "E", ha="left" if x else "right", va="center", fontsize=11)
for x, s in ((0, "$v_{be}$"), (6.2, "$v_{ce}$")):
    c.text(x, 2.5, "+", ha="center", va="center", fontsize=11); c.text(x, 0.5, "−", ha="center", va="center", fontsize=11)
    c.text(x, 1.5, s, ha="center", va="center", fontsize=11)
for x, d, s in ((0.7, 1, "$i_b$"), (5.7, -1, "$i_c$")):
    c.annotate("", xy=(x + d * 0.2, 3), xytext=(x - d * 0.2, 3), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6, shrinkA=0, shrinkB=0))
    c.text(x, 3.15, s, ha="center", va="bottom", fontsize=11)
c.plot(*zip(*seg), color=INK, lw=1.4, zorder=1)
c.set(xlim=(-0.7, 6.9), ylim=(-0.4, 3.8)); c.set_aspect("equal"); c.axis("off")
save(fig)
