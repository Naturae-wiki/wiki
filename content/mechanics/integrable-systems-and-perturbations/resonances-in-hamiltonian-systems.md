---
id: mechanics/integrable-systems-and-perturbations/resonances-in-hamiltonian-systems
title: Resonances in Hamiltonian systems
summary: Rational relations between the frequencies of a nearly integrable system, which produce small divisors, break resonant tori into chains of islands and set the width of the perturbed region.
prerequisites: [mechanics/integrable-systems-and-perturbations/canonical-perturbation-theory]
tags: [hamiltonian-mechanics, resonance, perturbation-theory]
aliases: [risonanze nei sistemi hamiltoniani]
references:
  - title: "Kirkwood gap"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kirkwood_gap"
    license: "CC-BY-SA-4.0"
    note: "Positions of the 3:1 (2.502 AU) and 3:2 (3.972 AU) resonances with Jupiter; few asteroids near 2.50 AU, Hilda asteroids at 3:2."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push a child on a swing at random moments and little happens. Push once per swing and small pushes add up. A **resonance** in a Hamiltonian system is the same effect between parts of the system itself: when two of its natural frequencies stand in a ratio of whole numbers, a weak coupling acts with the same sign cycle after cycle instead of averaging away. The picture to keep in mind is a chain of islands. Where the unperturbed motion had a smooth family of tori, the resonance carves out a strip in which the motion rocks back and forth like a pendulum. This page finds the width of that strip, checks it numerically, and shows what happens when two strips meet.

## Resonance condition and small divisors

Consider $H = H_0(\vec J) + \varepsilon H_1(\vec J,\vec\theta)$ in [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) with $n$ degrees of freedom. The unperturbed frequencies are $\vec\omega(\vec J) = \partial H_0/\partial\vec J$, in $\unit{rad/s}$, and $\varepsilon$ is a small dimensionless parameter. A torus $\vec J$ is **resonant** if there is a non-zero vector $\vec k$ of integers with

$$
\vec k\cdot\vec\omega(\vec J) = 0 .
$$

The number $|\vec k| = \sum_i|k_i|$ is the **order** of the resonance. For two degrees of freedom the condition says that $\omega_1/\omega_2$ is rational, and every orbit on the torus closes. In general an orbit on a resonant torus covers only a lower-dimensional part of it.

First-order [canonical perturbation theory](canonical-perturbation-theory.md) needs a generating function whose terms are proportional to $h_{\vec k}/(\vec k\cdot\vec\omega)$, where $h_{\vec k}$ is the Fourier coefficient of $H_1$ belonging to $e^{i\vec k\cdot\vec\theta}$. On a resonance with $h_{\vec k}\neq0$ this term is infinite; close to it, the divisor is small and the "correction" is large. The reason is physical: the angle $\vec k\cdot\vec\theta$ barely moves, so its force has a long time to act in one direction. If $H_0$ is non-degenerate, $\det(\partial^2H_0/\partial J_i\partial J_j)\ne0$, frequencies vary from torus to torus and the resonant tori are dense in action space. No open region is free of them.

## The pendulum model of an isolated resonance

Near one resonance, keep only the harmonic that causes the trouble; the others can be averaged away as usual. A real perturbation contains $h_{\vec k}$ together with its complex conjugate $h_{-\vec k}$, and the two add up to a cosine:

$$
\varepsilon\left(h_{\vec k}e^{i\vec k\cdot\vec\theta} + \text{c.c.}\right) = -V\cos(\vec k\cdot\vec\theta), \qquad V = 2\varepsilon|h_{\vec k}| ,
$$

after a shift of the origin of the angles that absorbs the phase and the sign. The combination $\phi = \vec k\cdot\vec\theta$ is the **slow angle**. Since $H$ depends on the angles only through $\phi$, Hamilton's equations give $\dot{\vec J} = -V\sin\phi\;\vec k$: the actions can move only along $\vec k$. Write $\vec J = \vec J_r + I\,\vec k$, where $\vec J_r$ is the resonant torus and the number $I$, an action, measures the distance from it. Then $\dot I = -V\sin\phi$. Expanding $H_0$ to second order in $I$,

$$
H_0(\vec J_r + I\vec k) = H_0(\vec J_r) + I\,\vec k\cdot\vec\omega(\vec J_r) + \tfrac12 G I^2 + \dots,
\qquad G = \sum_{i,j}k_i\frac{\partial^2H_0}{\partial J_i\,\partial J_j}k_j .
$$

The linear term vanishes because the torus is resonant. Dropping the constant, we are left with

$$
H_\text{res} = \tfrac12 G I^2 - V\cos\phi .
$$

This is a pendulum whose "inverse mass" is $G$. We take $G>0$; if it is negative, reverse the overall sign and shift $\phi$ by $\pi$. For $H_\text{res}<V$ the slow angle rocks about $\phi = 0$: the orbit is **trapped** in the resonance. For $H_\text{res}>V$ it circulates. The curve between them, the separatrix, has $H_\text{res} = V$, that is $I^2 = 2V(1+\cos\phi)/G$. It is widest at $\phi = 0$, where $I = \pm2\sqrt{V/G}$, so the full width of the island is

$$
\Delta I = 4\sqrt{\frac VG},
$$

and small rocking motions, for which $\ddot\phi = G\dot I \approx -GV\phi$, have angular frequency $\sqrt{GV}$.

**The width grows as $\sqrt\varepsilon$, not as $\varepsilon$.** Away from resonances a perturbation of relative size $10^{-4}$ shifts the actions by about $10^{-4}$; inside a resonance it moves them by about $10^{-2}$. No power series in $\varepsilon$ contains a square root, which is why the ordinary expansion must fail here.

## Worked example: a particle in one wave, then two

Take $H = \tfrac12p^2 - V\cos x - V\cos(x - t)$, in units where mass, wave number and wave frequency are $1$: a particle in one wave at rest and another moving at speed $1$. A free particle has $\dot x = p$, so it keeps step with the first wave if $p = 0$ and with the second if $p = 1$. Each resonance has $G = 1$. For $V = 0.01$ the pendulum model predicts islands of width $4\sqrt{0.01} = 0.40$ and a slow frequency $\sqrt{0.01} = 0.1$, about ten wave periods per oscillation.

![Left: level curves of the pendulum model with V = 0.01 and G = 1. Trapped orbits (solid) lie inside the separatrix (dashed), whose full width is $4\sqrt{V/G} = 0.4$; the others (dotted) circulate. Right: numerically computed orbits of a particle in two waves, recorded once per wave period, with the two predicted separatrices drawn on top (dashed). Between them, at p = 1/2, a chain of two much smaller islands appears that neither wave produces alone.](../../../figures/mechanics/integrable-systems-and-perturbations/resonance-island-width.svg)

The right panel compares this with a direct integration. Starting at $x = 0$ and searching for the largest and smallest $p$ that stay trapped near the first wave gives total widths

| $V$ | measured width | $4\sqrt V$ |
|---|---|---|
| $0.0100$ | $0.396$ | $0.400$ |
| $0.0050$ | $0.281$ | $0.283$ |
| $0.0025$ | $0.199$ | $0.200$ |

Dividing $V$ by four halves the width, as the square root requires. The small islands at $p = \tfrac12$ are a second-order effect: there the particle moves midway between the two waves and feels their combined action.

## What is left of a resonant torus

For two degrees of freedom a [Poincaré section](../nonlinear-dynamics-and-chaos/poincare-sections.md) turns the flow on an energy surface into an area-preserving map. A torus with $\omega_1/\omega_2 = p/q$ (integers without a common factor) becomes a circle whose points all return after $q$ steps. The Poincaré–Birkhoff theorem, quoted without proof, says that, if the frequency ratio changes from circle to circle, a small area-preserving perturbation leaves at least two of these period-$q$ orbits. Generically one is stable and sits at the centres of a chain of $q$ islands; the other is unstable and sits at the corners between them.

The pendulum model draws a perfectly sharp separatrix through the corners. In the full system the discarded harmonics split it, and a thin chaotic layer takes its place: this is where [Hamiltonian chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md) begins.

## Overlap of resonances

As $\varepsilon$ grows the islands widen until neighbours touch. **Chirikov's overlap criterion** takes this as the onset of large-scale chaos: the sum of the half-widths of two neighbouring resonances equals their distance. For the two waves this reads $2\sqrt V + 2\sqrt V = 1$, so $V = 1/16 = 0.0625$.

The real threshold is lower. In a numerical test with 100 orbits started within $0.1$ of the corner of the first island and followed for 3000 wave periods, none got beyond $p = 0.41$ at $V = 0.03$, while at $V = 0.035$ some reached the second wave. The criterion ignores the smaller islands in the gap and the chaotic layers around them, which bridge it early. For the [standard map](../nonlinear-dynamics-and-chaos/standard-map.md) it gives $K = \pi^2/4\approx2.47$ against the true $0.97$. It is a quick estimate, not a theorem.

## Checks and common mistakes

- **Dimensions.** $G$ is an energy per action squared and $V$ an energy, so $\sqrt{V/G}$ is an action and $\sqrt{GV}$ is an energy divided by an action, a frequency.
- **Degenerate case.** If $G = 0$, as for coupled harmonic oscillators, the frequency does not change with $I$, nothing detunes the resonance, and the pendulum model does not apply. Higher orders are then needed.
- **"Resonance means instability."** Not necessarily. A trapped orbit rocks within a bounded strip. In the asteroid belt the $3:1$ resonance with Jupiter, at $5.204\times3^{-2/3} = 2.50$ astronomical units by [Kepler's third law](../gravitation-and-central-forces/keplers-laws.md), is a nearly empty gap, but the Hilda asteroids are trapped in the $3:2$ resonance at $3.97$.
- **Forgetting the factor 2 in $V$.** With complex Fourier coefficients the cosine amplitude is $2\varepsilon|h_{\vec k}|$, because $\vec k$ and $-\vec k$ both contribute.

## Connections

This page continues [canonical perturbation theory](canonical-perturbation-theory.md) at the point where it fails. The tori whose frequencies stay far enough from every resonance survive a weak perturbation, which is the content of the [KAM theorem](kam-theorem.md). For resonance with an outside force and damping, see [resonance](../oscillations/resonance.md).
