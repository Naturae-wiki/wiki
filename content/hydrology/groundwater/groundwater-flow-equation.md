---
id: hydrology/groundwater/groundwater-flow-equation
title: "Groundwater flow equation"
summary: "Combining Darcy's law with conservation of mass to obtain the diffusion equation for hydraulic head, and boundary conditions."
prerequisites: [hydrology/groundwater/hydraulic-conductivity, differential-equations/partial-differential-equations/heat-equation]
tags: [groundwater, diffusion-equation, darcy-law, boundary-conditions]
aliases: [equazione di flusso delle acque sotterranee, equazione di Boussinesq, ipotesi di Dupuit]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Groundwater flow equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Groundwater_flow_equation"
    license: "CC-BY-SA-4.0"
    note: "Mass balance, diffusion form, hydraulic diffusivity, assumptions, steady Laplace form, Dupuit-Forchheimer equations and the head-squared form."
  - title: "Hydraulic conductivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydraulic_conductivity"
    license: "CC-BY-SA-4.0"
    note: "Range table (after Bear 1972) supporting the conductivity of sand used in the examples; transmissivity as conductivity times thickness."
---

If a river rises, when will a well half a kilometre away notice? If a field is irrigated, how high will the water table climb? Both questions ask how the head changes in space and time. Two statements are enough to answer them. Water moves from high to low head at a rate set by the conductivity, and water that enters a piece of ground without leaving it must be stored there. Put together they give one equation, with the same form as the one that governs heat in a metal bar. The head plays the part of the temperature, and a disturbance spreads by the same rule: twice the distance takes four times as long.

## Derivation

Let $h(x,y,z,t)$ be the head in metres and $\vec q$ the Darcy flux in $\mathrm{m/s}$. Consider a small fixed box of sides $\dd x,\dd y,\dd z$, large compared with the pores, in saturated ground.

**Inflow minus outflow.** Along $x$, mass enters at the rate $\rho q_x\,\dd y\,\dd z$ and leaves on the opposite face at $\left(\rho q_x+\dfrac{\partial(\rho q_x)}{\partial x}\dd x\right)\dd y\,\dd z$. The net gain is $-\dfrac{\partial(\rho q_x)}{\partial x}\,\dd x\,\dd y\,\dd z$. Adding the three directions gives $-\nabla\cdot(\rho\vec q)$ per unit volume. The density of water changes so little across the box that we may take it out: $-\rho\,\nabla\cdot\vec q$.

**Sources.** Let $W$ be the volume of water injected per unit volume and time, in $\mathrm{s^{-1}}$, negative for pumping. It adds the mass $\rho W$.

**Storage.** By definition of the [specific storage](porosity-and-storage-in-aquifers.md) $S_s$, a rise $\partial h/\partial t$ of the head stores the volume $S_s\,\partial h/\partial t$ per unit volume and time. This includes the compression of the water and the expansion of the pores, with a constant load above.

Gain equals storage. After dividing by $\rho$,

$$
S_s\frac{\partial h}{\partial t}=-\nabla\cdot\vec q+W .
$$

[Darcy's law](hydraulic-conductivity.md) gives $\vec q=-K\nabla h$, therefore

$$
S_s\frac{\partial h}{\partial t}=\nabla\cdot(K\,\nabla h)+W .
$$

This is the **groundwater flow equation**. In anisotropic ground $K$ is a tensor. If $K$ is uniform and isotropic it comes out of the divergence, and without sources

$$
\frac{\partial h}{\partial t}=D\,\nabla^2h,\qquad D=\frac{K}{S_s},
$$

which is the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md). The **hydraulic diffusivity** $D$ has units $\mathrm{(m/s)/m^{-1}=m^2/s}$.

The assumptions are: saturated ground, slow laminar flow, water of nearly uniform density, constant external load and elastic storage. In a steady state with no sources and uniform, isotropic $K$ the equation reduces to [Laplace's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), $\nabla^2h=0$, in which $K$ and $S_s$ no longer appear.

## Two dimensions: confined and unconfined aquifers

Aquifers are usually much wider than they are thick, so the flow is almost horizontal and $h$ hardly varies with depth. This is the **Dupuit–Forchheimer assumption**, $\partial h/\partial z=0$. We then balance the water in a vertical column of unit area.

**Confined aquifer of thickness $b$.** The discharge per unit width is $-Kb\,\nabla h=-T\,\nabla h$, with $T$ the transmissivity. The column stores $S\,\partial h/\partial t$, with $S=S_sb$ the storativity. Let $R$, in $\mathrm{m/s}$, be the water that enters from above or below. Then

$$
S\frac{\partial h}{\partial t}=\nabla\cdot(T\,\nabla h)+R ,\qquad D=\frac{T}{S}.
$$

**Unconfined aquifer.** Measure $h$ from the horizontal impermeable base. The saturated thickness is then $h$ itself, and the storage is governed by the specific yield $S_y$:

$$
S_y\frac{\partial h}{\partial t}=\nabla\cdot(K h\,\nabla h)+R .
$$

This is the **Boussinesq equation** of groundwater. It is nonlinear, because raising the head also makes the conducting layer thicker. If the variations of $h$ are small compared with the mean thickness $\bar b$, we replace $Kh$ with $K\bar b$ and recover the linear equation, with $S_y$ in place of $S$.

## Boundary and initial conditions

The equation has many solutions. The one we want is fixed by the head at the start and by one condition at every point of the boundary:

- **Given head** (Dirichlet): $h=h_0(t)$, where the aquifer meets a large river or lake.
- **Given flux** (Neumann): $-K\,\partial h/\partial n=q_n$. With $q_n=0$ it describes an impermeable wall or a groundwater divide.
- **Flux dependent on head** (Robin, or mixed): $q=(h_r-h)/c$, for a river of level $h_r$ whose bed has the resistance $c$ = thickness/conductivity, in seconds.
- **Water table**, in vertical sections: there $u=0$, so $h=z$, and the surface also gains the recharge and moves. Its position is part of the unknown.

A steady problem with fluxes on the whole boundary fixes $h$ only up to a constant, and has no solution at all if inflow and outflow do not balance. A known head, or a flux that depends on the head, is needed somewhere.

## How fast does a disturbance travel?

A long straight river cuts through an aquifer occupying $x>0$, with uniform head. At $t=0$ the river rises by $s_0$ and stays there. Let $s(x,t)$ be the rise of the head. We need $\partial_ts=D\,\partial_x^2s$, with $s(0,t)=s_0$ and $s\to0$ far away. No length is given in the data, so $s$ can depend only on $\eta=x/(2\sqrt{Dt})$. Substituting $s=s_0f(\eta)$, with $\partial_t\eta=-\eta/(2t)$ and $\partial_x\eta=1/(2\sqrt{Dt})$,

$$
-\frac{\eta}{2t}f'=D\,\frac{1}{4Dt}f''\quad\Longrightarrow\quad f''=-2\eta f'\quad\Longrightarrow\quad f'=C\,e^{-\eta^2}.
$$

With $f(0)=1$ and $f(\infty)=0$ this integrates to the complementary error function:

$$
s=s_0\,\operatorname{erfc}\!\left(\frac{x}{2\sqrt{Dt}}\right).
$$

Half of the rise has arrived when $\operatorname{erfc}\eta=\tfrac12$, that is $\eta=0.477$, at the time

$$
t_{1/2}=\frac{x^2}{4\times0.477^2\,D}=1.10\,\frac{x^2}{D}.
$$

**Example.** Take sand with $K=10^{-4}\unit{m/s}$ and thickness $30\unit{m}$, so $T=3\times10^{-3}\unit{m^2/s}$, and a well at $x=500\unit{m}$.

- Confined, $S=10^{-4}$: $D=30\unit{m^2/s}$ and $t_{1/2}=9.2\times10^3\unit{s}$, about $2.5$ hours.
- Unconfined, $S_y=0.20$: $D=0.015\unit{m^2/s}$ and $t_{1/2}=1.8\times10^7\unit{s}$, about $210$ days.

![Computed response of the head 500 m from a river that rises suddenly by $s_0$, for the two aquifers of the example. They have the same transmissivity; the storage differs by a factor of 2000, and so does the time.](../../../figures/hydrology/groundwater/head-response-to-river.svg)

The sand and the transmissivity are the same. The time differs by a factor of $2000$ because the unconfined aquifer must be *filled*, while the confined one only has to be pressurised. Neither time is that of the water itself, which moves far more slowly than a pressure signal in a confined aquifer.

## A steady water table between two rivers

Let two parallel rivers, a distance $L$ apart, both have the level $h_0$ above the base, with uniform recharge $R$ between them. In a steady state the Boussinesq equation reads $\dfrac{\dd}{\dd x}\left(Kh\dfrac{\dd h}{\dd x}\right)=-R$. Since $h\,h'=\tfrac12(h^2)'$, it is linear in $h^2$:

$$
\frac{\dd^2(h^2)}{\dd x^2}=-\frac{2R}{K}
\quad\Longrightarrow\quad
h^2=h_0^2+\frac{R}{K}\,x\,(L-x),
$$

where the two constants were fixed by $h=h_0$ at $x=0$ and $x=L$. The top of the mound is in the middle.

With $R=200\unit{mm/yr}=6.3\times10^{-9}\unit{m/s}$, $K=10^{-4}\unit{m/s}$, $L=2\unit{km}$ and $h_0=10\unit{m}$,

$$
h_{\max}=\sqrt{100+6.34\times10^{-5}\times10^6}=12.8\unit{m}.
$$

As a check, each river must receive the recharge of half the strip, $RL/2=6.3\times10^{-6}\unit{m^2/s}$. The formula gives $Khh'=\tfrac12K\,(h^2)'=\tfrac12RL$ at $x=0$, as required. The slope, $2.8\unit{m}$ in a kilometre, is small, so assuming horizontal flow was consistent.

## Limits and where it leads

- **Do not mix the storages.** $S_s$, in $\mathrm{m^{-1}}$, goes with $K$, while $S$ and $S_y$, pure numbers, go with $T$.
- **The Dupuit form fails near steep water tables**, and close to a well or a stream that cuts only part of the aquifer, where vertical flow matters.
- **Above the water table** both $K$ and the storage depend on the water content, and another equation is needed. Karst conduits and flow with strong density contrasts also fall outside this one.

Radial flow towards a pump gives the theory of [wells](well-hydraulics.md). In a vertical section, the steady equation describes [regional flow systems](regional-groundwater-flow.md). Real aquifers, with irregular shapes and variable $K$, are treated with numerical models on a grid: MODFLOW, of the US Geological Survey, solves this same equation by finite differences.
