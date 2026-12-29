---
id: energy-engineering/engineering-heat-transfer/forced-convection-correlations
title: "Forced convection correlations"
summary: "Nusselt, Reynolds and Prandtl numbers, and the correlations that give heat transfer in pipes and over plates."
prerequisites: [thermodynamics/temperature-and-heat/convection, fluid-dynamics/viscous-fluids/boundary-layer]
tags: [heat-transfer, forced-convection, nusselt-number, turbulence]
aliases: ["correlazioni per la convezione forzata", "numero di Nusselt", "correlazione di Dittus-Boelter"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Nusselt number"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nusselt_number
    license: CC-BY-SA-4.0
    note: "Checked: Nu uses the fluid's conductivity, Dittus-Boelter exponent differs for heating and cooling, Gnielinski is more accurate, laminar pipe value is constant. Numerical values not checked."
---

Blowing on hot soup cools it faster. The air that carries the heat away is the same as before, but the moving stream keeps the layer of warm air at the surface thin. Heat must cross that layer mostly by conduction, and a thin layer conducts well. Newton's law of cooling hides all this in one coefficient $h$, introduced in the page on [convection](../../thermodynamics/temperature-and-heat/convection.md). In **forced convection** a pump, a fan or the wind sets the speed, and the task is to predict $h$ from the speed, the size and the fluid. Exact solutions exist for a few laminar flows. For turbulent ones engineers use **correlations**: formulas fitted to measurements, written with dimensionless numbers so that one experiment serves many fluids and sizes.

## Three dimensionless numbers

Let the fluid have density $\rho$, viscosity $\mu$ (in $\mathrm{Pa\,s}$), specific heat $c_p$ and thermal conductivity $k$. Define the kinematic viscosity $\nu = \mu/\rho$ and the thermal diffusivity $\alpha = k/(\rho c_p)$, both in $\mathrm{m^2/s}$. With a speed $U$ and a length $\ell$, the diameter of a pipe or the distance along a plate, the numbers are

$$
\mathrm{Re} = \frac{U\ell}{\nu}, \qquad
\mathrm{Pr} = \frac{\nu}{\alpha} = \frac{\mu c_p}{k}, \qquad
\mathrm{Nu} = \frac{h\ell}{k} .
$$

- The [Reynolds number](../../fluid-dynamics/viscous-fluids/reynolds-number.md) describes the flow.
- The **Prandtl number** belongs to the fluid. It compares how fast momentum and heat diffuse. It is about $0.7$ for air, $4.3$ for water at $40^\circ\mathrm{C}$, hundreds or more for oils, and of order $0.01$ for liquid metals.
- The **Nusselt number** is the unknown, $h$ without its units.

To see what $\mathrm{Nu}$ means, note that fluid touching the wall is at rest, so there heat passes by conduction. With $y$ the distance from the wall, the flux is

$$
h\,(T_w - T_\infty) = -k\,\frac{\partial T}{\partial y}\bigg|_{y=0}
\quad\Rightarrow\quad
\mathrm{Nu} = \frac{\ell}{T_w - T_\infty}\left(-\frac{\partial T}{\partial y}\right)_{y=0} .
$$

If the temperature fell linearly across a film of thickness $\delta_\text{eq}$, then $h = k/\delta_\text{eq}$ and $\mathrm{Nu} = \ell/\delta_\text{eq}$. The Nusselt number is therefore the ratio of the size of the body to the thickness of the equivalent still film.

When the equations of flow and energy are written without units, for constant properties and negligible frictional heating, $\mathrm{Re}$ and $\mathrm{Pr}$ are the parameters that remain. So $\mathrm{Nu} = f(\mathrm{Re}, \mathrm{Pr})$ for each shape. This is what allows data for water to be used for air.

## The laminar plate, derived

Take a plate at uniform temperature $T_w$ along a stream $U$ at $T_\infty$. The [boundary layer](../../fluid-dynamics/viscous-fluids/boundary-layer.md) page finds $v_x = Uf'(s)$ with $s = y\sqrt{U/\nu x}$, where $f''' + \frac12ff'' = 0$ and $f''(0) = 0.332$. Let $\theta = (T - T_w)/(T_\infty - T_w)$, which runs from $0$ at the wall to $1$ outside. In a thin layer the energy equation is

$$
v_x\frac{\partial\theta}{\partial x} + v_y\frac{\partial\theta}{\partial y} = \alpha\frac{\partial^2\theta}{\partial y^2} .
$$

It has the form of the momentum equation, with $\alpha$ in place of $\nu$. The same change of variable gives

$$
\theta'' + \tfrac12\mathrm{Pr}\,f\,\theta' = 0, \qquad \theta(0) = 0,\quad \theta(\infty) = 1 .
$$

For $\mathrm{Pr} = 1$ the solution is $\theta = f'$: temperature and velocity have the same profile. In general, integrate once to get $\theta' = \theta'(0)\exp(-\tfrac12\mathrm{Pr}\int_0^sf\,\dd s')$, and fix the constant with $\theta(\infty) = 1$. If $\mathrm{Pr}$ is large, the thermal layer lies close to the wall, where $f \approx 0.332\,s^2/2$. Then

$$
\frac{1}{\theta'(0)} = \int_0^\infty e^{-0.332\,\mathrm{Pr}\,s^3/12}\,\dd s = \Gamma\!\left(\tfrac43\right)\left(\frac{12}{0.332\,\mathrm{Pr}}\right)^{1/3}
\quad\Rightarrow\quad \theta'(0) = 0.339\,\mathrm{Pr}^{1/3} .
$$

Numerical integration shows that the power $1/3$ is good far below this limit: the factor is $0.332$ at $\mathrm{Pr} = 1$ and $0.328$ at $\mathrm{Pr} = 0.6$. Since the slope at the wall is $\theta'(0)\sqrt{U/\nu x}$, the usual result for $\mathrm{Pr} \gtrsim 0.6$ is

$$
\mathrm{Nu}_x = \frac{h_xx}{k} = 0.332\,\mathrm{Re}_x^{1/2}\,\mathrm{Pr}^{1/3} .
$$

The local coefficient varies as $x^{-1/2}$. Its average over a length $L$ is $\frac1L\int_0^Lh_x\,\dd x = 2h_L$, so $\overline{\mathrm{Nu}}_L = 0.664\,\mathrm{Re}_L^{1/2}\,\mathrm{Pr}^{1/3}$. These formulas hold while the layer is laminar, up to $\mathrm{Re}_x$ of about $5\times10^5$ on a smooth plate. Farther on, a turbulent layer is commonly described by $\mathrm{Nu}_x = 0.0296\,\mathrm{Re}_x^{4/5}\,\mathrm{Pr}^{1/3}$.

![Left: velocity and temperature profiles in the laminar layer on a plate. At Pr = 7 the thermal layer is thinner than the velocity layer, at Pr = 0.7 it is thicker. Right: Nusselt number in a smooth pipe. Solid: the laminar constant and the Gnielinski formula; dashed: Dittus-Boelter for a heated fluid. The grey band is the unreliable range near transition, and the dot is the worked example.](../../../figures/energy-engineering/engineering-heat-transfer/thermal-boundary-layer-and-pipe-nusselt.svg)

## Flow in pipes

In a pipe the reference temperature is the **bulk temperature** $T_b$, the one the fluid would have if the cross-section were mixed, and $\ell$ is the diameter $D$.

**Laminar, $\mathrm{Re} < 2300$.** Far from the inlet the layers from the walls have met and nothing thins them any more. The Nusselt number is then constant: $3.66$ for a uniform wall temperature and $4.36$ for a uniform heat flux. Near the inlet it is higher.

**Turbulent.** Eddies bring core fluid close to the wall. A classic correlation, usually named after **Dittus and Boelter**, is

$$
\mathrm{Nu} = 0.023\,\mathrm{Re}^{0.8}\,\mathrm{Pr}^{n}, \qquad n = 0.4 \text{ (fluid heated)},\quad 0.3 \text{ (fluid cooled)} .
$$

It is meant for smooth pipes longer than about ten diameters, $\mathrm{Re} > 10^4$, $\mathrm{Pr}$ from about $0.6$ to $160$, and moderate temperature differences. The **Gnielinski** formula is usually more accurate and reaches down to $\mathrm{Re} \approx 3000$:

$$
\mathrm{Nu} = \frac{(f/8)(\mathrm{Re} - 1000)\,\mathrm{Pr}}{1 + 12.7\sqrt{f/8}\,(\mathrm{Pr}^{2/3} - 1)}, \qquad
f = (0.79\ln\mathrm{Re} - 1.64)^{-2} ,
$$

where $f$ is the Darcy friction factor of a smooth pipe, as in [pressure losses in pipes](../fluid-machinery/pressure-losses-in-pipes.md). The same eddies carry momentum and heat to the wall, which is why friction appears in a formula for heat.

## Worked examples

**Water in a pipe.** Water enters at $30^\circ\mathrm{C}$ and flows at $1.0\unit{m/s}$ in a smooth pipe with $D = 20\unit{mm}$, $3.0\unit{m}$ long, whose wall is at $60^\circ\mathrm{C}$. Take properties at $40^\circ\mathrm{C}$: $\rho = 992\unit{kg/m^3}$, $\mu = 6.53\times10^{-4}\unit{Pa\,s}$, $k = 0.631\unit{W/(m\,K)}$, $c_p = 4179\unit{J/(kg\,K)}$. Then $\mathrm{Re} = 3.04\times10^4$, $\mathrm{Pr} = 4.32$, and

$$
\mathrm{Nu} = 0.023\,(3.04\times10^4)^{0.8}\,(4.32)^{0.4} = 159, \qquad h = \frac{159\cdot0.631}{0.020} = 5.0\times10^3\unit{W/(m^2\,K)} .
$$

With mass flow rate $\dot m = 0.312\unit{kg/s}$, an energy balance on a slice $\dd x$ gives $\dot mc_p\,\dd T_b = h\pi D\,(T_w - T_b)\,\dd x$. The difference $T_w - T_b$ therefore decays exponentially, with exponent $h\pi DL/(\dot mc_p) = 0.727$. The outlet is at $60 - 30\,e^{-0.727} = 45.5^\circ\mathrm{C}$ and the heat rate is $20\unit{kW}$. The mean bulk temperature is then about $38^\circ\mathrm{C}$, so the properties were well chosen. Gnielinski gives $\mathrm{Nu} = 175$, which is $10\%$ more, and $21.5\unit{kW}$. That difference is a fair picture of the accuracy to expect.

**Air over a plate.** A plate at $60^\circ\mathrm{C}$, $0.30\unit{m}$ long and wide, stands in air at $20^\circ\mathrm{C}$. A fan now blows at $5.0\unit{m/s}$ along it. At the mean temperature $\nu = 1.70\times10^{-5}\unit{m^2/s}$, $k = 0.0271\unit{W/(m\,K)}$ and $\mathrm{Pr} = 0.71$. So $\mathrm{Re}_L = 8.8\times10^4$, laminar, $\overline{\mathrm{Nu}} = 176$ and $\bar h = 15.9\unit{W/(m^2\,K)}$. Each side loses $57\unit{W}$. In still air the same plate lost $16\unit{W}$ per side by natural convection. The equivalent film is only $0.30/176\unit{m} = 1.7\unit{mm}$ thick.

## Checks, mistakes and connections

- **Dimensions.** $\mathrm{Nu}$: $\mathrm{W/(m^2\,K)}\cdot\mathrm{m}/(\mathrm{W/(m\,K)}) = 1$.
- **Speed.** Turbulent pipe flow has $h \propto U^{0.8}$. Doubling the speed raises $h$ by $74\%$, but by the Blasius friction law the pumping power, close to $U^{2.8}$, rises about sevenfold.
- **Which conductivity?** $\mathrm{Nu}$ uses $k$ of the *fluid*. The similar [Biot number](transient-heat-conduction.md) uses $k$ of the solid.
- **Wrong regime.** At $\mathrm{Re} = 2000$ the water pipe would have $h = 3.66\,k/D = 115\unit{W/(m^2\,K)}$ far from the inlet, not the value of the turbulent formula. Check $\mathrm{Re}$ first.
- **Wrong length or temperature.** Each correlation states its length and the temperature for the properties: usually the mean of wall and stream for a plate, and the bulk value in a pipe.
- **Too many digits.** Errors of $10$ to $25\%$ are normal. Rough walls, bends, short pipes and strongly variable viscosity need corrections.
- **Liquid metals.** For very small $\mathrm{Pr}$ conduction reaches across the whole stream, and these formulas fail.

The coefficient $h$ then enters a [thermal resistance network](thermal-resistance-networks.md) as $1/(hA)$, and two of them form the overall coefficient of a [heat exchanger](heat-exchangers.md). If the fluid changes phase at the wall, other mechanisms take over: see [boiling and condensation](boiling-and-condensation.md).
