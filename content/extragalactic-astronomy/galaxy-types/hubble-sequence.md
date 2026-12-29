---
id: extragalactic-astronomy/galaxy-types/hubble-sequence
title: The Hubble sequence and galaxy classification
summary: Hubble's tuning-fork scheme of elliptical, lenticular, spiral and barred spiral galaxies, its later refinements, how a class is assigned from an image, and what morphology does and does not tell us about the physics of galaxies.
prerequisites: [astrophysics/galaxies/milky-way]
tags: [extragalactic-astronomy, galaxies, morphology, classification]
aliases: [sequenza di Hubble, classificazione morfologica delle galassie, diagramma a diapason]
references:
  - title: "Astronomy 2e, Types of Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59958/index.cnxml
    license: CC-BY-4.0
    note: Checked the Sa to Sc trends, the share of barred nearby spirals, S0 types, the mass ranges of spirals and ellipticals, irregulars and the failed evolutionary readings.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Before anyone knew how galaxies form, astronomers could at least sort them by appearance, as they had once sorted stellar spectra. Edwin Hubble noticed that the large, bright galaxies fall into a small number of shapes and that, within each shape, they can be lined up by one or two visible features. His arrangement, with smooth ellipticals on one side and spirals with and without bars branching off on the other, is drawn as a tuning fork and is called the **Hubble sequence**. It is still the common language of the subject: when a paper calls a galaxy "an Sb" or "an E4", it is using Hubble's labels or their refinements. The picture to keep in mind is a sorting scheme based on projected images, which turns out to correlate with physical properties such as gas content, colour and rotation, but which is not a time sequence and does not, by itself, explain anything.

## The classes

**Ellipticals** have smooth, featureless light distributions with elliptical outlines and no disc or arms. They consist almost entirely of old, reddish stars, with little dust or gas, and their stars move on orbits of all orientations rather than in one rotating disc. Hubble labelled them E$n$, where the integer $n$ measures how flattened the image looks:

$$
n = 10\left(1 - \frac{b}{a}\right),
$$

with $a$ and $b$ the apparent major and minor axes, rounded to a whole number. An E0 looks circular; the sequence ends at E7, with $b/a = 0.3$. Ellipticals span an enormous range, from giants of up to about $10^{13}$ solar masses, more massive than any spiral, to dwarfs of about $10^{6}$.

**Spirals** have a central bulge embedded in a thin disc of stars, gas and dust, in which spiral arms are traced by young blue stars and glowing nebulae; a faint halo surrounds both. Hubble ordered them from Sa through Sb to Sc by three features that change together: the bulge becomes smaller relative to the disc, the arms become more loosely wound, and young stars and ionised nebulae become more prominent. The [Milky Way](../../astrophysics/galaxies/milky-way.md) and Andromeda are intermediate types. Spirals in which a straight bar of stars crosses the centre, with the arms starting at its ends, form a parallel branch, SBa to SBc. Bars are common: about two thirds of nearby spirals have one, and the Milky Way has a modest bar.

**Lenticulars**, S0, sit where the prongs meet. They have a bulge and a disc but no clear arms and little gas or star formation, and they share properties with both ellipticals and early spirals. **Irregulars**, Irr, are the remainder: galaxies without a regular shape, often less massive than spirals, frequently rich in gas and forming stars vigorously. The Large and Small Magellanic Clouds, a little more than 160,000 light-years away, are the best known.

![Hubble's tuning-fork diagram. Ellipticals E0, E3, E5 and E7 on the left are drawn with axis ratios of 1.0, 0.7, 0.5 and 0.3. The lenticular S0, with bulge and disc but no arms, sits at the junction. The upper prong holds the unbarred spirals Sa, Sb and Sc and the lower prong the barred spirals SBa, SBb and SBc, with the bulge shrinking and the arms opening from left to right. Irregulars are noted apart, outside the fork, at the top left.](../../../figures/extragalactic-astronomy/galaxy-types/hubble-tuning-fork.svg)

## Later refinements

Later classification systems, now standard in catalogues, extend the scheme in three ways. First, the bar is treated as a continuous property, with a separate class for the galaxies between unbarred and strongly barred, which are common in practice. Second, the inner structure is recorded, for instance whether the arms start from an inner ring or emerge directly from the bulge or bar. Third, the spiral sequence is continued beyond Sc to galaxies with ever fainter bulges and looser, more fragmented arms, and from there to irregulars like the Magellanic Clouds. In this view the tuning fork becomes a three-dimensional volume, with stage along the sequence, bar strength and ring structure as its axes. The stage can also be coded by a number, which makes it possible to plot morphology against measured quantities.

## Assigning a class from an image

Classification is done by eye or by algorithms trained on human classifications, on images in visible light. Two choices affect the result. The first is the waveband: in ultraviolet or blue light the young stars of the arms dominate, so a spiral can look later in type or more irregular than in red or infrared light, where the old stars of bulge and disc dominate. The second is the viewing angle, which matters most for ellipticals because $n$ describes the projected shape, not the true one.

Consider, as a worked example, an oblate elliptical whose true shape is a flattened spheroid with intrinsic axis ratio $q = 0.3$, so that it would be classified E7 if seen exactly edge-on. Let $i$ be the angle between the line of sight and its symmetry axis. A section through the spheroid perpendicular to the line of sight has one axis of the full radius and the other shortened, and projecting the spheroid gives an apparent axis ratio

$$
\frac{b}{a} = \sqrt{\cos^2 i + q^2 \sin^2 i}.
$$

At $i = 90^\circ$ this is $q$, as it should be, and at $i = 0$ it is 1, a circular image. For $i = 60^\circ$, $b/a = \sqrt{0.25 + 0.09\times0.75} = 0.563$, which gives $n = 4.4$, so the galaxy is catalogued as E4. At $45^\circ$ it is E3 (strictly $n = 2.6$, rounded to 3), and at $30^\circ$ E1. How often does such a galaxy look as round as E3 or rounder? With $n$ rounded to the nearest whole number, that requires $n < 3.5$, so $b/a > 0.65$, or $\sin^2 i < 0.5775/(1 - q^2) = 0.635$, so $i < 52.8^\circ$. For randomly oriented galaxies the probability that the axis lies within an angle $i_0$ of the line of sight is $1 - \cos i_0$, the fraction of a hemisphere inside a cone. That gives $1 - \cos 52.8^\circ = 0.40$: about two fifths of these very flat galaxies would be catalogued as E3 or rounder.

**Check.** In the limit $q \to 1$ the formula gives $b/a = 1$ at every angle, as a sphere must look round from any direction. And the result can only make galaxies look rounder, never flatter, so the most flattened image in a sample sets a lower limit on how flat the flattest true shapes are.

## What morphology does and does not say

Along the sequence from E through S0 and Sa to Sc and Irr, several physical properties change in step: the fraction of mass in gas rises, the colours become bluer, the current rate of star formation relative to the stellar mass increases, and ordered rotation becomes more dominant over random motion. These correlations are why the scheme has lasted. Hubble also called ellipticals and S0s "early" types and late spirals "late" types, but the words were not a claim about age that survived. Attempts to read the sequence as an evolutionary track, in either direction, failed. The modern view is that galaxies can move across it in both directions: mergers can turn discs into ellipticals, and a spiral that exhausts its gas fades towards an S0 appearance.

## Common misconceptions

"Early-type galaxies are young." The labels are historical; ellipticals are dominated by old stars. "E$n$ measures the true shape." It measures the projected outline, which depends on the viewing angle, as the worked example shows. "The tuning fork is an evolutionary sequence." It is not, though galaxies do change type over time by processes that do not follow the fork. "Every galaxy fits a class." Many interacting, disturbed and distant galaxies do not, and dwarfs, probably the most common galaxies of all, fit the bright-galaxy scheme poorly.

## Connections

The page builds on the structure of the [Milky Way](../../astrophysics/galaxies/milky-way.md), a barred spiral of intermediate type, and on the orbits of [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md), which explain why ellipticals are supported by random motions and discs by rotation. Later pages treat each class in depth: *elliptical galaxies*, *spiral galaxies*, *lenticular galaxies*, *irregular galaxies* and *dwarf galaxies*, while *galactic bars and secular evolution* and *the red sequence and blue cloud* follow up the physical meaning of bars and of the colour change along the sequence.
