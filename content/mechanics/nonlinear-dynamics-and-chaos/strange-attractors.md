---
id: mechanics/nonlinear-dynamics-and-chaos/strange-attractors
title: Strange attractors
summary: Attracting sets of dissipative chaotic systems, combining contraction of phase-space volume with stretching and folding, which gives them a fractal structure and a positive Lyapunov exponent.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/lyapunov-exponents]
tags: [chaos, attractors, dissipative-systems, fractals]
aliases: [attrattori strani]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

In a dissipative system, phase-space volume shrinks and trajectories settle onto an attractor. Fixed points and [limit cycles](limit-cycles.md) are simple attractors with regular motion on them. A strange attractor is one on which the motion is chaotic: nearby trajectories on it separate exponentially while the set as a whole keeps drawing in trajectories from its surroundings.

## Attractors

For a flow $\varphi_t$ or a map in phase space, an **attractor** is a closed, bounded set $\mathcal{A}$ that is invariant ($\varphi_t(\mathcal{A}) = \mathcal{A}$), attracts all trajectories starting in some open neighbourhood $U$ (its basin contains $U$), and is minimal, in the sense that no proper subset has the same properties. Definitions in the literature differ in details, for example in how "minimal" is made precise. An attractor is called **strange** if it has a fractal structure, and **chaotic** if the motion on it has a positive largest [Lyapunov exponent](lyapunov-exponents.md) $\lambda_1$; in the physics literature the two words are often used together, since most known examples have both properties, but there are strange non-chaotic attractors in quasi-periodically forced systems.

## Stretching, folding and contraction

How can a bounded set have exponential separation while volumes shrink? The Lyapunov spectrum answers: if $\lambda_1 > 0$ but the sum of all exponents, the average phase-space divergence, is negative, the flow stretches in one direction and compresses more strongly in another. To stay bounded, stretched regions must also fold back on themselves. Repeating stretch-and-fold indefinitely produces a set that, in cross-section, looks like a Cantor set of layers: a [fractal](fractals.md). For flows the Poincaré–Bendixson theorem forbids this in two dimensions, so a chaotic attractor needs at least three phase-space dimensions; for invertible maps two are enough, and for non-invertible maps one suffices.

## Two standard examples

**Lorenz attractor.** Lorenz derived the system

$$
\dot x = \sigma(y - x),\qquad \dot y = x(\rho - z) - y,\qquad \dot z = xy - \beta z
$$

as a three-mode truncation of convection in a fluid layer heated from below, with $\sigma$ the Prandtl number, $\rho$ a scaled Rayleigh number and $\beta$ a geometric factor. Its divergence is the constant $-(\sigma + 1 + \beta)$, so every volume shrinks by $e^{-(\sigma+1+\beta)}$ per unit time. For $\sigma = 10$, $\beta = 8/3$ and $\rho = 28$ trajectories switch irregularly between two lobes around the unstable fixed points $(\pm\sqrt{\beta(\rho - 1)}, \pm\sqrt{\beta(\rho - 1)}, \rho - 1)$, that is $(\pm 8.49, \pm 8.49, 27)$. That this numerically observed object is a genuine strange attractor was proved by Tucker in 2002 with a computer-assisted argument; the proof is not reproduced here.

**Hénon map.** The map $x_{n+1} = 1 - a x_n^2 + y_n$, $y_{n+1} = b x_n$, with $a = 1.4$ and $b = 0.3$, has Jacobian determinant $-b$ everywhere, so it contracts areas by the factor $0.3$ at each step. Its attractor looks like a curve folded into a horseshoe, but magnification reveals bands made of thinner bands, without end. For these parameter values it is known numerically, but has not been proved, that the attractor is strange rather than a long periodic orbit; Benedicks and Carleson proved the existence of strange attractors for a positive-measure set of parameters with small $b$.

## Kaplan–Yorke dimension: worked example

The Lyapunov spectrum gives an estimate of the attractor's dimension. Let $j$ be the largest integer for which $\lambda_1 + \dots + \lambda_j\ge 0$. The Kaplan–Yorke dimension is

$$
D_\text{KY} = j + \frac{\lambda_1 + \dots + \lambda_j}{|\lambda_{j+1}|}.
$$

Kaplan and Yorke conjectured that it equals the information dimension for typical attractors; this is a conjecture, proved only in special cases. For the Lorenz attractor, with spectrum $(0.906,\ 0,\ -14.572)$, $j = 2$ and $D_\text{KY} = 2 + 0.906/14.572 = 2.062$: the attractor is only slightly thicker than a surface. For the Hénon map the largest exponent is about $\lambda_1 = 0.419$ per iteration, and since the exponents must add up to $\ln|\det| = \ln 0.3 = -1.204$, $\lambda_2 = -1.204 - 0.419 = -1.623$. Then $j = 1$ and $D_\text{KY} = 1 + 0.419/1.623 = 1.258$, close to the box-counting dimension of about $1.26$ measured directly. **Limiting case:** for a stable limit cycle the spectrum is $(0, \text{negative},\dots)$, so $j = 1$ and $D_\text{KY} = 1$, the dimension of a curve.

Strange attractors have been reconstructed from measured time series of convection experiments, chemical oscillators, driven damped pendulums and lasers, using time-delay embeddings of a single observed variable.
