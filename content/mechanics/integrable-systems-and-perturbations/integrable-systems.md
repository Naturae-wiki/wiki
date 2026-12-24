---
id: mechanics/integrable-systems-and-perturbations/integrable-systems
title: "Integrable systems"
summary: "The Liouville-Arnold theorem: n conserved quantities in involution and motion on invariant tori."
prerequisites: [mechanics/hamiltonian-mechanics/action-angle-variables, mechanics/hamiltonian-mechanics/poisson-brackets]
tags: [hamiltonian-mechanics, integrability, action-angle]
aliases: [sistemi integrabili]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Some mechanical problems can be solved completely: the harmonic oscillator, the planet around its star, the symmetric spinning top. Others, such as three bodies attracting one another, cannot, however hard one tries. The difference is not a matter of skill. Solvable systems have enough conserved quantities to force each motion onto a smooth surface shaped like a torus, on which it winds steadily for ever. Such systems are called **integrable**. The picture to keep in mind is a thread wound around a doughnut at constant slope: it either joins up with itself after a few turns, or goes on for ever and covers the surface more and more densely.

## Definition

Consider a system with $n$ degrees of freedom, so that phase space has dimension $2n$, and a Hamiltonian $H(q,p)$ that does not depend on time. It is **integrable in the sense of Liouville** if there are $n$ smooth functions $F_1=H,F_2,\dots,F_n$ on phase space such that

- each is conserved: $\{F_i,H\}=0$;
- they are **in involution**: $\{F_i,F_j\}=0$ for all $i,j$, where the braces are [Poisson brackets](../hamiltonian-mechanics/poisson-brackets.md);
- they are independent: their gradients are linearly independent at almost every point.

Why $n$, and not $2n-1$, the number that would pin the motion down to a curve? Because the second condition makes each $F_j$ do double duty. It restricts the motion to the surface $F_j=c_j$, and it also generates a flow, $\dot z=\{z,F_j\}$, along which all the other $F_i$ are constant. So $n$ functions give $n$ restrictions and $n$ independent directions of motion within what is left, and the dimensions match: $2n-n=n$.

With $n=1$ the energy alone is enough. Every system with one degree of freedom and a time-independent Hamiltonian is integrable.

## The Liouville-Arnold theorem

**Theorem.** Let $M_c$ be a set of states on which all the $F_i$ have fixed values $c_i$. If $M_c$ is compact (closed and bounded) and connected, and the $F_i$ are independent on it, then $M_c$ is an $n$-dimensional torus. In a neighbourhood of it there are [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) $(J_i,\theta_i)$ for which $H$ depends on the actions only, and

$$
\dot J_i=0,\qquad \dot\theta_i=\omega_i(J)=\frac{\partial H}{\partial J_i} .
$$

**Why a torus?** Here is the main idea, without the technical details. Start from a point of $M_c$ and follow the flow of $F_1$ for a time $t_1$, then that of $F_2$ for $t_2$, and so on. Because the brackets vanish, the flows never leave $M_c$, and they can be carried out in any order with the same result. Every point of $M_c$ can be reached in this way, so the "times" $(t_1,\dots,t_n)$ serve as coordinates on it. But $M_c$ is bounded, while the space of times is not, so different sets of times must lead to the same point. The sets of times that lead back to the starting point form a regular lattice. The surface is therefore a space with coordinates that repeat periodically in $n$ independent directions: a torus.

In practice the solution then requires only integrals and the inversion of functions, which is what *solvable by quadratures* means.

## Motion on a torus

Each angle advances at its own constant rate. What the orbit looks like depends on the ratios of the frequencies.

- If all ratios $\omega_i/\omega_j$ are rational, the orbit closes and the motion is periodic.
- If there is no relation $k_1\omega_1+\dots+k_n\omega_n=0$ with whole numbers $k_i$ that are not all zero, the orbit never closes and covers the torus densely. The motion is **quasi-periodic**.
- For $n\geq3$ there are intermediate cases. With frequencies $1$, $2$ and $\sqrt2$, the orbit fills only a two-dimensional torus inside the three-dimensional one.

![An orbit on an invariant torus: with incommensurate frequencies it never closes and covers the torus densely.](../../../figures/mechanics/integrable-systems-and-perturbations/torus-orbit.svg)

Since the frequencies depend on the actions, neighbouring tori generally have different ratios, some rational and some not. Two orbits that start close together drift apart in proportion to the time. Exponential separation can occur only on exceptional sets such as separatrices, where the theorem does not apply, so an integrable system shows no chaos.

## Worked example: motion in a central force

A particle of mass $m$ moves in a plane under a [central force](../gravitation-and-central-forces/central-forces.md) with potential energy $V(r)$. There are two degrees of freedom, and two conserved quantities, $H$ and the angular momentum $L=p_\varphi$. Because $\varphi$ does not appear in $H$, $\{L,H\}=0$. The system is integrable for every $V(r)$. The two angles describe the oscillation in $r$ (angle $\theta_1$) and the turning around the centre ($\theta_2$).

Take $V=-\kappa/r-s/r^2$, with $\kappa$ and $s$ positive. The extra term can be absorbed in the centrifugal term $L^2/(2mr^2)$, which becomes $(L^2-2ms)/(2mr^2)$. The radial motion is therefore that of a Kepler problem with $L$ replaced by $L'=\sqrt{L^2-2ms}$, where $L^2>2ms$ is assumed. The Kepler result $H=-m\kappa^2/\big(2(J_1+L)^2\big)$, quoted in [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md), becomes

$$
H=-\frac{m\kappa^2}{2\left(J_1+\sqrt{J_2^2-2ms}\right)^2},\qquad J_2=L .
$$

Differentiating with respect to the two actions,

$$
\omega_1=\frac{m\kappa^2}{(J_1+L')^3},\qquad \omega_2=\omega_1\,\frac{L}{L'} .
$$

**Numbers.** In units with $m=\kappa=L=1$, choose $s=5/18=0.278$. Then $L'=\sqrt{1-5/9}=2/3$ and $\omega_2/\omega_1=3/2$: while the particle completes two oscillations in $r$ it goes three times round the centre, and the orbit closes. For the orbit in the figure, $E=-0.785$ and $J_1=0.1316$, so $\omega_1=(0.1316+0.6667)^{-3}=1.966$. The orbit should close after $2\times2\pi/\omega_1=6.39$ time units, and direct numerical integration of Newton's equations confirms it. With $s\approx0.2291$ the ratio is $1.3586$, chosen to be irrational. The orbit is then a rosette that never closes and fills the ring between its smallest and largest distance.

![Two orbits in the central potential energy −κ/r − s/r², and the same orbits drawn on the torus of the two angles, cut open into a square. When the frequency ratio is 3/2 the orbit closes after two radial oscillations, and the straight line on the torus closes too. When the ratio is irrational the orbit never closes; seven radial oscillations are shown. Dotted circles mark the smallest and the largest distance from the centre.](../../../figures/mechanics/integrable-systems-and-perturbations/central-orbit-on-torus.svg)

**Check of a limit.** For $s\to0$, $L'\to L$ and the ratio becomes $1$: the orbit closes after one turn, as a Kepler ellipse must.

## Which systems are integrable?

- [Coupled oscillators](../oscillations/coupled-oscillators.md) with linear forces: the energy of each normal mode is conserved.
- Motion in any central force in space: $H$, $L^2$ and $L_z$ are in involution. The three components of $\vec L$ are not, since $\{L_x,L_y\}=L_z$.
- The heavy [symmetric top](../rigid-body/symmetric-top.md) with one point fixed: the energy and two components of angular momentum.
- Some systems with infinitely many degrees of freedom, such as the *Korteweg-de Vries* equation of shallow-water waves, with infinitely many conserved quantities and [solitons](../../quantum-field-theory/non-perturbative-solutions/solitons.md) that pass through each other unharmed.

The Kepler problem has more conserved quantities than it needs, because the [Runge-Lenz vector](../gravitation-and-central-forces/runge-lenz-vector.md) is constant too. Such systems are called *superintegrable*, and their orbits fill tori of lower dimension: here, closed curves.

These are exceptions. The general [three-body problem](../gravitation-and-central-forces/three-body-problem.md) and the double pendulum have too few conserved quantities, and some of their orbits are chaotic. A [Poincaré section](../nonlinear-dynamics-and-chaos/poincare-sections.md) shows the difference at a glance: the orbits of an integrable system with two degrees of freedom trace smooth curves, while chaotic ones scatter over an area.

## Common mistakes and limits

- **"Integrable means that a formula for $q(t)$ exists."** The integrals may have no elementary form. What counts is the structure of the motion.
- **Counting conserved quantities without checking brackets.** $L_x,L_y,L_z$ are three, but they are not in involution.
- **"Irrational ratio means chaos."** Quasi-periodic motion is regular and predictable.
- **Unbounded motion.** If $M_c$ is not compact, as in scattering, it need not be a torus.
- **Exceptional level sets.** Where the $F_i$ are not independent, the theorem does not apply. On the separatrix of a pendulum there are no action-angle variables.
- **Failing to find conserved quantities proves nothing.** They may be there unnoticed; the Toda chain of masses with exponential springs is a famous case.

## Connections

This page builds on [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) and [Poisson brackets](../hamiltonian-mechanics/poisson-brackets.md). Many explicit cases come from separating the [Hamilton-Jacobi equation](../hamiltonian-mechanics/hamilton-jacobi-equation.md). What a small disturbance does to the tori is the subject of [canonical perturbation theory](canonical-perturbation-theory.md) and of the [KAM theorem](kam-theorem.md): most tori survive, slightly deformed, while those with [resonant](resonances-in-hamiltonian-systems.md) frequencies break up and leave room for [chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md).
