---
id: physical-chemistry/quantum-chemistry/equilibrium-constants-from-partition-functions
title: "Equilibrium constants from partition functions"
summary: "How translational, rotational, vibrational and electronic partition functions of the molecules give the equilibrium constant of a gas reaction."
prerequisites: [general-chemistry/thermochemistry/gibbs-energy-of-reaction, statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function]
tags: [statistical-thermodynamics, partition-function, chemical-equilibrium, gas-reactions, isotope-exchange]
aliases: [costanti di equilibrio dalle funzioni di partizione, termodinamica statistica dell'equilibrio chimico]
references:
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpy and Gibbs energy of formation and entropies of H(g) and H2(g) at 298 K: input for the dissociation energy and comparison for the computed Gibbs energy."
  - title: "Rotational partition function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rotational_partition_function"
    license: "CC-BY-SA-4.0"
    note: "Degeneracy 2J+1, sum replaced by an integral at high temperature, symmetry number 2 for H2 and D2 and 1 without a centre, role of nuclear spin (formulas not readable)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An equilibrium constant is usually measured, or calculated from tables of enthalpies and entropies that were themselves measured. It can also be calculated from the molecules alone: their masses, their bond lengths, their vibration frequencies and the energy needed to pull them apart. No vessel, no manometer, only a few numbers from spectroscopy.

The idea is a census. In a gas at equilibrium the atoms do not prefer products or reactants as such; they are spread over *all* the quantum states open to them, and each state is populated according to its energy. The side with more states within thermal reach holds more of the atoms. A reactant with the lowest energy has an advantage, but if the product offers a vastly larger number of states, a high temperature lets the crowd win. The [partition function](../../statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function.md) is the tool that does the counting.

## From one molecule to the chemical potential

Let $q = \sum_i e^{-\varepsilon_i/k_\text{B}T}$ be the partition function of *one* molecule in a volume $V$: a pure number, roughly the number of states it can reach at temperature $T$. For $N$ identical, independent molecules in a dilute gas $Z = q^N/N!$, so the Helmholtz free energy, with Stirling's formula $\ln N!\approx N\ln N-N$, is

$$
F = -k_\text{B}T\ln Z = -k_\text{B}T\,(N\ln q-N\ln N+N)
$$

The chemical potential per molecule is its derivative with respect to $N$, at fixed $T$ and $V$:

$$
\mu = \frac{\partial F}{\partial N} = -k_\text{B}T\ln\frac{q}{N}
$$

It is low when there are many states per molecule. In an ideal gas $q$ is proportional to $V$. Let $q^\circ$ be its value for the volume $V = k_\text{B}T/p^\circ$ that one molecule occupies on average at the standard pressure $p^\circ = 1\unit{bar}$. At partial pressure $p$ we have $V/N = k_\text{B}T/p$, hence $q/N = q^\circ p^\circ/p$ and

$$
\mu = -k_\text{B}T\ln q^\circ+k_\text{B}T\ln\frac{p}{p^\circ}
$$

The first term, times the Avogadro constant $N_\text{A}$, is the standard molar Gibbs energy.

## The equilibrium constant

For a gas reaction with stoichiometric numbers $\nu_i$ (positive for products, negative for reactants), equilibrium means $\sum_i\nu_i\mu_i = 0$. Inserting the last formula and taking the exponential,

$$
K = \prod_i\left(\frac{p_i}{p^\circ}\right)^{\nu_i} = \prod_i\,(q_i^\circ)^{\nu_i}
$$

All the energies must be counted from a common zero. It is more convenient to count those of each species from its own lowest level. This takes a factor $e^{-\varepsilon_{0,i}/k_\text{B}T}$ out of each $q_i$, and the factors combine into

$$
K = \left[\prod_i\,(q_i^\circ)^{\nu_i}\right]e^{-\Delta_rE_0/RT}
$$

From here on, $q$ is counted from the lowest level. $\Delta_rE_0$ is the molar energy of the products minus that of the reactants, all in their lowest levels; it is the reaction energy at $T = 0$ and includes the zero-point energies. The first factor compares numbers of accessible states, the second the energy to be paid. They correspond loosely to entropy and enthalpy in $\Delta_rG^\circ = \Delta_rH^\circ-T\Delta_rS^\circ$, and $K = e^{-\Delta_rG^\circ/RT}$.

## The four factors of a molecule

If the motions of a molecule are independent, its energies add and $q$ is a product, $q = q_\text{tr}\,q_\text{rot}\,q_\text{vib}\,q_\text{el}$. For a diatomic molecule:

**Translation.** The classical integral over position and momentum gives, for mass $m$ and Planck constant $h$,

$$
q_\text{tr}^\circ = \left(\frac{2\pi mk_\text{B}T}{h^2}\right)^{3/2}\frac{k_\text{B}T}{p^\circ}
$$

**Rotation.** A rigid molecule with moment of inertia $I = \mu r^2$ (here $\mu$ is the reduced mass and $r$ the bond length) has levels $J(J+1)\,k_\text{B}\theta_\text{rot}$, each with $2J+1$ states, $J = 0,1,2,\dots$ The rotational temperature is $\theta_\text{rot} = h^2/(8\pi^2Ik_\text{B})$. When $T\gg\theta_\text{rot}$ the sum becomes an integral. With $u = J(J+1)$ and $\dd u = (2J+1)\,\dd J$,

$$
q_\text{rot} = \frac1\sigma\int_0^\infty e^{-u\,\theta_\text{rot}/T}\,\dd u = \frac{T}{\sigma\,\theta_\text{rot}}
$$

The **symmetry number** $\sigma$ is $2$ for two identical nuclei and $1$ otherwise. Turning $\mathrm{H_2}$ by half a turn gives the same arrangement, which must not be counted twice.

**Vibration.** A harmonic oscillator of frequency $\nu$, counted from its lowest level, has energies $nh\nu$. The geometric series gives, with $\theta_\text{vib} = h\nu/k_\text{B}$,

$$
q_\text{vib} = \frac{1}{1-e^{-\theta_\text{vib}/T}}
$$

**Electrons.** Usually only the ground level counts, and $q_\text{el}$ is its degeneracy: $1$ for most stable molecules, $2$ for a hydrogen atom, whose electron has two spin states.

(The spin states of the nuclei are left out: they multiply both sides equally, because the nuclei are conserved.)

**Units.** $2\pi mk_\text{B}T/h^2$ is in $\mathrm{m^{-2}}$, its $3/2$ power in $\mathrm{m^{-3}}$, and $k_\text{B}T/p^\circ$ is a volume: every $q$ is a pure number.

## Worked example: hydrogen molecules and atoms

Take $\mathrm{H_2 \rightleftharpoons 2H}$. The data are the bond length $0.0741\unit{nm}$ and the wavenumber $4401\unit{cm^{-1}}$ of $\mathrm{H_2}$, which give $\theta_\text{rot} = 87.7\unit{K}$ and $\theta_\text{vib} = 6332\unit{K}$, and the dissociation energy from the lowest level, $\Delta_rE_0 = 432.2\unit{kJ/mol}$. (The last follows from the tabulated enthalpy at $298\unit{K}$, $435.9\unit{kJ/mol}$, minus the thermal terms $\tfrac32RT = 3.7\unit{kJ/mol}$: $\tfrac52RT$ for each of two atoms, less $\tfrac72RT$ for the molecule.)

| $T$ / K | $q^\circ(\mathrm{H})$ | $q_\text{tr}^\circ(\mathrm{H_2})$ | $q_\text{rot}$ | $q_\text{vib}$ | states factor | energy factor | $K$ |
|---|---|---|---|---|---|---|---|
| $298.15$ | $8.06\times10^4$ | $1.14\times10^5$ | $1.70$ | $1.000$ | $3.35\times10^4$ | $1.9\times10^{-76}$ | $6.4\times10^{-72}$ |
| $3000$ | $2.59\times10^7$ | $3.66\times10^7$ | $17.1$ | $1.138$ | $9.40\times10^5$ | $2.98\times10^{-8}$ | $0.028$ |

The column for the atom includes $q_\text{el} = 2$. The states factor is $q^\circ(\mathrm{H})^2/q^\circ(\mathrm{H_2})$.

**Comparison with measured data.** At $298.15\unit{K}$, $-RT\ln K = 406.4\unit{kJ/mol}$. The tables of Gibbs energies of formation give $2\times203.26 = 406.5\unit{kJ/mol}$. The energy came from the same tables, but the entropy did not: it was calculated from a mass, a length and a frequency.

**Degree of dissociation.** If a fraction $\alpha$ of the molecules is split at a total pressure of $1\unit{bar}$, then $K = 4\alpha^2/(1-\alpha^2)$. At $3000\unit{K}$, $\alpha = \sqrt{K/(4+K)} = 0.083$: about one molecule in twelve. Extrapolating with the $298\unit{K}$ enthalpy and entropy held constant would give $K = 0.0037$, almost eight times too small. The partition functions contain the heat capacities automatically.

![Left: decimal logarithm of the equilibrium constant for the dissociation of hydrogen (solid) as the sum of two parts, the factor counting states (dashed, large and almost constant) and the energy factor (dotted, tiny when cold). Right: the constant for hydrogen plus deuterium giving HD rises from 3.26 at 298 K towards the limit 4.](../../../figures/physical-chemistry/quantum-chemistry/equilibrium-constants-of-hydrogen-from-molecular-data.svg)

The left panel shows the competition. The states factor strongly favours the atoms at every temperature, mainly because two free particles have far more translational states than one. The energy factor holds them back until about $3700\unit{K}$, where $K$ passes through $1$, although $RT$ there is only $31\unit{kJ/mol}$, a fourteenth of the dissociation energy.

## A second example: isotope exchange

For $\mathrm{H_2 + D_2 \rightleftharpoons 2HD}$ the bonds on both sides are the same, with the same length and force constant, and the result comes from the masses alone. With the wavenumbers scaled by $1/\sqrt\mu$ ($3812\unit{cm^{-1}}$ for HD, $3113\unit{cm^{-1}}$ for $\mathrm{D_2}$), the factors at $298\unit{K}$ are:

- translation, $\left(m_\mathrm{HD}^2/m_\mathrm{H_2}m_\mathrm{D_2}\right)^{3/2} = 1.193$;
- rotation, $4\times\theta_\mathrm{H_2}\theta_\mathrm{D_2}/\theta_\mathrm{HD}^2 = 3.556$, the $4$ coming from the two symmetry numbers;
- vibration, $1$, since all are in the lowest level;
- zero-point energies, which favour the reactants by $\Delta_rE_0 = 0.66\unit{kJ/mol}$: $e^{-0.264} = 0.768$.

The product is $K = 3.26$. At high temperature $q_\text{vib}\to T/\theta_\text{vib}$, all the mass factors cancel, and $K\to4$. This is the purely statistical value: throw H and D together at random, half and half, and one obtains $\tfrac14$ $\mathrm{H_2}$, $\tfrac14$ $\mathrm{D_2}$ and $\tfrac12$ HD, so that $(\tfrac12)^2/(\tfrac14\times\tfrac14) = 4$.

## Limits and common mistakes

- **Mixing zeros of energy.** If $q_\text{vib}$ is counted from the lowest level, zero-point energies belong in $\Delta_rE_0$, not in both places. The depth of the potential well is not the dissociation energy.
- **Forgetting $\sigma$ or $q_\text{el}$.** For $\mathrm{H_2 \rightleftharpoons 2H}$, omitting the electronic $2$ of each atom changes $K$ by a factor of $4$.
- **Using $T/\sigma\theta_\text{rot}$ when cold.** For $\mathrm{H_2}$ at $298\unit{K}$ the exact sum is $10\%$ larger; for heavier molecules the formula is excellent, and at low temperature hydrogen needs the sum over levels, with nuclear spin.
- **Rigid rotor and harmonic oscillator** are approximations. At thousands of kelvin real molecules stretch as they rotate and their vibrational levels crowd together, so real $\mathrm{H_2}$ has more accessible states than the table assumes. At $3000\unit{K}$ a sum over its measured levels gives a $q$ about $13\%$ larger, and $K$ falls from $0.028$ to $0.025$.
- **Taking $q$ for a probability.** It is a count of accessible states, and only ratios of such counts matter.
- **Applying the formulas to liquids.** They rest on independent molecules. In a dense phase the energy of one depends on the others.

## Connections

The page gives a molecular origin to the tabulated quantities of the [Gibbs energy of reaction](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md), using the [partition function](../../statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function.md), and it leads again to the [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md). The bond lengths and frequencies come from *rotational* and *vibrational spectra* or from the minima of *potential energy surfaces*. Applied to a reactant and a saddle point instead of a reactant and a product, the same formula is the statistical form of *transition state theory*, and the ratio for two isotopes gives the *kinetic isotope effect*.
