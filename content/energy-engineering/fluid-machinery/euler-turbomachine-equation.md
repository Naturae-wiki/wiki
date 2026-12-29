---
id: energy-engineering/fluid-machinery/euler-turbomachine-equation
title: "Euler turbomachine equation"
summary: "The work exchanged between a rotor and a fluid from the change of angular momentum, with velocity triangles."
prerequisites: [mechanics/angular-momentum/angular-momentum-theorem, fluid-dynamics/ideal-fluids/continuity-equation]
tags: [turbomachinery, velocity-triangles, impeller, angular-momentum]
aliases: ["equazione di Eulero per le turbomacchine", "triangoli di velocità", "lavoro di Eulero"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Euler's pump and turbine equation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Euler%27s_pump_and_turbine_equation
    license: CC-BY-SA-4.0
    note: "Checked: torque equals the change in angular momentum, no circumferential pressure force on cylindrical surfaces, triangles of u, c and w. No sign convention, slip or second form seen."
---

A pump impeller, a fan and a turbine wheel all do the same thing: they change how fast a stream of fluid swirls about an axis. To make the fluid swirl more, the blades must exert a torque on it, and since the blades are moving, that torque does work. In a turbine the fluid arrives with swirl and the blades remove it, so the work goes the other way. The remarkable point is that the work per kilogram follows from the velocities at the entrance and the exit of the rotor alone. The detailed flow between the blades matters because it decides those velocities, but it does not appear in the final formula.

## Three velocities at each point

Consider a rotor turning at angular velocity $\omega$ (in $\mathrm{rad/s}$). At radius $r$ (in $\mathrm{m}$) the fluid has three velocities, all in $\mathrm{m/s}$:

- $\vec u$, the **blade velocity**, tangential, with magnitude $u = \omega r$;
- $\vec c$, the **absolute velocity** of the fluid, seen from the ground;
- $\vec w$, the **relative velocity** of the fluid, seen by an observer who turns with the rotor.

They are linked by the addition of velocities,

$$
\vec c = \vec u + \vec w ,
$$

which drawn as arrows is the **velocity triangle**. Two components of $\vec c$ matter most. The tangential component $c_u$, also called swirl, is positive in the direction of rotation. The meridional component $c_m$ lies in the plane containing the axis; in a radial impeller it points outwards at the exit.

The component $c_m$ carries the flow through the machine. By the [continuity equation](../../fluid-dynamics/ideal-fluids/continuity-equation.md), the volume flow rate $Q$ (in $\mathrm{m^3/s}$) of a fluid of constant density satisfies

$$
Q = 2\pi r_1 b_1\,c_{m1} = 2\pi r_2 b_2\,c_{m2} ,
$$

where $b$ is the width of the passage, the blade thickness is neglected, and the indices 1 and 2 mark the rotor inlet and outlet. The blade shape fixes the direction of $\vec w$. If the flow follows the blades, $\vec w$ makes the blade angle $\beta$ with the tangential direction. Here $\beta$ is measured from the direction opposite to $\vec u$, so blades that curve backwards have $\beta < 90^\circ$ and

$$
c_u = u - \frac{c_m}{\tan\beta} .
$$

![Left: a radial impeller with backward-curved blades turning anticlockwise, with the velocities at one blade tip; the relative velocity is tangent to the blade. Right: the inlet and outlet velocity triangles of the worked example, drawn to a common scale with the blade velocity pointing right. In each triangle the absolute velocity c is the sum of the blade velocity u and the relative velocity w.](../../../figures/energy-engineering/fluid-machinery/impeller-velocity-triangles.svg)

## Derivation from angular momentum

Take a control volume that encloses the rotor, bounded by an inlet surface at $r_1$ and an outlet surface at $r_2$. Assume that the flow is steady on average and that the velocities are uniform over each surface. Let $\dot m = \rho Q$ be the mass flow rate in $\mathrm{kg/s}$, with $\rho$ the density.

1. **Angular momentum entering.** A mass $\dd m$ at radius $r$ has angular momentum $\dd m\,r c_u$ about the axis. The components of $\vec c$ along the radius and along the axis contribute nothing. In a time $\dd t$ the mass $\dot m\,\dd t$ enters, bringing $\dot m\,\dd t\,r_1c_{u1}$.
2. **Angular momentum leaving.** The same mass leaves, taking away $\dot m\,\dd t\,r_2c_{u2}$.
3. **Balance.** The amount stored inside does not change in steady flow. By the [angular momentum theorem](../../mechanics/angular-momentum/angular-momentum-theorem.md), the net outflow per unit time equals the external torque $M$ on the fluid:

   $$
   M = \dot m\,(r_2c_{u2} - r_1c_{u1}) .
   $$

4. **Which torques act.** Pressure on the inlet and outlet surfaces acts through the axis or parallel to it, so it has no moment about the axis. Gravity has no net moment when the fluid is distributed evenly around the axis. Neglecting shear on the boundaries of the control volume, $M$ is the torque of the rotor on the fluid, in $\mathrm{N\,m}$.
5. **Power and work.** The rotor turns at $\omega$, so it delivers the power $P = M\omega$. With $\omega r = u$, and dividing by $\dot m$, the work given to each kilogram is

$$
e = \frac{P}{\dot m} = u_2c_{u2} - u_1c_{u1} .
$$

This is the **Euler turbomachine equation**, with $e$ in $\mathrm{J/kg}$. A positive $e$ means work done on the fluid (pump, fan, compressor); a negative $e$ means work extracted from it (turbine). Many books on turbines reverse the sign to keep the result positive.

For a liquid it is common to divide by the acceleration of gravity $g$. The **Euler head**, in metres, is

$$
H_\text{E} = \frac{u_2c_{u2} - u_1c_{u1}}{g} .
$$

Friction inside the passages does not invalidate the equation, because the balance never assumed an ideal fluid. Friction changes how the work is used: part of $e$ becomes internal energy, and the useful head is smaller than $H_\text{E}$.

## A second form: where the energy goes

Apply the cosine rule to the triangle, $w^2 = c^2 + u^2 - 2u c_u$, and solve for $u c_u = \tfrac12(c^2 + u^2 - w^2)$. Taking the difference between outlet and inlet,

$$
e = \frac{c_2^2 - c_1^2}{2} + \frac{u_2^2 - u_1^2}{2} + \frac{w_1^2 - w_2^2}{2} .
$$

The first term is the increase in kinetic energy. For an incompressible, frictionless flow, [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) with the work $e$ added shows that the other two terms equal the rise in $p/\rho + gz$ across the rotor. The second comes from the centrifugal effect of moving outwards. The third comes from slowing the relative flow. An axial machine has $u_1 = u_2$ on each streamline and loses the second contribution. This is one reason why a single axial stage usually gives less head than a radial one with the same tip speed.

## Worked example

An impeller turns at $2900$ rpm and pumps $Q = 12\unit{L/s}$ of water ($\rho = 998\unit{kg/m^3}$). Its data are $r_1 = 30\unit{mm}$, $b_1 = 15\unit{mm}$, $r_2 = 75\unit{mm}$, $b_2 = 8\unit{mm}$ and $\beta_2 = 25^\circ$. The water enters without swirl, $c_{u1} = 0$.

1. **Blade speeds.** $\omega = 2\pi\cdot2900/60 = 303.7\unit{rad/s}$, so $u_1 = 9.11\unit{m/s}$ and $u_2 = 22.78\unit{m/s}$.
2. **Meridional speeds.** $c_{m1} = 0.012/(2\pi\cdot0.030\cdot0.015) = 4.24\unit{m/s}$ and $c_{m2} = 0.012/(2\pi\cdot0.075\cdot0.008) = 3.18\unit{m/s}$.
3. **Inlet blade angle.** The blade should meet the relative flow without shock: $\tan\beta_1 = 4.24/9.11$, so $\beta_1 = 25.0^\circ$.
4. **Outlet swirl.** $c_{u2} = 22.78 - 3.18/\tan25^\circ = 15.95\unit{m/s}$.
5. **Work and head.** $e = u_2c_{u2} = 363\unit{J/kg}$, so $H_\text{E} = 363.3/9.81 = 37.0\unit{m}$.
6. **Torque and power.** $\dot m = 11.98\unit{kg/s}$, $M = 11.98\cdot0.075\cdot15.95 = 14.3\unit{N\,m}$ and $P = M\omega = 4.35\unit{kW}$.

The second form gives the same total. The three terms are $123.3$, $217.9$ and $22.1\unit{J/kg}$, with sum $363.3\unit{J/kg}$. The kinetic part is $34\%$ of the work, so a casing that slows the water gently after the rotor is needed to turn a good share of it into pressure.

## Checks, mistakes and limits

- **Dimensions.** $u c_u$ has units $\mathrm{m^2/s^2} = \mathrm{J/kg}$, and dividing by $g$ gives metres.
- **No blade, no work.** If $M = 0$, then $rc_u$ is constant. This is the free vortex found in an ideal passage without blades, where swirl grows as the fluid moves inwards.
- **Zero flow.** With $c_{u1} = 0$ the Euler head is
  $$
  H_\text{E} = \frac{u_2}{g}\left(u_2 - \frac{Q}{2\pi r_2b_2\tan\beta_2}\right) .
  $$
  For $\beta_2 < 90^\circ$ it falls linearly with $Q$, from $u_2^2/g = 52.9\unit{m}$ at zero flow in the example.
- **Wrong velocity.** The swirl in the formula belongs to $\vec c$, not to $\vec w$. The angular momentum theorem used here holds in the inertial frame.
- **Density.** The head does not contain $\rho$. The same impeller at the same speed and the same $Q$ gives air and water the same ideal head in metres of the fluid pumped, but very different pressures and powers.
- **Blade angle and flow angle.** With a finite number of blades the flow leaves at a smaller angle than the blade. This effect, called **slip**, lowers $c_{u2}$ and the work, even without friction.

The formula needs mean values of $rc_u$ weighted by mass flow when the velocities are not uniform. It also leaves out friction on the outer faces of the rotor disc, leakage and bearing losses, which add to the power demanded from the shaft or reduce the flow delivered.

The equation is the starting point for the head curve of [pumps](pumps-and-cavitation.md) and for the blade speeds of [hydraulic turbines](hydraulic-turbines.md). For gases the same $e$ equals the change in stagnation enthalpy when heat exchange is negligible, which is how it enters the stages of [gas turbines](../thermal-power-and-refrigeration/gas-turbines-and-combined-cycles.md).
