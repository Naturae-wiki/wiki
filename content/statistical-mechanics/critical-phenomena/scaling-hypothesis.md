---
id: statistical-mechanics/critical-phenomena/scaling-hypothesis
title: Scaling
summary: The hypothesis that singular parts of thermodynamic functions are homogeneous, relating different critical exponents.
prerequisites: [statistical-mechanics/critical-phenomena/critical-exponents]
tags: [statistical-mechanics, scaling, critical-exponents, homogeneous-functions, data-collapse]
aliases: [ipotesi di scala, leggi di scala]
references:
  - title: Widom scaling
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Widom_scaling
    license: CC-BY-SA-4.0
    note: Checked the homogeneous form of the singular free energy and the expressions of the exponents in terms of two parameters.
  - title: Universality class
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Universality_class
    license: CC-BY-SA-4.0
    note: Source of the three-dimensional Ising exponents used in the worked example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Six [critical exponents](critical-exponents.md) describe how a magnet behaves near its critical point. Measured values obey simple relations, such as $\alpha+2\beta+\gamma=2$, which the definitions alone do not explain. The scaling hypothesis explains them. It says that temperature and field do not act independently near the critical point, but only through one particular combination. Two numbers then determine all six exponents.

## The idea in words

Near a critical point the correlation length $\xi$ is much larger than the spacing between atoms. Suppose that $\xi$ is the only length that matters for the singular behaviour. Take a photograph of the magnet slightly away from $T_\text{c}$, with $\xi$ equal to 100 spacings, and another one closer to $T_\text{c}$, with $\xi$ equal to 1000 spacings. If the second picture is reduced ten times, the two look statistically alike.

A change of scale can therefore be traded for a change of temperature and field. The magnetization curves measured at different temperatures are then the same curve drawn in different units. If each curve is stretched by the right factors along both axes, all of them fall on top of one another. This is called **data collapse**.

This form of the hypothesis is due to Benjamin Widom, in the 1960s. In 1966 Leo Kadanoff gave the picture of blocks of spins that motivates it below.

## Precise statement

Let $t=(T-T_\text{c})/T_\text{c}$ be the reduced temperature and $h$ the field, divided here by a fixed energy such as the coupling $J$, so that both are pure numbers. Split the free energy per spin into a smooth part and a **singular part** $f_\text{s}$, which contains all the non-analytic behaviour. The scaling hypothesis states that, for small $t$ and $h$ and every $b>0$,

$$
f_\text{s}(t,h)=b^{-d}f_\text{s}(b^{y_t}t,\;b^{y_h}h)
$$

Here $d$ is the space dimension, and $y_t>0$ and $y_h>0$ are two fixed numbers. A function with this property is called a **generalized homogeneous function**. The factor $b$ is a pure number, the ratio of the two length scales being compared.

Two similar statements hold for the correlation length, in lattice spacings, and for the correlation function $G$ at distance $r$:

$$
\xi(t,h)=b\,\xi(b^{y_t}t,\,b^{y_h}h),\qquad G(r,t,h)=b^{-2(d-y_h)}\,G(r/b,\,b^{y_t}t,\,b^{y_h}h)
$$

**Motivation.** Group the spins into blocks of side $b$ spacings, with $b\ll\xi$. Spins in a block are mostly correlated, so treat the block as one new spin. A block contains $b^d$ old spins, so the free energy per block is $b^d$ times that per spin. Measured in block sizes, the correlation length is $\xi/b$, so the block system is farther from criticality, with larger effective $t$ and $h$. The powers $b^{y_t}$ and $b^{y_h}$ are the simplest assumption, because rescaling by $b_1$ and then by $b_2$ must equal rescaling by $b_1b_2$. This argument is suggestive and is not a proof.

## Scaling functions

Since $b$ is free, choose it to simplify the formula. With $b=|t|^{-1/y_t}$ the first argument becomes $\pm1$, the sign of $t$, and

$$
f_\text{s}(t,h)=|t|^{d/y_t}\,\Phi_\pm\!\left(\frac{h}{|t|^{\Delta}}\right),\qquad \Delta=\frac{y_h}{y_t}
$$

where $\Phi_\pm(x)=f_\text{s}(\pm1,x)$ is a function of one variable, with one branch above $T_\text{c}$ and one below. The number $\Delta$ is called the **gap exponent**. The magnetization per spin is $m=-\partial f/\partial h$ (up to the constant energy unit), and each derivative with respect to $h$ brings out a factor $|t|^{-\Delta}$:

$$
m=|t|^{(d-y_h)/y_t}\,M_\pm\!\left(\frac{h}{|t|^\Delta}\right),\qquad M_\pm=-\Phi_\pm'
$$

A function of two variables has become a pair of functions of one variable. That is the experimental content of the hypothesis.

## Deriving the exponents

**$\beta$.** For $h\to0^+$ and $t<0$, $M_-$ tends to a constant, so $m\sim(-t)^\beta$ with $\beta=(d-y_h)/y_t$.

**$\gamma$.** A second derivative gives $\chi=|t|^{(d-2y_h)/y_t}M_\pm'(0)$. Hence $\gamma=(2y_h-d)/y_t$, the same on both sides of $T_\text{c}$.

**$\alpha$.** At $h=0$, $f_\text{s}\propto|t|^{d/y_t}$. The heat capacity contains $\partial^2f_\text{s}/\partial t^2\sim|t|^{d/y_t-2}$, so $\alpha=2-d/y_t$.

**$\delta$.** Differentiate the hypothesis with respect to $h$ at $t=0$: $m(0,h)=b^{y_h-d}\,m(0,b^{y_h}h)$. Choosing $b=h^{-1/y_h}$ gives $m\sim h^{(d-y_h)/y_h}$, so $\delta=y_h/(d-y_h)$.

**$\nu$.** At $h=0$ the same choice of $b$ as before gives $\xi\propto|t|^{-1/y_t}$, so $\nu=1/y_t$.

**$\eta$.** At $t=h=0$ choose $b=r$. Then $G\propto r^{-2(d-y_h)}$. Comparison with $r^{-(d-2+\eta)}$ gives $\eta=d+2-2y_h$.

Six exponents depend on two numbers, so there are four relations. Eliminating $y_t$ and $y_h$ gives the **scaling relations**:

| Relation | Name | Verification |
|---|---|---|
| $\alpha+2\beta+\gamma=2$ | Rushbrooke | $2-\frac{d}{y_t}+\frac{2d-2y_h}{y_t}+\frac{2y_h-d}{y_t}=2$ |
| $\gamma=\beta(\delta-1)$ | Widom | $\delta-1=\frac{2y_h-d}{d-y_h}$ |
| $\gamma=\nu(2-\eta)$ | Fisher | $2-\eta=2y_h-d$ |
| $d\nu=2-\alpha$ | Josephson | both sides equal $d/y_t$ |

The last one contains $d$ explicitly and is called a **hyperscaling** relation. Also $\Delta=\beta\delta=\beta+\gamma$.

## Data collapse

The square-lattice [Ising model](ising-model.md) has $\beta=\tfrac18$ and $\delta=15$, so $\Delta=\tfrac{15}8$. The figure tests the hypothesis with a Monte Carlo simulation in a field. The raw curves at six temperatures are all different. Plotted as $m/|t|^{1/8}$ against $h/(J|t|^{15/8})$, the points form two branches. On the lower one the scaled magnetization starts proportional to the scaled field, which is the ordinary linear response above $T_\text{c}$. The upper one tends to the constant spontaneous value below $T_\text{c}$. For large argument the branches approach each other, because $|t|$ is then negligible and both must become $m\propto h^{1/15}$. The two dashed limits do not come from the simulation. The constant follows from the exact magnetization formula. The straight line, $m=0.4242\,(h/J)\,t^{-7/4}$, uses the literature value $0.96258$ for the amplitude of $k_\text{B}T\chi$, multiplied by $J/k_\text{B}T_\text{c}=0.4407$.

![Left: simulated magnetization of the square-lattice Ising model against field at six temperatures, three below Tc (filled markers) and three above (open markers), giving separate curves. Right: the same points in scaled variables fall on two branches; dashed lines are the exact limits, a constant 1.22 below Tc and a straight line of slope one above](../../../figures/statistical-mechanics/critical-phenomena/scaling-data-collapse.svg)

The match is not perfect. The points at $|t|=0.1$ or at large field deviate by a few per cent, since the hypothesis keeps only the leading singular terms.

## Worked example

**From two numbers to six.** For the three-dimensional Ising model $\nu=0.62997$ and $\eta=0.03630$. Then $y_t=1/\nu=1.5874$ and $y_h=(5-\eta)/2=2.4819$, and

- $\alpha=2-3/1.5874=0.110$
- $\beta=(3-2.4819)/1.5874=0.326$
- $\gamma=(2\times2.4819-3)/1.5874=1.237$
- $\delta=2.4819/(3-2.4819)=4.79$

These agree with the values in the table of the critical-exponents page.

**Two simulated points.** At $t=0.1$ and $h=0.012J$ the simulation gives $m=0.279\pm0.002$. At $t=0.05$ and $h=0.003J$ it gives $m=0.230\pm0.006$. In scaled variables the points are $(0.90,\,0.373)$ and $(0.83,\,0.335)$. The ratios of ordinate to abscissa are both $0.41$, equal within the errors, although the fields differ by a factor of four.

**Using the law.** Suppose the magnetization of a uniaxial magnet is known at $t=-0.01$ in some field $h$. At $t=-0.001$, the same point of the scaling curve is reached with a field smaller by $10^{\Delta}=10^{1.563}=37$, and the magnetization there is smaller by $10^{0.326}=2.1$. No new measurement is needed.

## Checks

**Dimensions.** Every argument is a pure number: $t$, $h/J$ and $b$ have no units. The energy units of $f_\text{s}$ sit in its prefactor.

**Mean-field theory.** [Landau theory](landau-theory.md) gives $aT_\text{c}t\,m+b_4m^3=h$, where $b_4$ is the quartic coefficient. Put $m=|t|^{1/2}\mu$ and $h=|t|^{3/2}x$. A factor $|t|^{3/2}$ cancels and leaves $\pm aT_\text{c}\mu+b_4\mu^3=x$, which contains no $t$. So Landau theory does scale, with $\beta=\tfrac12$ and $\Delta=\tfrac32$.

**Where hyperscaling fails.** Mean-field theory has $\alpha=0$ and $\nu=\tfrac12$, so $d\nu=2-\alpha$ requires $d=4$. For $d>4$ the exponents stay at the mean-field values and hyperscaling is violated. The assumption that $\xi$ is the only relevant length breaks down there, because the coefficient $b_4$ of the quartic term cannot be ignored even though its effects shrink with scale. The first three relations still hold.

## Common mistakes

- **Applying the form to the whole free energy.** It concerns the singular part only. The smooth background contributes to the heat capacity and can hide a weak singularity.
- **Forgetting that there are two branches.** Data above and below $T_\text{c}$ collapse on different curves.
- **Expecting the hypothesis to give exponents.** It relates them. The values of $y_t$ and $y_h$ must come from experiment, simulation or the renormalization group.
- **Reading $\alpha=0$ literally.** When $d/y_t$ is an integer, as in two dimensions, a logarithm can multiply the power: there $f_\text{s}\propto t^2\ln|t|$ at $h=0$.
- **Judging a collapse by eye.** On logarithmic axes a fairly wrong $T_\text{c}$ or exponent can still look acceptable. Deviations must be compared with the errors.

## Connections

The page derives the relations quoted for the [critical exponents](critical-exponents.md). It leaves two questions open. Why do different materials share $y_t$ and $y_h$, and even the scaling functions? That is the subject of *universality*. Why should the free energy be homogeneous at all? The *renormalization group* answers by turning Kadanoff's blocks into a calculation, in which $y_t$ and $y_h$ appear as eigenvalues. The same reasoning applies to *percolation*, with the occupation probability in the role of temperature.
