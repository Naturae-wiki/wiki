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
A planet circling the Sun would follow the same ellipse for ever if the other planets did not pull on it. A pendulum would keep exact time if its restoring force were exactly proportional to the displacement. Many systems are like this: a problem we can solve completely, plus a small term that spoils the solution. Canonical perturbation theory does not chase the disturbed trajectory step by step. It **changes the coordinates slightly, so that in the new coordinates the disturbed system looks solvable again**. The picture to keep in mind is a quantity that should be constant but wobbles a little as the motion goes round. The wobble is predictable, so we subtract it, and what is left is constant to a better approximation.

## Setting: nearly integrable Hamiltonians

Let $(\vec J, \vec\theta)$ be the [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) of an [integrable system](integrable-systems.md) with $n$ degrees of freedom. The actions $\vec J = (J_1,\dots,J_n)$ are measured in $\unit{J\,s}$, and each angle $\theta_i$ is defined modulo $2\pi$. A nearly integrable Hamiltonian has the form

$$
H(\vec J, \vec\theta) = H_0(\vec J) + \varepsilon H_1(\vec J, \vec\theta),
$$

where $\varepsilon$ is a small dimensionless parameter and $H_1$, an energy, is $2\pi$-periodic in every angle. For $\varepsilon = 0$ the actions are constant and the angles advance at the frequencies $\omega_i(\vec J) = \partial H_0/\partial J_i$. For $\varepsilon \neq 0$ Hamilton's equations give $\dot J_i = -\varepsilon\,\partial H_1/\partial\theta_i$, so the actions are no longer conserved.

The trouble comes entirely from the dependence of $H$ on the angles. If a [canonical transformation](../hamiltonian-mechanics/canonical-transformations.md) could turn $H$ into a function of new actions alone, those would be constant and the problem would be solved. We cannot do this exactly, but we can do it order by order in $\varepsilon$.

## Removing the angles at first order

We look for new variables $(\vec J', \vec\theta')$ close to the old ones. A type-2 [generating function](../hamiltonian-mechanics/generating-functions.md) guarantees that the change is canonical:

$$
F(\vec\theta, \vec J') = \vec\theta\cdot\vec J' + \varepsilon S_1(\vec\theta, \vec J') + O(\varepsilon^2),
\qquad \vec J = \frac{\partial F}{\partial\vec\theta},\quad \vec\theta' = \frac{\partial F}{\partial\vec J'} .
$$

The first term alone is the identity; $S_1$, an action, is the correction to be found. The first relation gives $\vec J = \vec J' + \varepsilon\,\partial S_1/\partial\vec\theta$. Insert this in $H_0$ and expand,

$$
H_0(\vec J) = H_0(\vec J') + \varepsilon\,\vec\omega(\vec J')\cdot\frac{\partial S_1}{\partial\vec\theta} + O(\varepsilon^2),
$$

while in $\varepsilon H_1$ the difference between $\vec J$ and $\vec J'$ matters only at order $\varepsilon^2$. The new Hamiltonian is therefore

$$
H' = H_0(\vec J') + \varepsilon\left[ H_1(\vec J', \vec\theta) + \vec\omega(\vec J')\cdot\frac{\partial S_1}{\partial\vec\theta} \right] + O(\varepsilon^2).
$$

Now choose $S_1$ so that the bracket does not depend on the angles. Expand $H_1$ in a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md), $H_1 = \sum_{\vec k} h_{\vec k}(\vec J')\, e^{i\vec k\cdot\vec\theta}$, where $\vec k$ runs over all vectors of $n$ integers. The term $\vec k = 0$ is the average of $H_1$ over the angles, $\langle H_1\rangle$. The derivative of a periodic function has zero average, so no $S_1$ can cancel it. Every other term is cancelled by

$$
S_1 = \sum_{\vec k \neq 0} \frac{i\, h_{\vec k}(\vec J')}{\vec k\cdot\vec\omega(\vec J')}\, e^{i\vec k\cdot\vec\theta}.
$$

To check, note that $\vec\omega\cdot\partial/\partial\vec\theta$ multiplies each exponential by $i\,\vec k\cdot\vec\omega$. The denominators drop out, $i\times i = -1$, and the result is $-\sum_{\vec k\ne 0}h_{\vec k}e^{i\vec k\cdot\vec\theta} = \langle H_1\rangle - H_1$. What survives is

$$
H'(\vec J') = H_0(\vec J') + \varepsilon\langle H_1\rangle(\vec J') + O(\varepsilon^2).
$$

**To first order, the effect of a perturbation on the frequencies is the effect of its average**: $\vec\omega' = \partial H'/\partial\vec J'$. The part that oscillates only makes the old actions wobble by an amount of order $\varepsilon$.

## Second order in one degree of freedom

The same steps can be repeated at order $\varepsilon^2$, with a function $S_2$ that removes the angles there. The case $H_0 = \omega_0 J$ with one degree of freedom is short enough to write out. Since $H_0$ is linear, its expansion has no quadratic term, and $S_2$ contributes only $\omega_0\,\partial S_2/\partial\theta$, which has zero average. The remaining term comes from evaluating $H_1$ at $J' + \varepsilon\,\partial S_1/\partial\theta$, so

$$
H'_2 = \left\langle \frac{\partial H_1}{\partial J}\,\frac{\partial S_1}{\partial\theta}\right\rangle
= \frac{1}{\omega_0}\left\langle \frac{\partial H_1}{\partial J}\,\bigl(\langle H_1\rangle - H_1\bigr)\right\rangle .
$$

At this order it is the oscillating part of $H_1$ that matters. For long calculations the mixed old and new variables of $F$ become awkward, and modern versions build the transformation from Lie series instead, but the logic is the same.

## Worked example: the quartic oscillator

Take a unit-mass oscillator with a stiffening spring, $H = \tfrac12 p^2 + \tfrac12\omega_0^2 q^2 + \tfrac14\beta q^4$; it is the undamped [Duffing oscillator](../nonlinear-dynamics-and-chaos/duffing-oscillator.md). The harmonic part has $q = \sqrt{2J/\omega_0}\,\sin\theta$ and $H_0 = \omega_0 J$. The quartic term, with $\beta$ playing the role of $\varepsilon$, becomes $(\beta J^2/\omega_0^2)\sin^4\theta$. Using $\langle\sin^4\theta\rangle = 3/8$ and $\langle\sin^8\theta\rangle = 35/128$, the two formulas above give

$$
H'(J') = \omega_0 J' + \frac{3\beta J'^2}{8\omega_0^2} - \frac{17\beta^2J'^3}{64\,\omega_0^5} + O(\beta^3).
$$

The second-order coefficient is $\tfrac{2}{\omega_0^5}\left(\tfrac{3}{8}\cdot\tfrac38 - \tfrac{35}{128}\right) = -\tfrac{17}{64\,\omega_0^5}$. To first order the action and the amplitude $A$ are related by $J' = \tfrac12\omega_0A^2$, so the frequency is

$$
\omega' = \omega_0 + \frac{3\beta J'}{4\omega_0^2} + \dots = \omega_0 + \frac{3\beta A^2}{8\,\omega_0} + \dots
$$

**Numbers.** Let $\omega_0 = 1\unit{s^{-1}}$, $\beta = 0.1\unit{m^{-2}\,s^{-2}}$ and $A = 1\unit{m}$. First order predicts $\omega' = 1.0375\unit{s^{-1}}$; the exact value, from the period integral, is $1.0367\unit{s^{-1}}$. The shift is right to about $2\%$.

![Quartic oscillator with $\omega_0 = 1$ and $\beta = 0.1$. Left: along one exact orbit of amplitude 2 the old action (red, dashed) swings between 2.0 and 2.4, while the first-order new action (blue, solid) stays much closer to the exact value 2.236 (dotted). Right: exact frequency against action (solid), with first order (dashed) and second order (dotted). Second order is the closer of the two over this range, but it too bends away from the exact curve as the action grows.](../../../figures/mechanics/integrable-systems-and-perturbations/quartic-oscillator-new-action.svg)

The left panel shows the method at work for a larger amplitude, $A = 2\unit{m}$. The old action swings by $0.40\unit{m^2/s}$ (per unit mass) during a cycle; the new one, $J'$, solves $J = J' + \beta J'^2\left(\tfrac38 - \sin^4\theta\right)/\omega_0^3$ and swings by $0.13\unit{m^2/s}$. The remaining wobble is of order $\beta^2$.

## Checks and limits of the method

- **Dimensions.** $\beta q^3$ is a force per unit mass, so $\beta$ has dimensions $[L]^{-2}[T]^{-2}$ and $\beta A^2/\omega_0$ is $[T]^{-1}$, a frequency.
- **Limit.** For $\beta\to0$ the frequency returns to $\omega_0$ for every amplitude, as for the [harmonic oscillator](../oscillations/harmonic-oscillator.md).
- **Small divisors.** With one degree of freedom $\vec k\cdot\vec\omega$ is just $k\omega$, which is never zero while $\omega\ne0$. With two or more it vanishes wherever the frequencies are rationally related, and becomes arbitrarily small nearby. There $S_1$ is not small and the method breaks down; see [resonances in Hamiltonian systems](resonances-in-hamiltonian-systems.md).
- **Convergence.** Poincaré proved that, for a non-degenerate $H_0$ and a generic analytic $H_1$, no further first integral independent of $H$ is analytic in $(\vec J,\vec\theta,\varepsilon)$. The series therefore cannot supply a full set of conserved actions on an open region. Cut off after a few terms, it is still very useful. Nekhoroshev's theorem (also quoted without proof) says that, for analytic $H$ and a suitable steepness condition on $H_0$, the actions stay within $O(\varepsilon^b)$ of their initial values for times of order $\exp(c\,\varepsilon^{-a})$, with positive constants $a$, $b$, $c$.

## Common mistakes

- **Expanding the solution in time instead.** Writing $q = q_0(t) + \varepsilon q_1(t)$ with the unperturbed frequency produces terms that grow like $t\sin\omega_0t$. They are a frequency shift in disguise; here it is built into $H'$ from the start.
- **Confusing $\vec J$ with $\vec J'$.** The original action still oscillates at first order. The conserved quantity is the corrected one.
- **Trusting high orders blindly.** Adding terms improves the result only while the terms shrink. In the right panel the second-order error is ten times smaller than the first-order one at $J = 0.5$, but only a third smaller at $J = 4$.

## Connections

The method rests on [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) and [generating functions](../hamiltonian-mechanics/generating-functions.md). The amplitude-dependent frequency agrees with the direct treatment of [anharmonic oscillations](../oscillations/anharmonic-oscillations.md). What happens where the divisors vanish is the subject of [resonances](resonances-in-hamiltonian-systems.md), and which tori survive for all time is answered by the [KAM theorem](kam-theorem.md).
