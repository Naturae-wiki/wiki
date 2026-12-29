---
id: energy-engineering/fluid-machinery/pressure-losses-in-pipes
title: "Pressure losses in pipes"
summary: "The Darcy-Weisbach equation, friction factor and Moody chart, fittings, and pipes in series and parallel."
prerequisites: [fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow, fluid-dynamics/ideal-fluids/bernoullis-principle, fluid-dynamics/viscous-fluids/reynolds-number]
tags: [pipe-flow, friction-factor, moody-chart, head-loss]
aliases: ["perdite di carico", "perdite di carico distribuite e concentrate", "equazione di Darcy-Weisbach"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Darcy-Weisbach equation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Darcy%E2%80%93Weisbach_equation
    license: CC-BY-SA-4.0
    note: "Checked: loss proportional to pipe length, laminar factor 64/Re, Darcy factor four times the Fanning factor."
---

Water flowing steadily along a level pipe of constant diameter does not speed up or slow down, yet its pressure falls from one end to the other. The wall drags on the fluid, and a pressure difference must push against that drag. The mechanical energy spent in this way becomes internal energy of the fluid, and a pump or a drop in height has to supply it. To size a pump or choose a pipe, an engineer must predict this **pressure loss** from the flow rate, the pipe and the fluid.

## The Darcy-Weisbach equation

Take a straight pipe of length $L$ and inner diameter $D$ (both in $\mathrm{m}$), filled by a fluid of constant density $\rho$ (in $\mathrm{kg/m^3}$) with volume flow rate $Q$ (in $\mathrm{m^3/s}$). The mean velocity is $V = Q/A$, with $A = \pi D^2/4$. The flow is steady and fully developed, which means that the velocity profile no longer changes along the pipe.

Consider all the fluid in the pipe, taken as horizontal. Its momentum does not change, so the forces along the axis balance. The pressure difference $\Delta p$ (in $\mathrm{Pa}$) acts on the cross-section, and the wall shear stress $\tau_w$ (in $\mathrm{Pa}$) acts on the side surface $\pi D L$:

$$
\Delta p\,\frac{\pi D^2}{4} = \tau_w\,\pi D L \quad\Rightarrow\quad \Delta p = \frac{4L}{D}\,\tau_w .
$$

The shear stress is still unknown. Compare it with the dynamic pressure $\tfrac12\rho V^2$ through a dimensionless number, the **Darcy friction factor** $f$, defined by

$$
f = \frac{4\tau_w}{\tfrac12\rho V^2} .
$$

Substituting $4\tau_w = f\,\tfrac12\rho V^2$ gives the **Darcy-Weisbach equation**:

$$
\Delta p = f\,\frac{L}{D}\,\frac{\rho V^2}{2}, \qquad h_f = \frac{\Delta p}{\rho g} = f\,\frac{L}{D}\,\frac{V^2}{2g} .
$$

The **head loss** $h_f$, in metres, is the height of a column of the same fluid whose weight gives the pressure $\Delta p$; $g$ is the acceleration of gravity.

In a sloping pipe the friction loss is the same, but the pressure also changes with height. The loss then enters [Bernoulli's equation](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) as an extra term. Between section 1 and section 2 downstream, with no pump between them,

$$
\frac{p_1}{\rho g} + \alpha_1\frac{V_1^2}{2g} + z_1 = \frac{p_2}{\rho g} + \alpha_2\frac{V_2^2}{2g} + z_2 + h_\text{loss} ,
$$

where $z$ is the height and $\alpha$ corrects for the velocity profile: $\alpha = 2$ in laminar flow and is close to $1$ in turbulent flow.

## The friction factor and the Moody chart

So far $f$ is only a definition. By dimensional analysis it can depend on two numbers: the [Reynolds number](../../fluid-dynamics/viscous-fluids/reynolds-number.md) $\mathrm{Re} = \rho VD/\mu$, with $\mu$ the viscosity in $\mathrm{Pa\,s}$, and the **relative roughness** $\varepsilon/D$, where the length $\varepsilon$ describes the bumps on the wall.

**Laminar flow** (below $\mathrm{Re} \approx 2300$) can be solved exactly. The [Poiseuille law](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md) is $Q = \pi D^4\Delta p/(128\mu L)$. Put $Q = \pi D^2V/4$ and solve for the pressure:

$$
\Delta p = \frac{32\,\mu LV}{D^2} = \frac{64\,\mu}{\rho VD}\,\frac{L}{D}\,\frac{\rho V^2}{2}
\quad\Rightarrow\quad f = \frac{64}{\mathrm{Re}} .
$$

Ordinary roughness does not appear, because the fluid slides past small bumps in smooth layers.

**Turbulent flow** (above $\mathrm{Re} \approx 4000$) has no such exact formula. A standard fit to measurements is the Colebrook equation:

$$
\frac{1}{\sqrt f} = -2\log_{10}\!\left(\frac{\varepsilon/D}{3.7} + \frac{2.51}{\mathrm{Re}\sqrt f}\right) .
$$

Since $f$ appears on both sides, the equation is solved by iteration: guess $f$, compute the right-hand side, and repeat. The **Moody chart** is this equation and the laminar line drawn on logarithmic axes.

![Moody chart: friction factor against Reynolds number for several relative roughnesses, given at the right end of each curve. The laminar line falls as 1/Re. In turbulent flow each rough-pipe curve levels off, while the smooth-pipe curve (dashed) keeps falling. The dot is the worked example on this page.](../../../figures/energy-engineering/fluid-machinery/moody-chart.svg)

The two terms in the bracket explain the shape of the curves. At low $\mathrm{Re}$ the second term is the larger, and the pipe behaves almost as if smooth. At high $\mathrm{Re}$ the first dominates: $f$ becomes constant, and the loss grows as $V^2$. Between $2300$ and $4000$ the flow may switch between the two regimes, and the prediction is uncertain.

## Fittings, series and parallel

Bends, valves, entrances and sudden expansions disturb the flow and create eddies that dissipate energy. Each one adds a **minor loss** (or local loss), described by a measured coefficient $K$:

$$
\Delta p_K = K\,\frac{\rho V^2}{2} .
$$

The name can mislead: in a short pipe with many fittings, minor losses may exceed the friction in the straight parts. One value of $K$ is easy to remember. A pipe discharging into a large tank loses all its kinetic energy, so $K = 1$ when $\alpha = 1$.

Pipes combine by two rules:

- **In series**, the same flow rate passes through every part, and the losses add: $\Delta p = \Delta p_1 + \Delta p_2 + \dots$
- **In parallel**, the branches join the same two points, so each has the same loss, and the flow rates add: $Q = Q_1 + Q_2 + \dots$

They resemble the rules for resistors, but in turbulent flow the loss is not proportional to the flow. Insert $V = 4Q/(\pi D^2)$ in the Darcy-Weisbach equation:

$$
\Delta p = \frac{8\,\rho fL}{\pi^2D^5}\,Q^2 .
$$

At a given loss, $Q$ therefore scales as $\sqrt{D^5/(fL)}$. Take two parallel branches of equal length and, for simplicity, equal $f$, one with twice the diameter of the other. The wide one carries $2^{5/2} = 5.66$ times the flow of the narrow one, which is $85\%$ of the total.

## Worked example

Water at about $20\,^\circ\mathrm{C}$ ($\rho = 998\unit{kg/m^3}$, $\mu = 1.00\times10^{-3}\unit{Pa\,s}$) flows at $Q = 12\unit{L/s}$ through $200\unit{m}$ of steel pipe with $D = 100\unit{mm}$ and $\varepsilon = 0.045\unit{mm}$. The fittings are an entrance ($K = 0.5$), four elbows ($K = 0.9$ each), an open gate valve ($K = 0.2$) and the exit ($K = 1.0$), values assumed here as typical.

1. **Velocity.** $A = 7.854\times10^{-3}\unit{m^2}$, so $V = 0.012/A = 1.53\unit{m/s}$.
2. **Regime.** $\mathrm{Re} = 998\cdot1.528\cdot0.100/(1.00\times10^{-3}) = 1.52\times10^5$: turbulent. The relative roughness is $0.045/100 = 0.00045$.
3. **Friction factor.** Start from $f = 0.0200$. The Colebrook equation gives $0.01904$, then $0.01910$, then $0.01909$. Take $f = 0.0191$.
4. **Friction loss.** The dynamic pressure is $\tfrac12\rho V^2 = 1165\unit{Pa}$. Then $\Delta p_f = 0.0191\cdot2000\cdot1165 = 44.5\unit{kPa}$.
5. **Minor losses.** $\sum K = 5.3$, which gives $5.3\cdot1165 = 6.2\unit{kPa}$, or $12\%$ of the total.
6. **Total.** $\Delta p = 50.7\unit{kPa}$, a head of $5.17\unit{m}$. The power given to the fluid to overcome it is $\Delta p\,Q = 608\unit{W}$; the pump needs more, because its efficiency is below one.

Now replace the pipe with one of $80\unit{mm}$ at the same flow rate. The factor $f$ hardly changes ($0.0192$), but the friction loss rises to $137\unit{kPa}$, which is $3.07$ times larger. The diameter is a strong lever.

## Checks, mistakes and connections

- **Dimensions.** $f$ and $L/D$ are pure numbers, and $\rho V^2$ has units $\mathrm{kg/(m\,s^2)} = \mathrm{Pa}$.
- **Laminar limit.** With $f = 64/\mathrm{Re}$ the factor $V^2$ becomes $V$: the loss is proportional to the flow rate, as Poiseuille's law requires.
- **Doubling the flow.** In the example, doubling $Q$ multiplies the friction loss by $3.75$, not exactly $4$, because $f$ falls slightly to $0.0179$.
- **Two friction factors.** The Fanning factor is $\tau_w/(\tfrac12\rho V^2)$, a quarter of the Darcy factor. If a chart shows $16/\mathrm{Re}$ in the laminar region, it is a Fanning chart.
- **Wrong velocity.** At a change of diameter, check which velocity a tabulated $K$ refers to. For the exit it is the velocity in the pipe.
- **Pressure drop is not always loss.** Pressure also changes with height and with velocity, and those changes are recoverable in principle. Friction losses are not.

The equation assumes a fully developed flow of constant density in a full pipe. The entrance region has a larger loss per metre, and a gas whose density changes appreciably needs a compressible treatment. The Colebrook equation is a fit, and the roughness of a real, ageing pipe is poorly known, so three digits in $f$ express arithmetic rather than accuracy. For ducts that are not circular, $D$ is replaced by the hydraulic diameter $4A/P$, with $P$ the wetted perimeter; this works well for many turbulent flows and less well for laminar ones.

The curve of head loss against flow rate is the friction part of the system curve used to choose [pumps](pumps-and-cavitation.md). Obstructions such as an orifice plate cause a pressure difference on purpose, for [flow measurement](flow-measurement.md). The same turbulent mixing that raises the friction also improves heat transfer at the wall, as the [forced convection correlations](../engineering-heat-transfer/forced-convection-correlations.md) show.
