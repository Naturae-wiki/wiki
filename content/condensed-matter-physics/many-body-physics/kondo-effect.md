---
id: condensed-matter-physics/many-body-physics/kondo-effect
title: Kondo effect
summary: Screening of a magnetic impurity by conduction electrons, giving a resistivity minimum and a characteristic Kondo temperature.
prerequisites:
- condensed-matter-physics/magnetism/paramagnetism
- condensed-matter-physics/electrons-in-solids/free-fermi-gas
tags: [condensed-matter, kondo-effect, magnetic-impurities, resistivity, renormalization-group]
aliases: [effetto Kondo, temperatura di Kondo]
references:
  - title: Kondo effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kondo_effect
    license: CC-BY-SA-4.0
    note: Checked the gold resistance minimum near 10 K reported in 1930, the role of magnetic impurities, Kondo's 1964 logarithm and the quantum-dot version.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cool a pure metal such as copper and its resistance falls, then levels off at a value set by impurities. From 1930 some samples of gold were found to behave differently: below about ten kelvin their resistance rose again. The cause turned out to be traces of magnetic atoms such as iron. In 1964 Jun Kondo showed that the spin of such an atom makes its scattering of electrons stronger and stronger as the temperature falls. His calculation explained the minimum, but it also predicted an infinite resistance at zero temperature. Finding out what really happens there took another decade.

## The idea in words

An ordinary impurity scatters electrons like a fixed obstacle, with nearly the same strength at all low temperatures. A magnetic impurity has an internal state, its spin. In a collision the electron can flip its own spin and the impurity spin with it. The next electron then meets an impurity that remembers the previous one. Successive collisions are no longer independent, and the conduction electrons become correlated with each other through the impurity.

If the coupling prefers antiparallel spins, these correlations reinforce the scattering, and more so for electrons closer to the Fermi energy. At high temperature the effect is a small correction, and the impurity behaves as a free moment that obeys Curie's law. Below a characteristic **Kondo temperature** $T_\text K$ the electrons act together: their spins form a cloud that cancels the impurity spin. The moment disappears, and what is left is a non-magnetic but very strong scatterer.

![Left: resistivity as the sum of a fifth-power phonon term and a logarithmic impurity term for concentrations c = 1, 2, 3, with dots at the minima, and for a pure metal (c = 0). Right: effective coupling on cooling from right to left; it grows without limit in the scaling theory if antiferromagnetic (solid), only slowly in Kondo's first-order formula (dashed), and shrinks if ferromagnetic (dotted)](../../../figures/condensed-matter-physics/many-body-physics/kondo-resistivity-and-coupling.svg)

## Precise statement

A single impurity with spin $\vec S$ (in units of $\hbar$, quantum number $S = \frac12$ in the simplest case) sits at the origin of a free electron gas. Its coupling to the electrons is

$$
H_\text K = -J\,\vec S\cdot\vec s(0)
$$

where $\vec s(0)$ is the spin density of the conduction electrons at the origin, in units of $\hbar$, so in $\mathrm{m^{-3}}$. The constant $J$ is then in $\mathrm{J\,m^3}$. The sign follows this wiki's convention for magnetism: $J<0$ is **antiferromagnetic**, favouring antiparallel spins. Much of the literature on the Kondo effect writes $+J$ instead.

Let $N_0 = \frac12g(E_F)$ be the density of states at the Fermi energy for one spin direction, assumed constant in a band from $-D$ to $D$ around $E_F$. The strength of the coupling is the pure number

$$
g = -JN_0
$$

positive in the antiferromagnetic case. (It should not be confused with the function $g(E)$ or with a $g$-factor.) For small $g$ and $T$ well above $T_\text K$ the impurity resistivity is

$$
\rho_\text{imp} = c\,\rho_1\left[1+2g\ln\frac D{k_\text{B}T}+\dots\right],\qquad k_\text{B}T_\text K = D\,e^{-1/g}
$$

where $c$ is the concentration of impurities and $\rho_1\propto g^2$ a constant.

## Where the logarithm comes from

Consider an electron with energy $\varepsilon$ just above the Fermi level, scattered into another state of the same energy. We measure energies from $E_F$ and take $T = 0$. To first order the amplitude is $-J\,\vec S\cdot\vec s$, with $\vec s$ the spin operator of the electron, $\frac12$ times the Pauli matrices.

To second order the electron passes through an intermediate state of energy $\varepsilon'$, reached by a component $a$ of $\vec S\cdot\vec s = \sum_aS^as^a$ and left by a component $b$. There are two ways.

1. The electron goes to an **empty** state $\varepsilon'$, then to the final state. The impurity operators act in the order $S^bS^a$ (first $a$, then $b$). The energy denominator is $\varepsilon-\varepsilon'$.
2. An electron from an **occupied** state $\varepsilon'$ goes first to the final state, and then the incoming electron fills the hole. Now the impurity feels $b$ before $a$: the order is $S^aS^b$. The denominator is $-(\varepsilon-\varepsilon')$, and exchanging two electrons gives another minus sign.

In both cases the electron operators combine as $s^bs^a$. Let $f(\varepsilon')$ be $1$ for occupied and $0$ for empty states. The sum of the two is

$$
J^2N_0\int_{-D}^{D}\dd\varepsilon'\,\frac{(1-f)\,S^bS^a+f\,S^aS^b}{\varepsilon-\varepsilon'}\,s^bs^a
$$

with summation over $a$ and $b$. If the impurity had no spin operators, or if they commuted, the terms with $f$ would cancel. The Fermi sea would then have no influence, and the remaining integral is close to zero for a symmetric band. This is why ordinary impurities give no logarithm. For a spin,

$$
S^aS^b-S^bS^a = \mathrm i\sum_c\epsilon_{abc}S^c
$$

with $\epsilon_{abc}$ the antisymmetric symbol. The electron spin obeys the same rule, so $\sum_{ab}\epsilon_{abc}s^bs^a = -\mathrm i s^c$. The part that contains $f$ is therefore $\mathrm i(-\mathrm i)\,\vec S\cdot\vec s = \vec S\cdot\vec s$ times

$$
J^2N_0\int_{-D}^0\frac{\dd\varepsilon'}{\varepsilon-\varepsilon'} = J^2N_0\ln\frac{D+\varepsilon}\varepsilon\approx J^2N_0\ln\frac D\varepsilon
$$

It has the same form as the first-order amplitude. Together they give

$$
-J\,\vec S\cdot\vec s\left[1+g\ln\frac D\varepsilon\right]
$$

At temperature $T$ the edge of the Fermi distribution is smeared over $k_\text{B}T$, which replaces $\varepsilon$ in the logarithm for typical electrons. The resistivity is proportional to the squared amplitude, and squaring the bracket gives the factor $2g$. With $g>0$ it grows on cooling. With $g<0$ it falls.

## The resistance minimum

In a simple metal phonons contribute $AT^5$ to the resistivity at low temperature, with $A$ a constant. Add the impurity term and set the derivative to zero:

$$
5AT^4-\frac{2gc\rho_1}T = 0\quad\Rightarrow\quad T_\text{min} = \left(\frac{2g\rho_1c}{5A}\right)^{1/5}
$$

The minimum moves only as the fifth root of the concentration. A tenfold increase of $c$ raises $T_\text{min}$ by a factor $1.6$. The formula assumes that each impurity acts on its own, so that their contributions add in proportion to $c$.

## Below the Kondo temperature

The correction equals the leading term when $g\ln(D/k_\text{B}T) = 1$, so the expansion fails at $T_\text K$. A better method, due to Philip Anderson, removes the electrons far from the Fermi level step by step. Lower the cut-off from $D$ to $D-\dd D$. The amplitude above stays the same if $g$ is changed to compensate, $g(D)+g^2\ln D = \text{const}$ to this order, or

$$
\frac{\dd g}{\dd\ln D} = -g^2\quad\Rightarrow\quad g(D') = \frac g{1-g\ln(D/D')}
$$

Here $g(D')$ is the effective coupling of the electrons within $D'\sim k_\text{B}T$ of the Fermi level. The ferromagnetic coupling fades away. The antiferromagnetic one grows and diverges at $D' = k_\text{B}T_\text K$. The divergence is not real, since the equation holds only for small $g$. It does show that the low-temperature state is one of strong coupling.

For $S = \frac12$ the limit of very strong coupling is simple. One electron at the impurity site forms a singlet with it, a state of total spin zero, and the other electrons are kept away from that site. Kenneth Wilson's numerical renormalization group of the 1970s confirmed that the system passes smoothly from the free moment to this screened state. No phase transition occurs. As $T\to0$:

- the resistivity levels off at a finite maximum, with a correction proportional to $-(T/T_\text K)^2$;
- the susceptibility of the impurity stops following Curie's law and tends to a constant of order $C/T_\text K$, where $C$ is the Curie constant of the free moments;
- the entropy of the impurity falls from $k_\text{B}\ln2$ to zero.

## Worked example: iron in gold and silver

For iron in gold, fits to resistance measurements give $T_\text K\approx1\unit K$; for iron in silver, about $5\unit K$. (The best fits use spin $\frac32$ and three electron channels, and other choices of the spin change $T_\text K$ by up to a factor of two, so we use the simple formula only for orders of magnitude.) Take $D\approx E_F$. Both metals have $E_F\approx5.5\unit{eV}$, or $D/k_\text{B} = 6.4\times10^4\unit K$. Then

$$
g_\text{Au} = \frac1{\ln(6.4\times10^4)} = 0.090,\qquad g_\text{Ag} = \frac1{\ln(1.28\times10^4)} = 0.106
$$

A coupling $17\%$ larger multiplies $T_\text K$ by five. This sensitivity explains why Kondo temperatures of different alloys range from millikelvins to hundreds of kelvins. It also shows why a small $g$ can matter: at $10\unit K$ in gold, $g\ln(D/k_\text{B}T) = 0.79$, so the correction is no longer small.

The size of the screening cloud is estimated as $\hbar v_F/k_\text{B}T_\text K$, with $v_F = 1.4\times10^6\unit{m/s}$ the Fermi velocity. For gold this is $11\unit{\mu m}$, tens of thousands of atomic distances.

## Checks

**Dimensions.** $J$ in $\mathrm{J\,m^3}$ times $N_0$ in $\mathrm{J^{-1}\,m^{-3}}$ is a pure number.

**Consistency.** Expanding the scaling result for small $g$ gives $g[1+g\ln(D/D')]$, the perturbative bracket.

**The scale is unique.** Starting from any reduced cut-off $D'$ with $g(D')$, one finds $D'e^{-1/g(D')} = De^{-1/g}$. The Kondo temperature does not depend on where one stops.

## Common mistakes and limits

- **Expecting a phase transition at $T_\text K$.** It marks a smooth crossover, and different definitions differ by numerical factors.
- **Extending the logarithm to $T = 0$.** It holds only above $T_\text K$. The true resistivity is finite.
- **Thinking that any impurity gives a minimum of this kind.** The Kondo logarithm raises the resistivity on cooling only for a magnetic moment with antiferromagnetic coupling.
- **Forgetting other impurities.** At higher concentration the moments interact with each other through the electrons and may freeze in random directions before they are screened.

## Connections

The page combines the free moments of [paramagnetism](../magnetism/paramagnetism.md) with the sharp Fermi surface of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md). The factor $e^{-1/g}$ also appears in *BCS theory*, where a logarithm at the Fermi surface has a similar origin. The growth of a coupling at low energy resembles that of the strong force between *quarks*. In *quantum dots* a single trapped electron plays the part of the impurity, and there the Kondo effect raises the conductance.
