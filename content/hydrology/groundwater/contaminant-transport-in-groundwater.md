---
id: hydrology/groundwater/contaminant-transport-in-groundwater
title: "Contaminant transport in groundwater"
summary: "Advection, dispersion, sorption and decay of solutes, the advection-dispersion equation and contaminant plumes."
prerequisites: [hydrology/groundwater/groundwater-flow-equation]
tags: [groundwater, contaminants, dispersion, sorption]
aliases: [Trasporto di contaminanti in falda, Equazione di avvezione-dispersione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hydrogeology"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrogeology"
    license: "CC-BY-SA-4.0"
    note: "Advection, molecular diffusion, dispersivity and its dependence on scale, retardation by adsorption, examples of contaminants."
  - title: "Groundwater pollution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Groundwater_pollution"
    license: "CC-BY-SA-4.0"
    note: "Plumes and their sources, light and dense non-aqueous liquids (benzene, chlorinated solvents) as long-term sources."
---

When a soluble substance leaks into the ground and reaches the water table, the moving groundwater carries it away. The stain does not simply travel: it spreads, because water follows many paths at different speeds; it often lags behind the water, because part of it sticks to the grains; and it may fade, because microbes or radioactive decay destroy it. The cloud of polluted water that results is a **plume**. To predict where it will be, and how concentrated, we write a balance of mass for the solute and add these processes one at a time.

## Advection: how fast the water really moves

**Advection** is transport with the mean flow. Darcy's law gives the flux $q=Ki$, where $K$ is the hydraulic conductivity and $i$ the gradient of head (taken positive along the flow). This $q$ is a volume per unit of *total* area. The water moves through the pores alone, so its mean velocity is larger:

$$
v=\frac{q}{n_e}=\frac{K\,i}{n_e},
$$

where $n_e$ is the *effective porosity*, the fraction of the volume in which water flows. With $K=10\ \mathrm{m/d}$, $i=0.003$ and $n_e=0.25$ we have $q=0.030\ \mathrm{m/d}$ and $v=0.12\ \mathrm{m/d}$, or $44\ \mathrm{m}$ per year. Forgetting the porosity would make every arrival time four times too long.

A solute flux of $n_e v c$ corresponds to this motion, with $c$ the concentration, in mass per volume of water.

## Diffusion and dispersion: why the plume spreads

**Molecular diffusion** moves solutes from high to low concentration. The time needed grows with the square of the distance, so in an aquifer it matters over short distances or in very slow water, as in clay.

**Mechanical dispersion** is usually much stronger. Water is faster in the middle of a pore than near the walls, faster in wide pores than in narrow ones, and it must divide around every grain. On a larger scale, it is faster in lenses of gravel than in silt. Molecules that start together are gradually separated. After many independent deviations the spread resembles a [random walk](../../probability-and-statistics/stochastic-processes/random-walks.md), so it is described by a law with the form of diffusion:

$$
J=-n_e D\,\frac{\partial c}{\partial x},\qquad D=D_m+\alpha_L v .
$$

Here $D_m$ is the molecular coefficient in the porous medium and $\alpha_L$, a length, is the **longitudinal dispersivity**. Across the flow a smaller transverse dispersivity $\alpha_T$ applies, which is why plumes are generally long and narrow.

Dispersivity is not a constant of the material like density. It summarises variations of velocity that we have not described, and its value grows with the size of the plume: a column in the laboratory and a field of the same sand give very different numbers. A value fitted at one scale should not be used at another without caution.

## The advection-dispersion equation

Take a one-dimensional column with uniform $v$, $n_e$ and $D$. A unit volume of aquifer contains the dissolved mass $n_ec$ and the sorbed mass $\rho_b\,c_s$, where $\rho_b$ is the dry bulk density and $c_s$ the mass sorbed per mass of solid. If both forms decay with the rate constant $\lambda$, the balance of mass is

$$
\frac{\partial}{\partial t}\left(n_ec+\rho_bc_s\right)
=-\frac{\partial}{\partial x}\left(n_evc-n_eD\frac{\partial c}{\partial x}\right)-\lambda\left(n_ec+\rho_bc_s\right).
$$

Now assume that sorption is fast, reversible and linear, $c_s=K_dc$, with the **distribution coefficient** $K_d$ in $\mathrm{L/kg}$. This is the low-concentration limit of the [adsorption isotherms](../../physical-chemistry/mixtures-and-interfaces/adsorption-isotherms.md). Then $n_ec+\rho_bc_s=n_eR\,c$, with the **retardation factor**

$$
R=1+\frac{\rho_b K_d}{n_e}.
$$

Dividing by $n_e$ we obtain the *advection-dispersion equation*:

$$
R\,\frac{\partial c}{\partial t}=D\,\frac{\partial^2c}{\partial x^2}-v\,\frac{\partial c}{\partial x}-\lambda R\,c .
$$

Dividing again by $R$ shows the meaning of the factor: the solute behaves as if water moved at $v/R$ and spread with $D/R$. At equilibrium a fraction $1/R$ of the solute is dissolved, and it moves during that fraction of the time. The same mechanism separates substances in a [chromatographic column](../../analytical-chemistry/separation-methods/principles-of-chromatography.md).

## A short release

Let a mass $M$ per unit area of aquifer cross-section enter at $x=0$ and $t=0$. In coordinates that move at $v/R$, and after the substitution $c=e^{-\lambda t}c'$, the equation becomes the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) with diffusivity $D/R$. Its solution for a point source is a Gaussian:

$$
c(x,t)=\frac{M}{n_eR}\,\frac{e^{-\lambda t}}{\sqrt{4\pi Dt/R}}\,
\exp\left[-\frac{(x-vt/R)^2}{4Dt/R}\right].
$$

The centre is at $x_c=vt/R$ and the standard deviation is $\sigma=\sqrt{2Dt/R}$. If $D\approx\alpha_Lv$, then $\sigma=\sqrt{2\alpha_Lx_c}$: the spread depends on the distance travelled and not on the time taken.

**Example.** Use $v=43.8\ \mathrm{m/yr}$ from above, $\alpha_L=10\ \mathrm{m}$, $\rho_b=1.7\ \mathrm{kg/L}$ and a solute with $K_d=0.30\ \mathrm{L/kg}$:

$$
R=1+\frac{1.7\times0.30}{0.25}=3.04 .
$$

After ten years a non-sorbing solute is centred at $438\ \mathrm{m}$ with $\sigma=94\ \mathrm{m}$. The sorbed one is centred at $438/3.04=144\ \mathrm{m}$ with $\sigma=54\ \mathrm{m}$. If it also decays with a half-life of $5$ years, a quarter of its mass is left.

![Computed concentration ten years after a release of 1 kg per square metre of cross-section, for the values of the example (half-life 5 years for the lowest curve). Areas differ because sorption hides part of the mass from the water, and decay removes it.](../../../figures/hydrology/groundwater/solute-pulses.svg)

As a check, the area under each curve times $n_eR$ must be the remaining mass, $Me^{-\lambda t}$; and for $K_d=0$, $\lambda=0$, $\alpha_L\to0$ the pulse just moves with the water.

## A continuous source and the length of a plume

Many sources, such as a buried waste, leak for decades. If the solute does not decay, the plume grows until it reaches a stream, a well or the sea, and dilution lowers its concentration. If it decays, the plume can become stationary. Set $\partial c/\partial t=0$ and try $c=c_0e^{-kx}$: then $Dk^2+vk-\lambda R=0$. The positive root, with $D=\alpha_Lv$, is

$$
k=\frac{1}{2\alpha_L}\left(\sqrt{1+\frac{4\lambda R\alpha_L}{v}}-1\right).
$$

For small $\alpha_L$ this tends to $\lambda R/v$, that is, decay during the travel time $xR/v$. With the solute above and a shorter half-life of two years ($\lambda=0.347\ \mathrm{yr^{-1}}$), the travel time to $x=200\ \mathrm{m}$ is $13.9\ \mathrm{yr}$, nearly seven half-lives. Without dispersion $c/c_0=0.008$; with $\alpha_L=10\ \mathrm{m}$ it is $0.018$. Dispersion lets some solute arrive early, before it has decayed. So it lowers the peak of a pulse but can raise the concentration at a distant well.

If just the dissolved part decays, as when microbes cannot use the sorbed molecules, $\lambda R$ is replaced by $\lambda$. Then sorption slows the plume without changing its final length.

## Where the simple model fails

- **Slow exchange.** Solutes diffuse into clay lenses and dead-end pores and come back after the source has been removed. Concentrations then show long tails, and pumping out polluted water may take far longer than one replacement of the pore water suggests.
- **Nonlinear sorption and chemistry.** $K_d$ depends on the mineral, on $\mathrm{pH}$ and on competing ions. Metals can precipitate or be released when the oxygen in the water changes. A tabulated value is a rough guide.
- **Other liquids.** Petrol compounds such as benzene are less dense than water and can float on the water table as a separate phase; chlorinated solvents are denser and sink until a layer of low permeability stops them. Both dissolve slowly and can feed a plume for a long time. The equation above describes the dissolved part.
- **Preferential paths.** In fractures and in [karst](karst-hydrogeology.md) the mean velocity says little about the first arrival.

Plumes are mapped by sampling wells at several depths; one long screen mixes clean and polluted water and hides thin plumes. Flow directions come from heads, velocities from tracers, and $\alpha_L$, $R$ and $\lambda$ are then fitted. They are not independent: slower motion and stronger decay can look alike in one snapshot, so records in time and a non-reactive companion solute, such as chloride, are valuable.

The same balance, with density differences added, describes [saltwater intrusion](saltwater-intrusion.md). The speed of the water that carries the solute comes from [regional groundwater flow](regional-groundwater-flow.md).
