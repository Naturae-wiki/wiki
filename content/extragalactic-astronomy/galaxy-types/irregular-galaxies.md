---
id: extragalactic-astronomy/galaxy-types/irregular-galaxies
title: Irregular galaxies
summary: Small, gas-rich galaxies with no spiral arms or smooth symmetric shape, why their patchy light hides an often orderly gas disc, and why they stay poor in heavy elements.
prerequisites: [extragalactic-astronomy/galaxy-types/hubble-sequence]
tags: [extragalactic-astronomy, galaxies, star-formation, metallicity]
aliases: [galassie irregolari, galassia irregolare]
references:
  - title: "The Interstellar Medium of Dwarf Galaxies"
    author: Christian Henkel, Leslie K. Hunt and Yuri I. Izotov
    url: https://arxiv.org/abs/2202.08231
    license: CC-BY-4.0
    note: Checked hydrogen detection rates, gas-to-star ratio, oxygen abundances, CO in NGC 6822, hydrogen holes and bursts of star formation.
  - title: "Gas dynamics in dwarf galaxies as testbeds for dark matter and galaxy evolution"
    author: Federico Lelli
    url: https://arxiv.org/abs/2201.11752
    license: CC-BY-4.0
    note: Checked that most star-forming dwarfs have regular rotating hydrogen discs, their velocities, molecular share and gas depletion times.
  - title: "The Local Volume Database: a library of the observed properties of nearby dwarf galaxies and star clusters"
    author: Andrew B. Pace
    url: https://arxiv.org/abs/2411.07424
    license: CC-BY-4.0
    note: Source, with its catalogue v1.1.3 (CC0), of distances, magnitudes, stellar and hydrogen masses, and of the 21 cm mass formula.
  - title: "Astronomy 2e, Types of Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59958/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of the class, its mix of young and old stars, the Magellanic Clouds and 30 Doradus.
  - title: "Irregular galaxy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Irregular_galaxy
    license: CC-BY-SA-4.0
    note: Checked the classes Irr I and Irr II, the subtypes Sm and Im, and the present types of the Magellanic Clouds.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some galaxies have no spiral arms, no dominant bulge and no smooth oval outline. Their light is a patchwork of bright blue knots scattered over a faint background, often off centre. Edwin Hubble put them in a class of leftovers, the **irregular galaxies**. The name suggests chaos, and it is partly misleading. Most of these systems are small, slowly rotating discs that are rich in gas, and what looks chaotic is mainly the pattern of the youngest stars. This page explains why small gas-rich discs look untidy, how their gas is weighed, and why it contains so little oxygen.

## What belongs to the class

On the [Hubble sequence](hubble-sequence.md) irregulars are placed beyond the latest spirals. Later classifiers made the transition gradual: types Sd and Sm have ragged arms, and type Im, or *Magellanic irregular*, has none. The two best-known examples, visible to the naked eye from the southern hemisphere, are the Large and Small Magellanic Clouds, at about 50 and $62\unit{kpc}$. Their absolute visual magnitudes are about $-18.1$ and $-16.8$. The Large Cloud has an off-centre bar and a trace of one arm, so it is now usually typed SBm, just before the pure irregulars.

A second, smaller group got its shape by accident. A collision or close passage can pull a galaxy of any type out of symmetry, as described under [galaxy interactions](../interactions-and-mergers/galaxy-interactions-and-tidal-tails.md). Older texts divide the class differently: Irr I shows some structure, whereas Irr II fits nowhere in the sequence, often because of a collision. No such division is strict, because the Small Cloud is both a low-mass gas-rich disc galaxy and a victim of tides from a neighbour.

Most irregulars are less massive and less luminous than spirals. Many have luminosities low enough to be counted as dwarfs too: "irregular" describes a shape, "dwarf" a luminosity.

## Why a small disc looks irregular

**Little shear.** Let gas move in circles of radius $r$ with speed $v(r)$ and angular speed $\Omega = v/r$. Two neighbouring points at $r$ and $r+\dd r$ drift apart along the orbit at the rate

$$
\left|r\,\frac{\dd\Omega}{\dd r}\right|\dd r = \left|\frac{\dd v}{\dd r}-\frac vr\right|\dd r .
$$

The factor in front of $\dd r$ is the shear rate. In the flat part of a spiral's rotation curve $\dd v/\dd r = 0$ and the shear rate equals $\Omega$. At $8\unit{kpc}$ with $v = 220\unit{km/s}$ this is $27.5\unit{km/s}$ per kiloparsec, so a cloud complex is strongly stretched after $1/\Omega\approx36$ million years. In the inner part of a low-mass galaxy the speed typically rises slowly, roughly in proportion to $r$. If it were exactly proportional, $\dd v/\dd r = v/r$, the shear would vanish and the disc would turn like a solid wheel. A patch of young stars then stays a patch. Shear is one of the ingredients that draw out arms, and here it is weak.

![Computed fate of two star-forming patches in a disc whose outer edge turns at 60 km/s. Left: where the speed grows in proportion to the radius, the patches move round but keep their shape. Right: with a constant speed the same patches are drawn into arcs within 50 million years.](../../../figures/extragalactic-astronomy/galaxy-types/irregular-galaxies-shear.svg)

**A thick gas layer.** In [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) the balance between random motions and the pull of a disc with surface density $\Sigma$ gives a scale height $h = \sigma^2/(2\pi G\Sigma)$. The random speed $\sigma$ of neutral hydrogen is about $5$ to $10\unit{km/s}$ in small galaxies. For illustration take $8\unit{km/s}$. A dense disc with $\Sigma = 49\,M_\odot\unit{pc^{-2}}$ has $h = 48\unit{pc}$, a feeble one with $10\,M_\odot\unit{pc^{-2}}$ has $h = 240\unit{pc}$, a sizeable fraction of a galaxy only one or two kiloparsecs in radius. Supernovae in such a loose layer blow holes $100$ to $1500\unit{pc}$ across.

**Few star-forming regions.** A large spiral has thousands of nebulae at any time, and their sum looks smooth. A small galaxy may have a handful. Massive young stars outshine far larger numbers of old ones, so where the last few clusters formed decides how the whole galaxy looks in blue light. In red and infrared light, which old stars dominate, the same galaxy usually looks calmer. The 30 Doradus complex in the Large Cloud is an extreme case of one region that dominates a view.

## Order in the gas

The $21\unit{cm}$ line of atomic hydrogen shows the galaxy without this bias. Most star-forming dwarfs with stellar masses between about $3\times10^7$ and $3\times10^9\,M_\odot$ have regularly rotating hydrogen discs, on average $1.8$ times as wide as the stellar body. In the galaxy DDO 125, for example, the gas turns in an orderly way at only about $20\unit{km/s}$. Below this mass range rotation becomes comparable with random motion, and the picture is less tidy.

The line also weighs the gas. For optically thin gas the emission counts the atoms, and in astronomers' units

$$
\frac{M_\mathrm{HI}}{M_\odot} = 2.356\times10^5\left(\frac{D}{\mathrm{Mpc}}\right)^2\left(\frac{S}{\mathrm{Jy\,km\,s^{-1}}}\right),
$$

where $D$ is the distance and $S$ the flux summed over the line's velocity width. In a sample of galaxies within $11\unit{Mpc}$, hydrogen was detected in $91$ percent of the late-type dwarfs observed (irregulars and their relatives) but in only $7$ percent of the early-type ones.

![Atomic hydrogen mass divided by stellar mass for confirmed galaxies within 3 Mpc with both values in the Local Volume Database, without the three large spirals of the Local Group. Circles are mostly irregulars and late spirals. Many lie near the dashed line of equal masses, while some of the smallest fall well below it, having kept little gas. The dwarf ellipticals NGC 185 and NGC 205 (squares) hold about a thousand times less.](../../../figures/extragalactic-astronomy/galaxy-types/irregular-galaxies-gas-to-stars.svg)

Molecular gas is harder to find. Carbon monoxide, its usual tracer, needs carbon, oxygen and a shield of dust, and all three are scarce. In the irregular NGC 6822 it survives only in clumps two or three parsecs across. Weak carbon monoxide emission therefore does not prove that molecular hydrogen is absent.

## Few heavy elements: a worked example

Oxygen in glowing [HII regions](../../astrophysics/interstellar-medium-and-star-formation/hii-regions.md) measures how much gas has passed through massive stars. It is quoted as $12+\log_{10}(\mathrm{O/H})$, a ratio of numbers of atoms, about $8.7$ to $8.9$ in the Solar System. The Small Cloud has $8.2$, the irregular galaxy WLM about $7.8$ and the extreme dwarf I Zw 18 only $7.2$.

Compare this with the simplest possible history, a **closed box**. Start with gas alone, let nothing enter or leave, and keep the gas well mixed. Let $M_g$ be the gas mass and $Z$ the fraction of it that is oxygen. When a mass $\dd s$ is locked for good into long-lived stars, the massive stars of that generation return new oxygen $p\,\dd s$, where $p$ is the **yield**. The oxygen in the gas changes by

$$
\dd(ZM_g) = p\,\dd s-Z\,\dd s,\qquad \dd M_g = -\dd s .
$$

Expanding the left side, $M_g\,\dd Z+Z\,\dd M_g = -(p-Z)\,\dd M_g$, so $M_g\,\dd Z = -p\,\dd M_g$. Integrating from $Z = 0$, when all the mass was gas,

$$
Z = p\,\ln\frac1\mu,\qquad \mu = \frac{M_g}{M_g+M_\ast} .
$$

**Data for WLM.** The distance is $D = 0.989\unit{Mpc}$ and the line flux $S = 297\unit{Jy\,km\,s^{-1}}$, so $M_\mathrm{HI} = 2.356\times10^5\times0.978\times297 = 6.8\times10^7\,M_\odot$. Multiplying by $1.33$ for helium gives $M_g = 9.1\times10^7\,M_\odot$. The stellar mass, for two solar masses per solar luminosity, is $M_\ast = 9.5\times10^7\,M_\odot$. Then $\mu = 0.49$ and $\ln(1/\mu) = 0.71$. Half of the ordinary matter is still gas.

**Prediction.** Applying the same formula to the most oxygen-rich spirals suggests $p\approx0.0035$ on the abundance scale used here. Models of stars often give a yield several times higher, so this is a cautious choice. The closed box gives $Z = 0.0035\times0.71 = 2.5\times10^{-3}$.

**Observation.** With $\mathrm{O/H} = 10^{-4.2} = 6.3\times10^{-5}$, 16 mass units per oxygen atom, and hydrogen making up $0.75$ of the gas, $Z = 16\times6.3\times10^{-5}\times0.75 = 7.6\times10^{-4}$.

The galaxy has about $3.3$ times less oxygen in its gas than its gas fraction implies, and a higher yield would widen the gap. Being gas-rich explains part of the low metallicity, but not all of it. The box must leak, or be diluted: supernova-heated gas carrying fresh oxygen escapes more easily from a shallow gravitational well, and infalling or outlying gas with few metals lowers the average. The example cannot tell these apart.

## Checking the box

The formula behaves sensibly at the ends: $\mu\to1$ gives $Z\to0$, and for a small stellar fraction $Z\approx p\,M_\ast/M_g$, the oxygen made divided by the gas that holds it. As $\mu\to0$ it diverges, although a mass fraction cannot exceed 1. A constant yield is a reasonable assumption only while $Z\ll1$.

Besides the yield, the weakest input is the stellar mass. With one solar mass per solar luminosity, which may suit a young population better, $\mu = 0.66$, the prediction falls to $1.5\times10^{-3}$, and the discrepancy to a factor of $1.9$. It shrinks but does not vanish.

## Slow, bursty, not young

It is tempting to conclude that irregulars are young galaxies. They are not: they contain old stars together with young ones, and even I Zw 18 seems to have an older generation, although this is debated. They are better described as *slow*. Typical star-forming dwarfs would need $10$ to $100$ billion years to use up their hydrogen at the present rate. The rate also fluctuates, more so in the smallest systems, because a few supernovae can disturb much of the gas.

Two other misreadings are common. An irregular appearance does not by itself imply a collision. And irregular shapes among very distant galaxies are not simply copies of the Magellanic Clouds: many of those clumpy objects are building up into larger galaxies.

## Connections

The class completes the [Hubble sequence](hubble-sequence.md) at its gas-rich, low-mass end. *Dwarf galaxies* takes up the many irregulars of low luminosity and asks how much dark matter they contain, and what turns some of them into gasless spheroids. *The Magellanic Clouds* have their own page, and *starburst galaxies* treats star formation at rates that a galaxy's gas supply cannot sustain for long.
