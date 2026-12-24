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
references:
  - title: "Hénon map"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/H%C3%A9non_map
    license: CC-BY-SA-4.0
    note: "Introduction by Hénon in 1976, classical parameters, box-counting dimension 1.261 (compare 1.26 here)."
---
Friction makes a system forget. A pendulum in air ends up hanging still, and a clock settles into its tick, whatever the start. One might expect every dissipative system to finish in some such dull state. Some do not: they settle, but onto a set on which the motion itself never becomes regular. A **strange attractor draws in all trajectories from its surroundings, yet drives them apart along itself**, and it has fine structure at every scale. The picture is a baker working dough: roll it out, fold it over, roll it out again. Two raisins that start side by side are soon far apart, but the dough never leaves the table.

## Attractors

Let $\varphi_t$ be the flow, the rule that carries a state forward by a time $t$ (or by $t$ steps for a map). An **attractor** is a closed, bounded set $\mathcal A$ in [phase space](phase-space.md) that

- is **invariant**: $\varphi_t(\mathcal A) = \mathcal A$;
- **attracts**: all states in some open region around it approach it as $t\to\infty$. The set of all states that do so is its **basin**;
- is **minimal**: no smaller part of it has the same two properties.

Authors differ on details, notably on how to phrase the last point. A stable [fixed point](fixed-points.md), a stable [limit cycle](limit-cycles.md) and a torus are attractors with regular motion on them.

An attractor is called **chaotic** if the motion on it has a positive largest [Lyapunov exponent](lyapunov-exponents.md), $\lambda_1 > 0$, and **strange** if it is a [fractal](fractals.md). The first word concerns the motion, the second the geometry. Most known examples are both, and physicists often use the words as synonyms, but strange attractors that are not chaotic do occur in systems driven at two incommensurate frequencies.

## Stretching and folding

There seems to be a contradiction: volumes shrink, but distances grow. The Lyapunov spectrum $\lambda_1\ge\lambda_2\ge\dots$ resolves it. The sum of all exponents is the average rate of change of the logarithm of a volume. It can be negative while $\lambda_1$ is positive, if the flow stretches in one direction and squeezes harder in another. A small ball becomes a long, thin ribbon.

A ribbon that keeps lengthening cannot fit in a bounded region unless it folds. Each round of stretching and folding doubles, roughly, the number of layers while squeezing each of them thinner. After infinitely many rounds a cut across the layers is a Cantor set: gaps between bundles of layers, smaller gaps inside each bundle, and so on. So the fractal structure is not an accident; it is the record of all past folds.

This needs room. In a flow, on any bounded attractor other than a fixed point, one exponent is zero, for displacements along the trajectory. One positive and one negative are needed besides, so a chaotic attractor of a flow requires at least **three dimensions**. Trajectories in the plane cannot cross, and the Poincaré–Bendixson theorem excludes chaos there. For an invertible map two dimensions suffice, and for a map that is not invertible, such as the [logistic map](logistic-map.md), one.

## The Hénon map

The simplest example with visible layers was proposed by Michel Hénon in 1976:

$$
x_{n+1} = 1 - ax_n^2 + y_n, \qquad y_{n+1} = bx_n, \qquad a = 1.4,\quad b = 0.3 .
$$

The quadratic term bends the plane, the factor $b$ squeezes it. Small areas are multiplied by the modulus of the Jacobian determinant,

$$
\det\begin{pmatrix}-2ax & 1\\ b & 0\end{pmatrix} = -b ,
$$

so every step reduces areas to $30\,\%$, everywhere in the plane.

![The Hénon attractor at three magnifications. Each red box is enlarged in the next panel. What looks like a few lines turns out to be bundles of lines, and near the fixed point the same pattern of bands returns in every enlargement.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/henon-attractor-zoom.svg)

**Fixed point.** Putting $x_{n+1} = x_n = x$ and $y = bx$ gives $ax^2 + (1 - b)x - 1 = 0$, whose positive solution is

$$
x^* = \frac{-(1 - b) + \sqrt{(1 - b)^2 + 4a}}{2a} = 0.6314, \qquad y^* = 0.1894 .
$$

The eigenvalues of the Jacobian there are $-1.924$ and $0.156$, with product $-0.3$ as required. One direction is stretched and the other squeezed, so this is a saddle, and it lies on the attractor. The figure repeats itself around this point because each squeeze maps the pattern of layers onto a smaller copy.

It has not been proved that the attractor at exactly $a = 1.4$, $b = 0.3$ is not an extremely long stable cycle. Benedicks and Carleson proved in 1991 that strange attractors exist for many parameter values, a set of positive measure with $b$ small.

## Worked example: dimension from the exponents

Kaplan and Yorke proposed a way to estimate the dimension of an attractor from its spectrum. Let $j$ be the largest number for which $\lambda_1 + \dots + \lambda_j\ge0$. A $j$-dimensional piece does not shrink, a $(j+1)$-dimensional one does. Interpolating between them,

$$
D_\text{KY} = j + \frac{\lambda_1 + \dots + \lambda_j}{|\lambda_{j+1}|} .
$$

They conjectured that for typical attractors this equals the information dimension. The conjecture is proved only in special cases.

**Hénon.** Averaging the stretching over $10^6$ iterations gives $\lambda_1 = 0.419$ per step. The sum must be $\ln0.3 = -1.204$, so $\lambda_2 = -1.623$. Then $\lambda_1\ge0$ but $\lambda_1 + \lambda_2 < 0$, hence $j = 1$ and $D_\text{KY} = 1 + 0.419/1.623 = 1.26$: more than a line, much less than a surface.

**Lorenz.** The [Lorenz system](lorenz-system.md) has the spectrum $(0.906,\ 0,\ -14.572)$. Here $j = 2$ and $D_\text{KY} = 2 + 0.906/14.572 = 2.06$. The squeezing is so strong that the attractor looks like a surface, and the layers are hard to see.

**Prediction.** On the Hénon attractor an error grows by $e^{0.419} = 1.52$ per step on average. Starting from $10^{-10}$ it reaches the size of the attractor, of order $1$, after about $23.0/0.419 = 55$ steps.

**Limiting case.** A stable limit cycle has the spectrum $(0, \text{negative},\dots)$, so $j = 1$ and $D_\text{KY} = 1$, the dimension of a curve.

## Recognising one in practice

An experiment often gives a single quantity $s(t)$. By a theorem of Takens, later extended to fractal sets, the vectors $\big(s(t), s(t - \tau), \dots, s(t - (m-1)\tau)\big)$, built from the signal and its past with a delay $\tau$, generically reproduce the geometry of the attractor if $m$ is more than twice its dimension. Exponents and dimensions can then be estimated from data. Strange attractors have been identified in this way in convection cells, chemical reactions, lasers and driven pendulums. Noise blurs the smallest layers, so in practice the fractal structure is seen only over a limited range of scales.

## Common mistakes and connections

- **"Attracting means that neighbours come together."** Trajectories approach the *set*. Two of them on it move apart.
- **"Any fractal in phase space is an attractor."** Boundaries between basins can be fractal too, and they repel.
- **Looking for one in a conservative system.** By [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md) volumes are preserved, so there are no attractors at all. Chaos there takes another form: see [Hamiltonian chaos](hamiltonian-chaos.md).
- **Trusting a plot alone.** A long transient or a very long cycle can look strange. A positive exponent that converges is better evidence.

This page builds on [Lyapunov exponents](lyapunov-exponents.md). The [Lorenz system](lorenz-system.md) and the [Duffing oscillator](duffing-oscillator.md) are its main examples in flows, [Poincaré sections](poincare-sections.md) make the layers visible, and [fractals](fractals.md) explains how their dimension is measured.
