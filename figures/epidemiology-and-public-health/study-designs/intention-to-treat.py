"""Intention-to-treat, per-protocol and as-treated analyses of an invented trial.

1000 people per arm. In both arms 800 would take the drug (risk 0.10 without it) and 200 would not
(risk 0.30). The drug multiplies the risk of those who take it by 1 (useless) or by 0.7.

Used by content/epidemiology-and-public-health/study-designs/randomised-controlled-trials.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/intention-to-treat.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r=6, fill="white", c=INK):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')


def square(x, y, fill, r=6):
    o.append(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')


N, TAKE, R_TAKE, R_NOT = 1000, 800, 0.10, 0.30
NOT = N - TAKE


def analyses(rr):
    """Risk ratios of the three analyses when the drug multiplies the risk by rr."""
    took, left = TAKE * R_TAKE * rr, NOT * R_NOT          # deaths in the drug arm
    control = TAKE * R_TAKE + left                        # deaths in the control arm
    return (("intention to treat", (took + left) / control),
            ("per protocol", took / TAKE / (control / N)),
            ("as treated", took / TAKE / ((control + left) / (N + NOT))))


title(340, 24, "Who is in the two arms")
X, BW = 130, 520
for y, arm, a, b in ((40, "drug arm", "800 take the drug", "200 do not take it"),
                     (92, "control arm", "800 would have taken it", "200 would not")):
    w = round(BW * TAKE / N)
    text(X - 10, y + 24, arm, "end")
    o.append(f'<rect x="{X}" y="{y}" width="{w}" height="40" fill="{BLUE}" fill-opacity=".18" stroke="{INK}"/>')
    o.append(f'<rect x="{X + w}" y="{y}" width="{BW - w}" height="40" fill="{OCHRE}" fill-opacity=".45" stroke="{INK}"/>')
    text(X + w // 2, y + 24, a, "middle")
    text(X + w + (BW - w) // 2, y + 24, b, "middle", INK, ' font-size="11"' if len(b) > 14 else "")
text(X + 208, 150, "risk without the drug 0.10", "middle")
text(X + 468, 150, "risk 0.30", "middle")
for x0, rr, head in ((150, 1.0, "The drug does nothing"), (430, 0.7, "The drug cuts risk by 30 %")):
    X1 = x0 + 220
    px = lambda v: round(x0 + 220 * (v - 0.3) / 0.8)
    title(x0 + 110, 190, head)
    path(f"M{x0} 340H{X1}")
    for v in (0.4, 0.6, 0.8, 1.0):
        path(f"M{px(v)} 340v5", INK, 1.2)
        text(px(v), 359, f"{v:g}", "middle")
    path(f"M{px(rr)} 204V340", GREEN, 2, "none", ' stroke-dasharray="6 4"')
    for i, (name, v) in enumerate(analyses(rr)):
        y = 232 + 38 * i
        path(f"M{x0} {y}H{X1}", INK, 0.4)
        if i == 0:
            circle(px(v), y, 7, BLUE)
        else:
            square(px(v), y, RED)
        text(px(v) + (-12 if v > 0.9 else 12), y - 5, f"{v:.2f}", "end" if v > 0.9 else "start")
        if x0 == 150:
            text(x0 - 10, y + 4, name, "end")
text(400, 380, "risk ratio, drug against control (dashed: true effect in those who take it)", "middle")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
