---
id: statistical-mechanics/critical-phenomena/renormalization-group-and-universality
title: Renormalization group and universality
summary: Coarse-graining procedure of Kadanoff and Wilson that explains scaling and universality through flows in parameter space.
prerequisites: [statistical-mechanics/critical-phenomena/universality]
tags: [statistical-mechanics, renormalization-group, coarse-graining, fixed-points, universality]
aliases: [gruppo di rinormalizzazione, gruppo di rinormalizzazione e universalità]
references:
  - title: Renormalization group
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Renormalization_group
    license: CC-BY-SA-4.0
    note: Checked the dates (Kadanoff 1966, Wilson 1971, Nobel Prize 1982), the block-spin idea and the meaning of relevant, irrelevant and marginal.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [scaling hypothesis](scaling-hypothesis.md) assumes that a change of length scale can be traded for a change of temperature and field. [Universality](universality.md) states that very different systems share the same exponents. The renormalization group derives both from one procedure: remove the short-distance details step by step, and follow how the couplings of the model change. Leo Kadanoff proposed the block-spin picture in 1966, and Kenneth Wilson turned it into a method of calculation from 1971 on, for which he received the 1982 Nobel Prize in Physics.

## The idea in words

Look at a magnet through a microscope and slowly reduce the magnification. Groups of spins merge into single dots. The picture still looks like a magnet, but one with slightly different couplings between its dots. Repeat this many times and watch the couplings.

Above the critical temperature, the blurred picture looks more and more random, as if the temperature were rising. Below it, the picture looks more and more uniform, as if the temperature were falling. Exactly at the critical point there are fluctuations of every size, so the picture never settles into either. The couplings then approach values that no longer change, called a **fixed point**.

Two different magnets, each tuned to its own critical temperature, can be drawn to the same fixed point. From far away they look the same. That is universality.

## Precise statement

Write the Boltzmann factor of the model as $e^{-\beta E}$ with $\beta=1/k_\text{B}T$. Collect the dimensionless coefficients of $-\beta E$ in a vector $\vec K=(K_1,K_2,\dots)$, for example $J/k_\text{B}T$ for nearest neighbours. A **renormalization-group transformation** with scale factor $b>1$ has two steps:

1. **Coarse-graining.** Sum over part of the degrees of freedom, so that the number left is smaller by $b^d$, where $d$ is the space dimension. The [partition function](../canonical-and-grand-canonical-ensembles/partition-function.md) $Z$ does not change.
2. **Rescaling.** Measure lengths in the new lattice spacing, $b$ times the old one.

The remaining variables have new couplings $\vec K'=\mathcal R_b(\vec K)$. Repeating the map produces a **flow** in the space of couplings. Because $Z$ is preserved and lengths are divided by $b$, the free energy per site $f$ (in units of $k_\text{B}T$) and the correlation length $\xi$ (in spacings) obey

$$
f(\vec K)=g(\vec K)+b^{-d}f(\vec K'),\qquad \xi(\vec K')=\xi(\vec K)/b
$$

The smooth function $g$ comes from the variables already summed. A fixed point satisfies $\vec K^*=\mathcal R_b(\vec K^*)$. The second equation then requires $\xi=\xi/b$, so $\xi$ is either $0$ or infinite. The infinite case describes a critical point.

## An exact example: the chain

For the one-dimensional [Ising model](ising-model.md) without field, with $K=J/k_\text{B}T$, sum over every second spin. This is called **decimation**, with $b=2$. A removed spin $s$ between $s_1$ and $s_2$ gives

$$
\sum_{s=\pm1}e^{Ks(s_1+s_2)}=2\cosh K(s_1+s_2)=A\,e^{K's_1s_2}
$$

This must hold in two cases. For $s_1=s_2$, $2\cosh2K=Ae^{K'}$. For $s_1=-s_2$, $2=Ae^{-K'}$. Dividing one by the other,

$$
K'=\tfrac12\ln\cosh2K
$$

which is equivalent to $\tanh K'=\tanh^2K$. Starting from $K=2$, the couplings are $1.654,\ 1.308,\ 0.964,\ 0.628,\ 0.320,\ 0.096,\dots$ Every finite $K$ flows to $K=0$, the fixed point of complete disorder. The only other fixed point is $K=\infty$, that is $T=0$. So the chain has no transition at $T>0$. With $\xi=-1/\ln\tanh K$, the rule gives $\xi'=\xi/2$ exactly: $27.30$ becomes $13.65$.

## Two dimensions: a nontrivial fixed point

On the square lattice, remove every second spin in a chessboard pattern. The rest form a square lattice rotated by $45^\circ$, with spacing $\sqrt2$, so $b=\sqrt2$. Each removed spin has four neighbours and gives $2\cosh K(s_1+s_2+s_3+s_4)$. For small $K$, use $\ln\cosh x\approx x^2/2$:

$$
\ln\cosh K(s_1+s_2+s_3+s_4)\approx\frac{K^2}2\Big(4+2\sum_{i<j}s_is_j\Big)=2K^2+K^2\sum_{i<j}s_is_j
$$

The sum contains six pairs. Four are nearest neighbours on the new lattice, and two are diagonal neighbours. Decimation has therefore created a coupling that was not there, so a diagonal coupling $L$ must be included from the start. Count the contributions:

- Each new nearest-neighbour pair is shared by two removed spins, which gives $2K^2$. The old diagonal coupling $L$ joins exactly such a pair and is added.
- Each new diagonal pair receives $K^2$ from one removed spin.

If the effect of $L$ on the removed spins is neglected, being of higher order when $L$ is counted as of order $K^2$, the recursion is

$$
K'=2K^2+L,\qquad L'=K^2
$$

At a fixed point $L=K^2$ and $K=3K^2$, so $K^*=\tfrac13$ and $L^*=\tfrac19$. The other solution is $K=L=0$. The approximation has a nontrivial fixed point, hence a transition.

![Left: exact recursion for the chain; the curve lies below the diagonal and the staircase from K = 2 descends to zero. Right: flow of two couplings on the square lattice; starts on the dashed critical line (circles) reach the ringed fixed point at (1/3, 1/9), a start below it (squares) goes to disorder and one above it (triangles) to strong coupling](../../../figures/statistical-mechanics/critical-phenomena/renormalization-flow.svg)

## Linearization gives the exponents

Near a fixed point put $\vec K=\vec K^*+\delta\vec K$. To first order $\delta\vec K'=\mathsf M\,\delta\vec K$, where $\mathsf M$ is the matrix of derivatives of the map. Let $\lambda_i$ be its [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) and $u_i$ the component of $\delta\vec K$ along eigenvector $i$. A step multiplies $u_i$ by $\lambda_i(b)$. Rescaling by $b_1$ and then $b_2$ equals rescaling by $b_1b_2$, so $\lambda_i(b_1)\lambda_i(b_2)=\lambda_i(b_1b_2)$. For positive eigenvalues the continuous solutions are powers, $\lambda_i=b^{y_i}$. Three cases follow:

- $y_i>0$: **relevant**. The deviation grows, and it must be tuned to zero to reach the critical point.
- $y_i<0$: **irrelevant**. The deviation dies out.
- $y_i=0$: **marginal**. Higher orders decide, often with logarithms.

In a magnet there are two relevant directions, proportional to the reduced temperature $t$ and the field $h$. The singular part of the free energy then satisfies $f_\text{s}(t,h)=b^{-d}f_\text{s}(b^{y_t}t,b^{y_h}h)$, once irrelevant components have become negligible. This is the scaling hypothesis, now derived, and $\nu=1/y_t$.

**Universality** follows as well. The points that flow to the fixed point form the **critical surface**. Models on it differ by irrelevant components only, so they share the exponents, which are properties of the fixed point. The value of $T_\text{c}$ depends on where a model's own line of couplings crosses the surface, and is not universal.

## Worked example

For the square-lattice recursion the derivatives at the fixed point give

$$
\mathsf M=\begin{pmatrix}4K^*&1\\2K^*&0\end{pmatrix}=\begin{pmatrix}\frac43&1\\\frac23&0\end{pmatrix},\qquad \lambda^2-\tfrac43\lambda-\tfrac23=0
$$

The eigenvalues are $\lambda_1=1.721$ and $\lambda_2=-0.387$. The first is relevant, and

$$
y_t=\frac{\ln1.721}{\ln\sqrt2}=1.566,\qquad \nu=\frac1{y_t}=0.639
$$

The second has modulus below one, so it is irrelevant. Its sign makes successive points jump from one side of the fixed point to the other, as the circles in the figure do.

**Critical temperature.** The ordinary Ising model starts on the axis $L=0$. Repeating the map by computer shows that starts below $K_\text{c}=0.3921$ flow to zero and starts above it to infinity. From $K_\text{c}$ itself the points are $(0.392,0)$, $(0.307,0.154)$, $(0.343,0.095)$, $(0.330,0.118)$, and so on towards $(\tfrac13,\tfrac19)$. Hence $k_\text{B}T_\text{c}/J=1/0.3921=2.55$.

The exact values are $2.269$ and $\nu=1$. The critical temperature is $12\%$ too high, and $\nu$ is far off, between the mean-field $\tfrac12$ and the exact $1$. An expansion in small $K$, cut at second order and used at $K=\tfrac13$, is not expected to do better. The example shows the mechanism, not an accurate method.

## Checks and limits

**Dimensions.** All couplings are ratios of energies to $k_\text{B}T$, and $b$ is a ratio of lengths, so $y_i=\ln\lambda_i/\ln b$ is a pure number.

**Why four dimensions are special.** Take the [Landau](landau-theory.md) free energy with a gradient term, in units of $k_\text{B}T$, for a smooth order parameter $\varphi(\vec x)$:

$$
\int\Big[\tfrac12|\nabla\varphi|^2+\tfrac12r\varphi^2+u\varphi^4\Big]\dd^dx
$$

Substitute $\vec x=b\vec x'$ and $\varphi=b^{-(d-2)/2}\varphi'$, which leaves the first term unchanged. Then $r'=b^2r$ and $u'=b^{4-d}u$. Fluctuations correct these rules, but near $r=u=0$ they show that $r$ is always relevant, with $y_t=2$ and $\nu=\tfrac12$, while $u$ is irrelevant for $d>4$. Mean-field exponents are then correct. For $d<4$ the coupling $u$ grows and drives the system to another fixed point. In 1972 Wilson and Michael Fisher computed its exponents as a series in $4-d$.

**Truncation.** An exact transformation in more than one dimension generates infinitely many couplings. Practical versions truncate them, expand in a small parameter or use simulations. Pure decimation has a further defect. It keeps the surviving spins unchanged, so an exact fixed point would need correlations that do not decay with distance, whereas at the true critical point they fall as $r^{-(d-2+\eta)}$. Better transformations use rescaled block averages.

## Common mistakes

- **Taking the flow for a motion in time.** The system is in equilibrium. What changes is the scale of the description.
- **Confusing critical point and fixed point.** A real magnet at $T_\text{c}$ sits somewhere on the critical surface, usually not at the fixed point.
- **Taking the word "group" literally.** Coarse-graining loses information and has no inverse, so the transformations form only a semigroup.
- **Thinking that irrelevant means absent.** Irrelevant couplings affect $T_\text{c}$, amplitudes and corrections to scaling. For $d>4$ the irrelevant $u$ even spoils the relation $d\nu=2-\alpha$, because the magnetization diverges if $u$ is set to zero.

## Connections

The flow is a discrete [dynamical system](../../mechanics/nonlinear-dynamics-and-chaos/fixed-points.md), and relevant and irrelevant directions are its unstable and stable ones. The fixed points of models with arrows of $n$ components are discussed in *O(n) models*. In two dimensions with $n=2$ the flow has a whole line of fixed points, which leads to the *Berezinskii-Kosterlitz-Thouless transition*. The same ideas in quantum field theory describe how the strength of an interaction changes with energy.
