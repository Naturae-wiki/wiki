---
id: differential-equations/partial-differential-equations/heat-equation
title: Heat equation
summary: The parabolic equation for diffusion of temperature or concentration over time, with its Gaussian fundamental solution.
prerequisites: [differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, parabolic, diffusion]
aliases: [equazione del calore]
references:
  - title: "Heat equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Heat_equation"
    license: "CC-BY-SA-4.0"
    note: "What the diffusivity depends on, product form of the n-dimensional kernel, smoothing, maximum principle and the unreliability of backward evolution."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Touch a hot spoon to a cold metal plate for an instant and take it away. The hot spot does not travel anywhere; it fades and widens. The **heat equation**, also called the *diffusion equation*, describes this kind of spreading. It says that a point warms up when it is colder than the average of its surroundings and cools when it is hotter, at a rate proportional to the difference. The same law describes ink in still water, or a crowd of randomly jostling particles, because in every case something conserved flows from where there is much of it to where there is little. Two features are worth remembering: spreading over twice the distance takes four times as long, and the process cannot be undone.

## Deriving the equation

Consider a rod along $x$ with insulated sides. Let $u(x,t)$ be its temperature in kelvin, $\rho$ its density in $\mathrm{kg/m^3}$ and $c_p$ its specific heat in $\mathrm{J/(kg\,K)}$. Let $q(x,t)$ be the heat flux, the energy crossing unit area per unit time, in $\mathrm{W/m^2}$.

**Conservation of energy.** A slice between $x$ and $x + \dd x$, of unit area, has heat capacity $\rho c_p\,\dd x$. Heat enters at one face and leaves at the other, so

$$
\rho c_p\,\dd x\,\frac{\partial u}{\partial t} = q(x) - q(x + \dd x) = -\frac{\partial q}{\partial x}\,\dd x .
$$

**Fourier's law.** Heat flows down the temperature gradient: $q = -k\,\partial u/\partial x$, with $k$ the [thermal conductivity](../../thermodynamics/temperature-and-heat/thermal-conduction.md) in $\mathrm{W/(m\,K)}$. Substituting, with $k$ constant,

$$
\frac{\partial u}{\partial t} = D\,\frac{\partial^2u}{\partial x^2}, \qquad D = \frac{k}{\rho c_p}.
$$

In three dimensions the same balance gives $\partial u/\partial t = D\,\nabla^2u$. The constant $D$ is the **thermal diffusivity**. Its units are $\mathrm{m^2/s}$, as they must be for $D\,\nabla^2$ to be a rate. For particles diffusing in a fluid, $u$ is the concentration and $D$ the diffusion coefficient; Fick's law replaces Fourier's.

## The spreading Gaussian

What happens when a unit amount of "stuff" is released at a single point, $x = 0$, on an infinite line? The problem contains no length of its own. The only length that can be built from $D$ and $t$ is $\sqrt{Dt}$, so the profile must keep one shape, stretched by $\sqrt{Dt}$ and lowered in proportion to keep the total fixed:

$$
G(x,t) = \frac{1}{\sqrt{Dt}}\;g(\eta), \qquad \eta = \frac{x}{\sqrt{Dt}} .
$$

Since $\partial\eta/\partial t = -\eta/(2t)$ and $\partial\eta/\partial x = 1/\sqrt{Dt}$,

$$
G_t = -\frac{1}{2t\sqrt{Dt}}\,(g + \eta\,g'), \qquad D\,G_{xx} = \frac{1}{t\sqrt{Dt}}\,g'' .
$$

Equating them gives $g'' + \tfrac12(g + \eta g') = 0$. The second term is the derivative of $\tfrac12\eta g$, so $g' + \tfrac12\eta g$ is a constant. It is zero: nothing distinguishes left from right, so $g$ is even, and both $g'$ and $\eta g$ vanish at $\eta = 0$. The remaining equation $g' = -\tfrac12\eta g$ has the solution $g = A\,e^{-\eta^2/4}$. The total is $\int G\,\dd x = A\int e^{-\eta^2/4}\,\dd\eta = A\sqrt{4\pi}$, and setting it to $1$ gives

$$
G(x,t) = \frac{1}{\sqrt{4\pi Dt}}\,\exp\!\left(-\frac{x^2}{4Dt}\right), \qquad t > 0 .
$$

This is the **fundamental solution**, or *heat kernel*. It is a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) with standard deviation

$$
\sigma = \sqrt{2Dt}.
$$

Any initial profile $u_0(x)$ is a row of such point releases, and the equation is linear, so on the infinite line $u(x,t) = \int G(x - x', t)\,u_0(x')\,\dd x'$. This is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) of the profile with the kernel. In three dimensions the kernel is the product of three one-dimensional ones, with prefactor $(4\pi Dt)^{-3/2}$.

![Left: temperature rise in copper after heat is released on the plane x = 0, at 25 s (solid), 100 s (dashed) and 400 s (dotted); the profile gets lower and wider while the area under it stays the same. Right: its width σ against time, a square-root curve. Each fourfold increase in time doubles the width, from 0.076 m to 0.152 m to 0.305 m.](../../../figures/differential-equations/partial-differential-equations/heat-kernel-spreading.svg)

## Worked example: a heat pulse in copper

Copper has $k = 401\unit{W/(m\,K)}$, $\rho = 8960\unit{kg/m^3}$ and $c_p = 385\unit{J/(kg\,K)}$. Hence $\rho c_p = 3.45\times10^6\unit{J/(m^3\,K)}$ and

$$
D = \frac{401}{3.45\times10^6}\unit{m^2/s} = 1.16\times10^{-4}\unit{m^2/s}.
$$

Release $Q = 1.0\times10^6\unit{J/m^2}$ on a plane inside a large block. The temperature rise is $(Q/\rho c_p)\,G(x,t)$, where $Q/\rho c_p = 0.290\unit{K\,m}$. After $t = 100\unit{s}$:

- the width is $\sigma = \sqrt{2\times1.16\times10^{-4}\times100}\unit{m} = 0.152\unit{m}$;
- the peak rise is $0.290/(0.152\sqrt{2\pi})\unit{K} = 0.76\unit{K}$.

After $400\unit{s}$ the width has doubled to $0.305\unit{m}$ and the peak has halved to $0.38\unit{K}$, as in the figure.

**Rule of thumb.** The time to diffuse over a distance $\ell$ is of order $\ell^2/D$. For copper this is $0.86\unit{s}$ over $1\unit{cm}$, but $8600\unit{s}$, about $2.4$ hours, over $1\unit{m}$. For wood, with $D$ of order $10^{-7}\unit{m^2/s}$, even $1\unit{cm}$ takes of order a quarter of an hour, which is why a wooden handle protects your hand.

## What solutions look like

**Smoothing.** A sine wave $e^{ikx}$, with wave number $k = 2\pi/\lambda$ (not the conductivity), evolves as $e^{ikx}\,e^{-Dk^2t}$: insert it in the equation to check. Short wavelengths, with large $k$, die first. Sharp edges are made of short wavelengths, so they disappear immediately, and the solution is smooth at any $t > 0$.

**No way back.** Reversing time turns the decay into growth, $e^{+Dk^2t}$. In copper, for a ripple of wavelength $1\unit{cm}$, $Dk^2 = 46\unit{s^{-1}}$. Trying to reconstruct the temperature one second earlier would multiply a measurement error of $10^{-6}\unit{K}$ at that wavelength by about $10^{20}$. The backward problem is [ill posed](boundary-and-initial-conditions.md), a mathematical trace of the irreversibility of heat flow.

**Maximum principle.** Without internal sources, the highest temperature in a bounded body over a time interval occurs either at the start or on the boundary. At an interior hot spot the curvature is negative or zero, so the equation does not let it become hotter.

**Steady state.** When $\partial u/\partial t = 0$ the equation becomes the [Laplace equation](laplace-and-poisson-equations.md).

## Checks

- **Dimensions.** $G$ is an amount per unit length: $1/\sqrt{Dt}$ is $1/\mathrm m$, and $x^2/(Dt)$ is a pure number.
- **Width without the kernel.** For any localised profile with unit total, two integrations by parts give $\frac{\dd}{\dd t}\int x^2u\,\dd x = D\int x^2u_{xx}\,\dd x = 2D\int u\,\dd x = 2D$. The mean square displacement grows as $2Dt$, in agreement with $\sigma^2$.
- **Early times.** As $t \to 0$ the kernel becomes infinitely narrow and tall with unit area, the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) we started from.

## Common mistakes and limits

- **"Heat spreads at a certain speed."** There is no constant speed: the distance grows as $\sqrt t$, fast at first and ever more slowly.
- **Confusing conductivity and diffusivity.** $k$ controls how much heat flows; $D$ controls how quickly temperatures even out. Air conducts badly, yet its diffusivity is higher than that of stainless steel, because it stores little heat per unit volume.
- **Taking the infinite range literally.** $G$ is positive everywhere at once, as if heat travelled infinitely fast. In copper, $1\unit{m}$ away after $0.01\unit{s}$, the exponential factor is about $10^{-93400}$. The prediction has no practical effect, but it shows that Fourier's law is an approximation, which fails on times as short as the collisions that carry the heat.
- **Using constant $D$ where it is not.** If $k$ varies in space the equation is $\rho c_p\,u_t = \nabla\cdot(k\nabla u)$.

## Connections

The heat equation is the model of a parabolic equation in the [classification of PDEs](classification-of-pdes.md). In a finite body it is solved by [separation of variables](separation-of-variables.md), and numerically by [finite difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md). The kernel reappears as a [propagator](../greens-functions/propagators.md), and as the probability density of a randomly moving particle in the theory of [stochastic processes](../../probability-and-statistics/stochastic-processes/stochastic-processes.md). Making $D$ imaginary gives the free [Schrödinger equation](schrodinger-equation-as-a-pde.md), whose solutions oscillate instead of decaying.
