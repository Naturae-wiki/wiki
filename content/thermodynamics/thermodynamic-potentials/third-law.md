---
id: thermodynamics/thermodynamic-potentials/third-law
title: "Third law of thermodynamics"
summary: "The Nernst heat theorem and the unattainability of absolute zero."
prerequisites: [thermodynamics/thermodynamic-potentials/response-functions]
tags: [thermodynamics, third-law, low-temperatures]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Quantum mechanics and zero entropy\"."
  - title: "Third law of thermodynamics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Third_law_of_thermodynamics"
    license: "CC-BY-SA-4.0"
    note: "Nernst's work of 1906 to 1912, unattainability in a finite number of steps, liquid helium, ice and glasses."
aliases: [terzo principio della termodinamica, teorema di Nernst]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The second law speaks of *changes* of entropy and leaves its zero open. It also says that cooling a body gets more expensive as it gets colder, without saying whether the last step to zero is possible. Both gaps are filled by looking at what matter does near absolute zero. As the temperature falls, disorder is frozen out: vibrations stop being excited, magnetic moments line up, and a substance settles towards a single, perfectly ordered state. The **third law of thermodynamics** says that this order is complete in the limit, whatever the pressure or the magnetic field. All the entropy curves of a substance run into the same point, and that is why the point cannot be reached.

## Statements

Let $S$ be the entropy, in $\mathrm{J/K}$, and $T$ the absolute temperature.

**Nernst's theorem.** In work begun in 1906, Walther Nernst proposed that the entropy change of any isothermal process between equilibrium states tends to zero as $T \to 0$. If $X$ is a parameter such as pressure, volume or magnetic field,

$$
\lim_{T\to0}\left[S(T, X_2) - S(T, X_1)\right] = 0 .
$$

**Planck's form.** The common limit may then be taken as zero. For a pure substance in a perfect crystal,

$$
\lim_{T\to0}S = 0 .
$$

**Unattainability.** In 1912 Nernst added that no procedure can reach $T = 0$ in a finite number of steps.

The law holds for equilibrium states. It is not restricted to crystals: helium, which stays liquid down to the lowest temperatures at ordinary pressure, obeys it too.

## Consequences for measurable quantities

**Heat capacities vanish.** With $X$ held fixed, $S(T) = \int_0^T C(T')\,\dd T'/T'$. If $C$ tended to a non-zero constant, the integral would diverge logarithmically at its lower end. So $C \to 0$. In non-magnetic insulating crystals $C \propto T^3$ at low temperature, from lattice vibrations. In metals the conduction electrons add a term proportional to $T$, explained by the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md).

**Expansion coefficients vanish.** A [Maxwell relation](maxwell-relations.md) gives $V\beta = -(\partial S/\partial p)_T$, where $\beta$ is the expansion coefficient and $V$ the volume. Near zero the entropy no longer depends on pressure, so $\beta \to 0$. In the same way $(\partial p/\partial T)_V \to 0$.

**The classical ideal gas is only an approximation.** Its entropy contains $nC_{V,\text m}\ln T$, with $n$ the number of moles and $C_{V,\text m}$ the constant molar heat capacity. This tends to minus infinity. The formula must fail at low temperature, and it does: real gases condense, and a gas kept dilute enough not to condense shows quantum behaviour instead.

## Worked example: the absolute entropy of nitrogen

Because the starting value is known, entropies can be measured on an absolute scale with a calorimeter. One integrates $C_p/T$ from near zero and adds $L/T_\text{tr}$ at each transition, with $L$ the latent heat and $T_\text{tr}$ its temperature. For one mole of nitrogen at atmospheric pressure:

| Stage | $\Delta S$, $\mathrm{J/(mol\,K)}$ |
|---|---|
| solid, $0$ to $10\unit{K}$ (extrapolated with $T^3$) | $1.92$ |
| solid, $10$ to $35.61\unit{K}$ | $25.25$ |
| change of crystal form, $229/35.61$ | $6.43$ |
| solid, $35.61$ to $63.14\unit{K}$ | $23.38$ |
| melting, $721/63.14$ | $11.42$ |
| liquid, $63.14$ to $77.32\unit{K}$ | $11.41$ |
| boiling, $L/T_\text{tr}$ at $77.32\unit{K}$ | $72.13$ |
| gas, $77.32$ to $298.15\unit{K}$ | $39.20$ |

The sum is $191.14\unit{J/(mol\,K)}$, the end point of the figure. A correction of $0.92$ for the non-ideality of the cold vapour brings it to $192.1$. In the first row, a heat capacity $C = kT^3$, with $k$ a constant, gives $S = kT^3/3 = C/3$: one measured value at $10\unit{K}$ supplies the whole stretch below.

![Molar entropy of nitrogen at atmospheric pressure from absolute zero to 298 K. It starts from zero, rises smoothly in the solid, liquid and gas, and jumps at the change of crystal form, at melting and, by far the most, at boiling. The heights at the ends of each stretch are measured; the curves between them are interpolated.](../../../figures/thermodynamics/thermodynamic-potentials/nitrogen-entropy-ladder.svg)

**Check.** Statistical mechanics gives the entropy of the gas independently, from the mass of the molecule and its rotation, without any low-temperature data. The result at $298.15\unit{K}$ is $191.5\unit{J/(mol\,K)}$. The two routes agree to $0.3\,\%$, so within the accuracy of the measurements the entropy of solid nitrogen starts from zero. Tables of standard entropies, used for [chemical equilibrium](../open-and-chemical-systems/chemical-equilibrium.md), rest on both methods.

## Why absolute zero cannot be reached

A cooling cycle alternates two moves between two values $X_1$ and $X_2$ of a parameter. In the first, the entropy is lowered at constant temperature. In the second, the sample is isolated and the parameter is brought back, and the temperature falls at constant entropy.

Suppose that the second move could end at $T = 0$. Starting from $T' > 0$ at $X_1$, it would conserve the entropy:

$$
S(0, X_1) + \int_0^{T'}\frac{C_{X_1}(T)}{T}\,\dd T = S(0, X_2) .
$$

By Nernst's theorem the two entropies at zero are equal, so the integral would have to vanish. But $C_{X_1}$ is positive, by the [stability conditions](stability-conditions.md), and so is the integral. No such move exists. An irreversible move does no better, since it raises the entropy.

![Entropy versus temperature for a paramagnet in two magnetic fields: alternating isothermal and adiabatic steps approach $T = 0$ through ever smaller drops, because both curves end at $S = 0$.](../../../figures/thermodynamics/thermodynamic-potentials/third-law-steps.svg)

The figure shows the staircase for *adiabatic demagnetization*. In an ideal paramagnet, a set of independent magnetic moments, the entropy depends only on the ratio $B/T$ of field to temperature. Lowering the field from $B_1$ to $B_2$ at constant entropy therefore gives

$$
T_2 = T_1\,\frac{B_2}{B_1} .
$$

With $B_1/B_2 = 10$ and a start at $1\unit{K}$, three cycles would reach $1\unit{mK}$ and six $1\unit{\mu K}$. Each divides the temperature by the same factor, and no finite number of divisions gives zero. Could one switch the field off completely? The formula would then give $T_2 = 0$, but real moments act on each other, so an effective field always remains.

## Microscopic origin and residual entropy

Boltzmann's formula $S = k_\text{B}\ln\Omega$, with $k_\text{B} = 1.38\times10^{-23}\unit{J/K}$, counts the microstates $\Omega$ available. At $T = 0$ a system in equilibrium is in its state of lowest energy. If that state is unique, $\Omega = 1$ and $S = 0$. A few equivalent ground states do not matter: $k_\text{B}\ln2$ is about $10^{-23}\unit{J/K}$ for the whole sample.

Some solids keep a measurable **residual entropy**, because on cooling they are trapped in one of a huge number of arrangements.

- In carbon monoxide the two ends of the molecule are almost alike, and molecules freeze in pointing either way. Fully random orientations would give $R\ln2 = 5.76\unit{J/(mol\,K)}$, with $R$ the gas constant; the measured value is somewhat smaller.
- In ice each oxygen has two near and two far hydrogens, in many possible patterns. Pauling's estimate is $R\ln\frac32 = 3.37\unit{J/(mol\,K)}$, in good agreement with experiment.
- Glasses are frozen liquids and also keep some entropy.

These are not violations: such solids are out of equilibrium, so the law does not apply to them as they stand.

## Common mistakes

- **"At absolute zero all motion stops."** Quantum mechanics leaves a zero-point motion. It is the entropy that vanishes, not the energy.
- **"The third law sets a lowest temperature."** There is no smallest positive temperature. Each new record is allowed, but not zero itself.
- **"Unattainability follows from the Carnot efficiency."** The second law makes cooling costly near zero. The impossibility in a finite number of steps needs the entropy curves to meet.
- **Assuming $S = 0$ for any cold solid.** Check first that it is in internal equilibrium.
