import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Light propeller aircraft in level flight at sea level (ISA).
W, S, AR, E0, CD0, RHO, CLMAX, PA = 1100 * 9.80665, 16.0, 7.5, 0.80, 0.030, 1.225, 1.5, 95e3
K = 1 / (np.pi * AR * E0)


def drag(V, rho=RHO):
    q = 0.5 * rho * V**2
    return q * S * CD0, K * W**2 / (q * S)


def speed(cl, rho=RHO):
    return np.sqrt(2 * W / (rho * S * cl))


VS, VMD, VMP = speed(CLMAX), speed(np.sqrt(CD0 / K)), speed(np.sqrt(3 * CD0 / K))
if __name__ == "__main__":
    v = np.linspace(VS, 75, 34)
    d0, di = drag(v)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.7), layout="constrained")
    a.plot(v, (d0 + di) / 1e3, color=INK, lw=2.2)
    a.plot(v, d0 / 1e3, color=BLUE, ls="--")
    a.plot(v, di / 1e3, color=RED, ls="-.")
    dm = sum(drag(VMD)) / 1e3
    a.plot(VMD, dm, "o", color=INK)
    a.annotate("minimum drag", (VMD, dm), xytext=(VMD, 1.38), ha="center", arrowprops=dict(arrowstyle="-", lw=0.7, color=INK, shrinkB=5))
    a.text(61, 1.4, "total", ha="right")
    a.text(63, 0.98, "zero-lift", color=BLUE, ha="left")
    a.text(58, 0.24, "induced", color=RED, ha="left")
    a.set(xlabel=r"speed $V$ (m/s)", ylabel="drag (kN)", xlim=(20, 76), ylim=(0, 1.9), yticks=[0, 0.5, 1, 1.5], xticks=[20, 40, 60])
    p = (d0 + di) * v / 1e3
    b.plot(v, p, color=INK, lw=2.2)
    b.axhline(PA / 1e3, color=BLUE, ls="--")
    pm, pd = sum(drag(VMP)) * VMP / 1e3, dm * VMD
    b.plot([VMP], [pm], "s", color=INK)
    b.plot([VMD], [pd], "o", color=INK)
    b.plot([0, VMD * 1.5], [0, pd * 1.5], color=INK, lw=0.9, ls=":")
    b.annotate("", (VMP, PA / 1e3), (VMP, pm + 2), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.3))
    b.text(VMP + 1.5, 65, "largest\nexcess", color=RED, va="center")
    b.text(6, 99, "power available", color=BLUE)
    b.text(VMP - 2.5, pm + 4, "minimum\npower", ha="right", va="bottom")
    b.text(VMD + 2, pd - 2, "minimum drag\n(tangent from origin)", va="top")
    b.text(65, 78, "power\nrequired", ha="left", va="center")
    b.set(xlabel=r"speed $V$ (m/s)", ylabel="power (kW)", xlim=(0, 84), ylim=(0, 125), yticks=[0, 50, 100])
    save(fig)
