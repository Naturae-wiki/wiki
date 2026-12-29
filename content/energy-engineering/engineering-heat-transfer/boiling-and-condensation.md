---
id: energy-engineering/engineering-heat-transfer/boiling-and-condensation
title: "Boiling and condensation"
summary: "The boiling curve, critical heat flux, film condensation, and the heat pipe that uses both."
prerequisites: [thermodynamics/temperature-and-heat/latent-heat, energy-engineering/engineering-heat-transfer/forced-convection-correlations]
tags: [boiling, condensation, critical-heat-flux, heat-pipe, phase-change]
aliases: ["ebollizione e condensazione", "flusso termico critico", "tubo di calore"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Nucleate boiling"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nucleate_boiling
    license: CC-BY-SA-4.0
    note: "Compared: Rohsenow correlation and its constant 0.013 for water on copper, order of the boiling regimes, maximum flux, vapour patches in transition boiling. Condensation is not covered."
  - title: "Boiling"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Boiling
    license: CC-BY-SA-4.0
    note: "Compared: natural convection at low superheat, bubbles from sites on the surface, transition boiling between the maximum and the minimum, insulating vapour film."
---

A kilogram of water that warms by 10 K takes up about 42 kJ. A kilogram that boils takes up 2257 kJ, over fifty times more, and its temperature does not change. Boiling and condensation are therefore the most compact ways to move heat between a wall and a fluid. The [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) is the cargo. The question is how quickly the new phase can get out of the way. A bubble that leaves makes room for liquid; a layer of vapour that stays insulates the wall. This competition gives boiling a behaviour not found in ordinary convection: beyond a certain point, a hotter wall gives *less* heat.

## The boiling curve

Consider a heated surface at temperature $T_w$ under a pool of liquid at its boiling temperature $T_\text{sat}$. The **excess temperature** is $\Delta T = T_w - T_\text{sat}$, in $\mathrm{K}$, and $q$ is the heat flux in $\mathrm{W/m^2}$. The **boiling curve** shows $q$ against $\Delta T$.

![Boiling curve of saturated water at atmospheric pressure on a flat horizontal surface, calculated from standard correlations, with an assumed wall emissivity of 0.8 in film boiling; the dotted transition branch only joins the two known points. If the heat flux is imposed and exceeds the maximum, the state jumps along the arrow to film boiling.](../../../figures/energy-engineering/engineering-heat-transfer/boiling-curve-of-water.svg)

1. **Natural convection.** For an excess of a few kelvin the liquid is stirred by buoyancy, and evaporation happens at the free surface.
2. **Nucleate boiling.** Bubbles form at small cavities, grow and leave. Each one stirs the liquid at the wall, and $q$ rises steeply.
3. **Critical heat flux.** So much vapour leaves that liquid cannot reach the wall fast enough. The flux has a maximum.
4. **Transition boiling.** Patches of vapour cover a growing part of the surface, and $q$ falls as $\Delta T$ increases.
5. **Film boiling.** A continuous vapour film separates liquid and wall. The flux passes through a minimum and rises again as conduction through the film and radiation grow. A drop that floats on a very hot pan, the *Leidenfrost effect*, rides on such a film.

Why are cavities needed? A vapour bubble of radius $r$ needs an inside pressure larger than outside by $2\sigma/r$, where $\sigma$ is the [surface tension](../../fluid-dynamics/fluid-statics/surface-tension.md) in $\mathrm{N/m}$. To hold this pressure, the liquid must be hotter than $T_\text{sat}$. The [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) for a light vapour of density $\rho_v$ gives a pressure rise $\rho_vL_v\,\Delta T/T_\text{sat}$, with $L_v$ the specific latent heat in $\mathrm{J/kg}$. Equating the two,

$$
r = \frac{2\sigma\,T_\text{sat}}{\rho_v L_v\,\Delta T} .
$$

For water at $1\unit{atm}$ ($\sigma = 0.0589\unit{N/m}$, $\rho_v = 0.596\unit{kg/m^3}$, $T_\text{sat} = 373\unit{K}$) and $\Delta T = 5\unit{K}$, $r = 6.5\unit{\mu m}$. Smaller bubbles collapse. Gas trapped in scratches of about this size provides the start, and a hotter wall activates smaller cavities.

## Nucleate boiling and its limit

The widely used **Rohsenow correlation** for the nucleate regime is

$$
q = \mu_l L_v\sqrt{\frac{g(\rho_l - \rho_v)}{\sigma}}\left(\frac{c_l\,\Delta T}{C_{sf}\,L_v\,\mathrm{Pr}_l^{\,m}}\right)^3 ,
$$

where the index $l$ means liquid, $\mu_l$ is the viscosity, $c_l$ the specific heat and $\mathrm{Pr}_l$ the [Prandtl number](forced-convection-correlations.md). The constant $C_{sf}$ depends on the pair of surface and fluid; it is often near $0.013$ for water on metals, with $m = 1$. What matters is the cube: doubling $\Delta T$ raises the flux eightfold. Read the other way, doubling the flux raises $\Delta T$ by only $26\%$.

The maximum can be estimated by a balance. Vapour leaves in columns at speed $u$ and carries $q = \rho_vuL_v$. The size and spacing of the columns are proportional to the capillary length $\lambda = \sqrt{\sigma/[g(\rho_l - \rho_v)]}$, about $2.5\unit{mm}$ for water. They break up when the dynamic pressure of the vapour, $\rho_vu^2$, becomes comparable with the capillary pressure $\sigma/\lambda = \sqrt{\sigma g(\rho_l - \rho_v)}$. Solving for $u$ and inserting it in $q$,

$$
q_\text{max} = C\,L_v\,\rho_v^{1/2}\,[\sigma g(\rho_l - \rho_v)]^{1/4} .
$$

The balance does not give the constant. Zuber's stability analysis leads to about $0.131$, and $0.149$ is commonly used for large flat surfaces. Viscosity and the surface material do not appear in this simple model, although experiments show some effect of wetting and roughness.

**Example.** For water at $1\unit{atm}$, with $\rho_l = 958\unit{kg/m^3}$, $L_v = 2.257\unit{MJ/kg}$ and $C = 0.149$, the maximum is $1.26\unit{MW/m^2}$. Take a heating element of $2.0\unit{kW}$ and area $0.020\unit{m^2}$ in boiling water. Its flux is $100\unit{kW/m^2}$, less than a tenth of the maximum. With $\mu_l = 2.79\times10^{-4}\unit{Pa\,s}$, $c_l = 4217\unit{J/(kg\,K)}$ and $\mathrm{Pr}_l = 1.76$, Rohsenow's formula gives $\Delta T = 9.0\unit{K}$. The coefficient is $h = q/\Delta T = 11\unit{kW/(m^2\,K)}$.

**Burnout.** An electric heater or a nuclear fuel rod imposes the *flux*, not the temperature. If $q$ is raised past $q_\text{max}$, no steady state exists on the nucleate branch. The wall heats up until film boiling can carry the flux. In the figure this happens at an excess of about $1900\unit{K}$, above the melting point of many metals. For this reason such equipment is designed to stay well below the critical flux.

## Film condensation

Vapour at $T_\text{sat}$ meets a colder vertical wall at $T_w$. Now let $\Delta T = T_\text{sat} - T_w$. If the liquid wets the wall, it forms a film that runs down under gravity, and the heat released at its surface must cross it. Nusselt's model assumes laminar flow, conduction straight across the film and no drag from the vapour.

Let $x$ point down, $y$ away from the wall, and let $\delta(x)$ be the film thickness. Weight minus buoyancy balances viscosity:

$$
\mu_l\frac{\dd^2u}{\dd y^2} = -(\rho_l - \rho_v)g, \qquad u(0) = 0, \quad \frac{\dd u}{\dd y}\bigg|_{y=\delta} = 0
\quad\Rightarrow\quad
u = \frac{(\rho_l - \rho_v)g}{\mu_l}\left(\delta y - \frac{y^2}{2}\right) .
$$

The mass flow per unit width is

$$
G = \rho_l\int_0^\delta u\,\dd y = \frac{\rho_l(\rho_l - \rho_v)g\,\delta^3}{3\mu_l} .
$$

In a height $\dd x$ the wall takes the heat $k_l(\Delta T/\delta)\,\dd x$, which condenses the mass $\dd G$:

$$
\frac{k_l\,\Delta T}{\delta}\,\dd x = L_v\,\dd G = L_v\,\frac{\rho_l(\rho_l - \rho_v)g\,\delta^2}{\mu_l}\,\dd\delta .
$$

Multiply by $\delta$ and integrate from $\delta = 0$ at $x = 0$:

$$
\delta(x) = \left[\frac{4\mu_lk_l\,\Delta T\,x}{\rho_l(\rho_l - \rho_v)g\,L_v}\right]^{1/4} .
$$

The local coefficient is $h_x = k_l/\delta \propto x^{-1/4}$. Averaged over a height $H$ it is $\frac43h_H$, and $\frac43\cdot4^{-1/4} = 0.943$:

$$
\bar h = 0.943\left[\frac{\rho_l(\rho_l - \rho_v)g\,k_l^3\,L_v}{\mu_l\,\Delta T\,H}\right]^{1/4} .
$$

**Example.** Steam at $100^\circ\mathrm{C}$ condenses on a wall at $90^\circ\mathrm{C}$, $0.50\unit{m}$ high. With $\rho_l = 962\unit{kg/m^3}$, $\mu_l = 2.97\times10^{-4}\unit{Pa\,s}$ and $k_l = 0.677\unit{W/(m\,K)}$, the film at the bottom is $0.12\unit{mm}$ thick and $\bar h = 7.6\unit{kW/(m^2\,K)}$. Each metre of width receives $38\unit{kW}$ and collects $0.017\unit{kg/s}$. The film Reynolds number $4G/\mu_l$ is $230$. Above about $30$ ripples appear and mix the film, so the real coefficient is somewhat higher, by perhaps $15$ to $20\%$.

If the liquid does not wet the wall, it gathers in drops that roll off and leave bare metal. This **dropwise condensation** gives much larger coefficients, but the surface treatment that causes it is hard to keep.

## The heat pipe

A **heat pipe** joins the two processes in a sealed tube with a little liquid and its vapour, and no air. Heat evaporates liquid at one end. The vapour flows to the cooler end and condenses there. A porous wick on the wall brings the liquid back by [capillarity](../../fluid-dynamics/fluid-statics/capillarity.md), so no pump is needed.

The power is $P = \dot mL_v$. The wick, with pores of radius $r_p$, permeability $K$, cross-section $A_w$ and length $\ell$, must supply the pressure for the return flow and for any climb of height $z$:

$$
\frac{2\sigma}{r_p} \ge \frac{\mu_l\,\dot m\,\ell}{\rho_lKA_w} + \rho_lgz ,
$$

if the small pressure loss of the vapour is neglected.

**Example.** Take water at $60^\circ\mathrm{C}$ ($\sigma = 0.0662\unit{N/m}$, $\rho_l = 983\unit{kg/m^3}$, $\mu_l = 4.66\times10^{-4}\unit{Pa\,s}$, $L_v = 2.36\unit{MJ/kg}$) in a pipe of $0.20\unit{m}$. The wick has $r_p = 50\unit{\mu m}$, $K = 10^{-10}\unit{m^2}$ and fills the ring between radii $3$ and $4\unit{mm}$, so $A_w = 22\unit{mm^2}$. For $P = 50\unit{W}$ the flow is $\dot m = 2.1\times10^{-5}\unit{kg/s}$. The capillary pressure is $2650\unit{Pa}$ and the wick needs $910\unit{Pa}$. A horizontal pipe works, up to about $145\unit{W}$. Upright with the heat source on top, gravity asks for another $1930\unit{Pa}$; the limit falls to $39\unit{W}$, and at $50\unit{W}$ the wick dries out. For comparison, a solid copper rod of $4\unit{mm}$ radius and equal length carries $2.0\unit{W}$ with $20\unit{K}$ between its ends.

## Checks, mistakes and connections

- **Dimensions.** $\sigma g\rho$ is in $\mathrm{kg^2/(m^2\,s^4)}$ and its fourth root in $\mathrm{kg^{1/2}/(m^{1/2}\,s)}$. Multiplied by $\rho_v^{1/2}$ it gives $\mathrm{kg/(m^2\,s)}$, a mass flux, and $L_v$ turns it into $\mathrm{W/m^2}$.
- **Thin film.** As $\Delta T \to 0$ the film vanishes and $\bar h \to \infty$, but the flux $\bar h\,\Delta T \propto \Delta T^{3/4}$ still goes to zero.
- **"A hotter wall always boils faster."** Not between the maximum and the minimum of the curve.
- **Treating $h$ as constant.** In nucleate boiling $h \propto \Delta T^2$.
- **Air in the vapour.** Even a small amount of air collects at a cold surface, and steam must diffuse through it. The coefficient drops sharply, so condensers are vented.
- **Accuracy.** For a given $\Delta T$, Rohsenow's flux may be wrong by a factor of two. The critical flux is known better, to some tens of per cent.

The formulas are for still pools and quiet vapour. Forced flow, pressure and subcooled liquid change them. In a [heat exchanger](heat-exchangers.md) a boiling or condensing stream keeps its temperature, as in the boiler and condenser of the [Rankine cycle](../thermal-power-and-refrigeration/rankine-cycle.md). Often the other side of the wall, with its smaller coefficient, then limits the heat flow.
