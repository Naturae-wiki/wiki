---
id: physical-chemistry/chemical-kinetics/kinetic-isotope-effect
title: "Kinetic isotope effect"
summary: "Why replacing hydrogen by deuterium slows the breaking of a bond, from zero-point energies, and what this reveals about mechanisms."
prerequisites: [physical-chemistry/chemical-kinetics/transition-state-theory]
tags: [chemical-kinetics, isotopes, zero-point-energy, reaction-mechanisms, tunnelling]
aliases: [effetto isotopico cinetico, effetto cinetico isotopico]
references:
  - title: "Kinetic isotope effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kinetic_isotope_effect"
    license: "CC-BY-SA-4.0"
    note: "Primary and secondary ranges, zero-point estimate of 6.9 from 3000 and 2200 cm^-1, Westheimer model, signs of tunnelling, values for toluene, ketone and nitropropane."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Deuterium is hydrogen with one more neutron. It has the same charge and the same electron, forms the same bonds, and gives practically the same energy at every arrangement of the atoms. It would seem that a C–H and a C–D bond should break equally fast. They do not: when the bond breaks in the step that controls the rate, the hydrogen compound often reacts about six times faster at room temperature.

The cause is a quantum effect. A bond is never at rest at the bottom of its energy well; even in its lowest state it vibrates, and the light atom vibrates with more energy than the heavy one. The hydrogen compound therefore starts from a higher step of the ladder and has less to climb. The ratio of the two rate constants, the **kinetic isotope effect** (KIE), is a probe planted inside the molecule. It reports whether a chosen bond is changing at the transition state, and it does this while leaving the energy surface as it was.

## Definition and types

For the same reaction of two molecules that differ in one isotopic position,

$$
\text{KIE} = \frac{k_\text{light}}{k_\text{heavy}}, \qquad\text{for example}\quad \frac{k_\mathrm{H}}{k_\mathrm{D}}
$$

It is a pure number that depends on temperature.

- **Primary** effect: the bond to the isotopic atom is made or broken in the step considered. Typical values of $k_\mathrm{H}/k_\mathrm{D}$ near room temperature run from about $2$ to $8$.
- **Secondary** effect: the isotope is a spectator near the reacting bond. Values lie between about $0.8$ and $1.3$ for each deuterium.
- **Normal** and **inverse**: above and below one.

## Zero-point energy

A chemical bond near its equilibrium length behaves as a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) with force constant $f$, in $\mathrm{N/m}$, and [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) $\mu$. Its frequency is

$$
\nu = \frac{1}{2\pi}\sqrt{\frac{f}{\mu}}, \qquad \mu = \frac{m_\mathrm{C}m_\mathrm{H}}{m_\mathrm{C}+m_\mathrm{H}}
$$

if we treat the rest of the molecule as one carbon atom. Quantum mechanics adds that the lowest possible energy is not zero but the **zero-point energy** $\tfrac12h\nu$, with $h$ the Planck constant. Spectroscopists give wavenumbers $\tilde\nu = \nu/c$, in $\mathrm{cm^{-1}}$, where $c$ is the speed of light; then $E_0 = \tfrac12hc\tilde\nu$. One mole of $1\unit{cm^{-1}}$ is $0.01196\unit{kJ/mol}$.

The force constant belongs to the electrons and is the same for both isotopes. The masses are not: $\mu = 0.930\unit{u}$ for C–H and $1.725\unit{u}$ for C–D. So

$$
\frac{\tilde\nu_\mathrm{D}}{\tilde\nu_\mathrm{H}} = \sqrt{\frac{0.930}{1.725}} = 0.734
$$

A C–H stretch at a typical $2900\unit{cm^{-1}}$ becomes a C–D stretch near $2130\unit{cm^{-1}}$, and the zero-point energies differ by

$$
\Delta E_0 = \tfrac12\times0.01196\times(2900-2129) = 4.6\unit{kJ/mol}
$$

## From zero-point energy to the ratio of rates

Use the [Eyring equation](transition-state-theory.md) for both molecules, and make three simplifications: only the stretch of the reacting bond matters; at ordinary temperature it is in its lowest state (the first excited one has a population of about $e^{-14}$ for C–H at $298\unit{K}$); and there is no tunnelling. The two Gibbs energies of activation then differ through zero-point energies alone, in the reactant and in the transition state ($\ddagger$):

$$
\Delta^\ddagger G^\circ_\mathrm{D}-\Delta^\ddagger G^\circ_\mathrm{H} = \tfrac12N_\text{A}hc\left[(\tilde\nu_\mathrm{H}-\tilde\nu_\mathrm{D})-(\tilde\nu^\ddagger_\mathrm{H}-\tilde\nu^\ddagger_\mathrm{D})\right]
$$

The universal factor $k_\text{B}T/h$ cancels in the ratio, and so does the electronic barrier, however high it is:

$$
\frac{k_\mathrm{H}}{k_\mathrm{D}} = \exp\left\{\frac{hc}{2k_\text{B}T}\left[(\tilde\nu_\mathrm{H}-\tilde\nu_\mathrm{D})-(\tilde\nu^\ddagger_\mathrm{H}-\tilde\nu^\ddagger_\mathrm{D})\right]\right\}
$$

What matters is the *change* of the zero-point difference. In the simplest case the bond is so far broken that its stretch has turned into the motion over the pass. That motion has no restoring force and no zero-point energy, so the second bracket vanishes.

**Worked example.** With the numbers above and $RT = 2.479\unit{kJ/mol}$ at $298.15\unit{K}$,

$$
\frac{k_\mathrm{H}}{k_\mathrm{D}} = e^{4.610/2.479} = 6.4
$$

The same estimate gives $4.4$ at $373\unit{K}$ and $3.0$ at $500\unit{K}$. For tritium $\tilde\nu_\mathrm{T} = 0.621\,\tilde\nu_\mathrm{H}$ and the ratio $k_\mathrm{H}/k_\mathrm{T}$ is $14$ at $298\unit{K}$. For a C–C bond near $1000\unit{cm^{-1}}$, replacing $\mathrm{^{12}C}$ by $\mathrm{^{13}C}$ changes the frequency by $2\%$ and the rate by $5\%$ at most: heavy-atom effects exist, but need very precise measurements.

**Comparison with experiment.** The bromination of toluene at the methyl group is $4.86$ times slower for $\mathrm{C_6H_5CD_3}$ than for $\mathrm{C_6H_5CH_3}$. If the temperature were $298\unit{K}$, this would correspond to a difference in barrier of $RT\ln4.86 = 3.9\unit{kJ/mol}$, about $85\%$ of the full stretching difference. The C–H bond is therefore being broken when the rate is decided.

## Why the effect is largest for a half-transferred hydrogen

Hydrogen usually does not fly off alone; it passes from one atom to another. In a linear arrangement $\mathrm{C\cdots H\cdots C}$ there are two stretching motions. One, in which H moves from the first carbon to the second, is the motion over the pass. In the other both bonds stretch together, and it is a real vibration with its own zero-point energy. If $f_1$ and $f_2$ are the force constants of the two partial bonds, with a coupling that makes the frequency of the first motion zero, the second has

$$
(2\pi\nu^\ddagger)^2 = \frac{f_1+f_2}{m_\mathrm{C}}+\frac{(\sqrt{f_1}-\sqrt{f_2})^2}{m_\mathrm{H}}
$$

The mass of hydrogen enters through the *difference* between the two bonds. If they are equally strong, H stands still between two carbons that move symmetrically, and H and D have the same frequency. The zero-point difference of the reactant is lost completely and the KIE is maximal. If the transition state resembles the reactant or the product, one bond is still strong, most of the difference survives and the KIE is small. This is the model of Frank Westheimer.

![Left: C–H and C–D vibrate in the same energy well, but the lowest level of H (solid) lies above that of D (dashed), so H has the shorter climb to the transition state. Right: ratio of the rate constants of H and D against the degree of hydrogen transfer in a linear carbon-hydrogen-carbon model; the maximum, 6.4 at 298 K (solid) and 4.4 at 373 K (dashed), is at half transfer.](../../../figures/physical-chemistry/chemical-kinetics/zero-point-energy-and-isotope-effect.svg)

The right panel takes $f_1 = f(1-n)$ and $f_2 = fn$, with $n$ the degree of transfer. A small primary effect is therefore ambiguous: it may mean an early or a late transition state, or a bent one, as well as a bond that is not broken in the slow step.

## Reading mechanisms

**Is the bond broken in the rate-determining step?** A KIE near one says that the C–H bond breaks after the slow step, or not at all; a large one says that it breaks in it. In the bromination of ketones in basic solution a value of $5.56$ was measured, although no bromine is involved in the step it reports on: loss of $\mathrm{H^+}$ from the carbon next to the carbonyl group is slow, and bromine reacts afterwards with the product of that loss.

**Partly rate-determining steps.** Let $\mathrm{A \rightleftharpoons I \rightarrow P}$, with first-order constants $k_1$, $k_{-1}$ and $k_2$, and let only $k_2$ depend on the isotope. If the intermediate is scarce, the observed constant is $k_1k_2/(k_{-1}+k_2)$. Taking the ratio for H and D, and writing $C = k_{2,\mathrm{H}}/k_{-1}$,

$$
\left(\frac{k_\mathrm{H}}{k_\mathrm{D}}\right)_\text{obs} = \frac{k_{2,\mathrm{H}}}{k_{2,\mathrm{D}}}\cdot\frac{k_{-1}+k_{2,\mathrm{D}}}{k_{-1}+k_{2,\mathrm{H}}} = \frac{\text{KIE}_2+C}{1+C}
$$

For $\text{KIE}_2 = 6.4$ the observed value is $6.4$ when $C\to0$, $3.7$ when $C = 1$ and $1.5$ when $C = 10$. An intermediate that goes on much more often than it returns hides the effect. Enzymes often behave like this.

**Secondary effects** measure changes of shape. A C–H bond on the reacting carbon keeps its strength, but its *bending* motions become looser when the carbon goes from four neighbours to three. The zero-point difference shrinks and $k_\mathrm{H}/k_\mathrm{D}$ is typically $1.1$ to $1.2$. In the opposite change the bends stiffen and the effect is inverse, $0.8$ to $0.9$.

## Tunnelling

Hydrogen is light enough to pass through the top of a barrier instead of over it, which classical motion forbids. Deuterium does so much less. Tunnelling adds to the ratio, and an effect well above the maximum of about $7$ to $8$ at room temperature is the usual sign: the removal of a proton from a nitropropane, for instance, shows about $25$ at $25\,^\circ\mathrm{C}$. Other signs are a difference $E_{a,\mathrm{D}}-E_{a,\mathrm{H}}$ larger than the zero-point difference, pre-exponential factors that differ for H and D, and rate constants that level off on cooling instead of following the Arrhenius law.

## Checks, limits and common mistakes

- **High-temperature limit.** The exponent goes as $1/T$, so the ratio tends to $1$. (At very high temperature the assumption that only the lowest level is occupied fails, and small mass factors remain.)
- **"Deuterium forms stronger bonds."** The electronic well is the same. The *dissociation energy measured from the lowest level* is larger, by the difference of zero-point energies.
- **Attributing the effect to the slow motion of a heavy atom.** The dominant part is the difference in energy, not in the speed of crossing.
- **Confusing the two kinds of experiment.** Comparing two separate runs tests the rate-determining step. If H and D compete inside one molecule or one flask, a KIE appears whenever the *product-determining* step breaks the bond, even if that step comes after the slow one.
- **Taking $6.4$ as a law.** It depends on the assumed wavenumber and neglects bending motions: with the O–H value of $3600\unit{cm^{-1}}$ the same formula gives $10.6$.

## Connections

The page is an application of [transition state theory](transition-state-theory.md), and one of the few ways to test its picture of the pass by experiment. The energy wells and passes on which the isotopes move are the subject of *potential energy surfaces and reaction coordinates*. Isotope effects help to tell apart the mechanisms of *elimination reactions* and to find the slow step in *enzyme kinetics*.
