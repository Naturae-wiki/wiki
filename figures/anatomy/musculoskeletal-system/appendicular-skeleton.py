"""The bones of one upper and one lower limb side by side, and the hip as a lever in one-legged stance.

Left and middle: the person's right limbs from the front (midline on the right of each drawing),
simplified; bone counts are for one side. Right: static model with the mean distances measured by
Warrener et al. 2015 (half the hip-to-hip distance 8.7 cm, abductor lever arm 5.6 cm, 65 kg).
Used by content/anatomy/musculoskeletal-system/appendicular-skeleton.md.
Run: python figures/anatomy/musculoskeletal-system/appendicular-skeleton.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 500
CREAM = "#f6ecd8"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" '
       f'stroke-linecap="round" stroke-linejoin="round">',
       "<defs>" + "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="{m}" markerHeight="{m}" '
       f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
       for i, c, m in (("a", INK, 7), ("r", RED, 5), ("b", BLUE, 5))) + "</defs>"]


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def bones(d, w):
    """Rod-shaped bones: an ink stroke with a lighter stroke on top."""
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}"/>'
               f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="{w - 3}"/>')


def shape(d, fill=CREAM, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="1.4"{extra}/>')


B = ' font-weight="bold"'
text(10, 16, "Upper limb (32 bones a side)", extra=B)
text(232, 16, "Lower limb (31 a side)", extra=B)
text(468, 16, "Standing on the right leg", extra=B)

# ---- upper limb, right side seen from the front: lateral is on the left
shape("M118 66L166 80L148 160Q140 166 134 152Z")                 # scapula
bones("M106 58Q132 46 152 58T196 60", 9)                          # clavicle
shape("M198 52h14v100h-14z", "none", ' stroke-dasharray="3 3"')   # sternum
bones("M98 84L92 196", 13)
out.append(f'<circle cx="103" cy="80" r="13" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>')
bones("M84 194H104", 13)
bones("M85 212L70 312", 10)                                       # radius, lateral
bones("M103 206L92 310", 9)                                       # ulna, medial
for x, y in ((66, 328), (76, 326), (86, 326), (95, 330), (64, 341), (74, 339), (84, 339), (94, 342)):
    out.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{CREAM}" stroke="{INK}"/>')
bones("M57 350L46 368M70 352L64 386M79 352L78 388M88 352L91 386M97 352L104 382", 7)
bones("M42 376L36 390M33 397L29 408"
      "M62 397L58 416M57 425L55 436M54 445L53 451"
      "M78 399L78 421M78 430L78 443M78 452L78 459"
      "M93 397L96 416M97 425L99 437M100 446L101 453"
      "M107 392L111 406M113 414L115 422M116 430L118 435", 6)
for y, s in ((44, "clavicle"), (180, "scapula")):
    text(136, y, s)
text(24, 145, "humerus")
text(205, 166, "sternum", "middle")
text(409, 126, "sacrum")
text(14, 262, "radius")
text(106, 262, "ulna")
text(114, 336, "8 carpals")
text(116, 370, "5 metacarpals")
text(124, 424, "14 phalanges")

# ---- lower limb, right side from the front
shape("M318 60Q340 40 378 56Q392 64 398 82L390 108L400 128Q396 142 376 138L360 152Q344 146 346 128"
      "Q328 124 326 104Q312 80 318 60Z")                          # hip bone
out.append(f'<ellipse cx="368" cy="131" rx="9" ry="6" fill="white" stroke="{INK}"/>')
shape("M398 62h22l-8 50h-12z", "none", ' stroke-dasharray="3 3"')  # half of the sacrum
bones("M311 124L324 252", 14)
bones("M311 126L332 112", 10)
out.append(f'<circle cx="338" cy="110" r="11" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>')
bones("M316 254H338", 14)
out.append(f'<circle cx="327" cy="244" r="8" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>')
bones("M318 272H338M330 274L328 384", 12)                         # tibia, medial
bones("M311 282L312 390", 7)                                      # fibula, lateral
shape("M310 400Q322 394 336 400L340 420Q326 428 308 420Z")
for x, y in ((314, 427), (324, 430), (334, 428), (343, 425)):
    out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{CREAM}" stroke="{INK}"/>')
bones("M310 436L298 456M317 438L309 460M325 438L320 462M333 438L332 463M342 436L345 460", 6.5)
bones("M295 463L294 464M307 468L306 470M318 470L317 473M332 471L332 474M346 468L346 474", 6)
text(404, 50, "hip bone", "middle")
text(268, 196, "femur")
text(270, 240, "patella")
text(270, 330, "fibula")
text(344, 330, "tibia")
text(350, 414, "7 tarsals")
text(354, 446, "5 metatarsals")
text(354, 476, "14 phalanges")

# ---- lever at the hip, seen from the front: the supporting right hip on the left
M, HALF, ARM = 64.9, 8.7, 5.6
g = 9.81
WT = M * g
F = WT * HALF / ARM
S = 12                                                            # pixels per cm
hx, hy = 560, 250
ax, mx = round(hx - ARM * S), round(hx + HALF * S)
shape(f"M{ax - 2} 186Q{hx + 4} 204 {hx - 2} 238H{hx + 18}Q{hx + 40} 262 {mx} 262V196Q{mx - 30} 214 {hx + 30} 200"
      f"Q{hx - 14} 160 {ax - 2} 186Z")
out.append(f'<circle cx="{hx}" cy="{hy}" r="12" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>')
bones(f"M{hx - 10} {hy + 6}L{ax + 6} {hy + 26}L{ax + 22} 380", 12)
out.append(f'<path d="M{ax + 4} 192L{ax} {hy + 12}" stroke="{RED}" stroke-width="3" marker-end="url(#r)"/>'
           f'<path d="M{mx} 216V330" stroke="{BLUE}" stroke-width="3" marker-end="url(#b)"/>'
           f'<path d="M{hx} 268V402M{ax} 290V402M{mx} 340V402" stroke="{INK}" stroke-dasharray="3 4"/>'
           f'<path d="M{ax + 2} 398H{hx - 2}M{hx + 2} 398H{mx - 2}" stroke="{INK}" '
           f'marker-start="url(#a)" marker-end="url(#a)"/>')
text((ax + hx) // 2, 416, f"{ARM} cm", "middle")
text((mx + hx) // 2, 416, f"{HALF} cm", "middle")
text(468, 134, "pull of the hip abductors", extra=f' fill="{RED}"')
text(468, 149, f"{round(F, -1):.0f} N", extra=f' fill="{RED}"')
text(mx - 18, 304, "weight", "end", f' fill="{BLUE}"')
text(mx - 18, 319, f"{round(WT, -1):.0f} N", "end", f' fill="{BLUE}"')
text(hx + 22, 224, "pelvis")
text(mx, 182, "midline", "middle")
text(hx + 8, 281, "hip = pivot")
text(468, 444, f"{ARM} cm × {round(F, -1):.0f} N = {HALF} cm × {round(WT, -1):.0f} N")
text(468, 462, "(both sides about 55 N m)")
out.append("</svg>")
print(F, F * ARM / 100)
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
