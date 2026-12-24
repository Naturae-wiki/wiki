"""Causes of birth defects in one population, and why the date of an exposure matters.

Left: 5504 cases among 270 878 births, Utah, births 2005-2009 (Feldkamp and colleagues, BMJ 2017).
Percentages of all cases are computed from the counts. Right: percentage of infants with
malformations after maternal rubella, by weeks of pregnancy at infection, as quoted in the Wikipedia
article Birth defect.
Used by content/pathology/genetic-and-developmental-disease/congenital-anomalies.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/genetic-and-developmental-disease/congenital-anomaly-causes-and-timing.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
CASES = 5504
CAUSES = [("unknown", 4390, OCHRE), ("chromosomal", 844, BLUE), ("other genetic", 208, BLUE),
          ("teratogen", 46, RED), ("twinning", 16, GREEN)]
assert sum(n for _, n, _ in CAUSES) == CASES
RUBELLA = [("1–4", 47), ("5–8", 22), ("9–12", 7), ("13–16", 6)]
LX, LW = 150, 130          # bars start and pixel length of 100 %
RX, BASE, SCALE = 430, 260, 4

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<text x="12" y="22" font-weight="bold">Cause found in {CASES} cases</text>',
       f'<text x="{RX - 50}" y="22" font-weight="bold">Malformation after rubella</text>']
for k, (name, n, col) in enumerate(CAUSES):
    y = 52 + 42 * k
    f = n / CASES
    out.append(f'<rect x="{LX}" y="{y}" width="{max(2, round(f * LW))}" height="24" fill="{col}"/>')
    out.append(f'<text x="{LX - 8}" y="{y + 16}" text-anchor="end">{name}</text>')
    out.append(f'<text x="{LX + max(2, round(f * LW)) + 7}" y="{y + 16}">{n} ({100 * f:.1f} %)</text>')
out.append(f'<path d="M{LX} 44V256" stroke="{INK}"/>')
out.append('<text x="12" y="290">Utah, births 2005 to 2009; bar length is the</text>'
           '<text x="12" y="306">share of all cases</text>')
out.append(f'<path d="M{RX} 50V{BASE}H660" fill="none" stroke="{INK}"/>')
out.append(f'<path d="{"".join(f"M{RX} {BASE - SCALE * v}h-4" for v in range(0, 51, 10))}" '
           f'stroke="{INK}"/>')
for v in range(0, 51, 10):
    out.append(f'<text x="{RX - 8}" y="{BASE - SCALE * v + 4}" text-anchor="end">{v}</text>')
for k, (name, v) in enumerate(RUBELLA):
    x = RX + 12 + 55 * k
    out.append(f'<rect x="{x}" y="{BASE - SCALE * v}" width="42" height="{SCALE * v}" fill="{RED}"/>')
    out.append(f'<text x="{x + 21}" y="{BASE - SCALE * v - 6}" text-anchor="middle">{v} %</text>')
    out.append(f'<text x="{x + 21}" y="{BASE + 17}" text-anchor="middle">{name}</text>')
out.append(f'<text x="{RX + 115}" y="{BASE + 40}" text-anchor="middle">weeks of pregnancy at infection'
           '</text>')
out.append(f'<text transform="translate(392 {(BASE + 55) // 2}) rotate(-90)" text-anchor="middle">'
           'affected infants, %</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
