---
id: developmental-biology/growth-and-form/limb-development
title: "Limb development"
summary: "How a bud grows into a limb with three axes, the signalling centres that pattern it, and the evolution of fins into limbs."
prerequisites: [developmental-biology/patterning-and-differentiation/morphogen-gradients, developmental-biology/patterning-and-differentiation/hox-genes]
tags: [developmental-biology, limb-bud, sonic-hedgehog, fgf, digits, fin-to-limb]
aliases: [sviluppo degli arti, abbozzo dell'arto, morfogenesi degli arti]
references:
  - title: "Sonic Hedgehog Signaling in Limb Development"
    author: "Cheryll Tickle, Matthew Towers"
    url: "https://doi.org/10.3389/fcell.2017.00014"
    license: "CC-BY-4.0"
    note: "Grafts, 5-6-fold Shh fall, 4/8/12 h timing, Gremlin1-FGF loop, Wnt7a, Gli3, ZRS enhancer, pythons, cattle, digits of Devonian tetrapods, open questions on digit identity."
  - title: "The evolutionary origin of digit patterning"
    author: "Thomas A. Stewart, Ramray Bhat, Stuart A. Newman"
    url: "https://doi.org/10.1186/s13227-017-0084-8"
    license: "CC-BY-4.0"
    note: "Fin rays of Tiktaalik, loss of dermal rays and origin of digits, late-phase Hoxa13 and Hoxd13 in the digit domain, Hox13 cells forming fin rays in zebrafish, Turing-type models of digits."
  - title: "Developmental mechanisms underlying webbed foot morphological diversity in waterbirds"
    author: "Masayoshi Tokita, Hiroya Matsushita, Yuya Asakura"
    url: "https://doi.org/10.1038/s41598-020-64786-8"
    license: "CC-BY-4.0"
    note: "Cell death between the toes in birds with free digits, few dying cells in the webbed foot of the duck, where Gremlin1 persists between the toes."
  - title: "Limb development"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Limb_development"
    license: "CC-BY-SA-4.0"
    note: "FGF10 induction of the ectoderm, Tbx5 and Tbx4, ridge removal and rescue by FGF beads, progress zone and early specification, retinoic acid, Wnt7a and Engrailed-1, cell death between digits."
  - title: "Data-driven modelling of a gene regulatory network for cell fate decisions in the growing limb bud"
    author: "Manu Uzkudun, Luciano Marcon, James Sharpe"
    url: "https://doi.org/10.15252/msb.20145882"
    license: "CC-BY-4.0"
    note: "Proximo-distal models: opposing signals from trunk (retinoic acid) and ridge (FGF), and the lack of consensus on how important retinoic acid is."
  - title: "Biology 2e, Amphibians"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66590/index.cnxml"
    license: "CC-BY-4.0"
    note: "Tiktaalik about 375 million years ago, fins with possibly weight-bearing attachment; Acanthostega and Ichthyostega as aquatic animals with limbs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A vertebrate limb starts as a small bulge on the flank of the embryo: a core of loose cells, the **mesenchyme**, under a thin sheet of ectoderm. It grows out into a structure whose parts are in the right order along three directions at once. The idea to keep in mind is that a few small groups of cells act as *signalling centres*. Each one mainly informs one axis, and each keeps the others active, so that pattern and growth advance together.

## Three axes and the parts of a limb

A limb has three axes:

- **proximo-distal**, from shoulder to fingertips;
- **antero-posterior**, from thumb to little finger;
- **dorso-ventral**, from the back of the hand to the palm.

Along the first axis the skeleton has three segments: the **stylopod** (one bone: humerus or femur), the **zeugopod** (two bones: radius and ulna, or tibia and fibula) and the **autopod** (wrist or ankle, and digits).

The bones and tendons come from the lateral plate mesoderm of the bud. The muscle cells have another origin: they migrate in from the somites, and the connective tissue of the limb tells them where to go.

## Step by step: from flank to bud

1. **Position.** *Hox genes* expressed along the trunk help to define where limbs form and give the future bud its first difference between anterior and posterior. The transcription factors Tbx5, in the forelimb, and Tbx4, in the hindlimb, help to start each bud.
2. **Induction.** The mesoderm of the limb field secretes the growth factor FGF10. The ectoderm above responds by forming a thickened rim along the tip of the bud, the **apical ectodermal ridge**.
3. **Outgrowth.** The ridge secretes other fibroblast growth factors (FGFs), which keep the mesenchyme beneath it alive and dividing. If the ridge is removed, the limb is truncated: the earlier the removal, the more is missing. A bead soaked in FGF can largely replace the ridge.
4. **Polarity.** A patch of mesenchyme at the posterior margin, the **polarising region** (or zone of polarising activity), secretes the protein Sonic hedgehog (Shh), which patterns the thumb-to-little-finger axis.
5. **Dorsal and ventral.** The dorsal ectoderm secretes Wnt7a, which gives the cells below a dorsal character. In the ventral ectoderm the protein Engrailed-1 represses Wnt7a. Mice without Wnt7a have limbs with ventral features on both sides.
6. **Shaping.** Cartilage condenses into the pattern of the future bones, and joints appear. In animals with free digits, most cells between them die; where fewer die, as in ducks' feet, webs remain.

## A loop that couples growth and pattern

The centres depend on each other. Shh from the polarising region induces *Gremlin1* in the neighbouring mesenchyme. Gremlin1 blocks BMP proteins, which would otherwise make the ridge regress. The preserved ridge secretes FGFs, and FGFs maintain *Shh*. This is a positive feedback loop between two tissues.

It explains two observations. First, damage to one centre spoils several axes: mice without Shh have no digits in the forelimb and at most one in the hindlimb. Second, outgrowth has an end. One proposal is that descendants of the polarising region, which cannot make Gremlin1, multiply and separate the source of Shh from the cells that respond, so that the loop breaks.

## Worked example: reading a gradient across the bud

The classic experiment uses the chick wing, which has three digits, called 1, 2 and 3 from anterior to posterior. If a second polarising region is grafted to the anterior margin, a wing with the mirror-image pattern 3-2-1-1-2-3 can form. Cells that produce Shh have the same effect. Let us see whether a [morphogen gradient](../patterning-and-differentiation/morphogen-gradients.md) can account for this.

**Decay length.** In the chick wing bud, the Shh activity measured in a posterior slice was 5 to 6 times that of a middle slice. Suppose, for illustration, that the slices were equal thirds of a bud of width $w$, so that their centres are $w/3$ apart, and that the profile is $C = C_0 e^{-x/\lambda}$, with $x$ measured from the posterior margin. Then

$$
e^{(w/3)/\lambda} = 5.5 \quad\Rightarrow\quad \lambda = \frac{w/3}{\ln 5.5} = 0.196\,w .
$$

**Thresholds.** Let digits 3, 2 and 1 require concentrations above $1/3$, $1/9$ and $1/27$ of $C_0$ (assumed values). Each zone is then $\lambda\ln 3 = 0.215\,w$ wide, and the three cover the posterior $0.64\,w$. The anterior rest forms no digit.

**Graft without widening.** Two sources at the two margins give

$$
C(x) = C_0\left[e^{-x/\lambda} + e^{-(w-x)/\lambda}\right].
$$

The minimum is in the middle: $2e^{-0.5\,w/\lambda}\,C_0 = 0.155\,C_0$. This is above $1/9 = 0.111$, so no cell reads the level of digit 1. The model predicts only digits 3 and 2.

**Graft with widening.** If the bud becomes 1.3 times wider, the minimum falls to $0.072\,C_0$, between $1/9$ and $1/27$. A digit 1 zone appears in the middle, $0.39\,w$ wide, nearly twice a normal zone: room for two digits. The order is now 3-2-1-1-2-3.

**Check.** This agrees with experiment. A grafted polarising region does stimulate cell division and widen the bud, and a full duplicate set needs that widening. Pattern cannot be understood without growth.

![Left: a limb bud from the dorsal side, with the apical ridge along its tip and the polarising region at its posterior margin; the two maintain each other. Right: computed Shh level on a logarithmic scale. In the normal bud (solid) it falls from the posterior margin through the bands of digits 3, 2 and 1. With an anterior graft and a bud 1.3 times wider (dashed) it falls and rises again, so the bands are crossed twice, in mirror order.](../../../figures/developmental-biology/growth-and-form/limb-bud-signals-and-digit-pattern.svg)

## Where the simple gradient falls short

**Time matters too.** When Shh signalling in the chick wing was blocked about 4 hours after it began, only digit 1 formed; at 8 hours, digits 1 and 2; at 12 hours, all three. Cells near the source pass through the states "digit 1" and "digit 2" before reaching "digit 3". Our static thresholds describe the end of this process at best.

**Mice differ from chicks.** In the mouse the two posterior digits arise from the polarising region itself. How the five digits are specified there is still debated.

**Digits can form without Shh.** Shh works largely by preventing the protein Gli3 from being cut into a repressor. Mice that lack Gli3 have many similar digits, even if Shh is also absent. The spacing of digits seems to come from self-organisation, of the kind studied in *Turing patterns*, while Shh influences their number and identity.

**The proximo-distal axis is not settled either.** In the older "progress zone" model, cells measure how long they have spent under the ridge. A rival model has the three segments specified already in the early bud, before they expand. Neither fits all the data. Later models give a larger part to opposing signals, retinoic acid from the trunk and FGFs from the ridge. The role of retinoic acid is disputed, however: experiments with mice that cannot make it suggest that the pattern of the limb does not need it. *Hox* genes take part: mice without both Hoxa13 and Hoxd13 fail to form normal digits, while the upper limb is present.

## From fins to limbs

Fish fins also grow from buds with a ridge, and a posterior source of Shh is found even in sharks. The signalling system is therefore older than limbs. What changed is the distal skeleton. In a typical bony fish, most of the fin is supported by **fin rays**, which are dermal bone; digits are endochondral bone, formed from a cartilage model.

Fossils record intermediate conditions. *Tiktaalik*, of about 375 Ma, had fin rays, but its fins were attached in a way that suggests that they could bear weight. The Devonian tetrapods *Acanthostega* and *Ichthyostega* had digits, up to eight on a limb, although they lived in water. So digits probably appeared before walking on land did.

Experiments add a developmental link. The part of the limb bud that forms digits is marked by a late phase of *Hoxa13* and *Hoxd13* activity. In zebrafish fins, cells that have expressed these genes end up in the fin rays. In tetrapods, the corresponding cells make the digits. One hypothesis is therefore that digits arose when the outermost cells of the bud changed fate from fin ray to cartilage.

Later changes often affected *when and where* a gene is active. A single enhancer, the ZRS, almost a million base pairs away from *Shh*, controls its expression in the limb. Point mutations in it can cause extra digits in humans. In pythons it is altered, *Shh* expression ends early, and the hindlimb bud stops growing. A mouse given the python sequence has truncated limbs. Deleting the ZRS spares the many other organs that use Shh, because other enhancers serve them.

## Common mistakes

- **"One centre, one axis."** Loss of Wnt7a in mice alters the dorsal side but also removes posterior digits, because Wnt7a helps to maintain *Shh*.
- **"Tetrapods first had five digits."** The earliest known ones had more. Five became the common basis later and has often been reduced since, as in cattle, with two main digits.

## Connections

The page applies the exponential profile and thresholds of [morphogen gradients](../patterning-and-differentiation/morphogen-gradients.md) to a tissue that grows while it is patterned, and gives a second role to the [Hox genes](../patterning-and-differentiation/hox-genes.md) met along the body axis. *Regeneration* shows salamanders using much the same signals to rebuild an adult limb. *Evolutionary developmental biology* generalises the lesson of the ZRS: a change in one switch can alter one part of the body and leave the rest intact.
