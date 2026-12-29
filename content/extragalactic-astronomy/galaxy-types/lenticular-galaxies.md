---
id: extragalactic-astronomy/galaxy-types/lenticular-galaxies
title: Lenticular galaxies
summary: S0 galaxies with discs but little gas or star formation, and the debate on whether they are faded spirals.
prerequisites: [extragalactic-astronomy/galaxy-types/spiral-galaxies, extragalactic-astronomy/galaxy-types/elliptical-galaxies]
tags: [extragalactic-astronomy, galaxies, galaxy-evolution, stellar-discs]
aliases: [galassie lenticolari, galassia lenticolare, galassie S0]
references:
  - title: "Early-Type Galaxies: Elliptical and S0 Galaxies, or Fast and Slow Rotators"
    author: Michele Cappellari
    url: https://arxiv.org/abs/2503.02746
    license: CC-BY-4.0
    note: Checked the history of the S0 class, the S0a to S0c scheme, inclination bias, the link with fast rotators, environment and stripping.
  - title: "The two formation pathways of S0 galaxies"
    author: Simon Deeley, Michael J. Drinkwater, Sarah M. Sweet et al.
    url: https://arxiv.org/abs/2111.04864
    license: CC-BY-4.0
    note: Checked the simulated shares of infall, mergers and passive fading, their timescales, rotational support, and the evidence on bulge and disc ages.
  - title: Lenticular galaxy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lenticular_galaxy
    license: CC-BY-SA-4.0
    note: Checked the dust and bar subclasses, the example NGC 5866, and the 1.5 magnitude offset from the Tully-Fisher relation.
  - title: "Toward Understanding the Evolutionary Role of Star-forming Lenticular Galaxies: New HI Detections and Comparison with Quiescent S0s and Red Spirals"
    author: Pei-bin Chen, Junfeng Wang, Tian-wen Cao et al.
    url: https://arxiv.org/abs/2412.14517
    license: CC-BY-SA-4.0
    note: Checked that some S0s form stars and hold atomic hydrogen, red spirals as possible progenitors, and misaligned gas as a sign of external origin.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take a spiral galaxy, remove its arms, its gas and its young blue stars, and leave the bulge and the disc of old stars in place. The result looks like a **lenticular galaxy**, or S0: seen edge-on it has the outline of a convex lens, with a central bulge that thins into a flat disc. Lenticulars share their shape and rotation with spirals and their old stars with ellipticals. Whether many of them really were spirals that lost their gas, or were built in another way, is one of the long debates about galaxies. This page explains how an S0 is recognised, what fading can and cannot do, and what the evidence says.

## Between ellipticals and spirals

Hubble placed the S0 class where the handle of his tuning-fork diagram meets its two prongs. When he drew it in 1936 it was a hypothetical class, needed to bridge the gap between the flattest ellipticals and the spirals. Real examples were recognised later.

An S0 has a large-scale stellar disc but no prominent spiral arms. Subclasses record secondary features. $\mathrm{S0_1}$ to $\mathrm{S0_3}$ describe increasing absorption by dust in the disc, and SB0 marks a bar. A different scheme, S0a, S0b and S0c, orders lenticulars by decreasing bulge, in parallel with Sa, Sb and Sc spirals. It makes an important point: S0s are not all dominated by their bulges. They cover the same range of bulge fractions as spirals do, so the class is better seen as a parallel sequence than as one step between E and Sa.

## Recognising a disc without arms

Edge-on, as in NGC 5866, the disc is obvious. Face-on, a smooth disc around a smooth bulge gives round isophotes and may be taken for an E0 galaxy. Two measurements help.

The first is the brightness profile. An S0 usually needs two components, a Sersic bulge and an exponential disc, as in [the decomposition of spirals](surface-brightness-profiles.md). A single Sersic law leaves systematic residuals.

The second is the velocity field. A disc is supported mainly by ordered rotation, and at all but nearly face-on inclinations a spectrograph sees one side approach and the other recede. Nearly all lenticulars belong to the *fast rotators* introduced with [elliptical galaxies](elliptical-galaxies.md). So do about two thirds of the galaxies that images classify as ellipticals. Many of these are discs that escaped notice because of their inclination, which means that catalogues based on images alone undercount disc galaxies without gas.

## Why there are no arms

Spiral structure and cold gas go together. A disc of stars responds to a disturbance if its self-gravity can overcome the random motions of its stars. Arms and passing clouds deflect the stars, so the random motions grow with time and the disc responds less and less. In [spiral galaxies](spiral-galaxies.md) cold gas counters this: it radiates away its random energy, stays in a thin layer and forms new stars on nearly circular orbits. Remove the gas and the disc has no way to cool. New arms become weak, and with no massive young stars to light them up, old ones lose contrast. Star formation, dust lanes and arms then fade together.

Most S0s are therefore red, with stellar populations older than about a billion years. The rule has exceptions. Some lenticulars still form stars and contain atomic hydrogen, and in some the gas rotates on a different axis from the stars. Such misaligned gas is hard to explain as a leftover of the original disc and was probably captured.

## Worked example: how much does a disc fade?

Suppose a disc formed stars at a constant rate for 10 billion years and then stopped. The visible light of a population falls with age roughly as a power law; the exponents derived in [stellar population synthesis](stellar-population-synthesis.md) lie between 0.5 and 0.9, and we take 0.8. With ages $t$ in Gyr, and brightness treated as constant below 3 million years, when the most massive stars are still alive, the disc at a time $\tau$ after the end of star formation has

$$
L_\text{disc}(\tau)\propto\int_\tau^{10+\tau}t^{-0.8}\,\dd t = 5\left[(10+\tau)^{0.2}-\tau^{0.2}\right].
$$

At $\tau = 0$ the integral must be cut at $t = 0.003$, and the younger stars add $0.003\times0.003^{-0.8} = 0.31$:

$$
L_\text{disc}(0)\propto5\,(1.585-0.313)+0.31 = 6.67 .
$$

After 2 Gyr it is $5\,(1.644-1.149) = 2.48$. The disc keeps $2.48/6.67 = 37$ percent of its light and has faded by $2.5\log_{10}(6.67/2.48) = 1.1$ magnitudes. More than half of that loss, 0.66 magnitudes, happens in the first half billion years, as the short-lived bright stars disappear.

Now put this disc in a spiral of $2.0\times10^{10}\,L_\odot$ whose bulge gives 20 percent of the light, and neglect the slow fading of the old bulge.

| | bulge ($10^{10}\,L_\odot$) | disc ($10^{10}\,L_\odot$) | total | bulge share |
|---|---|---|---|---|
| spiral | 0.40 | 1.60 | 2.00 | 20 % |
| 2 Gyr later | 0.40 | 0.59 | 0.99 | 40 % |

The galaxy has dimmed by 0.76 magnitudes, and its bulge share has doubled although no star has moved.

![Left: a disc that stops forming stars fades quickly at first and then slowly, by 1.1 magnitudes after 2 billion years, while the whole galaxy fades less because the bulge does not change. Right: surface brightness of the example before and 2 billion years after star formation stops. Only the disc drops, so the bulge stands out to larger radii.](../../../figures/extragalactic-astronomy/galaxy-types/lenticular-fading-disc.svg)

A limiting case checks the formula. For $\tau\gg10$ the bracket tends to $10\times0.2\,\tau^{-0.8}$, so $L\propto10\,\tau^{-0.8}$: the disc then behaves as a single old burst, as it should.

## What fading cannot do

The example shows both the strength and the limit of the faded-spiral idea. Fading raises the bulge *share*, but it cannot raise the bulge *luminosity*. An S0 whose bulge shines with $2\times10^{10}\,L_\odot$ cannot descend from our spiral by fading alone. Some bright lenticulars do seem too luminous to be faded versions of present-day spirals. Something must have added stars to the centre.

A second test uses mass. Fading leaves the rotation speed almost unchanged, so faded spirals should lie below the *Tully-Fisher relation* between luminosity and rotation speed. An offset is observed, but its size is disputed. One comparison gives about 1.5 magnitudes in the I band, just beyond visible red light, more than the 1.0 magnitude of total dimming that our simple model reaches in visible light after 5 Gyr. A 2010 study by Michael Williams and colleagues, which measured rotation in the same way for both classes, found only about 0.5 magnitudes in the near infrared. The sign agrees with fading, but the size does not yet settle the matter: rotation speeds of S0s are hard to measure from absorption lines, and spirals of several billion years ago differed from those of today.

## Ways to make a lenticular

**Losing gas.** Lenticulars are especially frequent in groups and clusters. A spiral falling into a cluster moves through hot gas, often at more than $1000\,\mathrm{km/s}$, and the resulting ram pressure can push the cold gas out of the disc. Stars are too compact to feel it. The disc survives, with its rotation.

**Merging.** A collision with a smaller galaxy, or sometimes with an equal, heats the disc and drives gas to the centre, where it forms stars and builds the bulge. If a disc survives or forms again, the remnant can be an S0 with less rotation. Mergers are easier in groups than in rich clusters, where galaxies pass each other too fast.

**Slow exhaustion.** An isolated spiral that receives no new gas can use up its supply.

The IllustrisTNG cosmological simulation gives a feeling for the proportions. In a 2021 study, 37 percent of its lenticulars had been transformed after falling into a group or cluster, most within one to two billion years. Another 57 percent had experienced a significant merger, after which arms could persist for more than four billion years, and 6 percent had faded in isolation. These are fractions in one simulation, whose volume contains no truly massive clusters, and not observed counts, but observations also point to more than one route: some cluster S0s have bulges younger than their discs, while some isolated ones have old bulges in younger discs.

## Common misconceptions

- **"S0 is the stage between elliptical and spiral."** The position in the diagram describes appearance. No galaxy has to pass through it.
- **"All lenticulars are faded spirals."** Some may be, but bright bulges and low rotation in others call for mergers or accretion.
- **"Every disc without arms is an S0."** Red, passive spirals still show arms, and faint arms can be missed in shallow images, so the boundary depends on image quality.
- **"No gas at all."** Cold gas is scarce on average, not absent.

## Connections

The page combines the discs of [spiral galaxies](spiral-galaxies.md) with the kinematic classes of [elliptical galaxies](elliptical-galaxies.md). [Galaxy mergers](../interactions-and-mergers/galaxy-mergers.md) describes how discs are heated, and [the red sequence](red-sequence-and-blue-cloud.md) shows where the faded galaxies gather. *Environmental effects on galaxies* treats ram pressure and its relatives quantitatively.
