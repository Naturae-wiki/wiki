---
id: cosmology/thermal-history/recombination
title: Recombination
summary: The formation of neutral hydrogen about 380,000 years after the Big Bang that made the universe transparent.
prerequisites: [cosmology/thermal-history/early-universe-thermodynamics]
tags: [cosmology, thermal-history, saha-equation, ionization, photon-decoupling, last-scattering]
aliases: [ricombinazione, ricombinazione cosmologica]
references:
  - title: Recombination (cosmology)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Recombination_(cosmology)
    license: CC-BY-SA-4.0
    note: Checked the time (about 378,000 years) and redshift near 1100, the three-level atom of Peebles and Zel'dovich (1968), the 8.22 per second two-photon rate, 90 percent neutral at 1070, helium stages.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For its first few hundred thousand years the universe was a glowing fog. Hydrogen was split into protons and free electrons, and light could not travel far without scattering off an electron. As space expanded and cooled, electrons and protons bound together into neutral atoms, which hardly touch visible or infrared light. Within a fairly short time the fog lifted, and the light that had been trapped set out on the journey that ends in our microwave receivers. This is **recombination**. The name is historical and slightly wrong: electrons and protons had never been combined before.

## The puzzle: why so late?

Removing the electron from a hydrogen atom takes $B = 13.6\unit{eV}$. Setting $k_BT = B$ gives $T \approx 1.6\times10^5\unit{K}$, so one might expect atoms to form there. In fact they form at $3000$ to $4000\unit{K}$, some forty to fifty times colder.

The reason is that matter is extremely dilute compared with what it could be. There are about $1.6\times10^9$ photons for every proton or neutron, and an electron set free has an enormous number of quantum states to choose from, while the bound state is just one. At each temperature, the balance is between energy, which favours the atom, and the number of available states, which favours freedom. Energy wins only when the Boltzmann factor $e^{B/k_BT}$ is larger than the number of free states per particle, and that number is about $10^{18}$.

## The Saha equation

Let $n_e$, $n_p$ and $n_\text{H}$ be the number densities of free electrons, free protons and neutral atoms, in $\mathrm{m^{-3}}$. Define $n = n_p + n_\text{H}$, the density of hydrogen nuclei, and the **ionisation fraction** $x_e = n_e/n$. Helium is already neutral by this time, so charge neutrality gives $n_e = n_p$.

In equilibrium, the reaction $p + e^- \leftrightarrow \text{H} + \gamma$ balances the [chemical potentials](../../thermodynamics/open-and-chemical-systems/chemical-potential.md). Photons are freely created, so theirs is zero, and $\mu_p + \mu_e = \mu_\text{H}$. For a dilute gas of particles of mass $m_i$ much heavier than $k_BT/c^2$, adding the Boltzmann factors of all momentum states gives

$$
n_i = g_i\left(\frac{m_ik_BT}{2\pi\hbar^2}\right)^{3/2}\exp\left(\frac{\mu_i - m_ic^2}{k_BT}\right),
$$

where $g_i$ counts spin states: $g_e = g_p = 2$, and $g_\text{H} = 4$ for the ground state. Form the ratio $n_en_p/n_\text{H}$. The chemical potentials cancel, $g_eg_p/g_\text{H} = 1$, and the rest energies leave $(m_p + m_e - m_\text{H})c^2 = B$. In the prefactor $m_p \approx m_\text{H}$, so only the electron mass survives:

$$
\frac{n_en_p}{n_\text{H}} = \left(\frac{m_ek_BT}{2\pi\hbar^2}\right)^{3/2}e^{-B/k_BT}.
$$

Inserting $n_e = n_p = x_en$ and $n_\text{H} = (1 - x_e)n$ gives the **Saha equation**:

$$
\frac{x_e^2}{1 - x_e} = \frac1n\left(\frac{m_ek_BT}{2\pi\hbar^2}\right)^{3/2}e^{-B/k_BT} \equiv s(T).
$$

The factor in front of the exponential is the number of free states per particle. The equation is a quadratic for $x_e$, with positive root $x_e = 2/\left(1 + \sqrt{1 + 4/s}\right)$.

## Worked example: when equilibrium would do it

Temperature and density follow from the redshift $z$, defined by $1 + z = a_0/a$, where $a$ is the scale factor and $a_0$ its present value: $T = 2.7255\,(1 + z)\unit{K}$ and $n = 0.19\,(1 + z)^3\unit{m^{-3}}$, using the measured density of ordinary matter, three quarters of it hydrogen by mass.

Try $z = 1369$, that is $T = 3734\unit{K}$. Then $n = 4.9\times10^8\unit{m^{-3}}$ and $(m_ek_BT/2\pi\hbar^2)^{3/2} = 5.5\times10^{26}\unit{m^{-3}}$, so there are $1.1\times10^{18}$ states per hydrogen nucleus. The exponent is $B/k_BT = 42.3$, and $s = 1.1\times10^{18}\times e^{-42.3} = 0.50$. The Saha equation is satisfied by $x_e = \frac12$: half the hydrogen is neutral, at $k_BT = 0.32\unit{eV} \approx B/42$.

The change is steep. Equilibrium gives $x_e = 0.9$ at $4010\unit{K}$, $0.1$ at $3420\unit{K}$ and $0.01$ at $3090\unit{K}$.

## Why the real process is slower

Equilibrium requires the reactions to be fast, and one step is not. When an electron falls directly to the ground state, it emits a photon of at least $13.6\unit{eV}$, which soon ionises another atom. Nothing is gained. Successful recombination goes through excited states, and from the first excited level, $n = 2$, there are two ways down.

- **The Lyman-alpha line.** The jump $2p \to 1s$ emits a $10.2\unit{eV}$ photon. It is quickly absorbed by another atom, which it lifts back to $n = 2$, where the abundant weaker photons can ionise it. Progress occurs only when expansion redshifts the photon out of the line before it is caught.
- **Two photons.** The jump $2s \to 1s$ can emit two photons sharing the $10.2\unit{eV}$. Neither can excite an atom from the ground state, so the atom stays neutral. But this is a rare process, with a rate of only $8.22\unit{s^{-1}}$ for each atom in the $2s$ state.

This bottleneck was worked out in 1968 by Peebles and, independently, by Zel'dovich and collaborators. They treated hydrogen as an *effective three-level atom*: ground state, $n = 2$, and ionised. In symbols,

$$
\frac{\dd x_e}{\dd t} = -C\left[\alpha\,n\,x_e^2 - \beta\,(1 - x_e)\,e^{-3B/4k_BT}\right].
$$

Here $\alpha$ ($\mathrm{m^3/s}$) is the coefficient for recombination to excited states, $\beta$ ($\mathrm{s^{-1}}$) the rate of ionisation from $n = 2$, and $C$ the probability that an atom in $n = 2$ reaches the ground state before being ionised again. With $C = 1$ the reactions would keep close to Saha. Numerically, $C$ is only about $0.002$ at $z = 1400$ and $0.02$ at $z = 1100$.

![Left: free electrons per hydrogen nucleus against redshift, on a logarithmic scale. Equilibrium (dashed) would empty the universe of free electrons quickly; with the real rates (solid) the fall is delayed and levels off. Right: probability that a photon we receive last scattered at a given redshift. It peaks near 1080, and the shaded band marks where it exceeds half its maximum](../../../figures/cosmology/thermal-history/recombination-history.svg)

Integrating this equation gives the solid curve. Half the hydrogen is neutral at $z \approx 1270$, and $90\%$ at $z \approx 1060$, where Saha predicts almost complete neutrality. At late times the electrons are so sparse that they rarely meet a proton, and recombination stops. A few electrons for every ten thousand hydrogen nuclei remain free. They later helped the first molecules to form.

## When the light was released

A photon scatters off free electrons at the rate $\Gamma = n_e\sigma_\text{T}c$, with $\sigma_\text{T} = 6.65\times10^{-29}\unit{m^2}$ the Thomson cross-section. As for any species, compare it with the expansion rate $H$.

At $z = 1100$, $n = 2.5\times10^8\unit{m^{-3}}$. If all the hydrogen were still ionised, the mean free path would be $1/(n\sigma_\text{T}) = 5.9\times10^{19}\unit{m}$, about $6000$ light-years. This is only a hundredth of the distance $c/H$ that light covers in an expansion time, so the universe would be opaque. With the actual $x_e = 0.15$ the ratio $\Gamma/H$ is still $14$, but it falls to $4$ at $z = 1000$ and to $1$ at $z \approx 900$.

Most photons had their last collision before that. The right panel shows the probability per unit redshift that a photon seen today last scattered at $z$. It peaks at $z \approx 1080$, when $T \approx 2945\unit{K}$, and exceeds half its maximum between about $970$ and $1170$. Integrating the Friedmann equation with matter and radiation gives an age of about $370\,000$ years at $z = 1090$. The *surface of last scattering* we see is therefore a shell of finite thickness.

## Checks and limits

- **Dimensions.** $m_ek_BT/\hbar^2$ has units $\mathrm{kg\,J/(J\,s)^2 = m^{-2}}$, and its power $\frac32$ is $\mathrm{m^{-3}}$, a number density. So $s$ is a pure number.
- **Hot limit.** As $T \to \infty$, $s \to \infty$ and $x_e \to 1$; as $T \to 0$, $x_e \approx \sqrt s \to 0$.
- **Dependence on density.** A denser universe has a smaller $s$ and recombines earlier, but only logarithmically: ten times the density shifts $T$ by a few per cent.
- **Accuracy.** The three-level model errs by up to about ten per cent. Modern calculations follow many levels and reach about $0.1\%$.
- **Helium.** It holds its electrons more tightly and recombines earlier, in two stages near $z = 6000$ and $z = 2000$.

## Common mistakes

- **Using $k_BT = 13.6\unit{eV}$.** This ignores the vast number of free states per particle.
- **Equating recombination with decoupling.** Atoms form over a range of redshifts; photons decouple when the few remaining electrons no longer scatter them. The two are close in time but distinct.
- **Thinking most photons came from forming atoms.** Recombination released only a few photons per atom, against a billion already present. The background is the old thermal radiation, set free.
- **Imagining a flash at one place.** It happened everywhere. We see light from the shell whose distance matches the travel time.

## Connections

The page builds on [early universe thermodynamics](early-universe-thermodynamics.md): the cooling law, equilibrium, and the comparison of $\Gamma$ with $H$, used there for neutrinos. The Saha equation is a case of [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md), and also gives the ionisation of gas in stars. The released light is the *cosmic microwave background*. Its small temperature variations record the state of the plasma at last scattering, and with the pressure of light gone, ordinary matter could begin to fall into the clumps that became galaxies.
