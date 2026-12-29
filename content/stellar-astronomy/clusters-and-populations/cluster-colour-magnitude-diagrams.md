---
id: stellar-astronomy/clusters-and-populations/cluster-colour-magnitude-diagrams
title: Colour-magnitude diagrams of star clusters
summary: How the colour-magnitude diagram of a coeval cluster shows the main sequence, turnoff, subgiant and giant branches, core helium burners and white dwarfs, and why each feature sits where it does.
prerequisites: [stellar-astronomy/clusters-and-populations/open-clusters, stellar-astronomy/spectra-and-classification/colour-indices-and-bolometric-corrections]
tags: [stellar-astronomy, star-clusters, stellar-evolution, photometry]
aliases: [diagramma colore-magnitudine, diagramma colore-magnitudine degli ammassi]
references:
  - title: "Checking Out the Theory"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59927/index.cnxml
    license: CC-BY-4.0
    note: Checked the cluster sequence from NGC 2264 to M41 and 47 Tucanae, the turnoff definition, the gap as a fast phase and pre-main-sequence stars in young clusters.
  - title: "Evolution from the Main Sequence to Red Giants"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59925/index.cnxml
    license: CC-BY-4.0
    note: Checked the table of main-sequence lifetimes and masses by spectral type used in the worked example.
  - title: "Star Clusters"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59926/index.cnxml
    license: CC-BY-4.0
    note: Checked that cluster stars share age, origin and composition and differ mainly in mass.
  - title: "Further Evolution of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59928/index.cnxml
    license: CC-BY-4.0
    note: Checked helium ignition at the top of the giant branch, the move to lower luminosity and higher temperature during core helium burning, and the second giant ascent.
  - title: "Red-giant branch"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Red-giant_branch
    license: CC-BY-SA-4.0
    note: Checked helium ignition at the tip, the red clump, the pronounced horizontal branches of old metal-poor clusters and the more luminous asymptotic giant branch.
  - title: "Globular cluster"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Globular_cluster
    license: CC-BY-SA-4.0
    note: Checked blue stragglers as products of interacting stars, white dwarfs at lower left, and ages from the coolest white dwarfs.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star cluster is a photograph of stellar evolution taken at one instant. Its stars formed from one cloud at nearly the same time, with the same chemical composition, and they lie at nearly the same distance from us. The one thing that varies from star to star is the mass at birth, and mass sets the pace of evolution. So when we plot the apparent magnitude of every member against its colour, we do not get a random scatter but a set of thin curves, and each curve is a group of stars of slightly different mass caught in the same phase of life. This **colour-magnitude diagram** (CMD) is where stellar evolution theory is tested and cluster ages are measured.

## The diagram and its axes

A CMD is the observer's version of the [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md). On the horizontal axis goes a [colour index](../spectra-and-classification/colour-indices-and-bolometric-corrections.md) such as $B-V$, which measures surface temperature: hot stars are blue, with small or negative $B-V$, and cool stars are red, with large $B-V$. On the vertical axis goes a magnitude, with bright stars at the top. For a single cluster we can plot apparent magnitude $V$ directly, because every member has the same distance modulus: the whole diagram is simply shifted up or down by $m-M$ compared with a plot of absolute magnitude $M_V$. Interstellar dust shifts it once more, down by the extinction $A_V$ and to the right by the colour excess $E(B-V)$, again by the same amount for every member if the dust lies in front of the cluster. These shifts change where the diagram sits, never its shape. That is why the shape alone carries information about age and composition, and why matching the position of the main sequence to a calibrated one (the subject of the later page *Main-sequence fitting and cluster distances*) yields the distance.

## Why each sequence appears where it does

The figure labels the features of an old cluster. In order of evolution they are these.

![Schematic colour-magnitude diagram of an old cluster. The thick main sequence ends at the turnoff, from which the subgiant branch runs right into the red giant branch; core helium-burning stars form a horizontal branch, or a compact red clump in metal-rich clusters; a dashed grey line 0.75 magnitudes above the main sequence marks unresolved equal-mass binaries; dots above the turnoff are blue stragglers; white dwarfs form a faint sequence at lower left.](../../../figures/stellar-astronomy/clusters-and-populations/cluster-cmd-anatomy.svg)

**The main sequence.** Stars burning hydrogen in their cores change little in colour and brightness over most of that phase, so they pile up along a curve set by mass: massive stars at the hot, bright upper end, low-mass stars at the cool, faint lower end. Because luminosity rises steeply with mass, a factor of a few in mass spans many magnitudes.

**The turnoff.** A star leaves the main sequence when its core hydrogen runs out. Lifetime falls with mass, so at age $t$ every star more massive than some $M_\text{TO}(t)$ has already left. The bluest, brightest point still on the sequence, where the stars bend away to the right, is the **main-sequence turnoff**. It moves down the main sequence as the cluster ages, which is what makes it a clock.

**The subgiant branch and the gap.** Stars just past the turnoff cross towards the red as their cores contract and hydrogen burning moves to a shell. In low-mass stars this crossing is slow enough that a populated subgiant branch links the turnoff to the giants. In stars of a few solar masses the crossing is fast, and an intermediate-age open cluster shows a gap, the *Hertzsprung gap*, between main sequence and giants. The gap is not a forbidden region; it is a region where stars spend so little time that a cluster of a few hundred members is unlikely to have one there at the moment we look.

**The red giant branch.** Shell-burning stars with swelling envelopes climb almost vertically in luminosity at nearly constant colour, as described on the [red giant branch](../evolved-stars/red-giant-branch.md) page. Its tip marks helium ignition.

**Core helium burners.** After helium ignites, a star settles at lower luminosity. In old, metal-poor clusters these stars spread along a **horizontal branch** at almost fixed magnitude; in metal-rich or intermediate-age clusters they bunch into a **red clump** on the lower part of the giant branch, at about the luminosity of a horizontal branch. Both are treated on the page on the [horizontal branch and red clump](../evolved-stars/horizontal-branch-and-red-clump.md).

**The asymptotic giant branch** is a second, sparser giant sequence close to the first and reaching higher luminosity, made of stars with an exhausted helium core and two burning shells.

**White dwarfs.** The cooling remnants are faint and hot, so they form a sequence at lower left. They grow fainter and redder as they cool, so the faint end of the sequence is a second, independent clock.

Two features break the single-star picture. Unresolved binaries sit above the main sequence, and **blue stragglers** sit above the turnoff where single stars of the cluster's age should no longer be; both involve two stars rather than one, since blue stragglers are thought to form by mass transfer in a binary or by the merger or collision of two stars.

## A worked example: reading an age from the turnoff

Suppose the bluest main-sequence stars of an open cluster are of spectral type A0, while every hotter star has become a giant. The table of main-sequence lifetimes in the OpenStax text gives an A0 star a mass of $3.3\,M_\odot$ and a lifetime of $5\times10^8$ years. The cluster is therefore about 500 million years old.

The same result follows from a simple argument. A main-sequence star burns a fixed fraction of its mass $M$ of hydrogen, so its lifetime is fuel divided by the rate of use, $t\propto M/L$. A solar-mass star lasts roughly $10^{10}$ years, and if luminosity rises as $L\propto M^{3.5}$ then $t\propto M^{-2.5}$:

$$
t_\text{MS}\approx 10^{10}\,\text{yr}\left(\frac{M}{M_\odot}\right)^{-2.5}.
$$

```python
for name, M, t_table in [("A0", 3.3, 5e8), ("F0", 1.7, 2.7e9)]:
    t = 1e10 * M**-2.5
    print(f"{name}: {M} M_sun, scaling {t:.2e} yr, table {t_table:.1e} yr")
```

```output
A0: 3.3 M_sun, scaling 5.05e+08 yr, table 5.0e+08 yr
F0: 1.7 M_sun, scaling 2.65e+09 yr, table 2.7e+09 yr
```

The scaling agrees with the tabulated lifetimes to within a few percent, so the exponent 3.5 describes these stars well. Inverting it, the turnoff mass of a cluster of age $t$ is $M_\text{TO}\approx(t/10^{10}\,\text{yr})^{-0.4}\,M_\odot$: a 12-billion-year-old cluster turns off at $0.93\,M_\odot$, below the Sun. Real age determinations fit full model isochrones rather than one point, as the later page *Isochrones, turnoff ages and cluster ages* explains.

## A check: the binary sequence

If two stars of identical mass are too close to be resolved, they have the same colour as one of them but twice the flux, so they appear brighter by

$$
\Delta m = 2.5\log_{10}2 = 0.75\ \text{mag}.
$$

Binaries of unequal mass fall between the single-star sequence and this line, since the fainter companion adds little light and nudges the colour to the red. A cluster main sequence therefore has a sharp blue edge and a smeared red-and-bright side, never more than $0.75$ magnitudes wide from binaries alone. A cluster whose main sequence is far wider is telling us about something else: field stars that are not members, differential reddening across the face of the cluster, or stars that are not all of one age and composition.

## How the diagrams are made

Cluster CMDs come from deep imaging in two or more filters, with the magnitude of every star measured by point-spread-function photometry. The hardest part is deciding which stars belong: foreground and background stars of the disc scatter across the diagram. Members share the cluster's proper motion and radial velocity, and astrometric surveys now make membership lists far cleaner, as the page on [open clusters](open-clusters.md) describes.

## Common misconceptions

A cluster CMD does not show stars moving. Each star sits still on human timescales; the shape is a snapshot of many masses at one age. Nor is the turnoff the place where stars are born or die; it marks the mass whose core hydrogen is just running out. Gaps in the diagram are not stars that cannot exist, only phases too short to catch. And the diagram is not the same for every old cluster: composition moves the sequences, so a metal-rich and a metal-poor cluster of equal age differ in colour and in the shape of their helium-burning stars.

## Connections

This page relies on colour indices and on the cluster as a group of coeval stars. Its features are explained one by one on the pages about the red giant branch, the horizontal branch and red clump, [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md) and the later page on blue stragglers. The diagram is the starting point for distances by main-sequence fitting, for ages from isochrones, and for comparing old [globular clusters](globular-clusters.md) with the young clusters of the disc.
