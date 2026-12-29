---
id: extragalactic-astronomy/interactions-and-mergers/galaxy-mergers
title: Galaxy mergers
summary: Major and minor mergers, violent relaxation, the formation of ellipticals and the merger rate through cosmic time.
prerequisites: [extragalactic-astronomy/interactions-and-mergers/galaxy-interactions-and-tidal-tails, extragalactic-astronomy/interactions-and-mergers/dynamical-friction]
tags: [extragalactic-astronomy, galaxies, mergers, violent-relaxation, elliptical-galaxies]
aliases: [fusione di galassie, fusioni galattiche, rilassamento violento]
references:
  - title: "Astronomy 2e, Galaxy Mergers and Active Galactic Nuclei"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59971/index.cnxml
    license: CC-BY-4.0
    note: Checked why stars do not collide, the starburst factor of up to 100, the billion-year duration, NGC 6240 and the 5 percent of nearby galaxies that interact.
  - title: "Galaxy merger"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Galaxy_merger
    license: CC-BY-SA-4.0
    note: Checked violent relaxation, the major, minor, wet and dry classes and the use of close pairs as a proxy for the rate.
  - title: "EMERGE: Empirical predictions of galaxy merger rates since z~6"
    author: O'Leary, Moster, Naab, Somerville
    url: https://arxiv.org/abs/2001.02687
    license: CC-BY-4.0
    note: Checked the 4:1 convention, the rate formula, the fitted pair fraction, time scale and rate, and the number of major mergers per galaxy.
  - title: "Proper Motions of M31 and M33 From Gaia DR4: Tighter Constraints on a Milky Way-Andromeda Merger"
    author: Wu, Huang et al.
    url: https://arxiv.org/abs/2612.10982
    license: CC-BY-4.0
    note: Checked the 94.3 percent merger probability within 10 billion years, the median time of 5.1 billion years and the 90.1 percent found earlier by the same group.
  - title: "Apocalypse When? No Certainty of a Milky Way-Andromeda Collision"
    author: Sawala, Delhomelle et al.
    url: https://arxiv.org/abs/2408.00064
    license: CC-BY-4.0
    note: Checked the earlier estimate of about 50 percent and the opposite effects of M33 and the Large Magellanic Cloud.
  - title: "Implications of Gaia DR4 proper motions for the dynamics of the Local Group"
    author: Sawala, Häkkinen, Kivekäs
    url: https://arxiv.org/abs/2612.07969
    license: CC-BY-4.0
    note: Checked the sideways speed of 181 km/s from the full Gaia DR4 sample and the large mass needed for a bound orbit.
  - title: "Electromagnetic counterparts to massive black-hole mergers"
    author: Bogdanović, Miller, Blecha
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9232481/
    license: CC-BY-4.0
    note: Checked the sinking of the two black holes, the 1 to 10 parsec separation of a bound pair and the final stage driven by gravitational waves.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When two galaxies meet slowly enough, they do not part again. Tides and [dynamical friction](dynamical-friction.md) turn the energy of their mutual orbit into random motion of stars and dark matter, the orbit shrinks, and within roughly a billion years a single galaxy is left. This is a **galaxy merger**. The stars themselves hardly notice: they are so small compared with the distances between them that almost none collide. What changes is the gravitational field in which they move, and with it every orbit. This page follows that change, works out what size and velocity spread the remnant must have, and explains how astronomers count events that last far longer than a human life.

## Slow encounters, major and minor mergers

An encounter ends in a merger if the galaxies lose enough orbital energy at their first passage to become bound to each other. The loss is large when the passage lasts about as long as the stars take to cross their own galaxy, so that they can respond to the pull of the intruder. That means a relative speed not much above the internal speeds, a few hundred kilometres per second for large galaxies. In a rich cluster, where galaxies pass one another at a thousand kilometres per second or more, most encounters disturb without merging.

Mergers are sorted in two ways:

- **By mass ratio.** A *major* merger joins galaxies of comparable mass, and a common convention sets the limit at 4:1 in stellar mass. More unequal events are *minor*. Other authors draw the limit elsewhere.
- **By gas content.** A *wet* merger involves gas-rich galaxies, a *dry* one galaxies with little gas.

The mass ratio matters because friction on a body grows with its mass, so equal partners sink together fast. A small companion is mostly torn apart on the way in, while the large galaxy keeps its shape, with its disc heated and thickened.

## Violent relaxation

In an isolated galaxy a star keeps its energy, because encounters with single stars are far too feeble to change it, as [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) shows. A merger removes the reason for this. Let $\varepsilon = \tfrac12v^2+\Phi(\vec x,t)$ be the energy per unit mass of a star of velocity $\vec v$ in the potential $\Phi$. Along its path,

$$
\frac{\dd\varepsilon}{\dd t} = \vec v\cdot\dot{\vec v}+\frac{\partial\Phi}{\partial t}+\vec v\cdot\nabla\Phi .
$$

The equation of motion is $\dot{\vec v} = -\nabla\Phi$, so the first and last terms cancel:

$$
\frac{\dd\varepsilon}{\dd t} = \frac{\partial\Phi}{\partial t} .
$$

In a steady potential the energy is constant. While two galaxies plunge through each other the potential at each point rises and falls by an amount comparable with $\Phi$ itself, in about the time a star needs to cross the system. Each star gains or loses energy according to where it happens to be, and orderly motion becomes a tangle of orbits in all directions. This is **violent relaxation**. It differs from the relaxation of a gas in two ways. It takes a few crossing times instead of an enormous number of encounters. And the mass of the star does not appear in the equation, so heavy and light bodies are treated alike, with no tendency towards equal kinetic energies.

It also switches itself off. As the remnant settles, $\partial\Phi/\partial t$ fades, and the mixing stops before it is complete. In the simulation of the figure, stars that were tightly bound beforehand still tend to be the tightly bound ones afterwards.

![A computed merger of two equal balls of 500 stars each, without gas or dark matter, in units where the gravitational constant and the mass and scale radius of each ball are 1. Left: the centres pass each other, separate, fall back and unite. Right: energy per unit mass of a sample of stars before and after. Without a changing potential all points would lie on the dashed line. Triangles mark stars that ended with positive energy and escape.](../../../figures/extragalactic-astronomy/interactions-and-mergers/merger-of-two-star-systems.svg)

## The size and velocity spread of the remnant

A dry merger is simple enough for an energy budget. Take a galaxy of mass $M$ in equilibrium, whose stars have mean square speed $\langle v^2\rangle$. The virial theorem says that its kinetic energy $K$ and total energy $E$ satisfy $E = -K$, so

$$
E = -\tfrac12M\langle v^2\rangle ,\qquad r\equiv\frac{GM}{\langle v^2\rangle},
$$

where $r$ is the *gravitational radius*, a measure of size. Let a second galaxy of mass $\eta M$ and mean square speed $\epsilon\langle v^2\rangle$ arrive on an orbit of zero energy, and suppose that nothing escapes. Energy is conserved, so the remnant, once in equilibrium, has $E_\text f = E_1+E_2$:

$$
(1+\eta)M\langle v_\text f^2\rangle = M\langle v^2\rangle+\eta M\epsilon\langle v^2\rangle
\quad\Rightarrow\quad
\frac{\langle v_\text f^2\rangle}{\langle v^2\rangle} = \frac{1+\eta\epsilon}{1+\eta} .
$$

Since $r_\text f = G(1+\eta)M/\langle v_\text f^2\rangle$,

$$
\frac{r_\text f}{r} = \frac{(1+\eta)^2}{1+\eta\epsilon} .
$$

**Equal galaxies** ($\eta = \epsilon = 1$): the velocity spread is unchanged and the radius doubles. Mean density, proportional to $M/r^3$, falls to $2/8 = 1/4$.

**Many tiny companions.** For small, loosely bound galaxies $\eta\ll1$ and $\epsilon\ll1$. One such event multiplies the mass by $1+\eta$, the radius by $(1+\eta)^2$ and the mean square speed by $1/(1+\eta)$. Repeated, this gives $r\propto M^2$ and $\langle v^2\rangle\propto1/M$. Doubling the mass by crumbs therefore quadruples the radius and lowers the typical speed by a factor $\sqrt2$, while the same mass gained in one equal merger only doubles the radius.

**Check.** For $\eta\to0$ both ratios tend to 1, as they must. The simulated pair gives a stricter test. The radius holding half of the stars was $1.29$ for each galaxy at the start and $2.48$ at the end, a factor of $1.92$ against the predicted 2. Without the 5 percent of stars that escaped it is $2.26$, a factor of $1.75$: they carried off energy, so the rest is bound more tightly than the budget assumes.

## From discs to ellipticals, and the role of gas

The remnant of two comparable discs has usually lost most of their flat, ordered rotation. Its stars then move on orbits of many inclinations, and it looks like an [elliptical galaxy](../galaxy-types/elliptical-galaxies.md). This is a leading explanation of how many ellipticals formed.

Gas behaves differently from stars, because clouds do collide. Shocks dissipate their energy, torques take away their angular momentum, and gas pours into the centre. The compression can raise the rate of star formation, in extreme cases by a factor of up to 100, which makes a *starburst*. The same inflow can feed a central black hole. The energy budget above then fails: radiation carries energy away, and a wet remnant is more compact than a dry one of the same mass.

Each large galaxy also brings its [central black hole](../supermassive-black-holes-and-active-galaxies/supermassive-black-holes-in-galaxy-centres.md). Dynamical friction drags the two inwards until they bind to each other, typically at 1 to 10 parsecs. Stars and gas must bring them closer still before gravitational waves can finish the job. In NGC 6240, a merger caught in the act, two active nuclei are seen some 4,000 light-years apart.

## Worked example: counting mergers

Observers cannot watch a merger from start to finish. They count the fraction $f_\text p$ of galaxies that have a close companion of comparable mass, and divide by the time $T_\text{obs}$ for which such a pair stays recognisable:

$$
\mathcal R = \frac{C\,f_\text p}{T_\text{obs}} ,
$$

where $\mathcal R$ is the number of mergers per galaxy per unit time and $C\le1$ the fraction of pairs that really merge. The model EMERGE, tuned to reproduce observed galaxy populations, gives a fit for galaxies above $2\times10^{10}\,M_\odot$ in stars with a major companion at a projected distance of 5 to 50 kpc. With $z$ the redshift and $C = 1$,

$$
f_\text p = 10^{-1.022}(1+z)^{1.933}e^{-0.630(1+z)},\qquad
T_\text{obs} = \left[2.385-0.360(1+z)\right]\unit{Gyr} .
$$

- Today, $z = 0$: $f_\text p = 0.0951\times0.533 = 0.051$ and $T_\text{obs} = 2.03\unit{Gyr}$, so $\mathcal R = 0.025$ per billion years.
- At $z = 1$: $f_\text p = 0.0951\times3.82\times0.284 = 0.103$ and $T_\text{obs} = 1.67\unit{Gyr}$, so $\mathcal R = 0.062$ per billion years.

Eight billion years ago galaxies above this mass thus went through major mergers about two and a half times as often as now, yet even then the average wait was $1/0.062 = 16$ billion years. In the same model more than 80 percent of galaxies of intermediate mass, like the Milky Way, have never had one, while about 90 percent of those above $10^{11}\,M_\odot$ have had at least one. Minor events are common.

The weak point is $T_\text{obs}$. With other published values for it, and other ways of selecting pairs, observers have obtained rates up to ten times those of this model at $z = 3$.

## The next large merger nearby

The Milky Way and Andromeda approach each other, but whether they merge depends on Andromeda's small sideways motion and on the pull of the Triangulum galaxy and the Large Magellanic Cloud. A study of 2024 gave only about an even chance within the next 10 billion years. A preprint of December 2026 puts more precise motions from the fourth data release of the Gaia satellite into the same type of model and finds 94 percent, with a median time of about 5 billion years. The new motions are not the whole reason for the change, since the same group had already found 90 percent with older data. The result is disputed: the standard analysis of the same release gives a sideways speed of about $180\unit{km/s}$ instead of $19$, too fast for a merger unless the galaxies are far heavier than thought. The authors of the preprint blame foreground stars for the difference.

## Common misconceptions

- **"Colliding galaxies are full of colliding stars."** Gas clouds collide, stars practically never do.
- **"Violent relaxation makes a galaxy hotter."** For equal partners on a zero-energy orbit the typical speed stays the same. The orbital energy goes into a larger size.
- **"Every elliptical is one merger of two spirals."** The most massive ones have complex histories with several mergers, many of them minor.

## Connections

This page completes what [interactions and tidal tails](galaxy-interactions-and-tidal-tails.md) and [dynamical friction](dynamical-friction.md) begin. The bursts of star formation belong to *starburst galaxies*, the effect on the galaxy population to *galaxy evolution and quenching*, and the joint growth of holes and bulges to the [black hole mass and bulge relations](../supermassive-black-holes-and-active-galaxies/m-sigma-relation.md).
