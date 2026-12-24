"""A schematic night, and the two-process model with one missed night.

Used by content/neuroscience/higher-functions/sleep-stages.md.
Left: schematic hypnogram (minutes per stage chosen to match known proportions, not a recording).
Right: S rises as 1 - (1 - S0) exp(-t/18 h) awake and falls as S0 exp(-t/4 h) asleep; thresholds
move with a daily wave of amplitude 0.1, lowest at 04:00. All constants are assumed.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/higher-functions/sleep-stages.py
"""
from math import cos, exp, log, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 340
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def line(d, c=INK, w=1.5, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


# left: hypnogram
text(8, 18, "One night (schematic)", extra=B)
night = "W5 N15 N215 N345 N212 R8 N222 N335 N218 R15 N235 N315 N220 R22 N14 N258 R30 W4 N16 N250 R35"
seg = []
for w in night.split():
    k = 1 if w[0] in "WR" else 2
    seg.append((w[:k], int(w[k:])))
row = {"W": 50, "R": 82, "N1": 114, "N2": 146, "N3": 178}
name = {"W": "awake", "R": "REM", "N1": "N1", "N2": "N2", "N3": "N3"}
X = lambda m: round(50 + 0.58 * m)
for k, y in row.items():
    text(44, y + 4, name[k], "end", RED if k == "R" else BLUE if k == "N3" else INK)
    line(f"M50 {y}H{X(480)}", INK, 0.5, ' stroke-opacity=".3"')
t, d = 0, ""
for k, m in seg:
    d += f"{'L' if d else 'M'}{X(t)} {row[k]}H{X(t + m)}"
    if k in ("R", "N3"):
        line(f"M{X(t)} {row[k]}H{X(t + m)}", RED if k == "R" else BLUE, 7, ' stroke-linecap="butt"')
    t += m
line(d)
for h in range(0, 9, 2):
    line(f"M{X(60 * h)} 192v4")
    text(X(60 * h), 209, h, "middle")
text(X(240), 226, "hours after going to bed", "middle")
tot = {k: sum(m for q, m in seg if q == k) for k in row}
asleep = t - tot["W"]
print({k: round(100 * v / asleep) for k, v in tot.items()}, asleep, t)
for i, (a, s, c) in enumerate((("N1", "alpha waves fade, slow rolling eyes", INK),
                               ("N2", "spindles (11–15 Hz), K-complexes", INK),
                               ("N3", "large slow waves (0.5–4.5 Hz)", BLUE),
                               ("REM", "fast small waves, darting eyes, limp muscles", RED))):
    text(12, 254 + 17 * i, a, c=c, extra=' font-weight="bold"')
    text(46, 254 + 17 * i, s, c=c)
text(12, 326, "Thick bars: N3 fills the early night, REM the late.")

# right: two-process model
tr, td = 18, 4
up = 1 - exp(-16 / tr)
S1 = up / (1 - exp(-16 / tr) * exp(-8 / td))   # sleep onset after 16 h awake
S0 = S1 * exp(-8 / td)                          # waking after 8 h asleep
wave = lambda h: 0.1 * cos(2 * pi * (h - 16) / 24)
U = lambda h: S1 - wave(23) + wave(h)
L = lambda h: S0 - wave(7) + wave(h)
rise = lambda s, t: 1 - (1 - s) * exp(-t / tr)
S2 = rise(S0, 40)
rec = 0
while S2 * exp(-rec / td) > L(71 + rec):
    rec += 0.01
print("S1", S1, "S0", S0, "S after 40 h", S2, "to same level", td * log(S2 / S0), "with wave", rec)
X2 = lambda h: round(388 + 4 * (h - 7))        # clock hours from 07:00 on day 1
Y2 = lambda s: round(258 - 200 * s)
END = 71 + rec
text(352, 18, "Sleep need S (model): one night missed", extra=B)
for a, b in ((23, 31), (71, END)):
    o.append(f'<rect x="{X2(a)}" y="58" width="{X2(b) - X2(a)}" height="200" fill="{INK}" fill-opacity=".12"/>')
    text((X2(a) + X2(b)) // 2, 52, "sleep", "middle")
text(X2(51), 52, "no sleep", "middle")
line(f"M{X2(7)} 58V258H{X2(82)}")
for v in (0, 0.5, 1):
    line(f"M{X2(7)} {Y2(v)}h-4")
    text(X2(7) - 7, Y2(v) + 4, v, "end")
for f in (U, L):
    line("M" + "L".join(f"{X2(h)} {Y2(f(h))}" for h in range(7, 82, 2)), OCHRE, 1.3, ' stroke-dasharray="4 3"')
text(X2(40), Y2(0.79), "sleep threshold", "middle", OCHRE)
text(X2(55), Y2(0.29), "waking threshold", "middle", OCHRE)
pts = [(h, rise(S0, h - 7)) for h in range(7, 24, 2)] + [(23 + h, S1 * exp(-h / td)) for h in range(1, 9)]
pts += [(31 + h, rise(S0, h)) for h in range(2, 41, 2)]
pts += [(71 + h, S2 * exp(-h / td)) for h in (1, 2, 3, 4, 5, 6, 7, 8, rec)]
line("M" + "L".join(f"{X2(h)} {Y2(v)}" for h, v in pts), BLUE, 2.5)
for h, v in ((23, S1), (71, S2)):
    o.append(f'<circle cx="{X2(h)}" cy="{Y2(v)}" r="4" fill="{BLUE}"/>')
    text(X2(h) + (6 if h < 30 else -6), Y2(v) - 6, f"{v:.2f}", "start" if h < 30 else "end", BLUE)
for h in range(7, 80, 24):
    line(f"M{X2(h)} 258v4")
    text(X2(h), 275, "7 am", "middle")
text(352, 298, "Blue: need rises awake, falls asleep. Dashed: the")
text(352, 313, "daily wave of the circadian clock moves both limits.")
text(352, 328, f"Night after: {rec:.1f} h of sleep instead of 8 h.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
