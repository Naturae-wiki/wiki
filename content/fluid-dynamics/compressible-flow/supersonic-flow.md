---
id: fluid-dynamics/compressible-flow/supersonic-flow
title: Supersonic flow
summary: "Flow faster than sound, with Mach number above one, Mach cones and nozzle behaviour."
prerequisites: [fluid-dynamics/compressible-flow/rankine-hugoniot-relations]
tags: [fluid-dynamics, compressible-flow, supersonic, mach-number, nozzle, shock-waves]
aliases: [flusso supersonico, cono di Mach, ugello di de Laval]
references:
  - title: "de Laval nozzle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/De_Laval_nozzle"
    license: "CC-BY-SA-4.0"
    note: "Checked de Laval's 1888 nozzle for an impulse turbine, sonic throat and choking, the assumptions of ideal gas and steady isentropic flow, and separation when the ambient pressure is too high."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A garden hose squirts faster if you narrow its end. A rocket does the opposite: past a narrow throat its nozzle *widens*, and the gas in the widening part goes faster and faster. Nothing is wrong with the conservation of mass. The gas there moves faster than sound, and above that speed several habits learned from slow flows are reversed. Pressure signals cannot travel upstream, disturbances stay inside a cone, and a wider channel means a faster stream.

## The idea in words

The quantity that matters is the **Mach number**

$$
M = \frac vc,
$$

a pure number, where $v$ is the speed of the flow in $\mathrm{m/s}$ and $c$ the *local* speed of sound. A flow is **subsonic** where $M < 1$, **sonic** where $M = 1$ and **supersonic** where $M > 1$.

A small pressure change travels at $c$ relative to the gas. In a subsonic stream it can work its way upstream, so the gas is "warned" of an obstacle or of an outlet and adjusts in advance. In a supersonic stream it is swept away faster than it can advance. If friction is neglected, the flow at a point then depends only on what lies upstream, within a limited region.

## The Mach cone

Let a small body move at constant speed $v > c$ through uniform gas at rest. At each instant it sends out a weak pressure pulse, a sphere that grows at speed $c$. After a time $t$ the sphere has radius $ct$, while the body has moved on by $vt$. All the spheres are touched by a cone with its tip at the body. Draw the tangent from the body to one sphere: the radius to the point of contact is perpendicular to it, so in the right-angled triangle the hypotenuse is $vt$ and the side opposite the half-angle $\mu$ of the cone is $ct$. Hence

$$
\sin\mu = \frac{ct}{vt} = \frac1M .
$$

This is the **Mach angle**. Outside the cone the gas has not yet received any signal. For $M < 1$ there is no such angle: the spheres are nested, and the body stays inside them all. A body of finite size makes stronger disturbances, and a shock takes the place of the cone. It is steeper than $\mu$ near the body and approaches the Mach angle far away, where the shock is weak.

![Left: pulses sent out at equal intervals by a body moving to the right at Mach 2. The circles touch a cone of half-angle 30 degrees; outside it nothing has been heard. Right: pressure along a nozzle whose exit area is 1.69 times that of the throat, for four outlet pressures. Curve a is subsonic everywhere; b just reaches sound speed at the throat; c becomes supersonic, then jumps back in a shock; d is supersonic up to the exit](../../../figures/fluid-dynamics/compressible-flow/mach-cone-and-nozzle-pressure.svg)

## Speed, temperature and pressure along a streamline

Now let the flow be steady, and let the gas be ideal, with constant ratio $\gamma$ of the heat capacities and gas constant $R_\text{s}$ per unit mass, in $\mathrm{J/(kg\,K)}$. Neglect gravity, friction and heat exchange. As in the [Rankine-Hugoniot relations](rankine-hugoniot-relations.md), the enthalpy per unit mass is $c^2/(\gamma - 1)$, and enthalpy plus kinetic energy is conserved. Let the index 0 mark the **stagnation** state, that of the gas at rest, for instance in a large tank that feeds the flow. Then

$$
\frac{c^2}{\gamma - 1} + \frac{v^2}2 = \frac{c_0^2}{\gamma - 1}.
$$

Divide by $c^2/(\gamma - 1)$ and use $c^2 = \gamma R_\text{s}T$, so that $c_0^2/c^2 = T_0/T$:

$$
\frac{T_0}{T} = 1 + \frac{\gamma - 1}2M^2 .
$$

This holds across a shock too, since the energy balance does. If in addition the entropy is constant (**isentropic** flow, without shocks), then $p \propto \rho^\gamma$ and $T \propto p/\rho$ give

$$
\frac{\rho_0}{\rho} = \left(\frac{T_0}T\right)^{1/(\gamma - 1)},\qquad
\frac{p_0}{p} = \left(\frac{T_0}T\right)^{\gamma/(\gamma - 1)} .
$$

## Why the nozzle must widen

Consider a channel of slowly varying cross-section $A$, and treat $v$, $p$ and $\rho$ as uniform over each section. Mass conservation says that $\rho vA$ is the same everywhere. Take the logarithm and differentiate:

$$
\frac{\dd\rho}\rho + \frac{\dd v}v + \frac{\dd A}A = 0 .
$$

The Euler equation along the flow is $v\,\dd v = -\dd p/\rho$. At constant entropy $\dd p = c^2\,\dd\rho$, so

$$
\frac{\dd\rho}\rho = \frac{\dd p}{\rho c^2} = -\frac{v\,\dd v}{c^2} = -M^2\,\frac{\dd v}v .
$$

Insert this in the first equation:

$$
\frac{\dd A}A = \left(M^2 - 1\right)\frac{\dd v}v .
$$

This **area-velocity relation** explains the shape of a rocket nozzle. The middle formula shows that a rise in speed of $1$ per cent thins the gas by $M^2$ per cent. For $M < 1$ the density falls less than the speed grows, and the same mass fits through a smaller section. For $M > 1$ it falls *more*, and the section must grow. A smooth passage through $M = 1$ with $\dd v \ne 0$ needs $\dd A = 0$: under these assumptions it can happen only at the narrowest section, the **throat**. A converging-diverging channel of this kind is a **de Laval nozzle**, after the engineer Gustaf de Laval, who designed one for a steam turbine in 1888.

**How wide?** Let a star mark the values at $M = 1$. From $\rho vA = \rho_*c_*A_*$,

$$
\frac A{A_*} = \frac{\rho_*}\rho\,\frac{c_*}{v} = \frac1M\,\frac{\rho_*}{\rho}\,\frac{c_*}{c} = \frac1M\left(\frac{T_*}T\right)^{\frac1{\gamma - 1} + \frac12} .
$$

With $T_*/T = (T_0/T)/(T_0/T_*)$ and $T_0/T_* = (\gamma + 1)/2$,

$$
\frac A{A_*} = \frac1M\left[\frac2{\gamma + 1}\left(1 + \frac{\gamma - 1}2M^2\right)\right]^{\frac{\gamma + 1}{2(\gamma - 1)}} .
$$

The right side has a minimum of 1 at $M = 1$. For each larger area there are two solutions, one subsonic and one supersonic. The pressure at the outlet decides between them.

## Choking and the outlet pressure

Keep the tank at $p_0$, $T_0$ and lower the pressure $p_\text{b}$ in the space outside. The figure shows what happens for $\gamma = 1.4$ and an exit area $1.69A_*$, which corresponds to $M = 2$.

- **a.** With $p_\text{b}$ just below $p_0$ the flow is subsonic throughout. It is fastest at the throat, as in a Venturi tube.
- **b.** At $p_\text{b} = 0.909\,p_0$ the throat reaches $M = 1$. There $p_* = p_0\,[2/(\gamma + 1)]^{\gamma/(\gamma - 1)} = 0.528\,p_0$.
- **c.** Lower still, the gas becomes supersonic after the throat, but a normal shock in the widening part brings it back to subsonic speed, and the pressure rises to $p_\text{b}$. The shock moves towards the exit as $p_\text{b}$ falls, and reaches it at $0.575\,p_0$.
- **d.** Below that value the flow is supersonic up to the exit, where $p = 0.128\,p_0$. If $p_\text{b}$ differs from this, the jet adjusts outside, through oblique shocks or by further expansion.

From b on, the mass flow no longer changes: the nozzle is **choked**. News of a lower outlet pressure cannot cross the sonic throat. The flow in mass per unit time, in $\mathrm{kg/s}$, is $\rho_*c_*A_*$, or

$$
\dot m = p_0A_*\sqrt{\frac{\gamma}{R_\text{s}T_0}}\left(\frac2{\gamma + 1}\right)^{\frac{\gamma + 1}{2(\gamma - 1)}} .
$$

This follows from $\rho_0 = p_0/(R_\text{s}T_0)$, $\rho_*/\rho_0 = (T_*/T_0)^{1/(\gamma - 1)}$ and $c_* = \sqrt{\gamma R_\text{s}T_*}$. It is proportional to $p_0$, whatever the pressure outside. In real nozzles friction complicates case c: the slow layer at the wall can separate, and the single plane shock becomes a more complex pattern.

## Worked examples

**A small nozzle.** Air ($\gamma = 1.4$, $R_\text{s} = 287\unit{J/(kg\,K)}$) leaves a tank at $p_0 = 1.00\unit{MPa}$, $T_0 = 500\unit{K}$ through a throat of $1.00\unit{cm^2}$ and an exit of $1.69\unit{cm^2}$, in regime d.

- Throat: $T_* = 500/1.2 = 417\unit{K}$, $p_* = 0.528\unit{MPa}$, $v = c_* = 409\unit{m/s}$.
- Exit: $T = 500/1.8 = 278\unit{K}$, $c = 334\unit{m/s}$, $v = 2c = 668\unit{m/s}$, $p = 128\unit{kPa}$.
- Mass flow at the throat: $4.42\unit{kg/m^3}\times409\unit{m/s}\times10^{-4}\unit{m^2} = 0.181\unit{kg/s}$.

*Control.* At the exit $\rho = 6.97/1.8^{2.5} = 1.60\unit{kg/m^3}$, and $1.60\times668\times1.69\times10^{-4} = 0.181\unit{kg/s}$, the same.

**When does the boom arrive?** An aircraft flies level at $M = 2$, at a height of $11\unit{km}$. Take $c = 295\unit{m/s}$ in all the air below (a simplification: near the ground $c$ is larger, which bends the front) and use the Mach cone for the shock. With $\mu = 30^\circ$ the cone reaches the ground $11\unit{km}/\tan30^\circ = 19\unit{km}$ behind the aircraft. An observer under its path hears the boom $19\,050/590\unit{s} = 32\unit{s}$ after it has passed overhead.

## Turning a supersonic stream

A wedge that forces the stream to turn by an angle $\theta$ towards itself creates an oblique shock at an angle $\beta > \mu$ to the incoming flow. The velocity along the front does not change. The perpendicular one, $v_1\sin\beta$, is reduced as in a normal shock at Mach number $M_1\sin\beta$. Since the tangents of $\beta$ and $\beta - \theta$ are the ratios of perpendicular to parallel velocity before and after,

$$
\frac{\tan(\beta - \theta)}{\tan\beta} = \frac{\rho_1}{\rho_2} = \frac{(\gamma - 1)M_1^2\sin^2\beta + 2}{(\gamma + 1)M_1^2\sin^2\beta} .
$$

For $M_1 = 2$ and $\theta = 10^\circ$ in air, the weaker of the two solutions is $\beta = 39.3^\circ$. The pressure rises $1.71$ times and the stream is still supersonic, at $M_2 = 1.64$. For $\theta \to 0$ this solution tends to $\beta = \mu$, the Mach cone. Beyond $\theta = 23^\circ$ there is no solution at this Mach number: the shock detaches and stands ahead of the body as a curved bow shock.

At a corner that turns *away* from the stream the gas expands instead, through a fan of weak waves. It accelerates, without a shock.

## Checks

- **Incompressible limit.** For $M \to 0$ the area relation becomes $\dd A/A = -\dd v/v$, that is $vA$ constant.
- **Slow flow.** Expanding, $p_0/p \approx 1 + \tfrac\gamma2M^2$. As $\gamma pM^2 = \rho v^2$, this is Bernoulli's $p_0 = p + \tfrac12\rho v^2$.
- **Expansion into vacuum.** For $M \to \infty$, $T \to 0$ and $v \to c_0\sqrt{2/(\gamma - 1)}$, here $1002\unit{m/s}$. All the enthalpy has become motion, so the speed is limited although $M$ is not.
- **Dimensions.** $p_0A_*/\sqrt{R_\text{s}T_0}$ is in $\mathrm{N/(m/s) = kg/s}$.

## Common mistakes and limits

- **Taking the sound speed of the tank.** $M$ uses the local $c$, and the gas cools as it accelerates.
- **Thinking that any converging-diverging tube gives supersonic flow.** The pressure ratio must also be sufficient.
- **Believing that a choked nozzle has a fixed mass flow.** It is fixed against changes *downstream*. Raising $p_0$ raises it.
- **Using the pressure formula across a shock.** $T_0$ is preserved, $p_0$ is reduced.
- **Extending constant $\gamma$ to very high speed.** The faster the flow, the hotter the gas when it is brought to rest. At $M = 5$ the formula gives $T_0 = 6T$, enough for the molecules of air to vibrate, which changes $\gamma$; at still higher Mach numbers they dissociate.
- **Forgetting the assumption of steady, nearly one-dimensional flow.** Rapidly widening nozzles and boundary layers need more complete models.

## Connections

The page joins the smooth flow of an ideal gas to the jumps of the [Rankine-Hugoniot relations](rankine-hugoniot-relations.md); how [shock waves](shock-waves.md) form was described earlier. The slow limit is *Bernoulli's principle*, and the narrow throat is the analogue of the critical point where the *solar wind* becomes supersonic, with gravity and spherical spreading in place of the walls. The cone has a relative in *Cherenkov radiation*, emitted by a charge that moves faster than light does in the medium.
