"""Nominal pi circuit, receiving-end voltage against load, and cable capacity against length."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig = plt.figure(figsize=(8.4, 6.2), layout="constrained")
gs = fig.add_gridspec(2, 2, height_ratios=[0.75, 1])
a = fig.add_subplot(gs[0, :]); bare(a)
a.set_xlim(0, 12); a.set_ylim(-0.6, 3.5)
def ln(x, y): a.plot(x, y, color=INK, lw=1.4)
ln([1, 4], [2.6, 2.6]); ln([5.2, 6], [2.6, 2.6]); ln([7.6, 11], [2.6, 2.6]); ln([1, 11], [0, 0])
ln([4, 5.2, 5.2, 4, 4], [2.4, 2.4, 2.8, 2.8, 2.4])
t = np.linspace(0, 4 * np.pi, 33)
ln(6 + 1.6 * t / t[-1], 2.6 + 0.25 * np.abs(np.sin(t)))
a.text(4.6, 2.98, "$R$", ha="center"); a.text(6.8, 2.98, "j$X$", ha="center")
for x in (2.6, 9.4):
    ln([x, x], [2.6, 1.42]); ln([x, x], [1.18, 0])
    for y in (1.42, 1.18): ln([x - .35, x + .35], [y, y])
    a.text(x + .5, 1.3, "j$B/2$", va="center")
for x, s, h in ((1, "$V_{s,p}$", "right"), (11, "$V_p$", "left")):
    a.plot([x, x], [2.6, 0], "o", mfc="white", mec=INK, ms=5)
    a.text(x + (-.2 if h == "right" else .2), 1.3, s, ha=h, va="center")
arrow(a, (3.1, 2.6), (3.75, 2.6), RED); a.text(3.4, 2.85, "$I$", color=RED, ha="center")
arrow(a, (10, 2.6), (10.65, 2.6), RED); a.text(10.3, 2.85, "$I_{load}$", color=RED, ha="center")
a.text(6, -0.45, "neutral", ha="center", fontsize=9)

b = fig.add_subplot(gs[1, 0])
w = 2 * np.pi * 50; l = 200
Z = complex(0.03, w * 1.043e-3) * l; Y = 1j * w * 10.93e-9 * l
A = 1 + Z * Y / 2; Vs = 400e3 / np.sqrt(3)
for pf, c, s, lab in ((1, BLUE, "-", "unity power factor"), (.95, RED, "--", "0.95 lagging")):
    V = np.linspace(1.03, 0.55, 400) * Vs
    P, U = [], []
    for v in V:   # solve |A v + Z S*/v| = Vs for the load P
        k = Z * complex(pf, -np.sqrt(1 - pf**2)) / v
        q = [abs(k)**2, 2 * (A * v * k.conjugate()).real, abs(A * v)**2 - Vs**2]
        d = q[1]**2 - 4 * q[0] * q[2]
        if d >= 0:
            p = (-q[1] + d**.5) / 2 / q[0]
            if p >= 0: P.append(3 * p / 1e6); U.append(v / Vs)
    n = int(np.argmax(P)); P, U = P[:n:9], U[:n:9]
    b.plot(P, U, s, color=c, label=lab)
b.axhline(1, color=INK, lw=.7, ls=":")
b.set_xlabel("load power (MW)"); b.set_ylabel("$V/V_s$"); b.set_ylim(.55, 1.15); b.set_xlim(0, 1300)
b.set_title("200 km overhead line, 400 kV", fontsize=10); b.legend(fontsize=8, loc="lower left")

d = fig.add_subplot(gs[1, 1])
for U, c, s in ((400e3, RED, "-"), (220e3, BLUE, "--")):
    lc = np.sqrt(3) * 1500 / (w * .2e-9 * 1e3 * U) 
    x = lc * np.sin(np.linspace(0, np.pi / 2, 25))
    d.plot(x, np.sqrt(np.maximum(0, 1 - (x / lc)**2)), s, color=c, label=f"AC, {U/1e3:.0f} kV")
d.axhline(1, color=INK, ls=":", label="DC")
d.set_xlabel("cable length (km)"); d.set_ylabel("$P_{max}$ / thermal rating")
d.set_ylim(0, 1.1); d.set_xlim(0, 220); d.legend(fontsize=8, loc="lower left")
d.set_title("cable, 1500 A, charged from one end", fontsize=10)
b.set_xticks([0, 400, 800, 1200]); b.set_yticks([.6, .8, 1]); d.set_yticks([0, .5, 1])
save(fig)

# make the file smaller: drop comments and metadata, round coordinates, collapse spaces
import re
svg = Path(__file__).with_suffix(".svg")
s = svg.read_text()
s = re.sub(r"<!--(?!\s*Created).*?-->|<metadata>.*?</metadata>", "", s, flags=re.S)
s = re.sub(r"\d+\.\d{3,}", lambda m: f"{float(m[0]):.2f}" if float(m[0]) >= 1 else f"{float(m[0]):.4f}", s)
s = re.sub(r'<g id="\w+">', "<g>", s)
s = s.replace("DejaVuSans-", "d").replace("Oblique-", "o")
s = re.sub(r"\n(?=[LQCMz])", " ", re.sub(r"\s*\n\s*", "\n", s))
svg.write_text(re.sub(r"\s*\n\s*", "\n", s))
