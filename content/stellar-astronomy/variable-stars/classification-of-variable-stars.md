---
id: stellar-astronomy/variable-stars/classification-of-variable-stars
title: Classification of variable stars
summary: How variable stars are sorted into intrinsic and extrinsic families, pulsating, eruptive, cataclysmic, eclipsing and rotating, and how the period, amplitude, shape and colour of a light curve identify the class.
prerequisites: [astrophysics/stars/hertzsprung-russell-diagram]
tags: [astrophysics, stars, variable-stars, photometry]
aliases: [stelle variabili, classificazione delle stelle variabili, curva di luce]
references:
  - title: "Variable Stars: One Key to Cosmic Distances, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59906/index.cnxml
    license: CC-BY-4.0
    note: Checked light curve terms, Cepheid periods, luminosities and amplitudes, Delta Cephei's 5.4 day period, Polaris, RR Lyrae periods, amplitudes and 50 solar luminosities, Goodricke.
  - title: "Diameters of Stars, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked Algol's period of 2 days 20 hours 49 minutes, its fading to one third, Goodricke's 1783 eclipse hypothesis and Vogel's 1889 confirmation.
  - title: "The Evolution of Binary Star Systems, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59936/index.cnxml
    license: CC-BY-4.0
    note: Checked that novae arise on white dwarfs in binaries, fade in months to years, and can recur.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Most stars shine steadily, the Sun included, to within a percent or two. A minority change in brightness, some barely measurably and some by many magnitudes, over times from minutes to years. These **variable stars** are sorted into classes by asking a single question first: is the light changing because the star itself is changing, or because something outside it, a companion or a spot carried round by rotation, is changing what we see? The answer splits variables into **intrinsic** and **extrinsic** families, and the light curve, a record of brightness against time, usually tells which it is and much more besides.

## Intrinsic and extrinsic variables

An **intrinsic variable** changes its actual luminosity. Its energy output, radius or temperature vary, and so the change would be seen from any direction. There are three broad groups. **Pulsating variables** expand and contract rhythmically, like a ringing bell; Cepheids, RR Lyrae stars and the long-period Mira variables belong here. **Eruptive variables** brighten irregularly through violent events on or near their surfaces: flares on magnetically active red dwarfs, the unsteady accretion of young T Tauri stars, the giant outbursts of very massive luminous blue variables. **Cataclysmic or explosive variables** are close binaries in which a white dwarf accretes matter from a companion, and the accreted gas ignites or flares, producing novae and dwarf novae; supernovae are sometimes counted here too.

An **extrinsic variable** keeps its luminosity constant, but the light reaching us changes. In an **eclipsing binary** two stars orbit in a plane seen nearly edge-on, and each periodically hides part of the other. In a **rotating variable** an uneven surface, with dark spots or bright magnetic patches, is carried in and out of view as the star spins, or the star is distorted into an ellipsoid by a close companion and shows a changing cross-section. Extrinsic variables are not "fake" variables: their light curves contain geometric information, radii, inclinations and rotation periods, that steady stars do not give.

## Reading a light curve

A light curve is plotted with magnitude increasing downwards, so that brighter is up. Four properties guide the classification.

The **period**, if there is one, is the interval between successive maxima. Its value narrows the choice at once: RR Lyrae stars always have periods under a day, most Cepheids between 3 and 50 days, and Mira variables have much longer cycles still.

The **amplitude** is the range in magnitude. Because magnitude is logarithmic, a ratio of brightness $F_\text{max}/F_\text{min}$ corresponds to

$$
\Delta m = 2.5\log_{10}\frac{F_\text{max}}{F_\text{min}} ,
$$

so a factor of 2 is $0.75$ magnitude and a factor of 10 is $2.5$ magnitudes.

The **shape** distinguishes mechanisms. A pulsating star such as a Cepheid typically rises quickly to maximum and declines slowly. An eclipsing binary stays at a nearly constant level most of the time and drops sharply during eclipses; there are usually two eclipses per orbit, a deep one when the hotter star is covered and a shallower one half an orbit later. A nova rises abruptly by many magnitudes and fades over months or years, and does not repeat on a regular cycle.

**Colour and spectrum** decide doubtful cases. A pulsating star changes colour during its cycle because its surface temperature changes, and its absorption lines move to the blue as the surface approaches and to the red as it recedes. An eclipse of two stars of similar temperature hardly changes the colour, while the lines of the two stars shift back and forth with the orbit.

![Four schematic light curves, magnitude against time with brighter upwards: a Cepheid with the 5.4 day period of Delta Cephei, rising fast and declining slowly; an RR Lyrae star with a period of less than a day; the eclipsing binary Algol, steady except for a deep eclipse every 2.867 days and a shallow one between them; and a classical nova, which rises abruptly and fades over months. Amplitudes of the pulsators and the nova are illustrative.](../../../figures/stellar-astronomy/variable-stars/variable-light-curves.svg)

## The physics behind the main families

The groups differ in where the energy for the variation comes from. In a pulsating star the outer layers oscillate around equilibrium. A self-sustained pulsation needs a layer that traps heat when compressed and releases it when expanded, so that each cycle receives a push rather than being damped; this valve works only for stars in a narrow range of surface temperature, which is why most pulsators fall in specific regions of the [Hertzsprung–Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md), the subject of *The instability strip* and *Stellar pulsation and the kappa mechanism*. Pulsation is a brief stage late in the lives of Cepheids and RR Lyrae stars, so their positions on the diagram are tied to their evolutionary state.

Eruptive variability draws on magnetic or gravitational energy: magnetic reconnection powers stellar flares, and infall from a disc powers the irregular brightening of young stars. Cataclysmic variables are powered by accretion in a binary. In a classical nova, hydrogen-rich gas from the companion piles up on the white dwarf until the base of the layer ignites in a thermonuclear runaway; the shell is expelled, the system fades over months to years, and since the binary survives, the process can repeat. Extrinsic variables need no energy source at all beyond the steady light of the stars; the variation is geometry.

## A worked example: the eclipses of Algol

Algol, in Perseus, is normally a bright star, but every 2 days, 20 hours and 49 minutes it fades to one third of its usual brightness. John Goodricke suggested in 1783 that a fainter companion passes in front of it, and Hermann Vogel confirmed in 1889 that Algol is a spectroscopic binary.

The period in days is $2 + 20/24 + 49/1440 = 2.867$ days. The depth of the eclipse in magnitudes is

$$
\Delta m = 2.5\log_{10}3 = 1.19 .
$$

Compare this with Polaris, a Cepheid that for a long time varied by about a tenth of a magnitude in just under 4 days: $10^{0.1/2.5} = 1.096$, a change of about 10 per cent in brightness. Both stars have periods of a few days, so the period alone does not classify them. The light curve does. Algol's light is flat between eclipses, with a narrow deep minimum taking up only a small fraction of the cycle; Polaris varies smoothly all the time and changes colour as it does. Algol is extrinsic, eclipsing; Polaris is intrinsic, pulsating.

A short computation turns brightness ratios into amplitudes: up to a factor of 2 for RR Lyrae stars, up to a factor of 10 for Cepheids, and Algol's factor of 3:

```python
import math
for name, ratio in (("RR Lyrae, factor 2", 2), ("Cepheid, factor 10", 10), ("Algol, factor 3", 3)):
    print(name, "->", round(2.5 * math.log10(ratio), 2), "mag")
```

```output
RR Lyrae, factor 2 -> 0.75 mag
Cepheid, factor 10 -> 2.5 mag
Algol, factor 3 -> 1.19 mag
```

## Checks and limiting cases

A good classification should be stable when the viewing direction changes, and the intrinsic and extrinsic division passes that test. An intrinsic variable seen from any direction varies in the same way; an eclipsing binary seen pole-on shows no eclipses at all and would be called constant. That is why only a small fraction of binaries are eclipsing. The amplitude check also works in the other limit: as a pulsation dies away, as appears to be happening in Polaris, whose variation has been shrinking, the star moves continuously from being a variable to being constant, showing that pulsation is a phase and not a permanent property.

## Common misconceptions

Variability does not mean instability in the sense of impending destruction: most Cepheids and RR Lyrae stars will pulsate quietly for a long time. A nova is not a new star, despite the name, nor is it the death of one; the white dwarf survives. Not every periodic variable is a pulsator, and not every irregular one is eruptive, because spots on a rotating star can give quasi-periodic curves that slowly change shape as spots form and decay. Finally, classes are defined by the prototype star, the first or best-studied member, so the names (Delta Cephei, RR Lyrae, Algol, Mira) record history, not physics; the same star can carry more than one type if, for example, a pulsating component sits in an eclipsing binary.

## Connections

Variable stars are placed and understood on the [Hertzsprung–Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md), and the pulsators among them are tied to [stellar evolution](../../astrophysics/stars/stellar-evolution.md) through their brief unstable stages. The families introduced here each have their own page: *Classical Cepheids*, *RR Lyrae stars*, *Mira and long-period variables*, *Flare stars and eruptive variables*, *Luminous blue variables* and, among the binaries, *Eclipsing binaries and their light curves* and *Cataclysmic variables*. The most important practical use of the pulsators, as distance indicators, is treated in *The period-luminosity relation*.
