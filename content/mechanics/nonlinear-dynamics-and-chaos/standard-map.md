---
id: mechanics/nonlinear-dynamics-and-chaos/standard-map
title: Standard map
summary: The area-preserving map of the periodically kicked rotor, a model for the breakup of KAM curves and the transition to global Hamiltonian chaos as the kick strength grows.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/poincare-sections]
tags: [hamiltonian-chaos, iterated-maps, kam-theory]
aliases: [mappa standard, mappa di Chirikov]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Take a wheel spinning without friction and give it a short kick at regular intervals, always by a force of the same kind, so that the effect depends only on where the wheel happens to point at that moment. That is all the physics in the **standard map**, also called the Chirikov–Taylor map. It is two lines of arithmetic, yet it contains the whole passage from regular to chaotic motion in conservative systems: smooth curves for weak kicks, island chains and thin chaotic layers for stronger ones, and finally a chaotic sea in which the wheel can gain speed without limit. Unlike the [logistic map](logistic-map.md) it preserves area, so it has no attractors. The picture to keep in mind is a set of fences across a field, broken one after another as the kicks grow.

## The kicked rotor

A rotor with moment of inertia $I$ (in $\unit{kg\,m^2}$) is kicked with period $T$. Its angle is $\theta$, its angular momentum $L$ (in $\unit{J\,s}$), and

$$
H(\theta, L, t) = \frac{L^2}{2I} + k\cos\theta\sum_{n=-\infty}^{\infty}\delta(t - nT),
$$

where $k$, the strength of a kick, has the units of $L$. During a kick the angle has no time to change, and $\dot L = -\partial H/\partial\theta$ integrates to a jump $\Delta L = k\sin\theta$. Between kicks $L$ is constant and $\theta$ advances by $LT/I$. Let $\theta_n$, $L_n$ be the values just before kick number $n$. Then $L_{n+1} = L_n + k\sin\theta_n$ and $\theta_{n+1} = \theta_n + L_{n+1}T/I$. With the dimensionless momentum $p = LT/I$, the angle turned between two kicks, this is

$$
p_{n+1} = p_n + K\sin\theta_n, \qquad \theta_{n+1} = \theta_n + p_{n+1}\pmod{2\pi}, \qquad K = \frac{kT}{I} .
$$

**One dimensionless number, $K$, controls everything.** Its dimensions check: $kT/I$ is $[ML^2T^{-1}][T]/[ML^2] = 1$. Adding $2\pi$ to $p$ changes nothing in the angles, so pictures need to show only one interval of length $2\pi$ in $p$.

**Example.** With $I = 10^{-3}\unit{kg\,m^2}$, $T = 0.5\unit{s}$ and $k = 10^{-3}\unit{J\,s}$ we get $K = 0.5$. Start at $(\theta_0,p_0) = (1, 0.5)$, a rotation rate $p_0/T = 1\unit{rad/s}$. Then $p_1 = 0.5 + 0.5\sin1 = 0.9207$ and $\theta_1 = 1 + 0.9207 = 1.9207$.

The map is a stroboscopic [Poincaré section](poincare-sections.md) that can be written in closed form, which is why it is so convenient: no differential equation has to be integrated.

## Area preservation and fixed points

Differentiating the map gives the Jacobian matrix of $(\theta_n,p_n)\mapsto(\theta_{n+1},p_{n+1})$,

$$
M = \begin{pmatrix} 1 + K\cos\theta & 1\\ K\cos\theta & 1\end{pmatrix}, \qquad \det M = 1, \qquad \operatorname{tr}M = 2 + K\cos\theta .
$$

The unit determinant means that areas are preserved, as [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md) demands. The product of the eigenvalues is therefore $1$. If $|\operatorname{tr}M|<2$ they are $e^{\pm i\alpha}$, and points near a fixed point rotate around it (elliptic, stable). If $|\operatorname{tr}M|>2$ they are real, $\lambda$ and $1/\lambda$, and points are stretched away along one direction (hyperbolic, unstable).

Fixed points with $p = 0$ need $\sin\theta = 0$. At $\theta = 0$ the trace is $2+K$: hyperbolic for every $K>0$. At $\theta = \pi$ it is $2-K$: elliptic for $0<K<4$, unstable beyond, with a period doubling at $K = 4$. For $K = 0.5$ the rotation angle satisfies $2\cos\alpha = 1.5$, so $\alpha = 0.723\unit{rad}$, and a small oscillation about $\theta = \pi$ takes $2\pi/\alpha = 8.7$ kicks.

Because only $p$ modulo $2\pi$ matters for the angles, there is a second kind of fixed point once $K\ge2\pi$: those with $K\sin\theta = 2\pi m$, $m$ a non-zero integer. The angle repeats while the momentum grows by $2\pi m$ at every kick. These *accelerator modes* are stable for $-4<K\cos\theta<0$, that is for $2\pi|m|<K<\sqrt{(2\pi m)^2+16}$; for $m = 1$ this is $6.28<K<7.45$.

## From fences to a chaotic sea

For $K = 0$ the momentum never changes. Every line $p = \text{const}$ is an invariant circle on which $\theta$ advances by $p$ per step. If $p/2\pi$ is rational every orbit on it is periodic; if not, each orbit fills the circle densely.

For small $K$, Moser's theorem, the map version of the [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md), says that circles with sufficiently irrational $p/2\pi$ survive, slightly bent. The rational ones break into chains of elliptic islands with hyperbolic points between them, each surrounded by a thin chaotic layer.

![Orbits of the standard map for three kick strengths. K = 0.5: regular orbits (small dots) almost everywhere. K = 0.97: a chaotic orbit started next to the hyperbolic point (large dots) fills a wide layer but stays between the two golden-mean invariant curves (solid lines). K = 2: the curves are gone and the chaotic orbit covers nearly everything except the central island.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/standard-map-three-strengths.svg)

**A surviving curve that spans all angles is a fence.** The map is continuous and sends the curve to itself, so points below it stay below. As $K$ grows the fences fall one by one. Greene's criterion, supported by very accurate numerics but not by a complete proof, puts the fall of the last ones at

$$
K_c \approx 0.9716 .
$$

They have the golden-mean rotation numbers, the hardest to approximate by fractions. They are the solid lines in the figure, where $\theta$ advances on average by $\pm2.40\unit{rad}$ per kick. Mather proved that no fence exists for $K>4/3$, and computer-assisted proofs have brought the rigorous bounds much closer to $K_c$.

A quick estimate comes from [resonance overlap](../integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md). Near $p = 0$ and for small $K$ the map follows the pendulum $\tfrac12p^2 + K\cos\theta$, whose separatrix has half-width $2\sqrt K$. The identical island at $p = 2\pi$ touches it when $4\sqrt K = 2\pi$, so $K = \pi^2/4\approx2.47$. This is too large by a factor of about $2.5$, because it ignores the smaller island chains in between.

## Escape and diffusion

What happens just above $K_c$? A numerical experiment: start 1000 orbits with $\theta$ and $p$ within $10^{-3}$ of $(0,0)$ and count the kicks until $|p|$ first exceeds $2\pi$.

| $K$ | kicks followed | orbits past $2\pi$ | median time of those |
|---|---|---|---|
| $0.97$ | $200\,000$ | none (largest $\lvert p\rvert$: $2.94$) | |
| $1.0$ | $200\,000$ | none (largest $\lvert p\rvert$: $4.27$) | |
| $1.2$ | $20\,000$ | $79\%$ | about $8000$ |
| $1.5$ | $20\,000$ | $99.9\%$ | about $600$ |
| $2.0$ | $20\,000$ | all | about $100$ |

At $K = 1.0$ no fence exists any more, but its broken remains, invariant Cantor sets called *cantori*, let orbits through very slowly: in a longer run of $10^7$ kicks, 27 orbits out of 40 did pass $2\pi$. **The absence of a barrier does not mean fast transport.**

For large $K$ the angle changes so much at each kick that successive values of $\sin\theta_n$ are nearly uncorrelated. Then $p$ performs a *random walk*: each step $K\sin\theta$ has zero mean and mean square $K^2/2$, so

$$
\langle(p_n - p_0)^2\rangle \approx \tfrac12K^2n .
$$

The average is over many starting points. Iterating $200\,000$ random starts for $100$ kicks, the ratio of the true spread to this estimate is $0.98$ at $K = 5$, $0.65$ at $K = 10$, $0.92$ at $K = 15$ and $1.36$ at $K = 20$. The scaling is right; the deviations come from correlations between successive kicks. In the windows with accelerator modes, orbits that stick to those islands travel much further and simple diffusion fails.

## Common mistakes

- **Using $p_n$ instead of $p_{n+1}$ in the second equation.** The determinant becomes $1 - K\cos\theta$ and area is no longer preserved.
- **Calling the chaotic sea an attractor.** Nothing is attracted; orbits wander.
- **"Above $K_c$ all motion is chaotic."** Islands persist well above it. What disappears at $K_c$ is the last barrier.

## Connections

The map builds on [Poincaré sections](poincare-sections.md) and makes the [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md) visible. Its chaotic layers and their origin are treated in [Hamiltonian chaos](hamiltonian-chaos.md), and the rate at which nearby orbits separate in [Lyapunov exponents](lyapunov-exponents.md).
