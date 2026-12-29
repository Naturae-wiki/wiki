---
id: developmental-biology/early-development/fertilisation
title: "Fertilisation"
summary: "The meeting and fusion of sperm and egg, the blocks to entry of a second sperm, and the activation of the egg."
prerequisites: [developmental-biology/early-development/gametogenesis]
tags: [developmental-biology, fertilisation, polyspermy, acrosome-reaction, calcium-signalling, egg-activation]
aliases: [fecondazione, blocco della polispermia, attivazione dell'uovo]
references:
  - title: "Biology 2e, Fertilization and Early Embryonic Development"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66678/index.cnxml"
    license: "CC-BY-4.0"
    note: "Zona pellucida, acrosome reaction, fast and slow blocks described by E. E. Just, polyspermic embryos die early."
  - title: "Sperm-Egg Fusion: A Molecular Enigma of Mammalian Reproduction"
    author: "Karolina Klinovska, Natasa Sebkova, Katerina Dvorakova-Hortova"
    url: "https://doi.org/10.3390/ijms150610652"
    license: "CC-BY-3.0"
    note: "Capacitation, triggers of the acrosome reaction, IZUMO1, Juno and CD9 in knockout mice, shedding of Juno after fertilisation."
  - title: "Sperm-Induced Ca2+ Release in Mammalian Eggs: The Roles of PLCζ, InsP3, and ATP"
    author: "Karl Swann"
    url: "https://doi.org/10.3390/cells12242809"
    license: "CC-BY-4.0"
    note: "PLC zeta, calcium oscillations lasting hours, first wave across mouse and hamster eggs in 5 to 10 s, weak response to sperm without PLC zeta."
  - title: "The Xenopus Oocyte System: Molecular Dynamics of Maturation, Fertilization, and Post-Ovulatory Fate"
    author: "Ken-Ichi Sato"
    url: "https://doi.org/10.3390/biom16010022"
    license: "CC-BY-4.0"
    note: "Egg about 1.2 mm wide, calcium wave at 5 to 10 micrometres per second, fast and slow blocks in the frog, no PLC zeta gene in Xenopus."
  - title: "Polyspermy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polyspermy"
    license: "CC-BY-SA-4.0"
    note: "Electrical block in sea urchins and frogs, not in mouse, hamster, rabbit; mechanical block after about a minute; enzymes free the envelope; extra spindle organisers; birds, salamanders."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An egg waiting for a sperm is a cell on hold. It carries a large store of materials, but its cell cycle is stopped and it will die within hours or days if nothing happens. **Fertilisation** is the fusion of the two gametes made by [gametogenesis](gametogenesis.md). It does three things: it brings together two sets of chromosomes, it closes the egg to further sperm, and it starts development. Picture a door that must open once and then shut quickly. The difficulty is that conditions which make it likely that *one* sperm arrives also make it likely that a second follows.

## From meeting to fusion

Many aquatic animals release their gametes into the water, while land animals usually fertilise internally. The order of events is broadly similar.

1. **Approach.** In many species, substances released by the egg or the cells around it change the way sperm swim and guide them. Mammalian sperm must also spend time in the female tract before they can fertilise. This maturation, **capacitation**, changes their membrane and their swimming.
2. **Acrosome reaction.** The acrosome is a vesicle at the front of the sperm head. It fuses with the sperm's own plasma membrane by [exocytosis](../../cell-biology/trafficking-and-cytoskeleton/endocytosis-and-exocytosis.md). This releases enzymes and exposes new membrane proteins. In sea urchins the trigger is the jelly around the egg. In mammals contact with the egg coat and the hormone progesterone can both trigger it, and it may also occur spontaneously.
3. **Crossing the coat.** The egg is covered by an extracellular layer, called the **zona pellucida** in mammals and the vitelline envelope in sea urchins and frogs. Binding to it favours sperm of the same species.
4. **Fusion.** The two plasma membranes meet and join, and the contents of the sperm enter the egg.

In the mouse, a protein on the sperm, IZUMO1, must bind a protein on the egg, Juno. Males without IZUMO1 are sterile: their sperm cross the zona but do not fuse. Females without Juno are infertile as well. This pair explains adhesion; how the membranes then merge is still being worked out.

## Why a second sperm is a problem

In most animals the sperm brings in more than a nucleus. It also supplies a centriole, around which the egg assembles the poles of the first [mitotic](../../cell-biology/cell-division/mitosis.md) spindle. Two sperm bring two centrioles, which can organise a spindle with three or four poles. The daughter cells then receive irregular numbers of chromosomes. Such embryos usually die early. In the mouse the sperm's centrioles do not play this part, but three sets of chromosomes are still abnormal.

**Polyspermy** is the entry of more than one sperm. Eggs that must avoid it use up to two kinds of defence:

- The **fast block** is electrical. The inside of an unfertilised sea urchin egg is negative with respect to the sea water. The first fusion lets positive ions in, and within a second or so the inside becomes positive. Sperm can still attach but do not fuse. The change is temporary, lasting about a minute. Frogs also have an electrical block, although different ions carry the current.
- The **slow block** is structural. A rise of calcium makes thousands of **cortical granules**, vesicles lying under the membrane, release their contents. In the sea urchin, enzymes cut the links between membrane and envelope, water enters the space between them, and the envelope lifts and hardens. This *fertilisation envelope* is a lasting barrier.

The biologist Ernest Everett Just described both a fast and a slow change in the eggs of marine invertebrates. Eggs of the mouse, hamster and rabbit lack the electrical block. In mammals few sperm reach the egg at one time, cortical granules modify the zona so that sperm no longer bind or cross it, and the egg membrane also becomes less receptive. In the mouse, Juno is shed from its surface.

![Top, the surface of a sea urchin egg: before fusion the envelope lies on the membrane and cortical granules lie below it; seconds after fusion the inside is positive and calcium rises; after about a minute the granules are empty and the envelope has lifted away with the other sperm outside. Bottom, computed fraction of eggs fused with exactly one sperm in ten minutes. If the egg closes after 1 s (solid) this fraction stays near one over a wide range of fusion rates; if it closes after 60 s (dashed) the peak is lower and narrower.](../../../figures/developmental-biology/early-development/blocks-to-polyspermy.svg)

## Worked example: what a fast block is worth

Suppose sperm that could fuse arrive at random at a constant mean rate $\lambda$, as in a [Poisson process](../../probability-and-statistics/stochastic-processes/poisson-process.md). The egg is exposed for a time $T$, and it closes completely a time $\tau$ after the first fusion. The probability of no fusion at all is $e^{-\lambda T}$. After a first fusion, the probability that no other occurs before the egg closes is $e^{-\lambda\tau}$. For $\tau$ much shorter than $T$ the fraction of eggs with exactly one sperm is therefore

$$
P_1 = \left(1-e^{-\lambda T}\right)e^{-\lambda\tau} .
$$

To estimate $\lambda$, take an egg of radius $R = 50\unit{\mu m}$ in water with $10^6$ sperm per millilitre, that is $c = 10^{-6}\unit{\mu m^{-3}}$, swimming at $v = 150\unit{\mu m/s}$ in random directions. A sphere presents the cross-section $\pi R^2$, so the number of hits per second is

$$
c\,v\,\pi R^2 = 10^{-6}\times150\times7854 = 1.18\unit{s^{-1}} .
$$

If 2 per cent of hits could lead to fusion, $\lambda = 0.0236\unit{s^{-1}}$. All these inputs are illustrative. With $T = 600\unit{s}$ practically every egg is reached. The fraction of fertilised eggs that receive extra sperm is $1-e^{-\lambda\tau}$:

- slow block alone, $\tau = 60\unit{s}$: $1-e^{-1.41} = 0.76$;
- fast block, $\tau = 1\unit{s}$: $1-e^{-0.0236} = 0.023$.

**Checks.** Both exponents are a rate times a time, so they have no units. When $\lambda \to 0$, $P_1 \to 0$ because eggs stay unfertilised; when $\lambda$ is large, $P_1$ falls again because of polyspermy. With 100 times fewer sperm, only $1-e^{-0.141} = 13$ per cent of eggs are fertilised at all, and the fast block hardly matters. This suggests why an egg that meets few sperm at a time can do without an electrical block.

## Waking the egg

The common signal of **egg activation** is a rise of free calcium in the cytoplasm. Most of it is released from the endoplasmic reticulum, through channels opened by the small molecule $\mathrm{IP_3}$. In mammals the sperm itself delivers an enzyme, phospholipase C zeta (PLCζ), that makes $\mathrm{IP_3}$ from a membrane lipid. Mouse sperm without this enzyme trigger only a few, late calcium spikes. Frogs of the genus *Xenopus* have no such gene, and seem to start the signal through proteins at the egg surface.

Calcium helps to release more calcium, so the signal crosses the egg as a **wave** from the point of fusion. The frog's wave moves at 5 to $10\unit{\mu m/s}$. To cross an egg $1.2\unit{mm}$ wide it should then take $1200/10 = 120$ to $1200/5 = 240\unit{s}$, two to four minutes. The mouse egg, about $70\unit{\mu m}$ across, is crossed by its first wave in 5 to 10 seconds, a speed of 7 to $14\unit{\mu m/s}$. The speeds are similar; the times differ mainly because of size. Afterwards the patterns differ: the frog egg has one large rise, while mammalian eggs show repeated spikes for hours.

Calcium then has several effects:

1. cortical granules fuse with the membrane, which makes the slow block;
2. in eggs that were arrested, proteins that hold the cell cycle are destroyed. A vertebrate egg stopped in metaphase II finishes [meiosis](../../cell-biology/cell-division/meiosis.md) and expels the second polar body;
3. metabolism changes, and stored messenger RNAs are translated in a new pattern.

Some eggs can be activated without sperm, by an artificial calcium rise: the signal, not the paternal DNA, starts the programme.

## Two genomes in one cell

The compact sperm nucleus swells as egg proteins replace those that packed its DNA, and becomes the male **pronucleus**. The egg's chromosomes form the female pronucleus. Microtubules bring the two together. In sea urchins the pronuclei fuse into one nucleus. In mammals they do not: each copies its DNA, the envelopes break down, and the two sets of chromosomes first share a cell division at the first mitosis. The new cell is the **zygote**, which is diploid.

The contributions are unequal outside the nucleus. Nearly all the cytoplasm comes from the egg, and in most animals so do the mitochondria that are passed on.

## Common mistakes and limits

- **"The fastest sperm wins."** In mammals the first to arrive need not be the one that fuses. It must also be capacitated and have undergone the acrosome reaction.
- **"All animals prevent polyspermy at the surface."** In birds and some salamanders several sperm normally enter the large egg. One male pronucleus joins the female one and the others degenerate.
- **"Fertilisation always comes after meiosis."** It does in sea urchins, but in most vertebrates it comes during meiosis II.
- **The model is crude.** A real egg closes gradually, sperm differ in quality, and their number falls with time and distance.

## Connections

The page starts from the arrested egg of [gametogenesis](gametogenesis.md). The electrical block is a change of [membrane potential](../../physiology/cell-physiology/resting-membrane-potential.md), and the slow block is regulated exocytosis on a large scale. *Cleavage and blastula* follows the activated zygote as it divides. Failure of gametes to meet or fuse is one barrier in [reproductive isolation](../../evolutionary-biology/speciation-and-phylogeny/reproductive-isolation.md).
