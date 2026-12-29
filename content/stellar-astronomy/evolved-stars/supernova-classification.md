---
id: stellar-astronomy/evolved-stars/supernova-classification
title: Supernova classification
summary: How supernovae are sorted into types Ia, Ib, Ic and II and their subclasses by the lines in their spectra and the shapes of their light curves, and which physical explosion lies behind each type.
prerequisites: [astrophysics/stars/stellar-evolution, astrophysics/observational-foundations/astronomical-spectroscopy]
tags: [astrophysics, supernovae, spectroscopy, stellar-death]
aliases: [classificazione delle supernovae, supernova di tipo Ia, supernova di tipo II]
references:
  - title: "The Evolution of Binary Star Systems"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59936/index.cnxml
    license: CC-BY-4.0
    note: Checked that type I lacks hydrogen, that Ia is defined by strong silicon lines, the white dwarf origin, the Chandrasekhar limit near 1.4 M_sun and Ia in all types of galaxy.
  - title: "Type II supernova"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Type_II_supernova
    license: CC-BY-SA-4.0
    note: Checked Balmer lines as the type II criterion, II-P and II-L decline rates, IIn circumstellar interaction, IIb with SN 1993J, and Ib and Ic as stripped core collapse.
  - title: "Line Polarization of Si II 6355 A in Type Ia Supernovae: A New Statistical Approach to Probe the Explosion Physics and Diversity"
    author: Cikota, Hoeflich, Baade, Patat, Wang, Wheeler et al.
    url: https://arxiv.org/abs/2512.03957
    license: CC-BY-4.0
    note: Checked the Si II 635.5 nm feature of type Ia spectra and its blueshift velocities of about 10,000 to 15,000 km/s before peak.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A supernova is first seen as a new point of light in a galaxy, and for weeks the only information about it is its spectrum and how its brightness changes. The classification of supernovae grew out of that situation. It is a scheme of labels based on what can be measured, chiefly which chemical elements show lines in the spectrum near maximum light, and only later were the labels matched to physical causes. The result is a scheme in which the main dividing line, hydrogen or no hydrogen, does not separate the two main mechanisms. Type Ia supernovae are thermonuclear explosions of white dwarfs, while types Ib, Ic and II are all the collapse of the core of a massive star, differing in how much of the star's outer envelope was left when it died. Learning to read the labels means keeping both the observational definitions and the physics in mind.

## The scheme as observers use it

The first split is made on the spectrum near peak brightness. If it shows the Balmer lines of hydrogen, the supernova is of type II; if not, type I. Among type I events, a spectrum with a strong absorption line of singly ionised silicon is type Ia. Without that line, the presence of helium lines makes the supernova type Ib, and their absence as well makes it type Ic.

Type II supernovae are subdivided further, mostly by the shape of the light curve and the width of the lines. A type II-P supernova has a plateau, a stretch of weeks over which its brightness falls slowly, while a type II-L declines steadily, roughly linearly in magnitudes. Type IIn supernovae show narrow hydrogen emission lines, the mark of fast ejecta running into dense gas that the star shed before it exploded. Type IIb is a hybrid: early spectra show weak hydrogen, which then fades while helium lines appear, so the later spectrum resembles type Ib. SN 1993J is the classic example, and the remnant Cassiopeia A is thought to come from the same kind of event.

![Decision tree of supernova types. The spectrum near peak is first split by whether hydrogen lines are present. With hydrogen it is type II, with subtypes II-P, II-L, IIn and IIb, all from core collapse of a star with a hydrogen envelope. Without hydrogen it is type I, split by strong silicon into Ia, a white dwarf explosion, and otherwise by helium lines into Ib or, with neither, Ic, both from core collapse of stripped stars.](../../../figures/stellar-astronomy/evolved-stars/supernova-types-tree.svg)

## Why the spectra differ: what the ejecta are made of

A supernova spectrum near maximum light is formed in the outermost layers of the ejecta, which are expanding at thousands of kilometres per second. Lines form where atoms absorb the light coming from deeper, hotter layers, and because that gas is moving towards the observer the absorption is blueshifted, giving broad lines whose absorption is shifted to shorter wavelengths, the Doppler effect of the [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md) page. The lines therefore report the composition of the star's outer layers at the moment of explosion.

That is the key to the whole scheme. A massive star at the end of its life is layered like an onion, as the [stellar evolution](../../astrophysics/stars/stellar-evolution.md) page describes: an iron core, then shells of silicon, oxygen, carbon and helium, and an outer hydrogen envelope. If the star keeps its hydrogen envelope, its outer layers are hydrogen and the supernova is type II. If strong winds or a binary companion have stripped the hydrogen, the helium layer is on the outside and the supernova is type Ib. If the helium has gone too, the outside is carbon and oxygen and the supernova is type Ic. Type IIb and type II-L fit between: stars that kept only a thin hydrogen layer, which becomes transparent early or cannot hold the light for long. So types II, IIb, Ib and Ic form a sequence of increasing stripping of the same kind of star, and all of them are expected to leave a neutron star or black hole.

A white dwarf is entirely different. It is made of carbon and oxygen and has no hydrogen, so its explosion is type I. When a carbon-oxygen white dwarf in a binary system approaches the Chandrasekhar limit of about $1.4$ solar masses, by accretion from a companion or by merging with another white dwarf, carbon fuses explosively throughout the star. The burning turns a large part of it into iron-group elements, especially radioactive nickel-56, and the outer layers into intermediate-mass elements, of which silicon is prominent. Those outer layers form the strong silicon line that defines type Ia. No compact remnant is left.

The light-curve subtypes of type II have a similar physical reading. In a II-P event the thick hydrogen envelope is ionised by the shock; as it expands and cools, a recombination front moves inwards through it and releases the stored energy at a nearly constant rate, which is the plateau. With less hydrogen there is less to recombine, and the curve falls steadily.

## Where they occur

The environments support the physical picture. Type Ia supernovae are found in all types of galaxies, including ellipticals with old stellar populations, which fits white dwarfs that may take a long time to reach the explosion. Types II, Ib and Ic need massive stars that live only millions of years, so they appear in galaxies that are still forming stars, near spiral arms and H II regions.

## Worked example: reading an expansion speed

Suppose the spectrum of a type Ia supernova shows the silicon absorption minimum at $615.0\unit{nm}$, an illustrative value, and take $635.5\unit{nm}$ as the rest wavelength of this blended silicon feature. The shift is $\Delta\lambda = -20.5\unit{nm}$, a blueshift. To first order the Doppler formula gives

$$
v = c\,\frac{|\Delta\lambda|}{\lambda_0} = 2.998\times10^5\unit{km/s}\times\frac{20.5}{635.5} = 9.67\times10^3\unit{km/s}.
$$

The full relativistic formula for motion along the line of sight, with $r = \lambda_0/\lambda = 1.0333$, is

$$
\frac{v}{c} = \frac{r^2 - 1}{r^2 + 1} = 0.0328, \qquad v = 9.83\times10^3\unit{km/s}.
$$

The two agree to $1.6$ per cent, as expected for $v/c \approx 0.03$, where the next correction is of order $v/c$ itself. This number is the speed of the layer where the line forms, not of the whole star. A layer moving at $10^4\unit{km/s}$ travels $10^4\times86\,400 \approx 8.6\times10^8\unit{km}$ a day, so after twenty days it is about $1.7\times10^{10}\unit{km}$, or roughly $115$ astronomical units, from the centre.

The light curves can be put in numbers too. Typical net decline rates are about $0.0075$ magnitudes per day for type II-P and $0.012$ for type II-L. Over $100$ days that is $0.75$ and $1.2$ magnitudes, or factors of $10^{0.4\times0.75} = 2.0$ and $10^{0.4\times1.2} = 3.0$ in flux.

## Checks and limits of the scheme

A good check of any classification is whether it predicts something else. The split by spectrum predicts that types Ib, Ic and II leave compact remnants and come from young populations, while Ia does not; neutron stars found inside the remnants of core-collapse events and type Ia events in elliptical galaxies bear this out. The scheme also has limits. Classification depends on the epoch: a IIb looks like a II early and like a Ib later, and the hydrogen of a thin envelope may be missed in a noisy spectrum. Some events do not fit at all, such as unusually luminous supernovae or Ia events with peculiar spectra, and new labels keep being added.

## Common misconceptions

The most frequent error is to think that type I and type II are two mechanisms. They are not: Ib and Ic are core-collapse events like type II, and only Ia is thermonuclear. Another is that the Roman numerals are an order of energy or brightness; they record history and spectra, not power. A third is that every type Ia white dwarf must reach exactly $1.4$ solar masses by slow accretion; mergers of two white dwarfs are also considered, and which channel dominates is still debated. Finally, the absence of hydrogen in type Ia does not mean the companion had none, only that the exploding star itself did not.

## Connections

The page builds on the late stages of massive stars in [stellar evolution](../../astrophysics/stars/stellar-evolution.md) and on line formation and Doppler shifts in [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md), and the compact remnants are treated in [neutron stars](../../astrophysics/compact-objects/neutron-stars.md) and [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md). Later pages take each branch further: *core-collapse supernovae*, *type Ia supernovae*, *supernova light curves and radioactive decay* and *supernova remnants*.
