"""Clamped inductive turn-on, loss against frequency, and safe operating area."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig = plt.figure(figsize=(8.6, 6.4), layout="constrained")
gs = fig.add_gridspec(2, 2)
g = gs[0, :].subgridspec(1, 2)
a, p = fig.add_subplot(g[0]), fig.add_subplot(g[1])
t = [-20, 0, 20, 40, 60]
a.plot(t, [400, 400, 400, 2, 2], color=BLUE); a.set_ylabel("voltage (V)"); a.set_ylim(0, 520)
a.text(-18, 420, "$v$", color=BLUE)
r = a.twinx(); r.plot(t, [0, 0, 20, 20, 20], "--", color=RED); r.set_ylabel("current (A)"); r.set_ylim(0, 26)
r.text(52, 21, "$i$", color=RED)
a.set_xlabel("time (ns)"); a.set_title("turn-on: voltage and current", fontsize=10)
p.plot(t, [0, 0, 8, .04, .04], color=INK); p.fill_between([0, 20, 40], [0, 8, .04], color="0.8")
p.text(20, 2.4, "0.16 mJ", ha="center"); p.set_ylim(0, 9.5)
p.set_xlabel("time (ns)"); p.set_ylabel("power (kW)"); p.set_title("turn-on: power in the switch", fontsize=10)

b = fig.add_subplot(gs[1, 0])
f = np.logspace(0, 2.3, 40)
b.loglog(f, 20 + .36 * f, color=BLUE, label="MOSFET"); b.loglog(f, 15 + .9 * f, "--", color=RED, label="IGBT")
fc = 5 / .54
b.plot(fc, 20 + .36 * fc, "o", color=INK); b.annotate("9.3 kHz", (fc, 20 + .36 * fc), (12, 16), fontsize=9)
b.set_xlabel("switching frequency (kHz)"); b.set_ylabel("total loss (W)"); b.legend(fontsize=9); b.set_ylim(10, 300)

d = fig.add_subplot(gs[1, 1])
for P, s, lab in ((250, "-", "DC, 250 W"), (12500, "--", "10 µs pulse, 12.5 kW")):
    v = [1, 6] + list(np.array([max(6, P / 60), 650, 650]))
    i = [10, 60, min(60, P / max(6, P / 60)), P / 650, .1]
    if P == 250: v = [1, 5, 650, 650]; i = [10, 50, 250 / 650, .1]
    d.loglog(v, i, s, color=INK, label=lab)
d.plot([400, 400, 2], [.1, 20, 20], ":", color=RED, lw=2, label="turn-on path")
d.text(1.6, 30, "on-resistance", fontsize=8, rotation=45, ha="center", va="center"); d.text(10, 68, "peak current", fontsize=8)
d.text(700, 1, "breakdown", fontsize=8, rotation=90, va="center")
d.set_xlim(1, 1300); d.set_ylim(.1, 150); d.set_xlabel("voltage (V)"); d.set_ylabel("current (A)")
d.legend(fontsize=8, loc="lower left"); d.set_title("safe operating area", fontsize=10)
for x in (b, d):   # plain labels at decades only
    x.minorticks_off()
b.set_xticks([1, 10, 100], ["1", "10", "100"]); b.set_yticks([10, 100], ["10", "100"])
d.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"]); d.set_yticks([.1, 1, 10, 100], ["0.1", "1", "10", "100"])
a.set_xticks([0, 20, 40, 60]); p.set_xticks([0, 20, 40, 60]); a.set_yticks([0, 200, 400]); r.set_yticks([0, 10, 20])
p.set_yticks([0, 4, 8])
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
