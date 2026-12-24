---
id: nuclear-physics/nuclear-properties/nuclear-spin
title: Nuclear spin
summary: Total angular momentum of a nucleus, with rules for ground-state spin and parity.
prerequisites: []
tags: [nuclear-physics, spin, parity, angular-momentum, shell-model]
aliases: [spin nucleare, spin e parità dei nuclei]
references:
  - title: "Nuclear shell model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nuclear_shell_model"
    license: "CC-BY-SA-4.0"
    note: "Rules for ground-state spin and parity of even-even, odd-A and odd-odd nuclei; magic numbers; the oxygen-17 example; limits of the model."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A nucleus is a bound system of protons and neutrons, each with an intrinsic spin of one half and, in the picture of nucleons moving in a common potential, an orbital angular momentum as well. The total of all these, the angular momentum of the nucleus as a whole in its own rest frame, is called the **nuclear spin**. From outside, the nucleus behaves like a single particle carrying that spin: it is what gives a nucleus its magnetic moment, what splits atomic lines into hyperfine components, what an NMR scanner flips, and what decides whether a nucleus is a boson or a fermion. Most of the angular momentum cancels in pairs, so a heavy nucleus with hundreds of nucleons usually has a spin of only a few units, and the rules that predict it, together with its **parity**, are among the first successes of the shell model.

## Definition

The nuclear spin is the total angular momentum operator $\vec I=\sum_{k=1}^{A}(\vec\ell_k+\vec s_k)$, summed over the $A$ nucleons, with $\vec\ell_k$ the orbital and $\vec s_k$ the spin angular momentum of nucleon $k$. Like any quantum [angular momentum](../../mechanics/angular-momentum/angular-momentum.md), its square and one component have sharp values in a stationary state:

$$
|\vec I|^2=I(I+1)\hbar^2,\qquad I_z=M_I\hbar,\quad M_I=-I,-I+1,\dots,I ,
$$

with $\hbar=1.055\times10^{-34}\unit{J\,s}$. The number $I$, a non-negative integer or half-integer, is what is quoted as "the spin" of the nucleus; a state of spin $I$ has $2I+1$ substates. In nuclear physics the same quantity is often written $J$, especially for excited states.

The strong and electromagnetic interactions do not distinguish a system from its mirror image, so a nuclear state also has a definite **parity** $\pi=\pm1$, its sign under the inversion $\vec r\to-\vec r$ of all coordinates. A nucleon in an orbit of orbital quantum number $\ell$ contributes $(-1)^\ell$, and the parity of the nucleus is the product over nucleons. Spin and parity are quoted together as $I^\pi$: for example $0^+$, $\tfrac52^+$, $\tfrac72^-$.

## Integer or half-integer

Each nucleon has total angular momentum $j=\ell\pm\tfrac12$, a half-integer. Adding two angular momenta $j_1$ and $j_2$ gives values from $|j_1-j_2|$ to $j_1+j_2$ in integer steps (the rule behind [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md)), so the sum of two half-integers is an integer, and the sum of an integer and a half-integer is a half-integer. By induction over the $A$ nucleons:

- if the mass number $A$ is even, $I$ is an integer, and the nucleus is a boson;
- if $A$ is odd, $I$ is a half-integer, and the nucleus is a fermion.

This does not depend on any model of the forces, only on the nucleons being spin-one-half particles.

## Ground-state rules

Which value occurs in the ground state does depend on the forces. Two facts carry most of the weight. First, nucleons fill single-particle levels $n\ell_j$ of a mean potential with a strong spin-orbit term, in the order shown in the figure, with large gaps after the magic numbers 2, 8, 20, 28, 50, 82 and 126; a level $j$ holds $2j+1$ protons or $2j+1$ neutrons. Second, the short-range attraction between nucleons makes two identical nucleons in the same level couple to total angular momentum zero, because the pair with opposite $m$ values overlaps most in space. This **pairing** gives:

- **Even $Z$, even $N$:** all nucleons paired, so $I^\pi=0^+$. There is no known exception for ground states.
- **Odd $A$:** the paired nucleons contribute nothing, and the spin and parity are those of the single unpaired nucleon: $I=j$ and $\pi=(-1)^\ell$ of its level. A level that is full except for one nucleon (a *hole*) gives the same $j$ and parity as one nucleon in it.
- **Odd $Z$, odd $N$:** one unpaired proton ($j_p$, $\ell_p$) and one unpaired neutron ($j_n$, $\ell_n$). The parity is $(-1)^{\ell_p+\ell_n}$, and the spin is one of the values from $|j_p-j_n|$ to $j_p+j_n$; which one wins depends on the residual interaction, and empirical rules exist for it.

![Single-particle levels of the shell model up to 50, schematic, with parity, capacity 2j+1 and running total; magic totals in bold. Arrows mark the level of the odd nucleon in oxygen-17, nitrogen-15 and calcium-41](../../../figures/nuclear-physics/nuclear-properties/shell-model-levels-and-spins.svg)

## Worked examples

**Oxygen-17** ($Z=8$, $N=9$). The eight protons and the first eight neutrons fill $1s_{1/2}$, $1p_{3/2}$ and $1p_{1/2}$ and pair off. The ninth neutron goes into $1d_{5/2}$, with $\ell=2$ and $j=\tfrac52$, so $I^\pi=\tfrac52^+$, as measured.

**Nitrogen-15** ($Z=7$, $N=8$). The neutrons fill the shell up to 8; the seven protons fill $1s_{1/2}$ (2) and $1p_{3/2}$ (4) and leave one proton in $1p_{1/2}$, which is one short of full. Either way of seeing it gives $j=\tfrac12$, $\ell=1$: $I^\pi=\tfrac12^-$. The mirror nucleus oxygen-15, with a neutron missing from the same level instead, is also $\tfrac12^-$.

**Calcium-41** ($Z=20$, $N=21$). Twenty protons and twenty neutrons fill the shells up to 20; the 21st neutron enters $1f_{7/2}$ ($\ell=3$), so $I^\pi=\tfrac72^-$.

**Heavy nuclei.** Lead-208, with $Z=82$ and $N=126$, is doubly magic and $0^+$. Lead-207 lacks one neutron from the last level below 126, $3p_{1/2}$, and is $\tfrac12^-$; bismuth-209 has one proton beyond 82, in $1h_{9/2}$, and is $\tfrac92^-$.

**An odd-odd case: the deuteron.** One proton and one neutron, both in $1s_{1/2}$: the parity is $(+1)(+1)=+$ and the spin can be 0 or 1. The measured ground state is $1^+$, with the two spins parallel; the $0$ combination is not bound.

## Checks

- **Spin and statistics.** Nitrogen-14 has $A=14$ and spin $1$. Before the neutron was known, a nucleus of 14 protons and 7 electrons would have had 21 spin-one-half particles and a half-integer spin; band spectra of the $\mathrm{N_2}$ molecule showed nitrogen nuclei to be bosons instead, one of the arguments that led to the neutron.
- **Counting.** The capacities in the figure, $2,4,2,6,2,4,8,4,6,2,10$, add up to $2,8,20,28,50$ at the gaps, which is a check of the level scheme against the magic numbers.
- **Where it fails.** Fluorine-19 ($Z=9$, $N=10$) has one proton beyond 8, which the rules put in $1d_{5/2}$, giving $\tfrac52^+$; the measured spin is $\tfrac12^+$. Between closed shells, nuclei are often deformed, and the order of nearby levels changes; the rules work best near magic numbers.

## Common mistakes

- **Adding magnitudes.** Angular momenta add as quantum vectors, not as numbers: two spin-$\tfrac12$ nucleons give $0$ or $1$, not just $1$.
- **Confusing $I$ with $|\vec I|$.** The length of the spin vector is $\sqrt{I(I+1)}\,\hbar$; for $I=\tfrac12$ that is $0.866\,\hbar$, not $0.5\,\hbar$.
- **Forgetting the orbital part.** Nuclear spin is not just the sum of nucleon spins: in oxygen-17 the odd neutron's $\tfrac52$ is $\ell=2$ plus $s=\tfrac12$.
- **Using the rules for excited states.** They predict ground states; the same nucleus has excited states of many other spins.
- **Mixing up atomic and nuclear spin.** The total angular momentum of an atom includes electrons; the nuclear spin $I$ is only the nucleus, and their coupling produces hyperfine structure.

## Connections

Nuclear spin builds on [angular momentum](../../mechanics/angular-momentum/angular-momentum.md) and on the quantum rules for adding it, and sits beside [nuclear size](nuclear-size.md) among the static properties of nuclei. Later pages use it directly: *nuclear electromagnetic moments*, which can only exist for certain spins (a magnetic dipole needs $I\ge\tfrac12$, an electric quadrupole $I\ge1$); the *nuclear shell model*, which explains the level order assumed here; and *gamma decay*, whose selection rules are stated in terms of the change of $I^\pi$ between initial and final states. Nuclei with $I=\tfrac12$, such as hydrogen-1, carbon-13 and phosphorus-31, are the workhorses of magnetic resonance.
