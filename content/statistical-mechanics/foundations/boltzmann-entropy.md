---
id: statistical-mechanics/foundations/boltzmann-entropy
title: Boltzmann entropy
summary: Entropy as Boltzmann's constant times the logarithm of the number of microstates.
prerequisites:
- statistical-mechanics/foundations/microcanonical-ensemble
tags: [statistical-mechanics, entropy, microstates, temperature, second-law]
aliases: [entropia di Boltzmann, formula di Boltzmann per l'entropia]
references:
  - title: Boltzmann's entropy formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Boltzmann%27s_entropy_formula
    license: CC-BY-SA-4.0
    note: Checked Boltzmann's role in the 1870s, Planck's writing of the formula around 1900, the meaning of W and the relation to the Gibbs entropy.
  - title: Ludwig Boltzmann
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ludwig_Boltzmann
    license: CC-BY-SA-4.0
    note: Checked that the formula is on Boltzmann's tombstone and that Planck named the constant after him.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Thermodynamics defines [entropy](../../thermodynamics/second-law/entropy.md) through heat and temperature, and observes that it never decreases in an isolated system. It does not say what entropy is, or why it behaves in this way. Boltzmann's answer is that entropy measures the number of microscopic arrangements hidden behind one macroscopic description. This page states the formula, shows why it must contain a logarithm, derives temperature and pressure from it, and turns the second law into a statement about overwhelming probabilities.

## The idea in words

Many microstates look the same from outside. A gas spread evenly through a box can be realized in vastly more ways than a gas gathered in one corner. If all microstates of an isolated system are equally likely, as the [microcanonical ensemble](microcanonical-ensemble.md) assumes, the system will almost always be found in the macroscopic condition that has the most microstates. Entropy is a convenient measure of that number, and "entropy increases" means "the system moves to conditions that can be realized in more ways".

The numbers involved are so large that we take their logarithm. There is also a deeper reason for the logarithm: when two systems are put side by side, their numbers of arrangements multiply, while their entropies must add.

## Precise statement

For an isolated system with energy $E$ (known to within a small width $\delta E$), volume $V$ and $N$ particles, let $\Omega(E,V,N)$ be the number of accessible microstates. The **Boltzmann entropy** is

$$
S(E,V,N) = k_\text{B}\ln\Omega(E,V,N)
$$

where $k_\text{B}=1.380649\times10^{-23}\unit{J/K}$ is the Boltzmann constant. $\Omega$ is a pure number, so $S$ is measured in $\mathrm{J/K}$.

The same formula is used for a single **macrostate** $M$ of the system, such as "a third of the energy is in the left half". If $W(M)$ is the number of microstates in it, then $S(M)=k_\text{B}\ln W(M)$, and since the microstates are equally likely, the probability of $M$ is

$$
P(M) = \frac{W(M)}{\Omega} = e^{[S(M)-S]/k_\text{B}}
$$

Boltzmann established the logarithmic relation between entropy and probability in the 1870s; the compact form $S=k\log W$, carved on his tombstone, was written by Planck around 1900. $W$ comes from *Wahrscheinlichkeit*, German for probability, and $\log$ means the natural logarithm.

## Why a logarithm

Let the entropy be some smooth function $S=f(\Omega)$. Two independent systems with $\Omega_1$ and $\Omega_2$ microstates have $\Omega_1\Omega_2$ microstates together, because each state of the first can be combined with each of the second. Entropy is additive, so

$$
f(\Omega_1\Omega_2) = f(\Omega_1)+f(\Omega_2)
$$

Treat $\Omega_1=x$ and $\Omega_2=y$ as continuous variables and differentiate with respect to $y$: $x f'(xy)=f'(y)$. Setting $y=1$ gives $f'(x)=f'(1)/x$, so $f(x)=f'(1)\ln x+\text{const}$. Putting $x=y=1$ in the original equation gives $f(1)=0$, so the constant is zero. Only a logarithm works, and its prefactor sets the unit. The value $k_\text{B}$ makes the result agree with the kelvin scale, as the ideal gas shows below.

## Temperature and pressure from counting

**Two systems exchanging energy.** Let systems A and B be in thermal contact and isolated from everything else, with $E_A+E_B=E$ fixed. The number of microstates in which A has energy $E_A$ is $\Omega_A(E_A)\,\Omega_B(E-E_A)$, so the entropy of that division is $S_A(E_A)+S_B(E-E_A)$. The most probable division maximizes it. Setting the derivative with respect to $E_A$ to zero,

$$
\frac{\partial S_A}{\partial E_A} - \frac{\partial S_B}{\partial E_B} = 0
$$

The minus sign comes from $E_B=E-E_A$. Two bodies in thermal equilibrium have the same temperature, so $\partial S/\partial E$ must be a function of temperature alone. Comparison with the [fundamental relation](../../thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation.md) $\dd S=(\dd E+p\,\dd V)/T$ (at constant $N$) identifies it, together with the pressure $p$:

$$
\frac1T = \left(\frac{\partial S}{\partial E}\right)_{V,N},\qquad \frac pT = \left(\frac{\partial S}{\partial V}\right)_{E,N}
$$

**Direction of heat flow.** If the temperatures differ, moving a small energy $\delta Q$ from A to B changes the total entropy by $\delta Q\,(1/T_B-1/T_A)$, which is positive when $T_A>T_B$. Heat flows from hot to cold because that direction leads to more microstates.

**Ideal gas.** For $N$ free atoms the microcanonical count gives $\Omega\propto V^NE^{3N/2-1}$. For large $N$ the $-1$ is negligible and

$$
S = Nk_\text{B}\ln V+\tfrac32Nk_\text{B}\ln E+(\text{terms without }E,V)
$$

Then $1/T=\frac32Nk_\text{B}/E$, so $E=\frac32Nk_\text{B}T$, and $p/T=Nk_\text{B}/V$, which is the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) $pV=Nk_\text{B}T$. Had we chosen another prefactor in $S$, the gas constant would come out wrong: this is what fixes $k_\text{B}$.

## Worked example: two solids sharing energy

Model a solid as $M$ oscillators, each able to hold any whole number of energy quanta of size $\epsilon$. The number of ways to put $q$ quanta in $M$ oscillators is found by drawing $q$ dots and $M-1$ dividing bars in a row and choosing which places are bars:

$$
\Omega(M,q) = \binom{q+M-1}{q}
$$

Solid A has $30$ oscillators, solid B has $60$, and they share $90$ quanta. The figure shows $\ln\Omega_A$, $\ln\Omega_B$ and their sum for every division.

![Left: entropies of solid A (30 oscillators), solid B (60 oscillators) and their sum against the number of quanta in A out of 90; the sum is largest at about 30, where the two slopes are equal and opposite. Right: the probability of each division, which becomes much narrower when both solids and the energy are ten times larger. In the axis label k is the Boltzmann constant](../../../figures/statistical-mechanics/foundations/entropy-of-two-solids.svg)

At $q_A=30$ the entropies are $S_A=38.6\,k_\text{B}$ and $S_B=79.9\,k_\text{B}$, in total $118.5\,k_\text{B}$. This is one quantum per oscillator in both solids, and it is also the mean value of $q_A$ (the single most probable value is $29$, a small effect of the finite size). If instead A held $60$ of the $90$ quanta, the total would be $108.2\,k_\text{B}$, and the division would be less likely by the factor $e^{108.23-118.48}\approx3.5\times10^{-5}$. For solids ten times larger the corresponding factor is $5\times10^{-45}$. The relative standard deviation of A's share of the energy falls from $7.0\%$ to $2.2\%$ of the total, a factor close to $\sqrt{10}$.

**Temperature.** For large $M$ and $q$, Stirling's formula $\ln n!\simeq n\ln n-n$ gives $\partial\ln\Omega/\partial q=\ln[(q+M)/q]$. With one quantum per oscillator this is $\ln2$. Since $E=q\epsilon$, $1/T=(k_\text{B}/\epsilon)\ln2$. If $\epsilon/k_\text{B}=200\unit K$, a typical size for vibrations in a solid, then $T=200\unit K/\ln2=289\unit K$, for both solids.

## Checks

**Free expansion.** Let one mole of ideal gas double its volume at constant energy. Then $\Omega$ is multiplied by $2^{N_A}$, with $N_A=6.022\times10^{23}$, and $\Delta S=k_\text{B}N_A\ln2=R\ln2=5.76\unit{J/K}$, where $R=N_Ak_\text{B}$ is the gas constant. This is the value found for the [free expansion](../../thermodynamics/first-law/free-expansion.md) by thermodynamic methods.

**The width $\delta E$.** Changing $\delta E$ by a factor $100$ adds $k_\text{B}\ln100=4.6\,k_\text{B}$ to the entropy. Compared with a macroscopic $S$ of order $10^{23}k_\text{B}$ this is nothing, so the arbitrary choice has no consequence.

**A single state.** If $\Omega=1$, then $S=0$. A system with a unique ground state has zero entropy at the lowest energy, in line with the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md).

**How rare are violations?** Heat of one microjoule passing from a body at $299\unit K$ to one at $300\unit K$ would lower the entropy by $1.11\times10^{-11}\unit{J/K}$, that is $8.1\times10^{11}k_\text{B}$. The probability of finding such a fluctuation is of order $e^{-8\times10^{11}}$. The second law is statistical, but for ordinary bodies its exceptions are never seen.

## Common mistakes and limits

- **Entropy as "disorder".** The word is vague and sometimes misleading. Entropy counts microstates compatible with given macroscopic data; use the count, not the impression.
- **Speaking of the entropy of a microstate.** A single microstate belongs to a macrostate, and it is the macrostate that has $W$ and an entropy.
- **Expecting entropy to be non-decreasing for each part.** A cooling body loses entropy. The total of the isolated whole is what grows.
- **Using $k_\text{B}\ln\Omega$ when the states are not equally likely.** For general probabilities $P_i$ the formula is the Gibbs entropy $S=-k_\text{B}\sum_iP_i\ln P_i$. With $P_i=1/\Omega$ for $\Omega$ states it gives $-k_\text{B}\ln(1/\Omega)=k_\text{B}\ln\Omega$, the present case.
- **Ignoring the size.** Fluctuations around the maximum are visible in small systems. "Entropy is maximal" is a precise statement only when the number of particles is large.

## Connections

The formula turns the counting of the [microcanonical ensemble](microcanonical-ensemble.md) into thermodynamics, and gives a microscopic meaning to the [principle of increase of entropy](../../thermodynamics/second-law/principle-of-increase-of-entropy.md). Two pages follow directly. The *Gibbs paradox* asks which arrangements of identical particles should count as different. The *canonical ensemble and partition function* applies the two-system argument when B is a very large reservoir. How the entropy grows in time in a dilute gas is the subject of the *H-theorem*.
