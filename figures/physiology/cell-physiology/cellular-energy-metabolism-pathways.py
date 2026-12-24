"""Overview of cellular energy metabolism: glycolysis in the cytosol, then pyruvate dehydrogenase,
beta-oxidation, the citric acid cycle, the electron transport chain and ATP synthase in the
mitochondrion. Yields per glucose are computed below from the per-step counts, with 2.5 ATP per
NADH and 1.5 ATP per FADH2 (Wikipedia, "Cellular respiration", CC BY-SA 4.0).
Used by content/physiology/cell-physiology/cellular-energy-metabolism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/physiology/cell-physiology/cellular-energy-metabolism-pathways.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 740, 350

# Per-glucose yields of each stage.
GLY_ATP, GLY_NADH = 2, 2
PDH_NADH = 2
TCA_GTP, TCA_NADH, TCA_FADH2 = 2, 6, 2
P_NADH, P_FADH2 = 2.5, 1.5
OX_MITO = (PDH_NADH + TCA_NADH) * P_NADH + TCA_FADH2 * P_FADH2            # 23
OX_LOW = round(OX_MITO + GLY_NADH * P_FADH2)                               # glycerol-phosphate shuttle
OX_HIGH = round(OX_MITO + GLY_NADH * P_NADH)                               # malate-aspartate shuttle
TOT_LOW, TOT_HIGH = GLY_ATP + TCA_GTP + OX_LOW, GLY_ATP + TCA_GTP + OX_HIGH

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
       f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def box(x, y, w, h, color, lines, bold_first=True, fill="#ffffff"):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" '
               f'stroke="{color}" stroke-width="2"/>')
    n = len(lines)
    y0 = y + h // 2 - 7 * (n - 1) + 4
    for i, s in enumerate(lines):
        weight = ' font-weight="bold"' if (i == 0 and bold_first) else ""
        out.append(f'<text x="{x + w // 2}" y="{y0 + 14 * i}" text-anchor="middle"{weight}>{s}</text>')


def arrow(d, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.6" '
               f'marker-end="url(#a)"{style}/>')


# Mitochondrion (matrix and inner membrane), drawn as a double outline.
out.append(f'<rect x="228" y="12" width="502" height="282" rx="28" fill="#f3ece4" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<rect x="234" y="18" width="490" height="270" rx="24" fill="none" stroke="{INK}" stroke-width="1"/>')
out.append(f'<text x="716" y="280" text-anchor="end" font-style="italic">mitochondrion</text>')
out.append(f'<text x="20" y="290" font-style="italic">cytosol</text>')

# Fuels and glycolysis (cytosol).
box(20, 30, 160, 32, OCHRE, ["Fatty acids"])
box(20, 96, 160, 30, BLUE, ["Glucose"])
box(20, 148, 160, 58, BLUE, ["Glycolysis", f"net {GLY_ATP} ATP, {GLY_NADH} NADH", "10 steps, no O₂"])
box(20, 238, 160, 32, GREEN, ["Amino acids", ])

# Mitochondrial steps.
box(242, 24, 176, 46, OCHRE, ["β-oxidation", "NADH, FADH₂ each round"])
box(280, 96, 100, 30, INK, ["acetyl-CoA"])
box(242, 150, 176, 48, BLUE, ["Pyruvate dehydrogenase", f"{PDH_NADH} NADH, 2 CO₂"])
CX, CY, R = 500, 125, 64
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
for i, s in enumerate(["Citric acid", "cycle", f"{TCA_GTP} GTP, {TCA_NADH} NADH", f"{TCA_FADH2} FADH₂, 4 CO₂"]):
    w = ' font-weight="bold"' if i < 2 else ""
    out.append(f'<text x="{CX}" y="{CY - 22 + 15 * i}" text-anchor="middle"{w}>{s}</text>')
box(588, 30, 130, 92, INK, ["Electron", "transport chain", "10 H⁺ per NADH", "O₂ → H₂O"])
box(588, 176, 130, 50, RED, ["ATP synthase", f"{OX_LOW} or {OX_HIGH} ATP"])

# Arrows: carbon (solid), amino-acid skeletons (dashed), electrons and protons (dotted).
arrow("M100 126V146")
arrow("M180 46H240")
arrow("M180 174H240")
out.append('<text x="204" y="190" text-anchor="middle" font-size="10">pyruvate</text>')
arrow("M330 70V94")
arrow("M330 150V128")
arrow("M380 111H434")
arrow("M180 254H500V191", dash="6 4")
out.append('<text x="330" y="248" text-anchor="middle" font-size="11">carbon skeletons</text>')
arrow(f"M{CX + R} 100H586", dash="2 3")
arrow("M653 122V174", dash="2 3")
out.append('<text x="646" y="152" text-anchor="end" font-size="11">H⁺ gradient</text>')
out.append('<text x="575" y="92" text-anchor="middle" font-size="10">e⁻</text>')

# Tally and key.
out.append(f'<text x="20" y="318" font-weight="bold" fill="{RED}">ATP per glucose: {GLY_ATP} (glycolysis) + '
           f'{TCA_GTP} (cycle) + {OX_LOW} to {OX_HIGH} (oxidative phosphorylation) = {TOT_LOW} to {TOT_HIGH}</text>')
out.append('<path d="M20 338h30" stroke="#2b2724" stroke-width="1.6"/><text x="56" y="342">carbon flow</text>')
out.append('<path d="M160 338h30" stroke="#2b2724" stroke-width="1.6" stroke-dasharray="6 4"/>'
           '<text x="196" y="342">amino-acid carbon (enters at several points)</text>')
out.append('<path d="M480 338h30" stroke="#2b2724" stroke-width="1.6" stroke-dasharray="2 3"/>'
           '<text x="516" y="342">electrons and protons</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
