"""Sensitivity and specificity read from a two-by-two table, and their trade-off at a cut-off.

Left: a two-by-two table for a hypothetical evaluation of a test in 200 people with the
condition and 800 without (by the reference standard). Sensitivity is read down the first
column, specificity down the second. Right: a hypothetical continuous marker, normally
distributed with mean 0 and SD 1 in people without the condition and mean 2 and SD 1 in people
with it; a result above the cut-off c = 1 counts as positive. The shaded tails are the false
negatives and false positives; the script computes sensitivity and specificity at three cut-offs.
Used by content/epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-and-specificity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-specificity-table.py
"""
from math import erf, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330

# --- Table data (hypothetical) ---
TP, FN, FP, TN = 180, 20, 40, 760
SE, SP = TP / (TP + FN), TN / (TN + FP)

# --- Marker data (hypothetical) ---
MU_NEG, MU_POS, CUT = 0.0, 2.0, 1.0


def phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def pdf(x, mu):
    return exp(-0.5 * (x - mu) ** 2) / sqrt(2 * pi)


for c in (0.5, 1.0, 1.5):
    print(f"cut-off {c}: sensitivity {1 - phi(c - MU_POS):.3f}, specificity {phi(c - MU_NEG):.3f}")
print(f"table: sensitivity {SE:.3f}, specificity {SP:.3f}")

X0, X1, Y0, YT = 372, 660, 262, 70     # plot area of the right panel (pixels)
XMIN, XMAX, PMAX = -3.0, 5.0, 0.42


def px(x):
    return round(X0 + (x - XMIN) / (XMAX - XMIN) * (X1 - X0))


def py(p):
    return round(Y0 - p / PMAX * (Y0 - YT))


def curve(mu, a=XMIN, b=XMAX, closed=False):
    n = 60
    pts = [(px(a + (b - a) * i / n), py(pdf(a + (b - a) * i / n, mu))) for i in range(n + 1)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    if closed:
        d += f" L{pts[-1][0]} {Y0} L{pts[0][0]} {Y0} Z"
    return d


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" '
     f'patternTransform="rotate(45)"><path d="M0 0V6" stroke="{BLUE}" stroke-width="2"/></pattern></defs>']

# ---------- Left panel: the table ----------
L, T, CW, RH = 120, 92, 92, 52        # left edge of cells, top of cells, cell width, row height
o.append(f'<text x="166" y="22" font-weight="bold" text-anchor="middle">Reference standard</text>')
o.append(f'<text x="{L + CW // 2}" y="44" text-anchor="middle" fill="{RED}">condition</text>')
o.append(f'<text x="{L + CW // 2}" y="60" text-anchor="middle" fill="{RED}">present</text>')
o.append(f'<text x="{L + 3 * CW // 2}" y="44" text-anchor="middle" fill="{BLUE}">condition</text>')
o.append(f'<text x="{L + 3 * CW // 2}" y="60" text-anchor="middle" fill="{BLUE}">absent</text>')
o.append(f'<text x="22" y="{T + RH + 4}" font-weight="bold" transform="rotate(-90 22 {T + RH})" '
         'text-anchor="middle">Test</text>')
o.append(f'<text x="{L - 8}" y="{T + RH // 2 + 4}" text-anchor="end">positive</text>')
o.append(f'<text x="{L - 8}" y="{T + 3 * RH // 2 + 4}" text-anchor="end">negative</text>')
o.append(f'<text x="{L - 8}" y="{T + 2 * RH + 22}" text-anchor="end">total</text>')
# column frames: solid red for "present", dashed blue for "absent"
o.append(f'<rect x="{L}" y="{T - 6}" width="{CW}" height="{2 * RH + 40}" fill="none" '
         f'stroke="{RED}" stroke-width="2.5" rx="4"/>')
o.append(f'<rect x="{L + CW}" y="{T - 6}" width="{CW}" height="{2 * RH + 40}" fill="none" '
         f'stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="7 4" rx="4"/>')
o.append(f'<path d="M{L} {T}h{2 * CW}M{L} {T + RH}h{2 * CW}M{L} {T + 2 * RH}h{2 * CW}" stroke="{INK}"/>')
cells = [(0, 0, "TP", TP), (1, 0, "FP", FP), (0, 1, "FN", FN), (1, 1, "TN", TN)]
for c, r, lab, v in cells:
    cx, cy = L + c * CW + CW // 2, T + r * RH
    o.append(f'<text x="{cx}" y="{cy + 22}" text-anchor="middle" font-size="11">{lab}</text>')
    o.append(f'<text x="{cx}" y="{cy + 41}" text-anchor="middle" font-size="16" '
             f'font-weight="bold">{v}</text>')
o.append(f'<text x="{L + CW // 2}" y="{T + 2 * RH + 22}" text-anchor="middle">{TP + FN}</text>')
o.append(f'<text x="{L + 3 * CW // 2}" y="{T + 2 * RH + 22}" text-anchor="middle">{FP + TN}</text>')
o.append(f'<text x="{L + CW // 2}" y="{T + 2 * RH + 60}" text-anchor="middle" fill="{RED}">'
         f'sensitivity</text>')
o.append(f'<text x="{L + CW // 2}" y="{T + 2 * RH + 76}" text-anchor="middle" fill="{RED}">'
         f'{TP}/{TP + FN}</text>')
o.append(f'<text x="{L + CW // 2}" y="{T + 2 * RH + 92}" text-anchor="middle" fill="{RED}">= {SE:.2f}</text>')
o.append(f'<text x="{L + 3 * CW // 2}" y="{T + 2 * RH + 60}" text-anchor="middle" fill="{BLUE}">'
         f'specificity</text>')
o.append(f'<text x="{L + 3 * CW // 2}" y="{T + 2 * RH + 76}" text-anchor="middle" fill="{BLUE}">'
         f'{TN}/{FP + TN}</text>')
o.append(f'<text x="{L + 3 * CW // 2}" y="{T + 2 * RH + 92}" text-anchor="middle" fill="{BLUE}">= {SP:.2f}</text>')

# ---------- Right panel: marker distributions ----------
o.append(f'<text x="{(X0 + X1) // 2}" y="22" font-weight="bold" text-anchor="middle">'
         'A cut-off on a continuous marker</text>')
# shaded tails: false positives (absent, above cut) hatched blue; false negatives (present, below) red
o.append(f'<path d="{curve(MU_NEG, CUT, XMAX, True)}" fill="url(#h)" stroke="none"/>')
o.append(f'<path d="{curve(MU_POS, XMIN, CUT, True)}" fill="{RED}" fill-opacity="0.35" stroke="none"/>')
o.append(f'<path d="{curve(MU_NEG)}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
o.append(f'<path d="{curve(MU_POS)}" fill="none" stroke="{RED}" stroke-width="2"/>')
o.append(f'<path d="M{X0} {Y0}H{X1}" stroke="{INK}"/>')
o.append(f'<path d="M{px(CUT)} {YT - 18}V{Y0 + 6}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 3"/>')
o.append(f'<text x="{px(CUT)}" y="{YT - 24}" text-anchor="middle">cut-off c = {CUT:g}</text>')
o.append(f'<text x="{px(-1.4)}" y="{py(0.36)}" text-anchor="middle" fill="{BLUE}">absent</text>')
o.append(f'<text x="{px(3.4)}" y="{py(0.36)}" text-anchor="middle" fill="{RED}">present</text>')
o.append(f'<text x="{px(CUT) - 8}" y="{Y0 + 20}" text-anchor="end" fill="{RED}" font-weight="bold">FN</text>')
o.append(f'<text x="{px(CUT) + 8}" y="{Y0 + 20}" fill="{BLUE}" font-weight="bold">FP</text>')
o.append(f'<text x="{X0}" y="{Y0 + 20}">← test negative</text>')
o.append(f'<text x="{X1}" y="{Y0 + 20}" text-anchor="end">test positive →</text>')
o.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 46}" text-anchor="middle" font-size="11">'
         'marker value (arbitrary units)</text>')
o.append('</svg>')

Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
