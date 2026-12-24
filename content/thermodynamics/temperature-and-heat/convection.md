---
id: thermodynamics/temperature-and-heat/convection
title: "Convection"
summary: "Heat transport by fluid motion, natural and forced convection and Newton's law of cooling."
prerequisites: [thermodynamics/temperature-and-heat/heat-transfer]
tags: [thermodynamics, heat-transfer, fluids]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": convection."
  - title: "Rayleigh–Bénard convection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh%E2%80%93B%C3%A9nard_convection"
    license: "CC-BY-SA-4.0"
    note: "Rayleigh number as the control parameter, critical value 1708, rolls and cells."
aliases: [convezione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold your hand beside a hot radiator and it is warm; hold it above and it is much warmer. The air touching the metal heats up, becomes lighter and rises, taking its energy along, while cooler air slides in to replace it. This is **convection**: heat transfer by the bulk motion of a fluid. Conduction passes energy from molecule to molecule; convection moves the molecules themselves, energy included. The picture to keep in mind has two parts. Far from the surface the fluid is a conveyor belt. Right at the surface it sticks and stands still, so energy must first cross a thin, nearly still layer by [conduction](thermal-conduction.md). That thin layer decides how fast a surface cools.

## Natural and forced convection

- In **natural** (or *free*) convection the flow is driven by buoyancy. Heated fluid expands and rises, and cooler, denser fluid sinks. Examples are the air over a radiator, water in a pot, the lower atmosphere, the Earth's mantle and the outer layers of the Sun.
- In **forced** convection a fan, a pump or the wind drives the flow. Blowing on soup is the everyday case.

Natural convection needs gravity, and it needs the density to depend on temperature. A candle flame in an orbiting spacecraft, where buoyancy is absent, is round instead of pointed for this reason.

## Newton's law of cooling

Let a surface of area $A$ be at temperature $T_s$, and let $T_\infty$ be the temperature of the fluid far away. The rate of heat flow into the fluid, in watts, is written

$$
P = hA\,(T_s - T_\infty),
$$

where $h$ is the **heat transfer coefficient**, in $\mathrm{W/(m^2\,K)}$. Indicative values are $2$ – $10$ for still air, $10$ – $100$ for moving air, $500$ – $10\,000$ for flowing water and up to about $10^5$ for boiling water.

What does $h$ mean? The fluid at the wall is at rest, so the flux there is given by Fourier's law, $P/A = -k\,(\dd T/\dd y)$ at $y = 0$, where $y$ is the distance from the wall and $k$ the conductivity of the fluid. Define $\delta$ as the thickness of a still layer that would carry the same flux, with the temperature falling linearly from $T_s$ to $T_\infty$. The flux is then $k\,(T_s - T_\infty)/\delta$, and comparing with Newton's law,

$$
h = \frac{k}{\delta}.
$$

For air, $k \approx 0.027\unit{W/(m\,K)}$, so $h = 5\unit{W/(m^2\,K)}$ corresponds to a layer about $5\unit{mm}$ thick. A fan raises $h$ by making the layer thinner. Water has a large $h$ partly because its conductivity is over twenty times that of air.

![Left: the warm layer of air on a hot vertical plate 30 cm tall, its width exaggerated. Arrows show the upward speed; the layer thickens with height. Right: calculated profiles half way up. The temperature (solid) falls from 60 °C to 20 °C; the speed (dashed) is zero at the plate and peaks 3 mm away. The dotted tangent marks the equivalent still layer, 6.8 mm thick.](../../../figures/thermodynamics/temperature-and-heat/natural-convection-layer.svg)

## How thick is the layer?

For natural convection beside a vertical plate of height $H$, two balances give the answer up to a numerical factor. Let $\Delta T = T_s - T_\infty$, let $v$ be the typical upward speed, $\nu$ the kinematic viscosity and $\alpha$ the thermal diffusivity of the fluid (both in $\mathrm{m^2/s}$), $\beta$ its thermal expansion coefficient (in $\mathrm{K^{-1}}$) and $g$ the acceleration of gravity.

1. **Energy.** Air spends a time $H/v$ passing the plate. In that time heat diffuses a distance $\delta \sim \sqrt{\alpha H/v}$, so $v \sim \alpha H/\delta^2$.
2. **Force.** The buoyancy per unit mass, $g\beta\,\Delta T$, is balanced by viscous friction, of order $\nu v/\delta^2$. So $v \sim g\beta\,\Delta T\,\delta^2/\nu$.

Equating the two speeds gives $\delta^4 \sim \nu\alpha H/(g\beta\,\Delta T)$, or

$$
\frac{\delta}{H} \sim \mathrm{Ra}^{-1/4}, \qquad \mathrm{Ra} = \frac{g\beta\,\Delta T\,H^3}{\nu\alpha}.
$$

The pure number $\mathrm{Ra}$ is the **Rayleigh number**. It measures how strongly buoyancy wins over viscosity and diffusion. **Dimensional check:** the numerator has units $\mathrm{(m/s^2)\,m^3 = m^4/s^2}$, and so does $\nu\alpha$.

Solving the equations of the layer properly for air supplies the missing factor. Averaged over the plate, $H/\delta = 0.516\,\mathrm{Ra}^{1/4}$, as long as the flow stays smooth, below roughly $\mathrm{Ra} \sim 10^9$.

**Worked example.** A plate $30\unit{cm}$ tall is at $60^\circ\mathrm{C}$ in air at $20^\circ\mathrm{C}$. At the mean temperature, $313\unit{K}$, take $\nu = 1.70\times10^{-5}\unit{m^2/s}$ and $\alpha = 2.39\times10^{-5}\unit{m^2/s}$; for an ideal gas $\beta = 1/T = 1/313\unit{K^{-1}}$. Then

$$
\mathrm{Ra} = \frac{9.81\times40\times0.30^3}{313\times1.70\times10^{-5}\times2.39\times10^{-5}} = 8.3\times10^7 ,
$$

so $H/\delta = 0.516\times95.5 = 49$, $\delta = 6.1\unit{mm}$ and $h = 0.027/0.0061 = 4.4\unit{W/(m^2\,K)}$. If the plate is $30\unit{cm}$ wide, each side loses $4.4\times0.09\times40 = 16\unit{W}$. At the same temperatures, [radiation](thermal-radiation.md) from a painted plate of emissivity $0.9$ has a coefficient of $6.3\unit{W/(m^2\,K)}$, so it removes even more.

## Cooling of a body

Take a body with heat capacity $C$, in $\mathrm{J/K}$, and a uniform temperature $T(t)$. The energy it loses goes into the fluid:

$$
C\,\frac{\dd T}{\dd t} = -hA\,(T - T_\infty).
$$

With $h$ constant, separate the variables, $\dd T/(T - T_\infty) = -(hA/C)\,\dd t$, and integrate from $T_0$ at $t = 0$:

$$
T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau}, \qquad \tau = \frac{C}{hA}.
$$

At $t = 0$ this gives $T_0$; for $t \gg \tau$ it approaches $T_\infty$. Large bodies cool slowly because $C$ grows with volume and $A$ only with surface.

![Newton's law of cooling for a drink at 80 °C in a room at 20 °C: the temperature difference from the surroundings decays exponentially with time constant $\tau = C/(hA)$.](../../../figures/thermodynamics/temperature-and-heat/newton-cooling.svg)

**Example.** Coffee cools from $80$ to $60^\circ\mathrm{C}$ in $10\unit{min}$ in a room at $20^\circ\mathrm{C}$. The difference falls from $60$ to $40\unit{K}$, so $e^{-10/\tau} = 2/3$ and $\tau = 10/\ln1.5 = 24.7\unit{min}$. The difference reaches $20\unit{K}$, at $40^\circ\mathrm{C}$, after $24.7\,\ln3 = 27.1\unit{min}$ from the start. For $250\unit{mL}$ of coffee, $C \approx 1050\unit{J/K}$, and this $\tau$ means $hA = 0.71\unit{W/K}$, or an initial loss of $43\unit{W}$. An area of $0.03\unit{m^2}$ would then need $h = 24$, too much for still air and radiation. The rest is evaporation, which is why a lid helps.

## When does a layer start to convect?

A horizontal layer of fluid heated from below is top-heavy, yet it can stay at rest. A blob that starts to rise is slowed by viscosity, and loses its warmth by diffusion before it gets far. Motion begins only when the Rayleigh number, with $H$ now the depth of the layer, exceeds a critical value: about $1708$ between rigid plates. Regular rolls or cells then appear (*Rayleigh–Bénard convection*).

For $1\unit{cm}$ of air at $20^\circ\mathrm{C}$ the threshold is a difference of about $16\unit{K}$; for $1\unit{cm}$ of water it is only $0.12\unit{K}$. Because $H$ enters as its cube, halving the depth raises the threshold eightfold. This is how foam, wool and down insulate: they divide air into pockets too small to convect. A drastically simplified model of this flow gave the [Lorenz system](../../mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md), the classic example of chaos.

## Common mistakes and limits

- **Treating $h$ as a property of the fluid.** It depends on speed, shape, size and, in natural convection, on $\Delta T$ itself. Since $h \propto \Delta T^{1/4}$ there, the flow of heat grows as $\Delta T^{5/4}$, and exponential cooling is only an approximation.
- **"Heat rises."** Warm *fluid* rises, when it is surrounded by denser fluid. Conduction goes equally well downwards.
- **Forgetting the inside of the body.** The exponential law needs a uniform temperature. It fails for a large roast, whose interior lags behind its surface.
- **"A fan cools the air of a room."** It thins the layer around warm skin and speeds up evaporation; its motor slightly warms the room.

## Connections

This page builds on [heat transfer](heat-transfer.md), where $h$ is combined with other resistances. The cooling law is a basic example of a [first-order differential equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md). When a fluid boils or condenses at a surface, it also carries [latent heat](latent-heat.md), which explains the very large coefficients of boiling water.
