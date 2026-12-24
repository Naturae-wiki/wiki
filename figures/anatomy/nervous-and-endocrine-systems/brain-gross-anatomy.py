"""The brain cut in the midline, with the ventricles numbered in the order the fluid follows, and the
layers between skull and cortex.

Left: midsagittal section, front on the left; the lateral ventricle lies to the side of the cut and is
dashed. Right: meninges in section and the key to the numbers. Schematic, thicknesses not to scale.
Used by content/anatomy/nervous-and-endocrine-systems/brain-gross-anatomy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/nervous-and-endocrine-systems/brain-gross-anatomy.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, col, w=1.5, fill="none", extra=""):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{extra}/>')


def num(x, y, n):
    out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{BLUE}"/>')
    text(x, y + 4, n, extra=' fill="#fff" font-weight="bold" font-size="11"')


def shade(col, op):
    return f'{col}" fill-opacity="{op}'


# ---- cerebrum, medial face of one hemisphere
path("M196 262C160 268 100 272 66 252C24 236 14 176 40 130C70 74 150 40 236 40C330 40 410 84 440 160"
     "C454 200 446 236 424 250C392 254 352 244 318 226L300 200H190Z", INK, 1.5, shade(OCHRE, ".13"))
path("M236 41C244 66 232 82 246 104M398 100C384 130 366 150 350 178", INK, 1.5)       # central, parieto-occipital sulci
path("M104 214C92 150 150 112 232 112C300 112 344 138 346 184", INK, 1, extra=' stroke-dasharray="2 3"')  # cingulate sulcus
# corpus callosum
path("M140 214C112 172 160 134 232 134C296 134 326 160 326 190C326 206 304 206 304 192C300 168 270 156 232 156"
     "C180 156 150 176 156 206C156 216 146 220 140 214Z", INK, 1.5, "#fff")
text(232, 150, "corpus callosum", extra=' font-size="11"')
# lateral ventricle (dashed, to the side)
path("M172 196C176 172 200 166 236 166C270 166 292 176 296 192C270 184 214 182 172 196Z", BLUE, 1.2, shade(BLUE, ".12"), ' stroke-dasharray="4 3"')
# brainstem
path("M262 214C250 230 236 238 226 246C214 262 208 292 222 312C232 326 246 330 252 340C262 366 268 392 270 430"
     "H296C296 392 292 360 288 340C286 318 290 296 292 280C294 256 300 236 296 218Z", INK, 1.5, shade(RED, ".22"))
path("M238 246L294 252M230 320L288 322", INK, 1, extra=' stroke-dasharray="2 3"')
# diencephalon
path("M194 214C200 196 236 188 270 194C290 198 296 210 290 218C276 226 262 222 252 232C240 244 226 246 214 256"
     "C204 262 196 252 198 242Z", INK, 1.5, shade(GREEN, ".35"))
path("M214 256L206 274", INK, 3)
out.append(f'<circle cx="203" cy="279" r="7" fill="{GREEN}" fill-opacity=".5" stroke="{INK}"/>')
# third ventricle, aqueduct, fourth ventricle, canal
path("M206 214C224 204 256 204 278 212C258 214 244 220 236 230L214 246C206 236 202 224 206 214Z", BLUE, 1, shade(BLUE, ".45"))
path("M276 213C288 224 288 244 282 262", BLUE, 3)
path("M282 260L306 290L286 322C278 302 278 280 282 260Z", BLUE, 1, shade(BLUE, ".45"))
path("M286 320C284 356 284 390 284 430", BLUE, 2)
# cerebellum
path("M300 262C318 246 372 252 398 278C416 300 406 330 376 340C346 350 306 344 290 326L306 290L292 270Z", INK, 1.5, shade(GREEN, ".16"))
path("M306 290L340 296M340 296L372 268M340 296L392 296M340 296L374 326M340 296L332 336M340 296L334 262", INK, 1)
# tentorium
path("M306 238C350 258 400 262 440 256", RED, 3)
# numbers
num(196, 186, "1")
num(219, 199, "2")
num(228, 219, "3")
num(287, 236, "4")
num(290, 292, "5")
num(302, 338, "6")
# labels
B = ' font-weight="bold"'
text(136, 104, "frontal lobe", extra=B)
text(310, 82, "parietal lobe", extra=B)
text(400, 176, "occipital", extra=B)
text(400, 191, "lobe", extra=B)
text(232, 32, "central sulcus", extra=' font-size="11"')
text(4, 300, "hypothalamus", "start")
path("M96 296L204 250", INK, .8)
text(4, 322, "pituitary", "start")
path("M62 318L196 281", INK, .8)
text(332, 225, "thalamus", "start")
path("M330 220L284 207", INK, .8)
text(150, 346, "midbrain", "end")
path("M154 341L266 236", INK, .8)
text(150, 370, "pons", "end")
path("M154 365L230 290", INK, .8)
text(150, 394, "medulla", "end")
path("M154 389L262 344", INK, .8)
text(258, 428, "spinal cord", "end")
text(352, 364, "cerebellum", extra=B)
text(406, 273, "tentorium", "start", f' fill="{RED}" font-size="11"')
text(24, 20, "front", "start", ' font-style="italic"')
text(440, 20, "back", "end", ' font-style="italic"')

# ---- meninges
text(570, 20, "From skull to cortex", extra=B)
layers = [(32, 24, "skull", INK, ".18"), (56, 18, "dura mater", RED, ".45"), (74, 16, "arachnoid", OCHRE, ".45"),
          (90, 40, "subarachnoid space", BLUE, ".25"), (130, 14, "pia mater", GREEN, ".5"), (144, 38, "cortex", OCHRE, ".15")]
for y, h, s, col, op in layers:
    out.append(f'<rect x="470" y="{y}" width="200" height="{h}" fill="{col}" fill-opacity="{op}" stroke="{INK}" stroke-width=".7"/>')
    text(478, y + h // 2 + 4, s, "start", ' font-size="11"')
out.append(f'<circle cx="640" cy="110" r="10" fill="{RED}"/>')
text(624, 126, "artery", "end", f' fill="{RED}" font-size="11"')
# ---- key
text(470, 212, "Path of the fluid", "start", B)
for i, s in enumerate(["lateral ventricle (to the side)", "interventricular foramen", "third ventricle",
                       "aqueduct", "fourth ventricle", "openings to the"]):
    num(479, 230 + 24 * i, str(i + 1))
    text(494, 234 + 24 * i, s, "start", ' font-size="11"')
text(494, 368, "subarachnoid space", "start", ' font-size="11"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
