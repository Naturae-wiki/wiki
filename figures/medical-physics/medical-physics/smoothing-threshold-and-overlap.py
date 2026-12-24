"""Why smoothing helps a threshold, and how overlap of two outlines is scored.

Left: histograms of two tissues (true values 40 and 100, equal numbers of pixels) with noise of
standard deviation 30, and after a Gaussian filter of one pixel (noise factor computed from the
discrete kernel); the dashed line is the threshold 70.
Right: a pixel grid with a reference region and a computed region, counted by the script.
Used by content/medical-physics/medical-physics/medical-image-processing.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/smoothing-threshold-and-overlap.py
"""
from math import erfc, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
k = [exp(-i * i / 2) for i in range(-6, 7)]
s = sum(k)
FACTOR = sum((v / s) ** 2 for v in k)          # 2-D separable kernel: product of two equal 1-D factors
S0, S1 = 30, 30 * FACTOR
print("noise factor", FACTOR, "continuous", 1 / (2 * sqrt(pi)), "sigma after", S1)
for sd in (S0, S1):
    print("sigma", round(sd, 2), "misclassified", 0.5 * erfc(30 / sd / sqrt(2)))

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, t, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{t}</text>')


def panel(y0, sd, title, hmax):
    """Two Gaussian histograms, intensity -40..180 mapped to x 30..360."""
    X = lambda v: round(30 + 1.5 * (v + 40))
    for m, col, name, dash in ((40, BLUE, "tissue A", ""), (100, RED, "tissue B", ' stroke-dasharray="6 3"')):
        pts = []
        for v in range(-40, 181, 2):
            pts.append((X(v), round(y0 - hmax * exp(-(v - m) ** 2 / 2 / sd ** 2))))
        d = "M" + " ".join(f"{a} {b}" for a, b in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"{dash}/>')
    out.append(f'<path d="M30 {y0}H360" stroke="{INK}"/>')
    out.append(f'<path d="M{X(70)} {y0 - 98}V{y0}" stroke="{INK}" stroke-dasharray="3 3"/>')
    text(195, y0 - 118, title, extra=' font-weight="bold"')
    for v in (0, 40, 70, 100, 140):
        out.append(f'<path d="M{X(v)} {y0}v4" stroke="{INK}"/>')
        text(X(v), y0 + 17, v, extra=' font-size="11"')
    text(X(20) - 24, y0 - 70, "tissue A", "end", f' fill="{BLUE}"')
    text(X(120) + 24, y0 - 70, "tissue B", "start", f' fill="{RED}"')


panel(140, S0, f"noisy image: noise {S0}, 16 % wrong", 85)
panel(302, S1, f"after smoothing: noise {S1:.1f}, 0.02 % wrong", 85)
text(195, 342, "pixel value (threshold 70)")
out.append(f'<path d="M385 10V340" stroke="{INK}" stroke-width=".6"/>')

# ---- overlap: discs on a 15 x 13 grid, cell 17 px
text(533, 22, "scoring an outline by overlap", extra=' font-weight="bold"')
C, gx, gy = 17, 406, 42
tp = fp = fn = 0
cells = {"tp": "", "fp": "", "fn": ""}
for i in range(15):
    for j in range(13):
        ref = (i - 6) ** 2 + (j - 6) ** 2 <= 27
        com = (i - 8) ** 2 + (j - 6) ** 2 <= 27
        key = "tp" if ref and com else "fn" if ref else "fp" if com else None
        if key:
            cells[key] += f"M{gx + C * i} {gy + C * j}h{C}v{C}h-{C}z"
            tp, fp, fn = tp + (key == "tp"), fp + (key == "fp"), fn + (key == "fn")
for key, col, op in (("tp", GREEN, .55), ("fn", BLUE, .35), ("fp", RED, .35)):
    out.append(f'<path d="{cells[key]}" fill="{col}" fill-opacity="{op}" stroke="{INK}" stroke-width=".5"/>')
D, J = 2 * tp / (2 * tp + fp + fn), tp / (tp + fp + fn)
print("TP FP FN", tp, fp, fn, "Dice", D, "Jaccard", J)
text(gx + 7.5 * C, gy + 6.5 * C + 4, "both (TP)", extra=' font-weight="bold"')
text(gx, 42 + 13 * C + 14, "reference", "start", f' fill="{BLUE}"')
text(gx, 42 + 13 * C + 28, "only (FN)", "start", f' fill="{BLUE}"')
text(gx + 15 * C, 42 + 13 * C + 14, "computed", "end", f' fill="{RED}"')
text(gx + 15 * C, 42 + 13 * C + 28, "only (FP)", "end", f' fill="{RED}"')
text(533, 318, f"TP {tp}, FP {fp}, FN {fn}")
text(533, 338, f"Dice {D:.2f}, Jaccard {J:.2f}")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
