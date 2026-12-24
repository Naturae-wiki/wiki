---
id: quantum-mechanics/angular-momentum/addition-of-angular-momenta
title: Addition of angular momenta
summary: Combining two angular momenta into total angular momentum states, with allowed values from the triangle rule.
prerequisites:
  - quantum-mechanics/angular-momentum/spin
tags: [quantum-mechanics, angular-momentum, spin-orbit-coupling, triangle-rule]
aliases: [composizione dei momenti angolari, somma di momenti angolari, addizione dei momenti angolari]
references:
  - title: Angular momentum coupling
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Angular_momentum_coupling
    license: CC-BY-SA-4.0
    note: Checked that interacting parts conserve only the total, the triangle condition, and that strong magnetic fields undo LS coupling (Paschen-Back effect).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electron in an atom has orbital angular momentum and [spin](spin.md). A hydrogen atom has the spin of its electron and the spin of its proton. In each case the parts act on one another, and only the total angular momentum is conserved. We therefore need to know which values the total can take, and which states carry them. The answer is a short counting rule, and it organizes the energy levels of atoms, nuclei and hadrons.

## The idea in words

Two classical arrows of lengths $a$ and $b$ add up to an arrow whose length lies anywhere between $|a-b|$, when they are opposite, and $a+b$, when they are parallel. The three lengths can always be the sides of a triangle. In quantum mechanics the same limits hold for the quantum numbers, but the total moves between them only in whole steps.

The picture to keep in mind is one set of states described in two ways. In the first description we say how each part is oriented along $z$. In the second we say how large the total is and how the total is oriented along $z$. Neither description contains more states than the other. They are two bases of the same space, and each is convenient for different questions.

## Precise statement

Let $\vec J_1$ and $\vec J_2$ be two sets of operators that each obey the [angular momentum algebra](angular-momentum-algebra.md), and let every component of $\vec J_1$ commute with every component of $\vec J_2$, because they belong to different particles or to independent properties of one particle. The first has fixed quantum number $j_1$, with $2j_1+1$ states $|j_1,m_1\rangle$, and the second has fixed $j_2$. The states of the whole system form the [tensor product](../../algebra/linear-algebra/tensor-product.md) of the two spaces, which has dimension $(2j_1+1)(2j_2+1)$. The **total angular momentum** is

$$
\vec J=\vec J_1+\vec J_2 ,
$$

in $\mathrm{J\,s}$, where $\vec J_1$ acts only on the first factor and $\vec J_2$ only on the second.

The **product basis** consists of the states $|m_1,m_2\rangle=|j_1,m_1\rangle|j_2,m_2\rangle$, which have definite $J_{1z}$ and $J_{2z}$. The **total basis** consists of the states $|J,M\rangle$ with

$$
J^2|J,M\rangle=\hbar^2J(J+1)|J,M\rangle,\qquad J_z|J,M\rangle=\hbar M|J,M\rangle .
$$

The **triangle rule** states that the quantum number $J$ takes each of the values

$$
J=|j_1-j_2|,\ |j_1-j_2|+1,\ \dots,\ j_1+j_2
$$

exactly once, and that for each $J$ the number $M$ runs from $-J$ to $J$ in whole steps. (The letter $J$ is used both for the vector operator, with an arrow or an index, and for this pure number.)

## Why the total basis is a different basis

**The sum is an angular momentum.** Since the two sets commute, $[J_x,J_y]=[J_{1x},J_{1y}]+[J_{2x},J_{2y}]=\mathrm i\hbar(J_{1z}+J_{2z})=\mathrm i\hbar J_z$, and the other relations follow cyclically. All the results of the algebra apply to $\vec J$: its possible values are $J=0,\tfrac12,1,\dots$, and the states come in complete ladders. A difference $\vec J_1-\vec J_2$ would not work, because the signs on the right-hand side would come out wrong.

**What commutes with what.** Squaring the sum gives

$$
J^2=J_1^2+J_2^2+2\,\vec J_1\cdot\vec J_2 .
$$

The operators $J_1^2$ and $J_2^2$ commute with every component of both vectors, so $J_1^2,J_2^2,J^2,J_z$ all commute with one another. However, $J^2$ does not commute with $J_{1z}$ alone. Using $[J_{1x},J_{1z}]=-\mathrm i\hbar J_{1y}$ and $[J_{1y},J_{1z}]=\mathrm i\hbar J_{1x}$,

$$
[J^2,J_{1z}]=2[J_{1x},J_{1z}]J_{2x}+2[J_{1y},J_{1z}]J_{2y}=2\mathrm i\hbar\,(J_{1x}J_{2y}-J_{1y}J_{2x}) .
$$

This is not zero in general. The commutator $[J^2,J_{2z}]$ is the opposite, so the sum $J_z$ does commute with $J^2$. We must therefore choose between $(m_1,m_2)$ and $(J,M)$: apart from special states, the length of the total and the orientations of the parts are not definite together.

## Derivation of the triangle rule

The product states are already eigenstates of $J_z$, with $M=m_1+m_2$. Take $j_1\ge j_2$ and count how many product states have a given $M$; call this number $N(M)$.

A state with a given $M$ is fixed by $m_2$, because then $m_1=M-m_2$. The only condition is $|M-m_2|\le j_1$. If $0\le M\le j_1-j_2$, every one of the $2j_2+1$ values of $m_2$ satisfies it. If $M$ is larger, the condition removes the lowest values of $m_2$ and leaves those from $M-j_1$ to $j_2$. Hence

$$
N(M)=\begin{cases}2j_2+1 & 0\le M\le j_1-j_2\\ j_1+j_2-M+1 & j_1-j_2\le M\le j_1+j_2\end{cases}
$$

with $N(-M)=N(M)$, and $N(M)=0$ beyond $j_1+j_2$.

Now count the same states in the total basis. A ladder with quantum number $J$ has one state at each $M$ with $|M|\le J$. The ladders that reach the height $M=J$ but not $J+1$ are exactly those with quantum number $J$. The number of ladders of type $J$ is therefore

$$
n(J)=N(J)-N(J+1) .
$$

In the first range $N$ is constant, so $n(J)=0$ for $J<j_1-j_2$. From $J=j_1-j_2$ to $J=j_1+j_2$, $N$ drops by one at each step, so $n(J)=1$. This is the triangle rule.

![Left: the fifteen product states for j₁ = 2 and j₂ = 1 as points, with dashed diagonals joining equal M. Right: the number of states at each M equals the number of rungs at that height when the states are sorted into one ladder each for J = 3, 2 and 1](../../../figures/quantum-mechanics/angular-momentum/addition-states-and-ladders.svg)

The proof counts states but does not construct them. The change of basis is written

$$
|J,M\rangle=\sum_{m_1+m_2=M}\langle m_1,m_2|J,M\rangle\,|m_1,m_2\rangle ,
$$

and its numbers are the [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md), found by starting from the top state $|j_1+j_2,j_1+j_2\rangle=|m_1{=}j_1,m_2{=}j_2\rangle$ and lowering. The top state of each smaller $J$ is then the combination with $M=J$ orthogonal to the ladders already built.

## Worked examples

**Two spins one half.** Here $j_1=j_2=\tfrac12$, so $J=1$ (three states, the **triplet**) or $J=0$ (one state, the **singlet**). Solving the formula for $J^2$ for the scalar product gives

$$
\vec J_1\cdot\vec J_2=\tfrac{\hbar^2}{2}\left[J(J+1)-j_1(j_1+1)-j_2(j_2+1)\right],
$$

which is $+\tfrac14\hbar^2$ in the triplet and $-\tfrac34\hbar^2$ in the singlet. In the ground state of hydrogen the magnetic interaction between electron and proton has the form $H=A\,\vec S_e\cdot\vec S_p/\hbar^2$, where $\vec S_e$ and $\vec S_p$ are the two spins and $A$ is a positive energy. The product states with opposite spins are not eigenstates of $H$, but the triplet and the singlet are, with energies $A/4$ and $-3A/4$. Their separation is exactly $A$. The measured transition frequency is $1420.4\unit{MHz}$, so $A=h\nu=9.41\times10^{-25}\unit{J}=5.87\times10^{-6}\unit{eV}$. The corresponding wavelength is $21.1\unit{cm}$, the hydrogen line of radio astronomy.

**A p electron.** With orbital $\ell=1$ and spin $s=\tfrac12$, the six product states become $J=\tfrac32$ (four states) and $J=\tfrac12$ (two states). By the formula above, $\vec L\cdot\vec S$ equals $+\tfrac12\hbar^2$ in the first set and $-\hbar^2$ in the second. A spin-orbit energy proportional to $\vec L\cdot\vec S$ therefore splits one level into two.

Now prepare the electron in the product state $m_\ell=0$, spin up, and measure $J^2$. Let $P$ be the probability of $J=\tfrac32$. The mean of $\vec L\cdot\vec S$ in this state is zero: $L_xS_x$ and $L_yS_y$ change $m_\ell$, and $L_zS_z$ gives $0\cdot\tfrac12$. It must also equal $\tfrac12P-(1-P)$ in units of $\hbar^2$. Setting this to zero gives $P=\tfrac23$. No table of coefficients was needed.

## Checks

**Dimension.** The ladders must contain all the states. For $j_1=2$, $j_2=1$ we have $7+5+3=15=5\times3$. In general the sum of $2J+1$ over the $2j_2+1$ allowed values is their number times their mean, $(2j_2+1)(2j_1+1)$.

**Average energy.** Weighted by the number of states, the spin-orbit energies of the p electron give $4\cdot\tfrac12+2\cdot(-1)=0$. The interaction splits the level without moving its centre, as it must, because the trace of $\vec L\cdot\vec S$ over the product states is zero.

**Limiting cases.** If $j_2=0$, only $J=j_1$ is allowed: adding nothing changes nothing. For large quantum numbers define an angle by $\cos\theta=\vec J_1\cdot\vec J_2/(|\vec J_1||\vec J_2|)$. As $j_1,j_2\to\infty$ the extreme values of $J$ give $\cos\theta\to\pm1$, and the steps between them become fine, as for classical arrows.

## Common mistakes

- **Adding lengths.** The quantum numbers at the top of the range add, not the lengths. For two spins one half in the triplet, $|\vec J|=\sqrt2\,\hbar=1.41\hbar$, less than $2\cdot\tfrac{\sqrt3}{2}\hbar=1.73\hbar$. The angle defined above is $70.5^\circ$, so "parallel" spins are not exactly parallel.
- **Equating $M=0$ with $J=0$.** The triplet also has a state with $M=0$. Both it and the singlet are superpositions of up-down and down-up; they differ in the relative sign.
- **Skipping by two or mixing types.** $J$ changes in steps of one, and all the values are integers or all are half-integers, according to $j_1+j_2$.
- **Assuming that the total basis is always the right one.** It is suited to an interaction that depends on $\vec J_1\cdot\vec J_2$. In a strong external magnetic field that acts on each part separately, the product basis is closer to the true states. In the atomic case this is the Paschen-Back effect.
- **Forgetting identical particles.** For two electrons the overall state must also be antisymmetric under exchange, which can forbid some of the $J$ values allowed here.

## Connections

The page uses the ladders of the [angular momentum algebra](angular-momentum-algebra.md) and the two-state system of [spin](spin.md). In the language of groups it decomposes a product of two representations of [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md) into irreducible ones. More than two angular momenta are added one at a time. [Tensor operators](tensor-operators.md) apply the same rule to operators, which produces selection rules. The spin of a nucleus, on the page on [nuclear spin](../../nuclear-physics/nuclear-properties/nuclear-spin.md), is built by adding the orbital and spin parts of its nucleons, and the energies of the p-electron example lead to the fine structure of atoms.
