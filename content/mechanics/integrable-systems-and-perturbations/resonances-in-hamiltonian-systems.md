---
id: mechanics/integrable-systems-and-perturbations/resonances-in-hamiltonian-systems
title: Resonances in Hamiltonian systems
summary: Rational relations between the frequencies of a nearly integrable system, which produce small divisors, break resonant tori into chains of islands and set the width of the perturbed region.
prerequisites: [mechanics/integrable-systems-and-perturbations/canonical-perturbation-theory]
tags: [hamiltonian-mechanics, resonance, perturbation-theory]
aliases: [risonanze nei sistemi hamiltoniani]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

In a nearly integrable Hamiltonian system a resonance is a torus on which the unperturbed frequencies satisfy an integer relation. Resonances are where [canonical perturbation theory](canonical-perturbation-theory.md) breaks down, where invariant tori are destroyed first, and where the seeds of chaotic motion lie.

## Resonance condition and small divisors

Consider $H(\vec J,\vec\theta) = H_0(\vec J) + \varepsilon H_1(\vec J,\vec\theta)$ in [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md), with $n$ degrees of freedom, unperturbed frequencies $\vec\omega(\vec J) = \partial H_0/\partial\vec J$ and a small parameter $\varepsilon$. A torus $\vec J$ is **resonant** if there is a non-zero integer vector $\vec k\in\mathbb{Z}^n$ with

$$
\vec k\cdot\vec\omega(\vec J) = 0 .
$$

The number $|\vec k| = \sum_i |k_i|$ is the order of the resonance. On a resonant torus an unperturbed orbit is not dense: it fills a lower-dimensional subtorus, and for $n = 2$ it is a closed orbit when $\omega_1/\omega_2$ is rational. The first-order generating function of perturbation theory contains the terms $h_{\vec k}/(\vec k\cdot\vec\omega)$, where $h_{\vec k}$ are the Fourier coefficients of $H_1$. Exactly at a resonance with $h_{\vec k}\ne 0$ the term diverges; near it, the denominator is small and the correction is large. If $H_0$ is non-degenerate, $\det(\partial^2 H_0/\partial J_i\partial J_j)\ne 0$, the map $\vec J\mapsto\vec\omega$ is locally invertible and resonant tori are dense in action space, so small divisors cannot be avoided by restricting to an open set.

## The pendulum model of an isolated resonance

Near a single resonance the dynamics is captured by a pendulum. Keep in $H_1$ only the resonant harmonic, $\varepsilon H_1 \approx -V\cos(\vec k\cdot\vec\theta)$ with $V = \varepsilon|h_{\vec k}|$ after a shift of the angle origin; the non-resonant harmonics can be removed to first order as on the perturbation-theory page. Introduce the slow angle $\phi = \vec k\cdot\vec\theta$, expand $H_0$ about a resonant action $\vec J_r$, and write the deviation as $\vec J - \vec J_r = I\,\vec k$ along the direction conjugate to $\phi$. Because $\vec\omega(\vec J_r)\cdot\vec k = 0$, the linear term drops out and

$$
H_\text{res} = \tfrac12 G I^2 - V\cos\phi, \qquad G = \vec k\cdot\frac{\partial^2 H_0}{\partial\vec J^2}\,\vec k .
$$

This is a pendulum with "inverse mass" $G$. Motion with $H_\text{res} < V$ librates around $\phi = 0$: the resonant torus has been replaced by a chain of islands. The separatrix $H_\text{res} = V$ reaches its largest action at $\phi = 0$, so the island has full width

$$
\Delta I = 4\sqrt{V/G},
$$

and small librations have angular frequency $\sqrt{GV}$. **The width grows as $\sqrt\varepsilon$, not as $\varepsilon$**: this non-analytic dependence is why a power series in $\varepsilon$ cannot describe the neighbourhood of a resonance. If $G = 0$ (degenerate $H_0$) the quadratic term vanishes and the estimate fails; one must then go to higher order.

**Example.** With $G = 1$ and $V = 0.01$ in some consistent units, the island width is $\Delta I = 4\sqrt{0.01} = 0.4$ and the libration frequency is $\sqrt{0.01} = 0.1$. Halving $V$ shrinks the width only by a factor $\sqrt2$, to $0.283$. **Dimensional check:** $G$ has dimensions of energy per action squared and $V$ of energy, so $\sqrt{V/G}$ is an action and $\sqrt{GV}$ an energy per action, that is, a frequency.

## What happens to a resonant torus

For two degrees of freedom the motion on an energy surface can be reduced to an area-preserving map of an annulus (a Poincaré section) whose unperturbed form is a twist map. A circle of rational rotation number $p/q$ consists of period-$q$ points. The Poincaré–Birkhoff theorem, stated here without proof, guarantees that for any area-preserving perturbation of a twist map at least two period-$q$ orbits survive; generically one is elliptic, surrounded by the island chain of the pendulum model, and one is hyperbolic, lying on the separatrix. The separatrix of the full system is not smooth: its stable and unstable manifolds generically cross, creating a thin chaotic layer (see [Hamiltonian chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md)).

## Overlap of resonances

Resonances of low order have the largest $h_{\vec k}$ and hence the widest islands. As $\varepsilon$ grows, neighbouring islands widen until their separatrices touch. Chirikov's overlap criterion estimates the onset of large-scale chaos as the parameter value at which the sum of the half-widths of two adjacent resonances equals their distance. It is a heuristic, not a theorem: it usually overestimates the threshold, and it is refined by including secondary resonances and the chaotic layers. For the [standard map](../nonlinear-dynamics-and-chaos/standard-map.md) it gives $K \approx \pi^2/4 \approx 2.47$, against the numerically found $K_c\approx 0.97$. Away from all low-order resonances, sufficiently non-resonant tori persist, as made precise by the [KAM theorem](kam-theorem.md).
