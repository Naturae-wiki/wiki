---
id: fluid-dynamics/ideal-fluids/bernoullis-principle
title: "Bernoulli's principle"
summary: "Along a streamline of steady ideal flow, pressure, kinetic energy and potential energy per unit volume sum to a constant."
prerequisites: [fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, ideal-fluid, energy-conservation, pressure, flow-measurement]
aliases: [teorema di Bernoulli, equazione di Bernoulli, trinomio di Bernoulli]
references:
  - title: Bernoulli's principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bernoulli's_principle
    license: CC-BY-SA-4.0
    note: Checked the history (Bernoulli 1738, Euler 1752), the conditions of validity, the irrotational case, the Mach 0.3 limit, and the wing and paper misconceptions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water flowing through a horizontal pipe with a narrow section has a *lower* pressure in the narrow part, where it is fastest. Many people expect the opposite, thinking of the water as "squeezed" there. But follow a drop of water into the narrow section. It speeds up, so something must be pushing it forward, and the only thing that can is a higher pressure behind it than in front. Fast water has come from a place of higher pressure. Bernoulli's principle turns this remark into an exact balance.

## The idea in words

For a ball that rolls without friction, the sum of kinetic and potential energy is constant, so one look at the height tells us the speed. A parcel of fluid in steady flow obeys a similar rule with one more term. The fluid behind does work on the parcel by pushing it, and the parcel does work on the fluid ahead. This exchange is accounted for by the pressure. Speed, height and pressure can be traded for one another, and their total, suitably expressed, does not change along the path.

## Statement

In the **steady** flow of an **ideal** fluid (no viscosity) of **uniform, constant density** $\rho$, the quantity

$$
p + \tfrac12\rho v^2 + \rho g z = \text{constant along each streamline}.
$$

Here $p$ is the pressure in pascals, $v$ the speed of the fluid in $\mathrm{m/s}$, $z$ the height in metres, positive upwards, $\rho$ the density in $\mathrm{kg/m^3}$ and $g$ the gravitational acceleration in $\mathrm{m/s^2}$. Each term is an energy per unit volume, since $1\unit{Pa} = 1\unit{J/m^3}$. The term $\tfrac12\rho v^2$ is called the **dynamic pressure**, and $p$ is often called the *static* pressure to distinguish it. Dividing by $\rho g$ gives three heights,

$$
\frac{p}{\rho g} + \frac{v^2}{2g} + z = \text{constant},
$$

which engineers call pressure head, velocity head and elevation head.

In general the constant differs from one streamline to another. If the steady flow is also **irrotational**, $\nabla\times\vec v = 0$, it is the same everywhere in the fluid.

## Derivation from the Euler equation

Start from the [Euler equation](euler-equation.md) in the form that contains the curl of the velocity:

$$
\frac{\partial\vec v}{\partial t} + \nabla\left(\frac{v^2}{2}\right) - \vec v\times(\nabla\times\vec v) = -\frac1\rho\nabla p + \vec g .
$$

*Steady flow*: the first term vanishes. *Uniform density*: $\rho$ can be moved inside the gradient, $\tfrac1\rho\nabla p = \nabla(p/\rho)$. *Uniform gravity*: $\vec g = -\nabla(gz)$. Collecting the gradients on the left,

$$
\nabla\left(\frac{v^2}{2} + \frac{p}{\rho} + gz\right) = \vec v\times(\nabla\times\vec v).
$$

Now take the scalar product with $\vec v$. The vector product on the right is perpendicular to $\vec v$, so

$$
\vec v\cdot\nabla\left(\frac{v^2}{2} + \frac{p}{\rho} + gz\right) = 0 .
$$

The derivative of the bracket in the direction of the velocity is zero. Moving along a line that is tangent to $\vec v$ at every point, a streamline, the bracket does not change. Multiplied by $\rho$, this is Bernoulli's equation.

If $\nabla\times\vec v = 0$, the right side of the previous equation is zero before any scalar product is taken. The gradient itself vanishes, and the bracket has one value in the whole flow.

## The same result from energy

Consider a thin stream tube in steady flow, with sections $A_1$ and $A_2$, speeds $v_1, v_2$ and heights $z_1, z_2$. In a time $\Delta t$ a volume $\Delta V = A_1v_1\Delta t$ enters, and by [continuity](continuity-equation.md) the same volume $A_2v_2\Delta t$ leaves. The fluid behind does the work $p_1A_1\,v_1\Delta t = p_1\Delta V$. The tube does the work $p_2\Delta V$ on the fluid ahead. The pressure on the sides is perpendicular to the motion and does no work.

Because the flow is steady, the state of the fluid between the two sections is the same at the end as at the beginning. The net change is as if the mass $\rho\,\Delta V$ had been taken from section 1 to section 2. Without friction the work equals the change of kinetic and potential energy:

$$
(p_1 - p_2)\,\Delta V = \tfrac12\rho\,\Delta V\,(v_2^2 - v_1^2) + \rho\,\Delta V\,g\,(z_2 - z_1).
$$

Dividing by $\Delta V$ and separating the indices gives again $p_1 + \tfrac12\rho v_1^2 + \rho gz_1 = p_2 + \tfrac12\rho v_2^2 + \rho gz_2$. This shows what $p$ stands for: work done per unit volume that passes, not an energy stored in the liquid.

## Worked examples

**The Venturi tube.** Water flows in a horizontal pipe of diameter $50\unit{mm}$ with a throat of $25\unit{mm}$. How can the flow be found from two pressures? The ratio of areas is $A_1/A_2 = 4$, so $v_2 = 4v_1$. With $z_1 = z_2$,

$$
p_1 - p_2 = \tfrac12\rho\left(v_2^2 - v_1^2\right) = \tfrac12\rho v_1^2\left[\left(\frac{A_1}{A_2}\right)^2 - 1\right]
\quad\Rightarrow\quad
v_1 = \sqrt{\frac{2\,(p_1 - p_2)}{\rho\left[(A_1/A_2)^2 - 1\right]}} .
$$

If the measured difference is $10.8\unit{kPa}$, then $v_1 = \sqrt{21\,600/15\,000}\unit{m/s} = 1.2\unit{m/s}$ and $v_2 = 4.8\unit{m/s}$. The flow rate is $A_1v_1 = 2.36\unit{L/s}$. In open vertical tubes the water would stand $10\,800/(1000\times9.81)\unit{m} = 1.10\unit{m}$ lower at the throat.

![Water flowing through a pipe with a throat of half the diameter. The level in the open tubes measures the pressure at each point: it is 1.10 m lower at the throat, where the water is four times faster. The dash-dotted line, pressure head plus velocity head, is level because no energy is lost; in a real pipe it would slope gently downwards and the level on the right would not fully recover](../../../figures/fluid-dynamics/ideal-fluids/venturi-pressure-tubes.svg)

**Water from a hole.** A large open tank has a small hole at depth $h$ below the surface. Follow a streamline from the surface to the jet. The pressure is atmospheric at both ends, since the jet is surrounded by air, and the speed at the surface is negligible. So $\rho gh = \tfrac12\rho v^2$, and

$$
v = \sqrt{2gh}.
$$

This is **Torricelli's law**: the same speed as a body falling freely from height $h$. For $h = 2.0\unit{m}$, $v = 6.3\unit{m/s}$. (The jet narrows just outside a sharp-edged hole, so the flow rate is less than $v$ times the area of the hole.) If the surface has area $A$ and the narrowed jet area $a$, its speed is $va/A$ and the exact result is $v = \sqrt{2gh/(1 - a^2/A^2)}$. For $a/A = 0.01$ the correction to the speed is only $0.005$ per cent.

**Measuring the speed of an aircraft.** Use the frame of the aircraft, because only there is the flow steady. Air that meets the open end of a forward-facing tube is brought to rest there. At this *stagnation point* the pressure is $p_0 = p + \tfrac12\rho v^2$. Comparing it with the static pressure $p$, taken from holes in a side wall, gives $v = \sqrt{2(p_0 - p)/\rho}$. With $\rho = 1.225\unit{kg/m^3}$, a difference of $2205\unit{Pa}$ means $60\unit{m/s}$. The instrument is the *Pitot tube*.

## Checks and limits

- **Dimensions.** $\rho v^2$ is in $\mathrm{(kg/m^3)(m^2/s^2) = kg\,m^{-1}\,s^{-2} = Pa}$, and $\rho gz$ likewise.
- **Fluid at rest.** $v = 0$ gives $p + \rho gz$ constant, which is [Stevin's law](../fluid-statics/hydrostatic-pressure.md).
- **Constant pressure.** If $p$ is the same at both ends, $\tfrac12v^2 + gz$ is constant, the motion of a free projectile. A jet in air behaves so.
- **Pressure cannot fall without limit.** When the absolute pressure of a liquid drops to its vapour pressure, bubbles of vapour normally form, a phenomenon called *cavitation*. Water at $20\,^\circ\mathrm{C}$ (vapour pressure about $2.3\unit{kPa}$), accelerated from rest at atmospheric pressure and constant height, gets there at about $14\unit{m/s}$.
- **Gases.** The formula holds for a gas as long as its density is nearly constant, that is, for speeds well below that of sound. When density changes without exchange of heat, $p/\rho$ is replaced by $\int\dd p/\rho$, the enthalpy per unit mass. For air brought to rest from a Mach number of $0.3$, the simple formula underestimates the pressure rise by about $2$ per cent.
- **Friction.** In a long pipe of constant section the speed is constant, and yet the pressure falls. Viscosity turns mechanical energy into heat, and the sum decreases downstream.

## Common mistakes

- **Comparing points on different streamlines of a rotational flow.** In water that turns like a solid at angular speed $\omega$, the [Euler equation](euler-equation.md) gives $p = p_\text{c} + \tfrac12\rho\omega^2r^2 - \rho gz$. With $v = \omega r$ the Bernoulli sum is $p_\text{c} + \rho\omega^2r^2$: constant on each circular streamline, but different from one to the next. Here the *faster* water has the *higher* pressure.
- **Assuming that moving air must have lower pressure than still air.** Blow over a sheet of paper and it rises, but not because "the moving air has lower pressure than the still air below". The jet and the room air do not have the same constant. The jet leaves the mouth at about atmospheric pressure. The paper rises because the jet bends along it, and pressure is lower on the inside of a bend.
- **The equal-time story of the wing.** It is often said that air passing above a wing must be faster in order to rejoin the air passing below. Nothing requires them to meet again, and in fact the upper air arrives first. Bernoulli's equation relates the pressures to the true speeds, but it does not explain why the speeds differ. A wing is lifted because it turns the air downwards: the streamlines curve, the pressure is lower above than below, and the air pushed down pushes the wing up. This is the same lift that Bernoulli's equation gives from the speeds, not a rival or additional one.
- **Reading it as cause and effect.** Speed does not "produce" low pressure. The parcel is accelerated by the difference of pressure.
- **Applying it across a pump, a fan or a turbine.** These add or remove energy, so a term for their work per unit volume is needed.
- **Using it for unsteady flow.** While a tap is being opened, $\partial\vec v/\partial t$ is not zero, and the simple form fails. Integrating the Euler equation at one instant along a streamline from point 1 to point 2 (the term with the curl is perpendicular to the path and drops out) gives an extra term:

$$
\rho\int_1^2\frac{\partial\vec v}{\partial t}\cdot\dd\vec s + \left[p + \tfrac12\rho v^2 + \rho gz\right]_1^2 = 0 .
$$

Part of the pressure difference is then spent in speeding up the whole column of water.

## Connections

Daniel Bernoulli published the principle in his *Hydrodynamica* of 1738; Euler gave the equation its usual form in 1752.

Bernoulli's equation is the [Euler equation](euler-equation.md) integrated along a streamline, as energy conservation is the integral of Newton's second law. With [continuity](continuity-equation.md) it solves most problems of ideal flow in tubes. In *potential flow* the constant is the same everywhere, so the pressure on a body follows from the velocity field, and this is how *lift and drag* are first approached. Losses by friction are the subject of *viscous fluids*, and the compressible form leads to the dynamics of gases at high speed.
