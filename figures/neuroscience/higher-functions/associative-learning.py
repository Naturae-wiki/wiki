"""Rescorla-Wagner learning, blocking, and the temporal-difference prediction error.

Left: V after each trial, alpha = 0.3, ten trials with lambda = 1 and ten with lambda = 0.
Middle: strength of B after ten AB trials, with and without ten earlier trials of A alone.
Right: delta_t = r_t + V_t - V_(t-1), learned over 1000 simulated trials; an unpredicted cue comes 10 steps before the reward.
Used by content/neuroscience/higher-functions/associative-learning.md.
Writes a small hand-built SVG next to this script.
Run: python figures/neuroscience/higher-functions/associative-learning.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 330
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=1.2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


def rw(v, lam, n, alpha=0.3):
    """n trials with all stimuli of the list v present; returns the history."""
    hist = [v[:]]
    for _ in range(n):
        e = lam - sum(v)
        v = [x + alpha * e for x in v]
        hist.append(v[:])
    return hist


B = ' font-weight="bold" font-size="12"'
# --- left panel
X, Y, SX, SY = 44, 262, 10, 190
text(10, 18, "Learning and extinction", extra=B)
text(10, 38, "associative strength V")
path(f"M{X} 56V{Y}H{X + 20 * SX}")
for v in (0, 0.5, 1):
    y = Y - round(SY * v)
    path(f"M{X - 4} {y}H{X}")
    text(X - 7, y + 4, v, "end")
acq = [h[0] for h in rw([0], 1, 10)]
ext = [h[0] for h in rw([acq[-1]], 0, 10)]
curve = acq + ext[1:]
pts = [(X + SX * i, Y - round(SY * v)) for i, v in enumerate(curve)]
path("M" + "L".join(f"{a} {b}" for a, b in pts), BLUE, 1.6)
for i, (a, b) in enumerate(pts):
    o.append(f'<circle cx="{a}" cy="{b}" r="3" fill="{BLUE if i <= 10 else "white"}" stroke="{BLUE}" stroke-width="1.4"/>')
path(f"M{X + 100} 56V{Y}", INK, 1, ' stroke-dasharray="3 3"')
text(X + 58, 222, "with", "middle")
text(X + 58, 236, "reward", "middle")
text(X + 158, 92, "without", "middle")
text(X + 158, 106, "reward", "middle")
for i in (0, 10, 20):
    path(f"M{X + SX * i} {Y}v4")
    text(X + SX * i, Y + 17, i, "middle")
text(X + 100, Y + 34, "trial", "middle")
# --- middle panel
X2 = 290
text(X2 - 14, 18, "Blocking", extra=B)
text(X2 - 14, 38, "strength of B")
path(f"M{X2} 56V{Y}H{X2 + 130}")
for v in (0, 0.5, 1):
    y = Y - round(SY * v)
    path(f"M{X2 - 4} {y}H{X2}")
control = rw([0, 0], 1, 10)[-1][1]
blocked = rw([acq[-1], 0], 1, 10)[-1][1]
for x, v, c, lab in ((X2 + 16, control, GREEN, ("A and B", "together", "from start")), (X2 + 82, blocked, RED, ("A trained", "first,", "then A, B"))):
    h = round(SY * v)
    o.append(f'<rect x="{x}" y="{Y - h}" width="36" height="{h}" fill="{c}" fill-opacity="0.6" stroke="{c}"/>')
    text(x + 18, Y - h - 6, f"{v:.2f}", "middle")
    for i, s in enumerate(lab):
        text(x + 18, Y + 17 + 14 * i, s, "middle")
# --- right panel: temporal difference
T, CUE, REW = 21, 5, 15
V = [0.0] * T


def trial(reward, learn=True, a=0.2):
    d = [0.0] * T
    for t in range(1, T):
        d[t] = (reward if t == REW else 0) + V[t] - V[t - 1]
        if learn and CUE <= t - 1 < REW:  # before the cue nothing can be predicted
            V[t - 1] += a * d[t]
    return d


first = trial(1, False)
for _ in range(1000):
    trial(1)
rows = (("Before learning", first, ""), ("After learning", trial(1, False), ""), ("Reward omitted", trial(0, False), ""))
X3, S3 = 462, 11
text(X3 - 14, 18, "Prediction error in time", extra=B)
for k, (name, d, _) in enumerate(rows):
    y0 = 92 + 82 * k
    text(X3 - 14, y0 - 37, name)
    path(f"M{X3} {y0}H{X3 + S3 * (T - 1)}", INK, 0.8)
    path("M" + "L".join(f"{X3 + S3 * t} {y0 - round(30 * v)}" for t, v in enumerate(d)), OCHRE, 2.4)
    print(name, [(t, round(v, 2)) for t, v in enumerate(d) if abs(v) > 0.01])
for t, s in ((CUE, "cue"), (REW, "reward due")):
    for k in range(3):
        path(f"M{X3 + S3 * t} {60 + 82 * k}v{66 if k == 2 else 40}", INK, 1, ' stroke-dasharray="3 3"')
    text(X3 + S3 * t, 308, s, "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
print(acq[5], acq[10], ext[5], ext[10], control, blocked, control / blocked)
