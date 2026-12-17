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
A Hamiltonian system with $n$ degrees of freedom is **integrable** if it has $n$ independent conserved quantities that are mutually compatible. Such systems can be solved by quadratures, and their motion is regular: quasi-periodic motion on invariant tori.

## Definition

A system with Hamiltonian $H(q, p)$ and $n$ degrees of freedom is (Liouville) integrable if there are $n$ functions $F_1 = H, F_2, \dots, F_n$ such that

- each is conserved: $\{F_i, H\} = 0$;
- they are in **involution**: $\{F_i, F_j\} = 0$ for all $i, j$ ([Poisson brackets](../hamiltonian-mechanics/poisson-brackets.md));
- they are functionally independent.

## The Liouville–Arnold theorem

If the level set $\{F_i = c_i\}$ is compact and connected, it is an $n$-dimensional **torus**. Near it there are [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) $(J_i, \theta_i)$ in which the Hamiltonian depends only on the actions, $H = H(J)$, and

$$
\dot J_i = 0, \qquad \dot\theta_i = \omega_i(J) = \frac{\partial H}{\partial J_i}
$$

The motion winds around the torus with constant frequencies. If the frequencies are rationally related, the orbit closes (periodic motion); if not, it fills the torus densely (quasi-periodic motion).

![An orbit on an invariant torus: with incommensurate frequencies it never closes and covers the torus densely.](../../../figures/mechanics/integrable-systems-and-perturbations/torus-orbit.svg)

## Examples

- Any system with one degree of freedom and conserved energy.
- The [harmonic oscillator](../oscillations/harmonic-oscillator.md) in any number of dimensions, and systems of [coupled oscillators](../oscillations/coupled-oscillators.md) (each normal mode's energy is conserved).
- The Kepler problem: energy, $L^2$ and $L_z$ are in involution.
- The heavy [symmetric top](../rigid-body/symmetric-top.md): energy and two angular momenta.
- Some continuous systems, such as the Korteweg–de Vries equation of shallow-water waves, with infinitely many conserved quantities and soliton solutions.

## Integrable systems are rare

Most systems are not integrable. The general three-body problem, a double pendulum, a driven pendulum: for these the conserved quantities are too few, and some orbits are chaotic. What happens when an integrable system is slightly perturbed is the subject of [canonical perturbation theory](canonical-perturbation-theory.md) and the [KAM theorem](kam-theorem.md): most tori survive, deformed, but near resonant tori chaos appears.
