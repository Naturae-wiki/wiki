---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/classical-ideal-gas
title: Classical ideal gas
summary: Statistical derivation of the ideal gas equation of state and thermodynamics from the partition function.
prerequisites:
- statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function
- statistical-mechanics/canonical-and-grand-canonical-ensembles/equipartition-theorem
tags: [statistical-mechanics, ideal-gas, partition-function, equation-of-state]
aliases: [gas ideale classico, gas perfetto classico]
references:
  - title: Sackur–Tetrode equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sackur%E2%80%93Tetrode_equation
    license: CC-BY-SA-4.0
    note: Checked that the entropy formula belongs to the classical regime with corrected Boltzmann counting and can be written with the thermal wavelength.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The ideal gas law $pV = Nk_\text{B}T$ was first found by experiment. Statistical mechanics derives it from a description of the molecules alone, and gives more than the law itself: the energy, the heat capacity, the entropy with its absolute value, and the chemical potential all follow from one function. The classical ideal gas is the simplest complete application of the partition function, and it is the reference against which real and quantum gases are compared.

## The idea in words

An ideal gas is a collection of molecules that do not act on each other. Each one moves in the container as if the others were absent. The energy of the gas is then a sum of single-molecule energies, and the partition function of the whole gas reduces to that of one molecule.

For one molecule the partition function can be read as a number of available states. Heat gives a molecule a typical momentum, and a quantum particle with that momentum has a typical wavelength $\lambda$. Two positions closer than about $\lambda$ do not count as distinct states. The volume $V$ therefore offers about $V/\lambda^3$ distinguishable places. The gas is **classical** when this number is far larger than the number of molecules, so that two of them almost never compete for the same state.

The equation of state needs only one part of this picture: the number of places is proportional to $V$. The mass, the rotation and the vibration of the molecules change how many states there are, but not the way the number depends on volume. That is why all dilute gases obey the same law.

## Precise statement

Take $N$ identical molecules of mass $m$ in a volume $V$, in equilibrium at absolute temperature $T$ in the [canonical ensemble](partition-function.md). They have no mutual interaction and, for now, no internal structure. Define the **thermal wavelength**

$$
\lambda = \frac{h}{\sqrt{2\pi mk_\text{B}T}}
$$

a length in metres, with $h$ the Planck constant and $k_\text{B}$ the Boltzmann constant. When $N\lambda^3/V\ll1$, the partition function $Z$ of the gas and its Helmholtz free energy $F$ in joules are

$$
Z = \frac{1}{N!}\left(\frac{V}{\lambda^3}\right)^N,\qquad F = -k_\text{B}T\ln Z = Nk_\text{B}T\left[\ln\frac{N\lambda^3}{V}-1\right]
$$

From them follow the pressure $p$, the mean energy $U$, the heat capacity at constant volume $C_V$, the entropy $S$ and the chemical potential $\mu$:

$$
p = \frac{Nk_\text{B}T}{V},\quad U = \tfrac32Nk_\text{B}T,\quad C_V = \tfrac32Nk_\text{B},\quad S = Nk_\text{B}\left[\ln\frac{V}{N\lambda^3}+\frac52\right],\quad \mu = k_\text{B}T\ln\frac{N\lambda^3}{V}
$$

## Derivation

**Step 1: one molecule.** The energy is $|\vec p|^2/2m$ inside the container and infinite outside. The position integral gives $V$. The momentum integral is a product of three Gaussian integrals, each equal to $\sqrt{2\pi mk_\text{B}T}$:

$$
Z_1 = \frac{1}{h^3}\int_V\dd^3r\int e^{-|\vec p|^2/2mk_\text{B}T}\,\dd^3p = \frac{V}{h^3}(2\pi mk_\text{B}T)^{3/2} = \frac{V}{\lambda^3}
$$

**Step 2: $N$ molecules.** Because the energy is a sum, the phase-space integral factorizes into $Z_1^N$. Permuting identical molecules gives no new state, so we divide by $N!$. This step is explained on the page on the *Gibbs paradox*.

**Step 3: free energy.** Stirling's formula $\ln N!\simeq N\ln N-N$ holds for large $N$, and gives $\ln Z = N\ln(V/N\lambda^3)+N$. Multiplying by $-k_\text{B}T$ gives $F$.

**Step 4: derivatives.** Only one term of $F$ contains the volume, namely $-Nk_\text{B}T\ln V$, so

$$
p = -\left(\frac{\partial F}{\partial V}\right)_{T,N} = \frac{Nk_\text{B}T}{V}
$$

For the energy, write $\beta = 1/k_\text{B}T$. Since $\lambda\propto\beta^{1/2}$, $\ln Z = -\tfrac32N\ln\beta+\text{(terms without }\beta)$, and $U = -\partial\ln Z/\partial\beta = \tfrac32N/\beta$. This is the [equipartition](equipartition-theorem.md) value for three quadratic terms per molecule. The entropy is $S = (U-F)/T$, which gives the **Sackur–Tetrode equation** written above. Finally $\mu = (\partial F/\partial N)_{T,V} = k_\text{B}T[\ln(N\lambda^3/V)-1]+k_\text{B}T = k_\text{B}T\ln(N\lambda^3/V)$.

## Molecules with internal structure

A real molecule also rotates and vibrates. If its internal energy does not depend on its position or on the motion of its centre of mass, the one-molecule partition function factorizes as $Z_1 = (V/\lambda^3)\,z_\text{int}(T)$. The free energy gains the term $-Nk_\text{B}T\ln z_\text{int}$, which does not contain $V$. The pressure is unchanged. The energy, the entropy, the heat capacity and $\mu$ all gain internal contributions, and $U$ is still a function of $T$ alone.

For a rigid diatomic molecule with moment of inertia $I$, the rotational levels are $E_J = J(J+1)k_\text{B}\theta_\text{rot}$ with degeneracy $2J+1$, where $J = 0,1,2,\dots$ and $\theta_\text{rot} = \hbar^2/(2Ik_\text{B})$, with $\hbar = h/2\pi$. For $T\gg\theta_\text{rot}$ the sum over $J$ becomes an integral in the variable $J(J+1)$, equal to $T/\theta_\text{rot}$. If the two atoms are identical, half a turn restores the same configuration, so half of these states must be dropped: $z_\text{rot} = T/2\theta_\text{rot}$. The rotational energy is then $Nk_\text{B}T$ and $C_V = \tfrac52Nk_\text{B}$.

## Worked example: the entropy of nitrogen

Take one mole of $\mathrm{N_2}$ at $T = 298.15\unit K$ and $p = 10^5\unit{Pa}$. The mass is $28.0134\unit u$, the rotational temperature is $\theta_\text{rot} = 2.863\unit K$, and $R = 8.314\unit{J/(mol\,K)}$ is the gas constant.

- **Thermal wavelength:** $\lambda = 1.910\times10^{-11}\unit m = 0.0191\unit{nm}$, smaller than the molecule.
- **Volume per molecule:** $V/N = k_\text{B}T/p = 4.116\times10^{-26}\unit{m^3}$, so $V/(N\lambda^3) = 5.905\times10^6$. There are almost six million states for each molecule.
- **Translation:** $S_\text{tr} = R[\ln(5.905\times10^6)+\tfrac52] = 150.42\unit{J/(mol\,K)}$.
- **Rotation:** $z_\text{rot} = 298.15/(2\times2.863) = 52.07$. From $F_\text{rot} = -Nk_\text{B}T\ln z_\text{rot}$ and $U_\text{rot} = Nk_\text{B}T$, $S_\text{rot} = R(\ln52.07+1) = 41.18\unit{J/(mol\,K)}$.
- **Vibration:** its first excited level lies about $3.4\times10^3\unit K$ above the ground state in units of $k_\text{B}$, and it adds only about $0.001\unit{J/(mol\,K)}$.

The total is $191.60\unit{J/(mol\,K)}$. The CODATA key value for nitrogen is $191.609\unit{J/(mol\,K)}$. Neither number includes the entropy of the nuclear spins, which is conventionally left out. The chemical potential, including rotation, is $k_\text{B}T[\ln(N\lambda^3/V)-\ln z_\text{rot}] = -0.50\unit{eV}$, measured from the energy of a molecule at rest in its lowest state.

## When the classical description holds

The condition is $N\lambda^3/V\ll1$. For helium gas at $300\unit K$ and $10^5\unit{Pa}$ the ratio is $3.1\times10^{-6}$. For liquid helium at $2.17\unit K$ it is $4.5$. For the conduction electrons of copper, about $8.5\times10^{28}$ per cubic metre and very light, it is $6.8\times10^3$ at $300\unit K$: they are nowhere near classical. These cases are marked in the figure, and quantum statistics must replace this page above the lines.

![Left: the partition function of a particle in a one-dimensional box, summed over its quantum levels and divided by the classical value L/λ; the ratio approaches 1 as the box becomes much longer than the thermal wavelength. Right: density against temperature, with the lines where density times λ cubed equals 1 for helium atoms (solid) and electrons (dashed). Helium gas lies far below its line, liquid helium just above it, and the electrons in copper far above theirs](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/ideal-gas-classical-regime.svg)

A second, independent condition is that interactions are negligible, which requires a mean distance between molecules much larger than the range of their forces. A gas can be classical but not ideal: steam near condensation is an example.

## Checks

**Dimensions.** $h/\sqrt{mk_\text{B}T}$ has units $\mathrm{J\,s/(kg\,m/s)} = \mathrm m$, so $V/\lambda^3$ is a pure number. $Nk_\text{B}T/V$ is an energy per volume, that is a pressure.

**The quantum sum.** In a one-dimensional box of length $L$ the levels are $E_n = n^2h^2/8mL^2$, with $n = 1,2,\dots$, and the Boltzmann factor is $e^{-\pi n^2\lambda^2/4L^2}$. For $L\gg\lambda$ the sum is $L/\lambda-\tfrac12$. The left panel shows the approach to the classical value $L/\lambda$. For helium at $300\unit K$ in a box of $0.1\unit m$, $L/\lambda = 2\times10^9$, and the correction is invisible.

**Adiabats.** At constant $N$, constant $S$ requires constant $V/\lambda^3\propto VT^{3/2}$. This is the law $TV^{\gamma-1} = \text{const}$ of an [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md) with $\gamma = 5/3$.

**Low temperature.** As $T\to0$ the formula gives $S\to-\infty$, which is impossible for a count of states. The assumption $N\lambda^3/V\ll1$ has failed long before.

## Common mistakes

- **Thinking the ideal gas law needs point particles or equipartition.** It needs only $Z_1\propto V$ and independent molecules. Even a gas of ultra-relativistic particles, with energy $c|\vec p|$, obeys $pV = Nk_\text{B}T$, although its energy is $3Nk_\text{B}T$.
- **Dropping $N!$ because the pressure comes out right.** The entropy and the chemical potential would then be wrong.
- **Expecting $\mu$ to be positive.** In the classical regime $N\lambda^3/V\ll1$, so for a structureless gas $\mu$ is negative and many times $k_\text{B}T$ in size.
- **Reading $\lambda$ as the size of a molecule.** It depends on mass and temperature only, and measures quantum indistinctness of position.

## Connections

The page applies the [partition function](partition-function.md) and the [equipartition theorem](equipartition-theorem.md), and gives a microscopic basis to the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md). The distribution of momenta inside $Z_1$ is the *Maxwell–Boltzmann distribution*. Adding interactions to $Z$ leads to the *virial expansion*, and leaving the classical regime leads to *Bose–Einstein* and *Fermi–Dirac statistics*.
