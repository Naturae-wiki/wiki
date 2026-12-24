---
id: astrophysics/interstellar-medium-and-star-formation/hii-regions
title: HII regions
summary: Clouds of ionized hydrogen surrounding hot young stars, shaped by photoionization and recombination.
prerequisites: [astrophysics/interstellar-medium-and-star-formation/interstellar-medium-phases]
tags: [astrophysics, interstellar-medium, photoionization, recombination, stromgren-sphere, emission-nebulae]
aliases: [regioni HII, regioni H II, sfera di Strömgren]
references:
  - title: H II region
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/H_II_region
    license: CC-BY-SA-4.0
    note: Checked sizes, densities, temperature near 10 000 K, H-alpha at 656.3 nm and the H-beta ratio, lifetime, the Orion Nebula (1610, 500 pc), Tarantula Nebula and Bowen's explanation of 500.7 nm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A newborn massive star is so hot that much of its light is ultraviolet, energetic enough to tear hydrogen atoms apart. The gas around it becomes a glowing bubble of protons and electrons, with a sharp edge beyond which hydrogen is almost untouched. This bubble is an **HII region**, written "H two": astronomers call neutral hydrogen HI and ionized hydrogen HII. The Orion Nebula, about $500\unit{pc}$ away, is the best known. The picture to keep in mind is a bucket with a hole in it. Photons pour in and ionize; electrons and protons keep finding each other and recombining. The bubble grows until the losses, summed over its whole volume, use up every ionizing photon the star supplies.

## Ionization and recombination

**Photoionization.** A photon can free the electron of a hydrogen atom in its ground state if its energy exceeds $13.6\unit{eV}$, that is, if its wavelength is below $91.2\unit{nm}$. At that threshold the cross-section of the atom is $\sigma_0 = 6.3\times10^{-22}\unit{m^2}$, and it falls roughly as the inverse cube of the photon energy. The star is described by one number, $Q$, the number of such photons it emits per second.

**Recombination.** A proton can capture a passing electron. Encounters need one of each, so the number of recombinations per unit volume and time is $\alpha\,n_en_p$, where $n_e$ and $n_p$ are the number densities of electrons and protons and $\alpha$ is the **recombination coefficient**, in $\mathrm{m^3/s}$. A subtlety decides which value to use. A capture directly into the ground state emits a photon above $13.6\unit{eV}$, which normally ionizes another atom nearby, so nothing is gained or lost. Only captures into excited levels count. This is *case B*, with

$$
\alpha_B \approx 2.6\times10^{-19}\unit{m^3/s}\quad\text{at }T = 10^4\unit K,
$$

falling slowly as the temperature rises.

## The Strömgren radius

Assume a star in uniform pure hydrogen of number density $n$, at rest, with no dust and a steady state. Suppose, as we shall check, that the gas is fully ionized out to a radius $R_\text S$ and neutral beyond. Inside, $n_e = n_p = n$, and the total number of recombinations per second is $\frac43\pi R_\text S^3\,n^2\alpha_B$. Each must be undone by one stellar photon, and in a steady state no photons are left over:

$$
Q = \frac43\pi R_\text S^3\,n^2\alpha_B
\quad\Longrightarrow\quad
R_\text S = \left(\frac{3Q}{4\pi n^2\alpha_B}\right)^{1/3}.
$$

This is the **Strömgren radius**, after Bengt Strömgren, who derived it in 1939. Dimensional check: $\mathrm{s^{-1}/(m^{-6}\,m^3\,s^{-1})} = \mathrm{m^3}$, whose cube root is a length.

**Is the inside really ionized?** Let $x$ be the ionized fraction and $S(r)$ the number of ionizing photons per second that survive to radius $r$. Neutral atoms, of density $(1-x)n$, absorb from the flux $S/4\pi r^2$ with mean cross-section $\sigma$, and balance requires

$$
(1-x)\,\sigma\frac{S}{4\pi r^2} = x^2n\,\alpha_B .
$$

Take $Q = 10^{49}\unit{s^{-1}}$ and $n = 100\unit{cm^{-3}} = 10^8\unit{m^{-3}}$, for which $R_\text S = 3.15\unit{pc}$. Halfway out, about seven eighths of the photons are left. With $\sigma = 2.5\times10^{-22}\unit{m^2}$, appropriate to photons of $18.6\unit{eV}$, the neutral fraction is $1-x\approx3.6\times10^{-4}$. The assumption is safe.

**Is the edge really sharp?** In neutral gas a photon travels a mean free path $1/n\sigma = 1.3\times10^{-3}\unit{pc}$, some 2400 times less than $R_\text S$. The transition cannot be much thicker than a few times this. The figure shows the full numerical solution: the neutral fraction stays tiny and then jumps to 1 within about 1 percent of the radius.

![Left: computed neutral fraction of hydrogen, on a logarithmic scale, around a star emitting 1e49 ionizing photons per second in gas of 100 atoms per cubic centimetre. In the shaded zone fewer than one atom in a hundred is neutral, except in a thin skin at the edge. Right: the hot bubble then expands into its surroundings, reaching about 19 pc after 3 million years if nothing else intervenes](../../../figures/astrophysics/interstellar-medium-and-star-formation/stromgren-sphere-and-expansion.svg)

## Worked example: one hot star

**Its photons.** Model the star as a blackbody of $40\,000\unit K$ and radius $10\,R_\odot$, with luminosity $2.3\times10^5\,L_\odot$. Integrating the Planck function above $13.6\unit{eV}$ gives $Q = 1.2\times10^{49}\unit{s^{-1}}$, carrying 41 percent of the power. A star of $20\,000\unit K$ and $4\,R_\odot$ gives $1.5\times10^{46}$. The Sun, treated in the same way, gives only $8\times10^{35}$, though its real ultraviolet output is larger because of its hot outer layers. This is why HII regions mark *hot* stars: types O and the earliest B.

**Its bubble.** With $Q = 10^{49}\unit{s^{-1}}$ and $n = 10^8\unit{m^{-3}}$,

$$
R_\text S = \left(\frac{3\times10^{49}}{4\pi\times10^{16}\times2.59\times10^{-19}}\right)^{1/3}\unit m = 9.7\times10^{16}\unit m = 3.15\unit{pc}.
$$

It contains about $325\,M_\odot$ of ionized hydrogen. Since $R_\text S\propto n^{-2/3}$, the same star in dense gas of $10^4\unit{cm^{-3}}$ ionizes only $0.15\unit{pc}$.

**Its time scale.** An electron stays free for $t_\text{rec} = 1/(n\alpha_B) = 3.9\times10^{10}\unit s\approx1200$ years. This is also how long the bubble takes to fill: while it grows, photons in excess of the recombinations ionize new gas, $4\pi R^2n\,\dd R/\dd t = Q-\frac43\pi R^3n^2\alpha_B$, whose solution is $R^3 = R_\text S^3\left(1-e^{-t/t_\text{rec}}\right)$. If the star were switched off, the region would vanish as quickly.

## Why it glows red, and at 10 000 K

A captured electron falls down the ladder of levels, emitting a line at each step. The drop from $n = 3$ to $n = 2$ is H$\alpha$ at $656.3\unit{nm}$, which gives these nebulae their red colour in photographs. In case B at $10^4\unit K$ about $0.45$ H$\alpha$ photons are emitted for each recombination, and recombinations equal ionizations, so the luminosity counts the star's hidden photons:

$$
L_{\mathrm H\alpha} \approx 0.45\,Q\,\frac{hc}{656.3\unit{nm}} = 1.4\times10^{30}\unit W \approx 3600\,L_\odot
$$

for $Q = 10^{49}\unit{s^{-1}}$. Astronomers use this relation to estimate the rate at which whole galaxies form massive stars.

The temperature is set by a thermostat. Each ionization leaves an electron with the energy the photon had above $13.6\unit{eV}$, here $5\unit{eV}$ on average. Collisions share it through the gas and spend it exciting ions of oxygen and nitrogen, whose forbidden lines carry the energy away. Exciting the $500.7\unit{nm}$ line of $\mathrm{O^{2+}}$ costs $2.5\unit{eV}$, equivalent to $29\,000\unit K$, so the cooling contains the factor $e^{-29\,000\unit K/T}$. It is $3.4$ times larger at $10\,000$ than at $7000\unit K$. This steepness holds nearly all HII regions between about $7000$ and $12\,000\unit K$, whatever the brightness of the star. Gas poor in oxygen cools badly and is hotter.

## Expansion

Ionization doubles the number of particles and raises the temperature from perhaps $100$ to $10^4\unit K$, so the pressure jumps by a factor of about 200, as noted in [phases of the interstellar medium](interstellar-medium-phases.md). The bubble must expand. Let its density be $n_\text i$ when its radius is $R$. Ionization balance still holds, $n_\text i^2R^3 = n^2R_\text S^3$, so $n_\text i = n(R_\text S/R)^{3/2}$. The bubble drives a shock into the cold gas, whose resistance is the ram pressure $\rho V^2$, with $V = \dd R/\dd t$. Setting it equal to the internal pressure $\rho_\text ic^2$, where $c = \sqrt{2k_BT/m_p} = 12.8\unit{km/s}$ is the isothermal sound speed inside,

$$
\frac{\dd R}{\dd t} = c\sqrt{\frac{n_\text i}{n}} = c\left(\frac{R_\text S}{R}\right)^{3/4}.
$$

Separating variables, $R^{3/4}\dd R = cR_\text S^{3/4}\dd t$, and integrating from $R_\text S$ at $t = 0$,

$$
R = R_\text S\left(1+\frac{7ct}{4R_\text S}\right)^{4/7}.
$$

For our example $R = 10.6\unit{pc}$ after one million years. The density inside has dropped to $16\unit{cm^{-3}}$ while the ionized mass has grown sixfold. Balance with the outer pressure would come only at $R\approx200^{2/3}R_\text S = 34\,R_\text S$, which the bubble has no time to reach: its star lives a few million years.

## Checks, mistakes and limits

- **Limits of $R_\text S$.** $Q\to0$ gives no bubble. For $n\to0$ the radius diverges: in a finite cloud the photons then escape, and the region is *density-bounded*.
- **The edge is not where starlight ends.** Visible light goes straight through. The edge is where ionizing photons run out.
- **Not "hot gas glowing like coal".** The light is in lines, produced by recombinations and collisions in a very thin gas, not blackbody radiation.
- **"H II" is not a molecule.** $\mathrm{H_2}$ is molecular hydrogen; HII is bare protons with their electrons.
- **Real regions are not spheres.** Clouds are lumpy, and gas streams out where the bubble breaks through a side. Dust absorbs part of $Q$ and shrinks the region. Helium, winds and radiation pressure are also left out here.
- **Range.** Observed regions go from about a light-year and over a million particles per cubic centimetre to hundreds of light-years and a few per cubic centimetre. The Tarantula Nebula, about $200\unit{pc}$ wide, is fed by a whole cluster.

## Connections

HII regions are the overpressured entry in the table of [interstellar phases](interstellar-medium-phases.md). They form where *molecular clouds* have made massive stars, and by dispersing the cloud they limit further *star formation*. Their lines are read with *astronomical spectroscopy*, and the ratio of H$\alpha$ to H$\beta$ measures *interstellar dust and extinction*.
