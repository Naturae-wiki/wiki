---
id: differential-equations/greens-functions/propagators
title: "Propagators"
summary: "Green's functions of time-dependent equations, giving evolution of a state from one point to another."
prerequisites: [differential-equations/greens-functions/greens-functions-for-differential-operators, analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [green-functions, propagator, diffusion, quantum-mechanics]
aliases: [propagatori]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Open a bottle of perfume in a still room, and a moment later the scent has spread to every point nearby, a little here, less there. If you know how one tiny puff spreads, you know how any cloud spreads: cut the cloud into puffs, let each evolve, and add the results. The function that says how much arrives at $x$ at time $t$ from a puff at $x'$ at time $t'$ is the **propagator**. It is a [Green's function](greens-functions-for-differential-operators.md) for equations that describe evolution in time, and it turns the state now into the state later. This page defines it, derives it for diffusion, and shows how the same formula with one factor $i$ governs a free quantum particle.

## Definition

Consider an equation of first order in time,

$$
\frac{\partial u}{\partial t}=\mathcal A\,u ,
$$

where $u(x,t)$ is the state and $\mathcal A$ is a linear operator acting on $x$ only, such as $D\,\partial_x^2$. The propagator $K(x,t;x',t')$ is the solution, for $t>t'$, that starts as a unit point source:

$$
\partial_tK=\mathcal A_x\,K,\qquad K(x,t';x',t')=\delta(x-x').
$$

Any starting state is a sum of point sources, $u(x,t')=\int\delta(x-x')\,u(x',t')\,\dd x'$. By linearity each evolves independently, so

$$
u(x,t)=\int K(x,t;x',t')\,u(x',t')\,\dd x' .
$$

Since $u$ has the same units on both sides, $K$ has units of $1/\mathrm m$ in one dimension. If $\mathcal A$ does not depend on time, $K$ depends only on the elapsed time $t-t'$.

## Relation to the Green's function

Propagators solve *initial value* problems; Green's functions handle *sources*. The two are the same object up to a step function. Define $G=\Theta(t-t')\,K$, with $\Theta$ equal to $1$ after $t'$ and $0$ before. The derivative of the step is a delta, so

$$
\left(\partial_t-\mathcal A\right)G=\delta(t-t')\,K+\Theta(t-t')\left(\partial_tK-\mathcal AK\right)=\delta(t-t')\,\delta(x-x').
$$

In the first term $K$ is evaluated at $t=t'$, where it is $\delta(x-x')$; the second bracket vanishes. So $G$ is the causal Green's function. With a source $f(x,t)$ and a start at $t=0$, the full solution is

$$
u(x,t)=\int K(x,t;x',0)\,u(x',0)\,\dd x'+\int_0^t\!\!\int K(x,t;x',t')\,f(x',t')\,\dd x'\,\dd t' .
$$

A source acting at $t'$ is simply a fresh initial condition added at that moment.

## The composition rule

Evolving from $t'$ to $t''$ and then from $t''$ to $t$ must agree with evolving directly. Applying the superposition formula twice gives

$$
K(x,t;x',t')=\int K(x,t;x'',t'')\,K(x'',t'';x',t')\,\dd x'' .
$$

In words: to go from $x'$ to $x$, sum over all the places $x''$ where one could be at the intermediate time. Repeating this for many intermediate times leads to the *path integral*, a sum over whole trajectories.

## Diffusion

Take $\mathcal A=D\,\partial_x^2$, with $D$ the diffusion coefficient in $\mathrm{m^2/s}$. The equation does not change under translations, so $K$ depends on $X=x-x'$ and $\tau=t-t'$. Take the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) in $X$, with wavenumber $k$:

$$
\partial_\tau\hat K=-Dk^2\,\hat K,\qquad\hat K(k,0)=1\qquad\Rightarrow\qquad\hat K=e^{-Dk^2\tau}.
$$

To transform back, complete the square, $-Dk^2\tau+\mathrm ikX=-D\tau\left(k-\frac{\mathrm iX}{2D\tau}\right)^2-\frac{X^2}{4D\tau}$. The remaining integral is a shifted Gaussian equal to $\sqrt{\pi/(D\tau)}$, so

$$
K=\frac1{2\pi}\int_{-\infty}^{\infty}e^{-Dk^2\tau+\mathrm ikX}\,\dd k=\frac{1}{\sqrt{4\pi D\tau}}\,\exp\!\left(-\frac{X^2}{4D\tau}\right).
$$

This is the kernel of the [heat equation](../partial-differential-equations/heat-equation.md), a Gaussian of standard deviation $\sigma=\sqrt{2D\tau}$. Its integral over $x$ is $\hat K(0)=1$: nothing is lost. In $d$ dimensions the kernel is a product of $d$ such factors, with prefactor $(4\pi D\tau)^{-d/2}$.

![Left: evolving in two steps. After 10 s a point release has the lower profile; each slice of it spreads for another 30 s (dashed), and the slices add up to the 40 s profile (solid). Right: the diffusion kernel (thick) dies out within a few widths, while the free quantum kernel at the same scaled time oscillates (thin) with a modulus (dashed) that is the same at every distance.](../../../figures/differential-equations/greens-functions/propagator-composition.svg)

## Worked example: water vapour in still air

For water vapour in air near room temperature, $D\approx2.4\times10^{-5}\unit{m^2/s}$.

**A thin sheet of vapour.** After $10\unit{s}$ its width is $\sigma=\sqrt{2\times2.4\times10^{-5}\times10}\unit{m}=2.19\unit{cm}$ and the peak of $K$ is $18.2\unit{m^{-1}}$. After $40\unit{s}$ the width is $4.38\unit{cm}$ and the peak $9.10\unit{m^{-1}}$: four times the time, twice the width, half the height.

**Checking composition.** Spreading for $10\unit{s}$ and then for $30\unit{s}$ combines widths of $2.19$ and $3.79\unit{cm}$. Variances of successive Gaussian spreadings add, $\sqrt{2.19^2+3.79^2}\unit{cm}=4.38\unit{cm}$, the direct result. Widths themselves do not add. The left panel of the figure shows this sum.

**A slab of vapour.** Let the concentration be $c_0$ for $|x|<b$, with $b=2\unit{cm}$, and zero outside. Then

$$
c(0,t)=c_0\int_{-b}^{b}\frac{e^{-x'^2/(4Dt)}}{\sqrt{4\pi Dt}}\,\dd x'=c_0\,\mathrm{erf}\!\left(\frac{b}{\sqrt{4Dt}}\right),
$$

with $\mathrm{erf}$ the error function. At the centre $c/c_0$ is $0.64$ after $10\unit{s}$ and $0.35$ after $40\unit{s}$. Treating the slab as a point release of amount $2b\,c_0$ would give $0.36$ at $40\unit{s}$. Once $\sigma$ exceeds the size of the source, its shape hardly matters.

## The free quantum particle

For a particle of mass $m$, the free [Schrödinger equation](../partial-differential-equations/schrodinger-equation-as-a-pde.md) is $\partial_t\psi=\frac{\mathrm i\hbar}{2m}\,\partial_x^2\psi$: diffusion with $D=\mathrm i\hbar/(2m)$. The derivation carries over, with a vanishingly small damping added to make the oscillating integral converge:

$$
K=\sqrt{\frac{m}{2\pi\mathrm i\hbar\tau}}\;\exp\!\left(\frac{\mathrm im\,X^2}{2\hbar\tau}\right).
$$

Now $K$ is a complex **amplitude** to go from $x'$ to $x$. Three features deserve attention.

- **The modulus does not depend on distance.** $|K|^2=m/(2\pi\hbar\tau)$ for every $X$. A particle known to be exactly at $x'$ has a completely undetermined momentum, so every arrival point is equally likely. The modulus does fall with *time*, as $\tau^{-1/2}$.
- **A classical check.** Momenta are spread with uniform density $\dd p/(2\pi\hbar)$, and a free particle arrives at $X=p\tau/m$. So $\dd p=m\,\dd X/\tau$, and the density in $X$ is $m/(2\pi\hbar\tau)$, as found.
- **The phase is classical too.** $mX^2/(2\tau)$ is the action $\tfrac12mv^2\tau$ of uniform motion at $v=X/\tau$, so the phase is the action divided by $\hbar$.

If a system has stationary states $\phi_n$ with energies $E_n$, each evolves by a phase, and $K=\sum_n\phi_n(x)\,\phi_n^*(x')\,e^{-\mathrm iE_n\tau/\hbar}$. All the energy levels are encoded in the propagator.

## Common mistakes and limits

- **Adding probabilities instead of amplitudes.** In quantum mechanics the composition rule holds for $K$, not for $|K|^2$. The difference is interference.
- **Using $K$ backwards in time for diffusion.** The Gaussian makes no sense for $\tau<0$; the backward problem is ill posed. The quantum kernel can be run backwards.
- **Mixing definitions.** Many quantum texts define $G$ by $(\mathrm i\hbar\,\partial_t-H)\,G=\delta\,\delta$, with $H$ the Hamiltonian, which gives $G=\Theta K/(\mathrm i\hbar)$.
- **Taking instantaneous spreading literally.** Both kernels are nonzero at any distance for any $\tau>0$. The diffusion and Schrödinger equations contain no maximum speed, so they fail where one matters.
- **Forgetting the boundaries.** The formulas here are for unbounded space. Near a wall, add [images](method-of-images.md).

## Connections

This page specializes [Green's functions for differential operators](greens-functions-for-differential-operators.md) to evolution equations, using the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md). For equations of second order in time, such as the wave equation, the initial velocity is also needed, and causality leads to the [retarded and advanced Green's functions](retarded-and-advanced-greens-functions.md). In relativistic field theory, propagators describe the exchange of particles; what they imply for signals is discussed in [causality and microcausality](../../quantum-field-theory/canonical-quantization/causality-and-microcausality.md).
