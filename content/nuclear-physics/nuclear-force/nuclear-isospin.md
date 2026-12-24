---
id: nuclear-physics/nuclear-force/nuclear-isospin
title: Isospin in nuclei
summary: Treating proton and neutron as two states of one particle, with approximate charge independence of the nuclear force.
prerequisites: [nuclear-physics/nuclear-force/nucleon-nucleon-scattering]
tags: [nuclear-physics, isospin, charge-independence, isobaric-analogue-states, mirror-nuclei]
aliases: [isospin nucleare, spin isobarico]
references:
  - title: Nuclear force
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_force
    license: CC-BY-SA-4.0
    note: Checked that the force is nearly independent of whether nucleons are protons or neutrons, and that Heisenberg's isospin labels the two.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A proton and a neutron have nearly the same mass, the same spin, and nearly the same strong interaction. If electric charge could be switched off, it would be hard to tell them apart. Nuclear physics takes this seriously: it treats them as two states of one particle, the **nucleon**, distinguished by a label called **isospin**. The label is worth having because it is almost conserved. It sorts nuclear levels into families spread over several nuclei, and it predicts some of their energies.

## The idea in words

Consider the spin of an electron in a magnetic field. The states "up" and "down" have different energies, but only because of the field; without it they are equivalent, and the laws do not prefer any direction. Heisenberg proposed in 1932 to describe proton and neutron in the same way. "Proton" and "neutron" correspond to up and down along an axis in an abstract space. The strong force has no preferred axis there, and the electric force acts as the external field that splits the states.

The consequence is familiar from spin. States come in multiplets, and the members of a multiplet would have the same energy without the splitting. Here the members belong to *different nuclei* with the same number of nucleons $A$.

## Precise statement

Each nucleon has isospin operators $\vec t=(t_1,t_2,t_3)$, dimensionless, with the algebra of a spin one half. The proton has $t_3=+\frac12$ and the neutron $t_3=-\frac12$. Many nuclear physics texts use the opposite sign; the choice made here is that of the page on [isospin of hadrons](../../particle-physics/symmetries/particle-isospin.md). The charge of a nucleon is $e\left(t_3+\frac12\right)$.

For a nucleus with $Z$ protons and $N$ neutrons the total isospin is $\vec T=\sum_i\vec t_i$, and

$$
T_3=\frac{Z-N}{2},\qquad T=|T_3|,\ |T_3|+1,\ \dots,\ \frac A2 .
$$

$T_3$ says which nucleus it is. $T$ is a property of the state, and it says in how many isobars that state appears: $2T+1$. Ground states usually have the smallest value allowed, $T=|T_3|$; a few odd-odd nuclei with $N=Z$ are exceptions.

Two different statements about the strong force $V$ should be kept apart:

- **Charge symmetry**: $V$ is unchanged when all protons and neutrons are interchanged. It relates proton-proton to neutron-neutron forces.
- **Charge independence**: $V$ commutes with all components of $\vec T$. It relates the neutron-proton force *in a state with $T=1$* to the other two as well.

The second is stronger and includes the first.

## Two nucleons and the exclusion principle

Couple two isospins one half. As for spins, the result is a triplet and a singlet:

$$
T=1:\quad pp,\quad \frac{pn+np}{\sqrt2},\quad nn;\qquad\qquad T=0:\quad \frac{pn-np}{\sqrt2} .
$$

The order of the letters says which nucleon is the first. The triplet is symmetric under exchange and the singlet is antisymmetric.

Since proton and neutron are now one kind of particle, the exclusion principle applies to every pair: the complete state must change sign when the two are exchanged. Three factors contribute. Exchanging the positions gives $(-1)^L$, with $L$ the relative orbital angular momentum. Exchanging the spins gives $(-1)^{S+1}$, which is $+1$ for the total spin $S=1$ and $-1$ for $S=0$. By the same argument exchanging the isospins gives $(-1)^{T+1}$. The product must be $-1$, so

$$
(-1)^{L+S+T}=-1\qquad\Longleftrightarrow\qquad L+S+T\ \text{odd}.
$$

For $L=0$ there are only two possibilities. One is $S=0$, $T=1$, open to $pp$, $np$ and $nn$. The other is $S=1$, $T=0$, open to $np$ only: this is the [deuteron](deuteron.md). It has no partners in the two-proton and two-neutron systems, because a state with $T=0$ is alone in its multiplet. Its absence from those systems does not contradict charge independence.

The dependence of the force on $T$ is usually written with $\vec\tau=2\vec t$. From $\vec T=\frac12(\vec\tau_1+\vec\tau_2)$ and $\tau_1^2=\tau_2^2=3$,

$$
T(T+1)=\tfrac14\left(6+2\,\vec\tau_1\cdot\vec\tau_2\right)\quad\Rightarrow\quad\vec\tau_1\cdot\vec\tau_2=2T(T+1)-3,
$$

which is $+1$ for $T=1$ and $-3$ for $T=0$. A potential $V_a(r)+V_b(r)\,\vec\tau_1\cdot\vec\tau_2$ is charge independent although it is different in the two channels.

## How good is the symmetry?

The page on [nucleon-nucleon scattering](nucleon-nucleon-scattering.md) gives scattering lengths for the channel $S=0$, $T=1$, after removing the Coulomb force: $-17.3\unit{fm}$ for $pp$, $-18.9\unit{fm}$ for $nn$ and $-23.7\unit{fm}$ for $np$. Exact charge independence would make them equal, and the last one looks very different.

The difference in the *force* is much smaller. The singlet state almost binds, and near that threshold the scattering length amplifies any change. Take a square well of radius $2.65\unit{fm}$. To obtain $-23.7\unit{fm}$ its depth must be $13.36\unit{MeV}$. To obtain $-18.1\unit{fm}$, the average of $pp$ and $nn$, it must be $13.02\unit{MeV}$, only 2.5% less. The $pp$ and $nn$ depths differ by less than 1%. Part of the remaining effect has a known origin: the charged and neutral pions, which carry the longest-range part of the force, have different masses.

## Worked example: the isobars with $A=14$

Carbon-14, nitrogen-14 and oxygen-14 have $T_3=-1,0,+1$. The ground states of carbon and oxygen have spin and parity $0^+$ and $T=1$. A third member of the triplet must exist in nitrogen-14, with the same $0^+$. The ground state of nitrogen-14 is $1^+$ and has $T=0$, but its first excited state, at $2.313\unit{MeV}$, is $0^+$. It is called the **isobaric analogue** of the other two.

The atomic masses put carbon-14 at $0.156\unit{MeV}$ and oxygen-14 at $5.144\unit{MeV}$ above the ground state of nitrogen-14. The triplet is therefore at $0.156$, $2.313$ and $5.144\unit{MeV}$, which hardly look equal. Two effects that do not come from the strong force must be removed.

**Mass difference.** Replacing a neutron by a hydrogen atom lowers the energy by $(m_n-M_\mathrm H)c^2=0.782\unit{MeV}$. The Coulomb energy therefore increases by more than the levels do:

$$
\mathrm C\to\mathrm N:\ 2.156+0.782=2.94\unit{MeV},\qquad
\mathrm N\to\mathrm O:\ 2.832+0.782=3.61\unit{MeV}.
$$

**Coulomb energy.** The number of proton pairs is $Z(Z-1)/2$, so take $E_C=b\,Z(Z-1)$, with $b$ the same for the three isobars. The product is $30$, $42$ and $56$. The first step fixes $b=2.94/12=0.245\unit{MeV}$. The second step is then predicted to be $14b=3.43\unit{MeV}$, and the measured value is $3.61\unit{MeV}$. The error, $0.19\unit{MeV}$, is small compared with the total shifts.

A uniform sphere of radius $R$ would have $b=\frac35(1.440\unit{MeV\,fm})/R$, which gives $R=3.5\unit{fm}$. This is larger than the $2.9\unit{fm}$ of the rule $1.2A^{1/3}\unit{fm}$, but reasonable: the nucleons being changed are the least bound, and they stay near the surface.

![Left: measured energies of the A = 14 isobars above the ground state of nitrogen-14. The three 0+ states with T = 1 lie at 0.16, 2.31 and 5.14 MeV. Right: with the Coulomb energy and the neutron-hydrogen mass difference removed they lie at 2.31, 2.31 and 2.50 MeV, while the T = 0 state of nitrogen, dashed, has no partners](../../../figures/nuclear-physics/nuclear-force/isobar-triplet-a14.svg)

With the corrections made, the three states line up, as the figure shows. The $T=0$ state remains alone, more than $2\unit{MeV}$ lower, like the deuteron.

## Mirror nuclei

Two nuclei with $Z$ and $N$ interchanged are called **mirror nuclei**. They test charge symmetry alone. Tritium ($^3\mathrm H$) and helium-3 have binding energies of $8.482$ and $7.718\unit{MeV}$. Helium-3 has one pair of protons, tritium has none. If the whole difference of $0.764\unit{MeV}$ were the Coulomb energy of two point charges, their effective distance would be $1.440/0.764=1.9\unit{fm}$, a sensible value for such a small nucleus. In heavier mirror pairs whole sequences of excited levels correspond one to one in spin, parity and approximate energy.

## Isospin as a selection rule

If $T$ is conserved, a reaction through the strong force cannot change it. The deuteron, helium-4 and oxygen-16 all have $T=0$ in their ground states. The reaction $^{16}\mathrm O+d\to{}^{14}\mathrm N+{}^4\mathrm{He}$ can therefore leave nitrogen-14 in its ground state but should not populate the $T=1$ state at $2.313\unit{MeV}$. That level is indeed produced only weakly. It is not completely absent, because the Coulomb force mixes states of different $T$.

## Checks

- **Counting.** Two nucleons have $2\times2=4$ charge states, equal to $3+1$.
- **Charge.** Summing $e\left(t_3+\frac12\right)$ over nucleons gives $e(T_3+A/2)=eZ$, as it must.
- **Limit without charge.** With $b\to0$ and equal masses the members of a multiplet coincide, and the most stable isobars are those with $N\approx Z$.

## Common mistakes and limits

- **Saying that $np$ and $pp$ forces are the same.** They are nearly the same only in the same state of $L$, $S$ and $J$. The $np$ system also has the $T=0$ states, where the force is different.
- **Confusing $T$ with $T_3$.** $T_3$ is fixed by $Z$ and $N$. Nitrogen-14 has $T_3=0$ throughout its spectrum, but its levels have $T=0$ or $T=1$.
- **Thinking that isospin is useless in heavy nuclei.** The Coulomb energy there is large, but it is nearly uniform over the nucleus, so it shifts the levels much more than it mixes them. Analogue states are found also in heavy nuclei, at high excitation energy.
- **Confusing isospin with ordinary spin.** Rotations in isospin space change protons into neutrons and leave positions and spins untouched.

## Connections

The coupling rules are those of the [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md). In particle physics the same symmetry follows from the near equality of the up and down quarks, as explained on the page on [isospin of hadrons](../../particle-physics/symmetries/particle-isospin.md). The factor $\vec\tau_1\cdot\vec\tau_2$ appears in the force due to pion exchange, described with the *Yukawa potential*, and transitions between analogue states are among the simplest cases of *beta decay*.
