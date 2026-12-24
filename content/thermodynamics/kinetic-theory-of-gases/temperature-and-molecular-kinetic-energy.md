---
id: thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy
title: "Temperature and molecular kinetic energy"
summary: "The mean translational kinetic energy (3/2) k T and the root-mean-square speed."
prerequisites: [thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion]
tags: [kinetic-theory, temperature]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Pressure, volume, and temperature\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.1 \"Temperature and Thermal Energy\": temperature and average kinetic energy."
aliases: [temperatura ed energia cinetica molecolare, interpretazione cinetica della temperatura]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A thermometer reads a number; what does the number measure? For a gas the answer is mechanical and simple: absolute temperature measures the average kinetic energy with which the molecules fly about. Hot air is air whose molecules move faster. The picture has one surprise. In a mixture of light and heavy molecules it is the average *energy* that is shared equally, not the speed, so the light ones dart while the heavy ones amble. This page derives the relation, works out typical speeds, and shows why collisions make the energies equal.

## Derivation

Two independent results describe the same quantity $pV$ for $N$ molecules of an ideal gas.

- **Mechanics.** Adding up the impacts on the walls ([pressure from molecular motion](pressure-from-molecular-motion.md)) gives $pV = \frac23N\langle\frac12mv^2\rangle$, where $m$ is the mass of a molecule, $v$ its speed, and the brackets mean an average over all molecules.
- **Experiment.** The [ideal gas law](../temperature-and-heat/ideal-gas-law.md) says $pV = Nk_\text{B}T$, with $T$ the absolute temperature in kelvins and $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$ Boltzmann's constant.

Equating the right-hand sides, $N$ cancels, and multiplying by $\frac32$ leaves

$$
\left\langle\tfrac12mv^2\right\rangle = \tfrac32k_\text{B}T .
$$

**The mean translational kinetic energy of a molecule is proportional to the absolute temperature, and depends on nothing else**: not on the pressure, nor on the mass or the kind of molecule. The word *translational* matters. The formula counts the motion of the molecule as a whole, not its rotation or internal vibration. Boltzmann's constant is the conversion factor between two ways of expressing the same thing, kelvins and joules.

## Root-mean-square speed

Solving for $\langle v^2\rangle$ and taking the square root defines a typical speed, the **root-mean-square speed**:

$$
v_\text{rms} = \sqrt{\langle v^2\rangle} = \sqrt{\frac{3k_\text{B}T}{m}} = \sqrt{\frac{3RT}{M}} .
$$

The last form multiplies numerator and denominator by Avogadro's number $N_\text{A}$: $R = N_\text{A}k_\text{B} = 8.314\unit{J/(mol\,K)}$ and $M = N_\text{A}m$ is the molar mass, which must be in $\mathrm{kg/mol}$. For nitrogen at $300\unit{K}$,

$$
v_\text{rms} = \sqrt{\frac{3\times8.314\times300}{0.02801}} = 517\unit{m/s} .
$$

| Gas at $300\unit{K}$ | $M$ (g/mol) | $\langle\frac12mv^2\rangle$ (J) | $v_\text{rms}$ (m/s) |
|---|---|---|---|
| hydrogen H₂ | $2.016$ | $6.2\times10^{-21}$ | $1927$ |
| helium He | $4.003$ | $6.2\times10^{-21}$ | $1367$ |
| nitrogen N₂ | $28.01$ | $6.2\times10^{-21}$ | $517$ |
| oxygen O₂ | $32.00$ | $6.2\times10^{-21}$ | $484$ |
| carbon dioxide CO₂ | $44.01$ | $6.2\times10^{-21}$ | $412$ |

![Left: the mean translational kinetic energy grows in proportion to the absolute temperature along a single line valid for every gas, reaching 6.2 × 10⁻²¹ J at 300 K. Right: the rms speeds of hydrogen (solid), helium (long dashes), nitrogen (short dashes) and carbon dioxide (dotted) grow as the square root of temperature; at 300 K they are 1927, 1367, 517 and 412 m/s.](../../../figures/thermodynamics/kinetic-theory-of-gases/rms-speed-versus-temperature.svg)

The figure contrasts the two statements: one line of energy for all gases, but a different curve of speed for each. The energy at $300\unit{K}$, $6.2\times10^{-21}\unit{J}$ or $0.039\unit{eV}$, is small compared with the few electronvolts of a chemical bond, which is why molecules survive their collisions at room temperature.

## Why collisions equalize energy

The derivation shows that two gases at the same temperature have equal mean energies. Collisions show how they get there. Let a molecule of mass $m_1$ and velocity $\vec v_1$ collide elastically with one of mass $m_2$ and velocity $\vec v_2$. The centre of mass keeps its velocity

$$
\vec V = \frac{m_1\vec v_1 + m_2\vec v_2}{m_1 + m_2} ,
$$

and the relative velocity $\vec g = \vec v_1 - \vec v_2$ keeps its magnitude $g$ but turns to a new direction $\hat e$. Afterwards $\vec v_1' = \vec V + \frac{m_2}{m_1+m_2}\,g\,\hat e$. Suppose that $\hat e$ is equally likely to point anywhere. Then the cross term averages to zero:

$$
\langle v_1'^2\rangle = \langle V^2\rangle + \frac{m_2^2}{(m_1+m_2)^2}\langle g^2\rangle .
$$

If the incoming velocities are unrelated, $\langle\vec v_1\cdot\vec v_2\rangle = 0$, so $\langle g^2\rangle = \langle v_1^2\rangle + \langle v_2^2\rangle$ and $\langle V^2\rangle = (m_1^2\langle v_1^2\rangle + m_2^2\langle v_2^2\rangle)/(m_1+m_2)^2$. Insert both, multiply by $\frac12m_1$ and subtract the initial energy. With $E_i = \langle\frac12m_iv_i^2\rangle$, the average gain of the first molecule is

$$
\Delta E_1 = \frac{2m_1m_2}{(m_1+m_2)^2}\,(E_2 - E_1) .
$$

Energy flows from the more energetic species to the less energetic one, whatever the masses, and stops when $E_1 = E_2$. This is heat flow seen from below. The argument is simplified, because fast approaching pairs collide more often than others, but it gives the right direction and the right end point. The prefactor is largest for equal masses and small when they are very different: a light gas and a heavy one exchange energy slowly.

## Worked examples

**Energy in a mole.** If molecules have no internal motion, as in helium or argon, the energy of the gas is all translational. For $\nu$ moles,

$$
U = N\cdot\tfrac32k_\text{B}T = \tfrac32\nu RT .
$$

One mole at $300\unit{K}$ holds $1.5\times8.314\times300 = 3.74\unit{kJ}$, the kinetic energy of a $1\unit{kg}$ mass moving at $86\unit{m/s}$. It depends on temperature only, in agreement with [free expansion](../first-law/free-expansion.md) experiments.

**Warming a room.** Going from $20$ to $40\,^\circ\mathrm{C}$ does not double anything. The ratio of absolute temperatures is $313.15/293.15 = 1.068$, so the mean energy rises by $6.8\,\%$ and the rms speed by only $3.4\,\%$.

**Separating isotopes.** In uranium hexafluoride the molecules containing $^{235}$U and $^{238}$U have molar masses $349.0$ and $352.0\unit{g/mol}$. Their speeds are in the ratio $\sqrt{352.0/349.0} = 1.0043$. Gaseous diffusion exploits this difference of $0.4\,\%$, and so needs over a thousand stages even for reactor-grade uranium.

**A dust grain.** The relation holds for anything in thermal equilibrium with the gas. A water-like grain of diameter $1\unit{\mu m}$ has mass $5.2\times10^{-16}\unit{kg}$, so at $300\unit{K}$ its rms speed is $4.9\unit{mm/s}$: this is the origin of *Brownian motion*.

## Checks and limits

- **Dimensions.** $k_\text{B}T$ is an energy; $k_\text{B}T/m$ has the dimensions $[L^2T^{-2}]$ of a squared speed.
- **Scaling.** Doubling $v_\text{rms}$ requires four times the absolute temperature.
- **$T \to 0$.** The classical formula makes all translational motion stop. Quantum mechanics modifies this limit: a confined particle keeps a zero-point motion, and every real gas at ordinary pressures condenses long before.
- **Relativity.** The result assumes kinetic energy $\frac12mv^2$, so it fails when $k_\text{B}T$ approaches $mc^2$.

## Common mistakes

- **Using degrees Celsius.** Energies are proportional to kelvins.
- **Using grams per mole** in $\sqrt{3RT/M}$, which makes the speed too small by $\sqrt{1000} \approx 32$.
- **"Heavier molecules carry more energy at the same temperature."** They are slower by just enough to have the same mean energy.
- **"One molecule has a temperature."** Temperature describes the average of a population. A single molecule has only a kinetic energy, which changes at every collision.
- **"A wind is hot because its molecules move together."** The kinetic energy in the formula is measured in the frame in which the gas as a whole is at rest.

## Connections

The relation gives only an average. The spread of speeds around it is the [Maxwell distribution](distribution-of-molecular-speeds.md). The factor $\frac32$ is three times $\frac12k_\text{B}T$, one share for each direction of motion; [equipartition of energy](equipartition-of-energy.md) extends the same share to rotations and vibrations and predicts the [specific heats of gases](../first-law/specific-heats-of-gases.md).
