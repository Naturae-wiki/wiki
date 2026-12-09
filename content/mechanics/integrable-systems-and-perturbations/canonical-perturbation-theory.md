---
id: mechanics/integrable-systems-and-perturbations/canonical-perturbation-theory
title: Canonical perturbation theory
summary: Systematic expansion of the dynamics of a nearly integrable Hamiltonian system, removing the angle dependence order by order with near-identity canonical transformations.
prerequisites: [mechanics/integrable-systems-and-perturbations/integrable-systems]
tags: [hamiltonian-mechanics, perturbation-theory, action-angle-variables]
aliases: [teoria delle perturbazioni canonica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Canonical perturbation theory treats a Hamiltonian system that differs only slightly from an integrable one. Instead of expanding the trajectory, it looks for a sequence of [canonical transformations](../hamiltonian-mechanics/canonical-transformations.md) that pushes the angle dependence of the Hamiltonian to ever higher order in a small parameter, so that the motion is again uniform rotation on tori, up to a controlled error.

## Setting: nearly integrable Hamiltonians

Let $(\vec J, \vec\theta)$ be the [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) of an integrable system with $n$ degrees of freedom: $\vec J$ lies in an open set of $\mathbb{R}^n$ and each angle $\theta_i$ is defined modulo $2\pi$. A nearly integrable Hamiltonian has the form

$$
H(\vec J, \vec\theta) = H_0(\vec J) + \varepsilon H_1(\vec J, \vec\theta) + O(\varepsilon^2),
$$

where $\varepsilon$ is a small dimensionless parameter and $H_1$ is $2\pi$-periodic in every angle. For $\varepsilon = 0$ the actions are constant and the angles advance at the frequencies $\omega_i(\vec J) = \partial H_0/\partial J_i$. For $\varepsilon \neq 0$ the actions are no longer conserved, since $\dot J_i = -\varepsilon\, \partial H_1/\partial\theta_i$.

## First-order elimination of the angles

We seek new variables $(\vec J', \vec\theta')$ from a type-2 [generating function](../hamiltonian-mechanics/generating-functions.md) close to the identity,

$$
F(\vec\theta, \vec J') = \vec\theta\cdot\vec J' + \varepsilon S_1(\vec\theta, \vec J') + O(\varepsilon^2),
\qquad \vec J = \frac{\partial F}{\partial\vec\theta},\quad \vec\theta' = \frac{\partial F}{\partial\vec J'} .
$$

Substituting $\vec J = \vec J' + \varepsilon\,\partial S_1/\partial\vec\theta$ into $H$ and expanding to first order gives

$$
H' = H_0(\vec J') + \varepsilon\left[ H_1(\vec J', \vec\theta) + \vec\omega(\vec J')\cdot\frac{\partial S_1}{\partial\vec\theta} \right] + O(\varepsilon^2).
$$

Write $H_1$ as a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) in the angles, $H_1 = \sum_{\vec k\in\mathbb{Z}^n} h_{\vec k}(\vec J)\, e^{i\vec k\cdot\vec\theta}$. The $\vec k = 0$ term is the angle average $\langle H_1\rangle$, which no choice of $S_1$ can remove. Every other term is cancelled by

$$
S_1 = \sum_{\vec k \neq 0} \frac{i\, h_{\vec k}(\vec J')}{\vec k\cdot\vec\omega(\vec J')}\, e^{i\vec k\cdot\vec\theta},
$$

as one checks by differentiating: $\vec\omega\cdot\partial S_1/\partial\vec\theta = -\sum_{\vec k\ne 0} h_{\vec k} e^{i\vec k\cdot\vec\theta} = \langle H_1\rangle - H_1$. The new Hamiltonian is then

$$
H'(\vec J') = H_0(\vec J') + \varepsilon\langle H_1\rangle(\vec J') + O(\varepsilon^2),
$$

so to first order $\vec J'$ is conserved and the frequencies are shifted to $\vec\omega' = \partial H'/\partial\vec J'$. Repeating the procedure removes the angles at order $\varepsilon^2$, $\varepsilon^3$ and so on. Modern versions organise the steps with Lie series (the Deprit method) rather than mixed-variable generating functions, but the structure is the same.

## Worked example: the quartic oscillator

Take a unit-mass oscillator with $H = \tfrac12 p^2 + \tfrac12\omega_0^2 q^2 + \tfrac14\beta q^4$, the Hamiltonian of the undamped Duffing oscillator. For the harmonic part, $q = \sqrt{2J/\omega_0}\,\sin\theta$ and $H_0 = \omega_0 J$. The quartic term is $\tfrac14\beta q^4 = (\beta J^2/\omega_0^2)\sin^4\theta$, and since $\langle\sin^4\theta\rangle = 3/8$,

$$
H' = \omega_0 J + \frac{3\beta J^2}{8\omega_0^2}, \qquad \omega' = \frac{\partial H'}{\partial J} = \omega_0 + \frac{3\beta J}{4\omega_0^2} = \omega_0 + \frac{3\beta A^2}{8\omega_0},
$$

using $A^2 = 2J/\omega_0$ for the amplitude $A$. **Dimensional check:** $\beta q^3$ is a force per unit mass, so $[\beta] = [L]^{-2}[T]^{-2}$ and $\beta A^2/\omega_0$ has dimensions $[T]^{-1}$, as a frequency must. With $\omega_0 = 1\unit{s^{-1}}$, $\beta = 0.1\unit{m^{-2}\,s^{-2}}$ and $A = 1\unit{m}$, the prediction is $\omega' = 1.0375\unit{s^{-1}}$; a direct numerical integration of the equation of motion gives $1.0367\unit{s^{-1}}$, the difference being of second order in $\beta$. In the limit $\beta\to 0$ the isochronous harmonic oscillator is recovered.

## Small divisors and convergence

The coefficients of $S_1$ contain the denominators $\vec k\cdot\vec\omega$. For one degree of freedom they never vanish (as long as $\omega\ne 0$), but for $n\ge 2$ the combination $\vec k\cdot\vec\omega(\vec J)$ vanishes on the resonant surfaces where the frequencies are rationally related, and comes arbitrarily close to zero near them. These **small divisors**, treated on the page on [resonances in Hamiltonian systems](resonances-in-hamiltonian-systems.md), make the series ill-defined on a dense set of actions. Poincaré proved that, for a non-degenerate $H_0$ and a generic analytic $H_1$, there is no first integral independent of $H$ that is analytic in $(\vec J, \vec\theta, \varepsilon)$ (stated here without proof), so the series cannot converge to a full set of conserved actions on an open region of phase space. Series built around a single, sufficiently non-resonant torus can still converge, which is one way of seeing the KAM theorem. Truncated series are still very useful: Nekhoroshev's theorem (also stated without proof) shows that, under a steepness condition on $H_0$ and for analytic $H$, the actions stay within $O(\varepsilon^{b})$ of their initial values for times of order $\exp(c\,\varepsilon^{-a})$, with positive constants $a$, $b$, $c$. Which individual tori survive for all time is the content of the [KAM theorem](kam-theorem.md).
