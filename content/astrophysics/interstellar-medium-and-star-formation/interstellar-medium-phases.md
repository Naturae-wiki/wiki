---
id: astrophysics/interstellar-medium-and-star-formation/interstellar-medium-phases
title: "Phases of the interstellar medium"
summary: "The coexisting cold, warm and hot gas phases and dust that fill the space between stars."
prerequisites: []
tags: [astrophysics, interstellar-medium, gas-phases, thermal-equilibrium, dust]
aliases: [mezzo interstellare, fasi del mezzo interstellare, materia interstellare]
references:
  - title: "Interstellar medium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Interstellar_medium"
    license: "CC-BY-SA-4.0"
    note: "Table of components (volume fractions, scale heights, temperatures, densities, tracers); composition; two- and three-phase models; heating and cooling processes."
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
---
The space between the stars of a galaxy is not empty. It holds a very thin mixture of gas and solid grains, the **interstellar medium** (ISM), out of which stars form and into which they return matter when they die. What makes the ISM remarkable is that it is not one uniform gas. It is found in a few distinct **phases**: cold dense clouds, warm diffuse gas and a very hot, extremely thin gas, with temperatures from about $10\unit{K}$ to more than $10^6\unit{K}$ and densities that differ by ten orders of magnitude. The picture to keep in mind is a foam: small cold clumps holding much of the matter, embedded in warm gas, all of it threaded by hot bubbles that fill a large part of the volume. This page describes the phases, explains why the gas settles into separate phases instead of a continuous range of states, and shows that most of them share roughly the same pressure.

## What the medium is made of

By number of atoms, interstellar gas is about $91\%$ hydrogen and $8.9\%$ helium, with about $0.1\%$ of heavier elements; by mass this is roughly $70\%$ hydrogen, $28\%$ helium and $1.5\%$ heavier elements. About $99\%$ of the mass of the ISM is gas. The remaining $1\%$ is **dust**: small solid grains built from the heavier elements. Dust matters far more than its mass suggests, because it absorbs and scatters starlight, heats the gas (see below) and offers the surfaces on which hydrogen atoms meet and form molecules.

The gas is described by three quantities:

- the **particle density** $n$, the number of free particles (atoms, molecules, ions and electrons) per unit volume. Astronomers quote it in $\mathrm{cm^{-3}}$; $1\unit{cm^{-3}} = 10^{6}\unit{m^{-3}}$;
- the temperature $T$ in kelvin;
- the state of hydrogen: **molecular** ($\mathrm{H_2}$), **neutral atomic** (written H I) or **ionized** (H II, free protons and electrons, a [plasma](../../plasma-physics/basic-concepts/plasma-state.md)).

Even the densest interstellar gas is a far better vacuum than any laboratory can produce. Air at sea level has $n = p/(k_\text{B}T) = 101325\unit{Pa} / (1.381\times10^{-23}\unit{J/K} \times 288\unit{K}) \approx 2.5\times10^{25}\unit{m^{-3}} = 2.5\times10^{19}\unit{cm^{-3}}$, whereas the average over the disc of our Galaxy is of order one atom per cubic centimetre.

## The phases

The table lists the components usually distinguished in the Milky Way, with typical values; the ranges are approximate and the boundaries are not sharp.

| Phase | Hydrogen | $T$ (K) | $n$ ($\mathrm{cm^{-3}}$) | Share of volume | Main tracer |
|---|---|---|---|---|---|
| Molecular clouds | $\mathrm{H_2}$ | $10$ to $20$ | $10^{2}$ to $10^{6}$ | below $1\%$ | molecular lines (radio, infrared) |
| Cold neutral medium | H I | $50$ to $100$ | $20$ to $50$ | $1$ to $5\%$ | $21\unit{cm}$ line in absorption |
| Warm neutral medium | H I | $6000$ to $10^{4}$ | $0.2$ to $0.5$ | $10$ to $20\%$ | $21\unit{cm}$ line in emission |
| Warm ionized medium | H II | about $8000$ | $0.2$ to $0.5$ | $20$ to $50\%$ | H$\alpha$ emission, pulsar dispersion |
| H II regions | H II | about $8000$ | $10^{2}$ to $10^{4}$ | below $1\%$ | H$\alpha$, radio recombination lines |
| Hot ionized medium | H II | $10^{6}$ to $10^{7}$ | $10^{-4}$ to $10^{-2}$ | $30$ to $70\%$ | X-ray emission, ultraviolet absorption lines |

Two of the entries are not diffuse phases in the same sense as the others. **Molecular clouds** are dense, cold condensations held together by their own gravity; they are where stars form. **H II regions** are the bubbles of gas around young massive stars, ionized by the stars' ultraviolet light: a photon can ionize a hydrogen atom if its energy exceeds $13.6\unit{eV}$, that is if its wavelength is shorter than $hc/(13.6\unit{eV}) \approx 91\unit{nm}$. The other four phases fill the bulk of the galactic disc. The cold phases are confined to a thin layer about the galactic plane (a thickness scale of order $100\unit{pc}$, where $1\unit{pc} \approx 3.086\times10^{16}\unit{m}$), while the hot gas reaches heights of a few thousand parsecs.

![The phases of the interstellar medium in the plane of particle density $n$ and temperature $T$, both on logarithmic scales. Each box spans the typical range of one phase. The dashed line is a line of constant thermal pressure, $nT = 3000\unit{K\,cm^{-3}}$: the diffuse phases lie along it, while H II regions lie far above it and molecular clouds, except the least dense, lie above it.](../../../figures/astrophysics/interstellar-medium-and-star-formation/ism-phases-density-temperature.svg)

## Pressure balance

The gas is so dilute that it obeys the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) in the form

$$
p = n\,k_\text{B}\,T ,
$$

with $p$ the thermal pressure in $\mathrm{Pa}$, $n$ in $\mathrm{m^{-3}}$ and $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$ the Boltzmann constant. **Dimensional check:** $\mathrm{m^{-3}} \times \mathrm{J/K} \times \mathrm{K} = \mathrm{J/m^3} = \mathrm{N/m^2} = \mathrm{Pa}$. Because $k_\text{B}$ is a constant, astronomers quote the pressure simply as the product $p/k_\text{B} = nT$, in $\mathrm{K\,cm^{-3}}$.

Two parcels of gas in contact can sit side by side only if their pressures are equal: otherwise the one at higher pressure expands and compresses the other, at about the speed of sound, until the pressures match. Phases that coexist for a long time must therefore satisfy

$$
n_1 T_1 = n_2 T_2 ,
$$

so that a phase a hundred times hotter is a hundred times less dense. On the logarithmic axes of the figure this condition is a straight line of slope $-1$.

**Worked example.** Take mid-range values from the table.

- Cold neutral medium: $nT = 30 \times 80 = 2400\unit{K\,cm^{-3}}$.
- Warm neutral medium: $nT = 0.4 \times 8000 = 3200\unit{K\,cm^{-3}}$.
- Hot ionized medium: $nT = 3\times10^{-3} \times 10^{6} = 3000\unit{K\,cm^{-3}}$.

Temperatures that differ by a factor $10^4$ give pressures that agree within the uncertainty of the input numbers. In SI units, $nT = 3000\unit{K\,cm^{-3}} = 3\times10^{9}\unit{K\,m^{-3}}$ corresponds to $p = 3\times10^{9} \times 1.381\times10^{-23} \approx 4\times10^{-14}\unit{Pa}$, about $4\times10^{-19}$ of atmospheric pressure.

The same arithmetic shows which components are *not* in balance. An H II region with $10^{2}$ ions and as many electrons per $\mathrm{cm^{3}}$ at $8000\unit{K}$ has $nT = 2\times10^{2} \times 8000 = 1.6\times10^{6}\unit{K\,cm^{-3}}$, about $500$ times the ambient value: it must expand into its surroundings. A molecular cloud with $n = 10^{3}\unit{cm^{-3}}$ at $15\unit{K}$ has $nT = 1.5\times10^{4}\unit{K\,cm^{-3}}$, five times the ambient value: it is not confined by the surrounding gas, and is held together by gravity.

**Volume is not mass.** The amount of matter in a phase is proportional to its share of the volume times its density. With mid-range values, the hot phase gives $0.5 \times 3\times10^{-3} = 1.5\times10^{-3}$ and the cold neutral medium $0.03 \times 30 = 0.9$ (in particles per $\mathrm{cm^{3}}$ of galactic disc). The hot gas fills half the volume and holds several hundred times less matter than cold clouds that occupy a few per cent of it. As a scale: with $1.4$ hydrogen masses per hydrogen atom (to count the helium), a cubic parsec of cold neutral gas at $30$ atoms per $\mathrm{cm^3}$ has a mass $30\times10^{6}\unit{m^{-3}} \times 1.4 \times 1.67\times10^{-27}\unit{kg} \times (3.086\times10^{16}\unit{m})^3 \approx 2.1\times10^{30}\unit{kg}$, about one solar mass.

## Why separate phases: thermal balance

Pressure balance says which pairs $(n, T)$ can coexist, not which ones occur. That is decided by the energy budget of the gas.

**Heating.** Diffuse gas is heated mainly by starlight acting on dust: an ultraviolet photon ejects an electron from a grain, and the electron shares its kinetic energy with the gas (photoelectric heating). Cosmic rays, X-rays and photoionization also contribute. In all these processes each atom or grain is heated by an external agent, so the heating rate per unit volume is proportional to the density: $n\,\Gamma$, with $\Gamma$ the energy gained per particle per unit time ($\mathrm{W}$).

**Cooling.** The gas cools by radiating. A collision between two particles excites an atom or ion, which then emits a photon that escapes. Collisions involve two particles, so the cooling rate per unit volume is proportional to the density squared: $n^2\Lambda(T)$, where the **cooling function** $\Lambda(T)$ ($\mathrm{W\,m^3}$) says how efficiently collisions at temperature $T$ produce photons. $\Lambda$ rises steeply at the temperatures where a new transition becomes excitable: near $100\unit{K}$ for the far-infrared lines of carbon and oxygen, and near $10^4\unit{K}$ for the Lyman-$\alpha$ line of hydrogen. In between it varies slowly.

**Equilibrium.** Gas keeps a steady temperature when gains equal losses:

$$
n\,\Gamma = n^2 \Lambda(T) \quad\Longrightarrow\quad n = \frac{\Gamma}{\Lambda(T)}, \qquad \frac{p}{k_\text{B}} = nT = \frac{\Gamma\,T}{\Lambda(T)} .
$$

For each temperature there is one equilibrium density and one equilibrium pressure.

**Stability.** Not every equilibrium survives. Consider gas at fixed pressure $p$ (the surroundings enforce it), so that $n = p/(k_\text{B}T)$. The net energy loss per particle is

$$
\mathcal{L}(T) = n\Lambda(T) - \Gamma = \frac{p}{k_\text{B}}\,\frac{\Lambda(T)}{T} - \Gamma ,
$$

and $\mathcal{L} = 0$ at equilibrium. Let the gas become slightly cooler than its equilibrium temperature. If $\mathcal{L}$ becomes negative (net heating) the gas warms back up and the equilibrium is stable; if $\mathcal{L}$ becomes positive, the gas cools further, contracts, cools still faster, and runs away. Stability therefore requires $\mathcal{L}$ to increase with $T$:

$$
\frac{\dd}{\dd T}\!\left(\frac{\Lambda}{T}\right) > 0 \quad\Longleftrightarrow\quad \frac{\dd \ln \Lambda}{\dd \ln T} > 1 .
$$

Equilibrium is stable only where the cooling function rises faster than $T$ itself. That holds on the two steep rises of $\Lambda$, near $100\unit{K}$ and near $10^4\unit{K}$, and fails in between. Gas at a few hundred or a few thousand kelvin is **thermally unstable**: it either cools and condenses into cold clouds or heats and expands into warm gas. This is the two-phase model of Field, Goldsmith and Habing (1969): one and the same pressure supports a cold dense phase and a warm diffuse phase, and nothing lasting in between.

**Check.** If $\Lambda$ did not depend on temperature the criterion would fail everywhere: compressing the gas at constant pressure would always raise the losses ($\propto n^2$) more than the gains ($\propto n$). Phases exist because cooling has thresholds.

**The hot phase** has a different origin. Supernova explosions drive shock waves that heat gas to about $10^6\unit{K}$; at such low density ($n^2$ is tiny) this gas takes a very long time to cool, and the bubbles overlap into a network. Adding this component, McKee and Ostriker (1977) arrived at the three-phase picture of the table.

## Common mistakes and limits

- **"Hot" does not mean "full of heat".** The hot phase has a temperature of a million kelvin and a negligible energy content per unit volume: its thermal energy density, $\tfrac{3}{2}p \approx 6\times10^{-14}\unit{J/m^3}$, is the same as that of the other diffuse phases, because the pressure is the same.
- **Phases here are not [thermodynamic phases](../../thermodynamics/thermodynamic-phase-transitions/phases-of-matter.md)** in the strict sense. All of them are dilute gases (or plasmas). They are distinct steady states of a system that is constantly heated and cooled, not equilibrium states of a closed system.
- **The largest volume is not the largest mass**, as computed above.
- **Thermal pressure is not the whole story.** Magnetic fields, turbulent motions and cosmic rays exert pressures comparable to or larger than the thermal one, and the medium is stirred continually, so a real map shows gas at intermediate temperatures too. The phases are a useful first approximation, not a strict classification.
- **Units.** Densities here are in $\mathrm{cm^{-3}}$; forgetting the factor $10^6$ when converting to SI is the most frequent numerical error.

## Connections

The page uses the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) and, for the ionized phases, the idea of a [plasma](../../plasma-physics/basic-concepts/plasma-state.md). Three later pages each take one component further. *H II regions* treats the overpressured ionized bubbles around massive stars and how far the ionizing photons reach. *Interstellar dust and extinction* treats the grains: how they dim and redden starlight and how that is measured. *Molecular clouds* treats the cold, self-gravitating component in which pressure no longer balances the surroundings and gravity can win, which leads to star formation.
