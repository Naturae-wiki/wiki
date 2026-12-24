---
id: statistical-mechanics/critical-phenomena/critical-exponents
title: Critical exponents
summary: Power-law exponents describing divergences of thermodynamic quantities near a critical point.
prerequisites: [statistical-mechanics/critical-phenomena/landau-theory]
tags: [statistical-mechanics, critical-exponents, critical-point, power-laws, correlation-length]
aliases: [esponenti critici]
references:
  - title: Critical exponent
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Critical_exponent
    license: CC-BY-SA-4.0
    note: Checked the definitions of the six exponents, the role of the upper critical dimension and the helium value measured on a space shuttle.
  - title: Ising critical exponents
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ising_critical_exponents
    license: CC-BY-SA-4.0
    note: Source of the exact two-dimensional and conformal-bootstrap three-dimensional values in the table.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Close to a critical point, many quantities either vanish or grow without limit. The magnetization of a magnet disappears, its susceptibility diverges, and regions of aligned spins become as large as the sample. All of this happens through power laws. The powers, called critical exponents, are the main numerical fingerprint of a continuous phase transition.

## The idea in words

Suppose you measure the magnetization of a magnet ever closer to its critical temperature $T_\text{c}$. A power law means that each time the distance to $T_\text{c}$ is divided by ten, the magnetization is divided by the same factor. There is no special temperature interval at which the behaviour changes. A plot on logarithmic axes is a straight line, and its slope is the exponent.

The size of the magnetization and the value of $T_\text{c}$ depend on the material. The slope turns out to be far less specific: chemically unrelated systems, such as a fluid and a magnet with one easy axis, can share the same exponents. This is why physicists care more about these numbers than about $T_\text{c}$ itself.

## Precise statement

Measure the distance from the critical point by the **reduced temperature**, a pure number:

$$
t=\frac{T-T_\text{c}}{T_\text{c}}
$$

A quantity $Q(t)$ has critical exponent $\lambda$ if

$$
\lambda=\lim_{t\to0}\frac{\ln|Q(t)|}{\ln|t|}
$$

This is written $Q\sim|t|^\lambda$. The symbol $\sim$ states only the leading power. It leaves out the prefactor, called the **amplitude**, and corrections that become negligible as $t\to0$. If $Q$ stays finite at the transition but has a singular part that vanishes there, the exponent refers to that part alone.

For a magnet with magnetization per spin $m$, field $h$, susceptibility $\chi=\partial m/\partial h$ at $h=0$, and heat capacity per spin $c$ at $h=0$, six exponents are standard:

| Exponent | Definition | Conditions |
|---|---|---|
| $\alpha$ | $c\sim\lvert t\rvert^{-\alpha}$ | $h=0$ |
| $\beta$ | $m\sim(-t)^\beta$ | $h=0$, $t<0$ |
| $\gamma$ | $\chi\sim\lvert t\rvert^{-\gamma}$ | $h=0$ |
| $\delta$ | $m\sim h^{1/\delta}$ | $t=0$ |
| $\nu$ | $\xi\sim\lvert t\rvert^{-\nu}$ | $h=0$ |
| $\eta$ | $G(r)\sim r^{-(d-2+\eta)}$ | $t=0$, $h=0$ |

Here $G(r)=\langle s_is_j\rangle-\langle s_i\rangle\langle s_j\rangle$ is the correlation function of two spins at distance $r$, $\xi$ is the correlation length over which it decays away from $T_\text{c}$, and $d$ is the number of space dimensions. On this page $\beta$ always denotes the exponent, so $1/k_\text{B}T$ is written out.

For a fluid at its critical point, $m$ is replaced by the difference between the density and its critical value, $h$ by the shift of chemical potential, and $\chi$ by the isothermal compressibility.

## Derivation of the mean-field values

[Landau theory](landau-theory.md) uses the free energy per spin $f=f_0+\frac a2(T-T_\text{c})m^2+\frac b4m^4-hm$ with positive constants $a$ and $b$. Its minimum satisfies

$$
aT_\text{c}\,t\,m+bm^3=h
$$

**$\beta$.** For $h=0$ and $t<0$, $m=\sqrt{aT_\text{c}(-t)/b}$, so $\beta=\tfrac12$.

**$\gamma$.** Differentiating with respect to $h$, $\chi=1/(aT_\text{c}t+3bm^2)$. This is $1/(aT_\text{c}t)$ above $T_\text{c}$ and $1/(2aT_\text{c}|t|)$ below. Both sides give $\gamma=1$, with amplitudes in the ratio $2$.

**$\delta$.** For $t=0$, $bm^3=h$, so $\delta=3$.

**$\alpha$.** The equilibrium free energy is $f_0$ above $T_\text{c}$ and $f_0-a^2T_\text{c}^2t^2/(4b)$ below. Its second derivative is finite on both sides, so $c$ jumps but does not diverge, and $\alpha=0$.

**$\nu$ and $\eta$.** Allow $m$ to vary in space, with an energy cost $\frac g2|\nabla m|^2$ per spin and $g>0$. For $t\ge0$ and a weak field, the minimum condition becomes $aT_\text{c}t\,m-g\nabla^2m=h$. In terms of [Fourier components](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) with wavevector $k$, $\nabla^2$ becomes $-k^2$ and

$$
m_k=\frac{h_k}{aT_\text{c}t+gk^2}=\frac{h_k}{g\,(k^2+\xi^{-2})},\qquad \xi=\sqrt{\frac{g}{aT_\text{c}t}}
$$

so $\nu=\tfrac12$. The correlation function is $k_\text{B}T$ times the response at one point to a field applied at another, so its Fourier transform is proportional to $1/(k^2+\xi^{-2})$. At $T_\text{c}$ this is $1/k^2$. For $d>2$, transforming back in $d$ dimensions and substituting $\vec k=\vec q/r$ gives

$$
G(r)\propto\int\frac{e^{\mathrm i\vec k\cdot\vec r}}{k^2}\,\dd^dk\propto r^{2-d}
$$

which means $\eta=0$.

## Real values

Fluctuations change these numbers when $d<4$. For the [Ising model](ising-model.md) the values are:

| | $\alpha$ | $\beta$ | $\gamma$ | $\delta$ | $\nu$ | $\eta$ |
|---|---|---|---|---|---|---|
| mean field | 0 | 1/2 | 1 | 3 | 1/2 | 0 |
| Ising, $d=2$ (exact) | 0 (log) | 1/8 | 7/4 | 15 | 1 | 1/4 |
| Ising, $d=3$ (numerical) | 0.1101 | 0.3264 | 1.2371 | 4.790 | 0.6300 | 0.0363 |

The value $\beta=\tfrac18$ can be read from the exact magnetization $m=[1-\sinh^{-4}(2J/k_\text{B}T)]^{1/8}$, with $J$ the coupling. The bracket is a smooth function of $T$ that vanishes linearly at $T_\text{c}$, and its eighth root behaves as $(-t)^{1/8}$. The three-dimensional values come from a numerical method called the conformal bootstrap. They are not known in closed form.

The figure compares the three rows. Its points for the cubic lattice come from a small Monte Carlo simulation, with statistical errors below $0.5\%$.

The liquid-gas critical point and magnets with a single easy axis belong to the $d=3$ row. At $d=4$ the exponents take their mean-field values, with extra logarithmic factors, and above four dimensions they are exactly those of mean-field theory.

![Left: magnetization of the Ising model against 1 − T/Tc on logarithmic axes; mean field (solid), exact square lattice (dashed) and simulated cubic lattice (squares, with a dotted line of slope 0.326) follow straight lines of different slope near the transition. Right: the local slopes rise towards 1/2, 1/8 and 0.326 (dotted lines) as the transition is approached](../../../figures/statistical-mechanics/critical-phenomena/order-parameter-exponent.svg)

## Worked example

**Measuring an exponent.** For the square lattice the exact formula gives $m=0.6859$ at $1-T/T_\text{c}=0.01$ and $m=0.5154$ at $0.001$. The slope between the two points is

$$
\beta_\text{eff}=\frac{\ln(0.6859/0.5154)}{\ln10}=0.124
$$

close to $0.125$. Farther away, near $1-T/T_\text{c}=0.1$, the local slope is only $0.102$. An exponent is a limit, and data taken too far from $T_\text{c}$ give an *effective* exponent.

**Sensitivity to $T_\text{c}$.** Repeat the calculation with an estimate of $T_\text{c}$ that is too high by $0.05\%$. The distances become approximately $0.0105$ and $0.0015$, and the result is $0.147$, wrong by $18\%$. With an estimate too low by the same amount it is $0.097$. Precise exponents require $T_\text{c}$ to be fitted together with them.

**How fast things grow.** In three dimensions, reducing $|t|$ by a factor of ten multiplies the correlation length by $10^{0.630}=4.3$ and the susceptibility by $10^{1.237}=17$. The magnetization falls by $10^{0.326}=2.1$, and the diverging part of the heat capacity grows by only $10^{0.110}=1.3$.

## Checks

**Dimensions.** Powers are taken of the pure number $t$. The units sit in the amplitudes: $\xi=\xi_0|t|^{-\nu}$ with $\xi_0$ in metres.

**Relations between exponents.** The six numbers are not independent. The *scaling hypothesis* leads to $\alpha+2\beta+\gamma=2$, $\gamma=\beta(\delta-1)$, $\gamma=\nu(2-\eta)$ and $d\nu=2-\alpha$. In two dimensions these read:

- $0+\tfrac14+\tfrac74=2$
- $\tfrac18\times14=\tfrac74$
- $1\times\tfrac74=\tfrac74$
- $2\times1=2$

In three dimensions, $0.1101+0.6528+1.2371=2.0000$. Mean-field values satisfy the first three. The last one, which contains $d$, holds for them only at $d=4$.

**Experiment.** At the superfluid transition of liquid helium, which has a different symmetry from the Ising model, measurements aboard a space shuttle gave $\alpha=-0.0127\pm0.0003$. Weightlessness avoided the pressure differences that blur the transition on the ground. The most precise theoretical values disagree with this result by more than the quoted errors, and the discrepancy is still discussed.

## Common mistakes

- **Reading $\alpha=0$ as "nothing happens".** It can mean a finite jump, as in mean-field theory, or a logarithmic divergence, as in the two-dimensional Ising model. The limit in the definition cannot tell them apart.
- **Treating a negative $\alpha$ as a divergence.** For helium $c$ stays finite at the transition and forms a sharp cusp.
- **Comparing amplitudes instead of exponents.** Amplitudes vary from material to material. Only certain ratios of them, such as the one above and below $T_\text{c}$, are shared.
- **Fitting a power law over too wide a range.** The figure shows the local slopes falling by $0.07$ to $0.15$ at the largest distances plotted.
- **Forgetting the finite sample.** The correlation length cannot exceed the size of the system, so in a simulation or a small sample the divergences are rounded off.

## Connections

The mean-field values come from [Landau theory](landau-theory.md), and the reason for their failure is the Ginzburg criterion derived there. In a fluid the divergence of the compressibility appears as critical opalescence. The *scaling hypothesis* page derives the relations used above, *universality* explains which systems share a set of exponents, and the *renormalization group* shows how to compute them. *Percolation*, a purely geometrical transition, has its own exponents defined in the same way.
