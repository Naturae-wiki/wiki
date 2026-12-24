---
id: physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield
title: "Photochemical laws and quantum yield"
summary: "Only absorbed light can cause a photochemical change, one photon excites one molecule, and the quantum yield counts what follows."
prerequisites: [physical-chemistry/chemical-kinetics/rate-of-reaction]
tags: [photochemistry, quantum-yield, photon, light-absorption, actinometry]
aliases: ["Leggi della fotochimica", "Resa quantica", "Legge di Stark-Einstein"]
references:
  - title: "Quantum yield"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quantum_yield"
    license: "CC-BY-SA-4.0"
    note: "Definition as events per absorbed photon, values above 1 for chain reactions, up to a million HCl molecules per photon of blue light in hydrogen and chlorine."
  - title: "Chemistry 2e, Electromagnetic Energy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68729/index.cnxml"
    license: "CC-BY-4.0"
    note: "Photon energy from frequency and wavelength; intensity as the number of photons arriving per unit time."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond energies of O2, Cl2 and I2 used for the threshold wavelengths."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A mixture of hydrogen and chlorine can be kept in the dark for a long time, yet blue light can make it react explosively. In most reactions the energy to get over the barrier comes from random collisions, and heating the mixture raises the energy of every molecule a little. In a photochemical reaction the energy comes in large portions, one photon at a time, and each portion goes to one molecule. The rest of the sample stays cold.

This changes how the reaction must be counted. The natural question is no longer only "how fast?", but "how many molecules react for each photon taken in?". The answer is a number called the **quantum yield**. Two simple laws tell us how to count the photons, and the quantum yield then says what the molecules do with them.

## The energy a photon delivers

Light of wavelength $\lambda$ consists of photons, each of energy

$$
E_\text{photon} = h\nu = \frac{hc}{\lambda}
$$

where $\nu$ is the frequency, $h = 6.626\times10^{-34}\unit{J\,s}$ the Planck constant and $c = 2.998\times10^{8}\unit{m/s}$ the speed of light. Chemists compare this with energies per mole, so multiply by the Avogadro constant $N_\text{A}$:

$$
E_\text{m} = \frac{N_\text{A}hc}{\lambda} = \frac{1.196\times10^{5}\unit{kJ\,nm/mol}}{\lambda}
$$

One mole of photons is sometimes called an *einstein*. At $700\unit{nm}$ (red) it carries $171\unit{kJ}$, at $400\unit{nm}$ (violet) $299\unit{kJ}$, and at $254\unit{nm}$ in the ultraviolet $471\unit{kJ}$. These are the sizes of bond energies. The thermal energy $RT$ at room temperature is only $2.5\unit{kJ/mol}$, so visible light can do things that room-temperature collisions practically never do.

![Left: energy of one mole of photons against wavelength; dashed lines mark the longest wavelengths whose photons carry the bond energies of oxygen, chlorine and iodine molecules. Right: fraction of the light absorbed by a sample against its absorbance (solid), with the straight-line approximation valid for weak absorption (dashed).](../../../figures/physical-chemistry/photochemistry/photon-energy-and-absorbed-fraction.svg)

Breaking the bond of $\mathrm{Cl_2}$ takes $243\unit{kJ/mol}$, so a single photon can do it only if $\lambda \le 1.196\times10^{5}/243 = 492\unit{nm}$. This agrees with the observation that blue light starts the reaction with hydrogen. Red light of any brightness, in ordinary conditions, does not: more photons per second are not more energy per photon.

## The two laws

**First law (Grotthuss and Draper).** *Only light that is absorbed can cause a photochemical change.* Light that passes through or is reflected has no effect. A photon with enough energy is therefore not sufficient: the molecule must also have an absorption band at that wavelength. A thin layer of water is almost perfectly transparent to visible light, which therefore passes through without changing it.

**Second law (Stark and Einstein).** *Each absorbed photon excites one molecule.* The primary act is

$$
\mathrm{A} + h\nu \rightarrow \mathrm{A^*}
$$

where $\mathrm{A^*}$ is A in an electronically excited state. If $n_\text{ph}$ moles of photons are absorbed, $n_\text{ph}$ moles of $\mathrm{A^*}$ are formed. The law speaks of excitation, not of reaction: the excited molecule may well return to A without any chemical change.

The second law belongs to ordinary light sources. In the focus of a strong pulsed laser a molecule can take up two photons at once, or absorb a second one before it has relaxed.

## How many photons are absorbed

Let a beam deliver $q_0$ moles of photons per second to a sample. If its power is $P$ in watts and it has a single wavelength, $q_0 = P/E_\text{m}$. The **absorbance** $A$ of the sample at that wavelength is defined by the transmitted flow $q$:

$$
A = \log_{10}\frac{q_0}{q}
\qquad\Rightarrow\qquad
q_\text{abs} = q_0 - q = q_0\left(1-10^{-A}\right)
$$

neglecting reflection. Divided by the volume $V$ of the sample, this gives the **rate of light absorption**

$$
I_\text{a} = \frac{q_0}{V}\left(1-10^{-A}\right)
$$

in $\mathrm{mol\,L^{-1}\,s^{-1}}$, the same unit as a [rate of reaction](../chemical-kinetics/rate-of-reaction.md). By the second law, $I_\text{a}$ is the rate at which excited molecules are formed, averaged over the sample.

Two limits matter, and the right panel of the figure shows them. For small $A$, write $10^{-A} = e^{-A\ln10}\approx 1-A\ln10$, so $I_\text{a}\approx 2.303\,A\,q_0/V$. The absorbance is proportional to the concentration of A (the *Beer-Lambert law*), so the excitation is first order in A. For $A$ above about $2$, more than $99\%$ of the light is caught, and $I_\text{a}\approx q_0/V$ no longer depends on the concentration: the excitation is of order zero. The rate is limited by the lamp.

## Quantum yield

The **quantum yield** $\Phi$ of any event is

$$
\Phi = \frac{\text{amount of the event (mol)}}{\text{amount of photons absorbed (mol)}}
= \frac{\text{rate of the event}}{I_\text{a}}
$$

It is a dimensionless number. The event must be named: disappearance of A, formation of a given product, emission of light. The denominator contains absorbed photons, not photons that hit the sample.

**Primary processes.** Suppose $\mathrm{A^*}$ has several ways to disappear, each a first-order step with its own constant $k_i$ in $\mathrm{s^{-1}}$: turning into product P ($k_\text{r}$), emitting light, or losing its energy as heat. The balance of $\mathrm{A^*}$ is

$$
\frac{\dd[\mathrm{A^*}]}{\dd t} = I_\text{a} - \sum_i k_i\,[\mathrm{A^*}]
$$

Excited molecules usually live so briefly that under steady light their concentration quickly becomes constant. Then the left side is zero and $[\mathrm{A^*}] = I_\text{a}/\sum_i k_i$. The product forms at the rate $k_\text{r}[\mathrm{A^*}]$, so its primary quantum yield is

$$
\phi_\text{r} = \frac{k_\text{r}[\mathrm{A^*}]}{I_\text{a}} = \frac{k_\text{r}}{\sum_i k_i}
$$

A quantum yield is thus the result of a race. With $k_\text{r} = 2\times10^{8}\unit{s^{-1}}$ against $8\times10^{8}\unit{s^{-1}}$ for all the other paths together, $\phi_\text{r} = 0.20$: a reaction with a very large rate constant still loses four times out of five. Summing the same formula over all paths gives

$$
\sum_i \phi_i = 1
$$

which is the second law again: every excited molecule has exactly one fate.

**Overall yields.** The primary product may react further in the dark, and then $\Phi$ can exceed $1$. For gaseous hydrogen iodide consider the steps

$$
\begin{aligned}
&\mathrm{HI} + h\nu \rightarrow \mathrm{H + I}\\
&\mathrm{H + HI \rightarrow H_2 + I}\\
&\mathrm{I + I + M \rightarrow I_2 + M}
\end{aligned}
$$

where M is any molecule that carries away the energy released. One photon destroys two HI molecules and gives one $\mathrm{H_2}$ and one $\mathrm{I_2}$, so $\Phi(\mathrm{HI}) = 2$ while $\Phi(\mathrm{H_2}) = 1$. The energy balance is not violated, because the photon only has to pay for the first step.

In a *chain reaction* the radicals regenerate themselves many times. A photon that splits $\mathrm{Cl_2}$ in a mixture with hydrogen can lead to as many as $10^6$ molecules of HCl. Here $\Phi$ measures mainly the length of the chain.

## Worked example: measuring a quantum yield

A compound E turns into its isomer Z under light of $365\unit{nm}$. The lamp sends $P = 12.0\unit{mW}$ into $5.00\unit{mL}$ of a $0.0200\unit{mol/L}$ solution, with $A = 0.70$ at that wavelength. After $600\unit{s}$ analysis finds $3.3\unit{\mu mol}$ of Z. (All data are invented for the exercise.)

1. **Energy per mole of photons:** $E_\text{m} = 1.196\times10^{5}/365 = 327.7\unit{kJ/mol}$.
2. **Photons arriving:** $q_0 = \dfrac{0.0120\unit{J/s}}{3.277\times10^{5}\unit{J/mol}} = 3.66\times10^{-8}\unit{mol/s}$.
3. **Fraction absorbed:** $1-10^{-0.70} = 0.800$, so $q_\text{abs} = 2.93\times10^{-8}\unit{mol/s}$.
4. **Photons absorbed in** $600\unit{s}$: $1.76\times10^{-5}\unit{mol} = 17.6\unit{\mu mol}$.
5. **Quantum yield:** $\Phi = 3.3/17.6 = 0.19$.

About one excited molecule in five becomes Z. Using all the incident photons, without step 3, would have given $0.15$, a wrong value that depends on the thickness of the cell.

*Check.* The solution holds $100\unit{\mu mol}$ of E, so only $3.3\%$ has reacted. This is important: if much Z were present it would absorb part of the light, and some of it would turn back into E.

The lamp power is the most uncertain number here. For this reason chemists often replace it with an **actinometer**: a solution whose quantum yield is already known is exposed in the same place, and the amount that reacts counts the photons.

## Common mistakes and limits

- **Confusing quantum yield with chemical yield.** With $\Phi = 0.01$ a reaction can still convert all of the reactant into one product; it only needs a hundred photons per molecule. Conversely, a primary step with $\phi = 1$ can be followed by losses.
- **Adding overall yields to one.** The sum rule holds for the primary processes, not after secondary reactions.
- **Reading a high quantum yield as high speed.** The rate is $\Phi I_\text{a}$: under a weak lamp even an efficient reaction is slow.
- **Taking the bond energy as the only condition.** The wavelength limit is necessary for direct breaking by one photon, but the molecule must also absorb there, and the excited state must lead to dissociation.
- **Assuming that $\Phi$ is a constant of the molecule.** It depends on solvent, temperature, dissolved oxygen and sometimes on the wavelength, because each changes the race between the paths.

The primary step usually depends little on temperature, because the photon has already supplied the energy. Secondary steps are ordinary reactions, with their own barriers.

## Connections

The page uses the [rate of reaction](../chemical-kinetics/rate-of-reaction.md) and compares it with a rate of light absorption. What an excited molecule does before it reacts, and how long it lives, is the subject of *fluorescence and phosphorescence*; the competition of rate constants met here returns there and in *excited-state quenching*. The dependence of absorbance on concentration belongs to the *Beer-Lambert law*. Photochemical steps started by sunlight control *stratospheric ozone*, and in *photosynthesis* the quantum yield tells how well a leaf uses the photons it absorbs.
