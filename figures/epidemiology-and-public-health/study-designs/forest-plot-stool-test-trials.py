"""Forest plot: five trials of screening for bowel cancer with the guaiac stool test.

Deaths and person-years from Zheng et al., Cancers 2023 (CC BY 4.0), Table 2. Rate ratios,
95 % intervals, inverse-variance weights and the DerSimonian-Laird pooled result are computed here.
Used by content/epidemiology-and-public-health/study-designs/systematic-reviews-and-meta-analysis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/forest-plot-stool-test-trials.py
"""
from math import exp, log, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
DATA = [("Minnesota", 437, 951047, 295, 469897), ("Funen", 786, 605023, 851, 603953),
        ("Gothenburg", 252, 471072, 300, 471980), ("Nottingham", 1176, 1296712, 1300, 1296614),
        ("Finland", 170, 805480, 164, 805693)]


def pool(data):
    y = [log(a / pa / (c / pc)) for _, a, pa, c, pc in data]
    v = [1 / a + 1 / c for _, a, pa, c, pc in data]
    w = [1 / x for x in v]
    fixed = sum(p * q for p, q in zip(w, y)) / sum(w)
    q = sum(p * (r - fixed) ** 2 for p, r in zip(w, y))
    c = sum(w) - sum(p * p for p in w) / sum(w)
    tau2 = max(0, (q - len(y) + 1) / c)
    ws = [1 / (x + tau2) for x in v]
    rand = sum(p * r for p, r in zip(ws, y)) / sum(ws)
    return y, v, w, fixed, 1 / sqrt(sum(w)), q, c, tau2, ws, rand, 1 / sqrt(sum(ws))


y, v, w, fixed, se_f, q, c, tau2, ws, rand, se_r = pool(DATA)
if __name__ == "__main__":
    for d, a, b, e, f in zip(DATA, y, v, w, ws):
        print(f"{d[0]:11s} y={a:.4f} se={sqrt(b):.4f} w={e:.1f} ({100*e/sum(w):.1f}%) w*={f:.1f} ({100*f/sum(ws):.1f}%) Q={e*(a-fixed)**2:.2f}")
    show = lambda m, s, t=1.96: f"{exp(m):.3f} ({exp(m - t*s):.3f} to {exp(m + t*s):.3f})"
    print("fixed", show(fixed, se_f), "Q", round(q, 2), "I2", round((q - 4) / q, 3), "C", round(c), "tau2", round(tau2, 5))
    print("random", show(rand, se_r), "se", round(se_r, 4), "prediction", show(rand, sqrt(tau2 + se_r**2), 3.182), sqrt(tau2 + se_r**2))
    r = pool(DATA[1:])
    print("without Minnesota: fixed", show(r[3], r[4]), "random", show(r[9], r[10]), "Q", r[5], "I2", (r[5] - 3) / r[5])

    W, H = 680, 372
    X = lambda r: round(180 + 290 * (log(r) - log(.6)) / (log(1.4) - log(.6)))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

    def text(x, yy, s, anchor="start", col=INK, extra=""):
        o.append(f'<text x="{x}" y="{yy}" text-anchor="{anchor}" fill="{col}"{extra}>{s}</text>')

    B = ' font-weight="bold"'
    text(16, 24, "Trial", extra=B)
    text(496, 24, "rate ratio (95 % interval)", extra=B)
    text(496, 40, "weight: fixed, random")
    o.append(f'<path d="M{X(1)} 48V318" stroke="{INK}"/>')
    o.append(f'<path d="M{X(exp(rand))} 48V318" stroke="{RED}" stroke-dasharray="4 4"/>')
    for i, d in enumerate(DATA):
        yy, s = 66 + 40 * i, sqrt(v[i])
        a, m, b = X(exp(y[i] - 1.96 * s)), X(exp(y[i])), X(exp(y[i] + 1.96 * s))
        h = round(20 * sqrt(w[i] / max(w)))
        o.append(f'<path d="M{a} {yy}H{b}" stroke="{BLUE}" stroke-width="2"/>')
        o.append(f'<rect x="{m - h // 2}" y="{yy - h // 2}" width="{h}" height="{h}" fill="{BLUE}"/>')
        text(16, yy + 4, d[0])
        text(496, yy - 2, f"{exp(y[i]):.2f} ({exp(y[i] - 1.96*s):.2f} to {exp(y[i] + 1.96*s):.2f})")
        text(496, yy + 14, f"{100*w[i]/sum(w):.0f} %, {100*ws[i]/sum(ws):.0f} %")
    for yy, name, m, s in ((268, "Pooled, fixed effect", fixed, se_f), (300, "Pooled, random effects", rand, se_r)):
        a, k, b = X(exp(m - 1.96 * s)), X(exp(m)), X(exp(m + 1.96 * s))
        o.append(f'<path d="M{a} {yy}L{k} {yy - 8}L{b} {yy}L{k} {yy + 8}Z" fill="{RED}"/>')
        text(16, yy + 4, name, col=RED, extra=B)
        text(496, yy + 4, f"{exp(m):.2f} ({exp(m - 1.96*s):.2f} to {exp(m + 1.96*s):.2f})", col=RED, extra=B)
    o.append(f'<path d="M180 318H470" stroke="{INK}"/>')
    for t in (.6, .7, .8, .9, 1, 1.2, 1.4):
        o.append(f'<path d="M{X(t)} 318v5" stroke="{INK}"/>')
        text(X(t), 336, t, "middle")
    text(X(1) - 10, 360, "← fewer deaths if invited", "end")
    text(X(1) + 10, 360, "more deaths if invited →")
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
