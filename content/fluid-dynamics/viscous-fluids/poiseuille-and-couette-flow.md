---
id: fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow
title: Poiseuille and Couette flow
summary: "Exact steady viscous flows in a pipe driven by a pressure gradient and between plates in relative motion."
prerequisites: [fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, viscosity, laminar-flow, pipe-flow, exact-solutions]
aliases: [legge di Hagen-Poiseuille, moto di Poiseuille, moto di Couette]
references:
  - title: "Hagen–Poiseuille equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hagen%E2%80%93Poiseuille_equation"
    license: "CC-BY-SA-4.0"
    note: "Checked the dates of Hagen, Poiseuille and Stokes, the assumptions of the law, its failure in turbulent flow and near the entrance, and the condition on length over radius."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water in a straight horizontal pipe moves at constant speed, and yet a pump must keep pushing it. The push does not accelerate the water. It is spent, entirely, against the friction of the water on itself and on the wall. A second simple case has no pump: a layer of oil between two flat surfaces, one of which slides over the other and drags the oil along. These two flows, named after Poiseuille and Couette, are among the few for which the equations of a viscous fluid can be solved exactly with elementary mathematics. They explain why thin tubes are so hard to push fluid through, how viscosity is measured, and how much heat a film of oil produces between sliding surfaces.

## The idea in words

In both flows every parcel moves in a straight line at constant speed, so the forces on it add up to zero. The fluid touching a wall has the velocity of the wall. In between, the speed must change from one value to the other, and neighbouring layers rub on each other.

In the pipe, think of the fluid as a set of thin tubes one inside the other, like the parts of a telescope. The outermost is stuck to the wall; each slides a little faster than the one around it, and the core is fastest. In the sliding layer of oil, think of a pack of cards pushed from the top.

## Why the nonlinear term disappears

Assume an incompressible Newtonian fluid of uniform density $\rho$ and viscosity $\eta$, in steady flow. Assume also that the velocity is everywhere along $x$, the axis of the channel. [Continuity](../ideal-fluids/continuity-equation.md), $\nabla\cdot\vec v = 0$, reduces to $\partial v_x/\partial x = 0$: the velocity profile is the same at every section. Then

$$
(\vec v\cdot\nabla)\vec v = v_x\,\frac{\partial\vec v}{\partial x} = 0 .
$$

The term that makes the [Navier-Stokes equations](navier-stokes-equations.md) difficult vanishes identically, not just approximately. Write $P = p + \rho gz$, with $z$ the height, to include gravity. The components across the channel give $\partial P/\partial y = \partial P/\partial z = 0$, so $P$ depends on $x$ only. The $x$ component is

$$
0 = -\frac{\dd P}{\dd x} + \eta\left(\frac{\partial^2v_x}{\partial y^2} + \frac{\partial^2v_x}{\partial z^2}\right).
$$

The first term depends only on $x$ and the second only on $y$ and $z$, so both are constant. The pressure falls *linearly* along the channel. We call $G = -\dd P/\dd x$ the pressure drop per unit length, in $\mathrm{Pa/m}$. In a horizontal pipe of length $L$, with pressures $p_1$ and $p_2$ at the ends, $G = (p_1 - p_2)/L = \Delta p/L$.

## Poiseuille flow in a pipe

Take a pipe of inner radius $R$, and within it a coaxial cylinder of fluid of radius $r$ and length $L$. The pressure pushes it forwards with the net force $\Delta p\,\pi r^2$. The slower fluid around it holds it back with a friction of magnitude $\eta\,|\dd v/\dd r|$ per unit area, over the side $2\pi rL$. There is no acceleration, so the two are equal. Since $v$ decreases outwards,

$$
-\eta\,\frac{\dd v}{\dd r}\,2\pi rL = \Delta p\,\pi r^2
\quad\Rightarrow\quad
\frac{\dd v}{\dd r} = -\frac{Gr}{2\eta} .
$$

Integrating from $r$ to the wall, where $v(R) = 0$,

$$
v(r) = \frac{G}{4\eta}\left(R^2 - r^2\right).
$$

The profile is a paraboloid, with its greatest value $v_\text{max} = GR^2/4\eta$ on the axis. This satisfies the equation above, because $\tfrac1r\frac{\dd}{\dd r}\left(r\frac{\dd v}{\dd r}\right) = -G/\eta$.

**Flow rate.** Add up the rings of area $2\pi r\,\dd r$:

$$
Q = \int_0^R\frac{G}{4\eta}\left(R^2 - r^2\right)2\pi r\,\dd r = \frac{\pi G}{2\eta}\left(\frac{R^4}{2} - \frac{R^4}{4}\right) = \frac{\pi R^4}{8\eta}\,\frac{\Delta p}{L} .
$$

This is the **Hagen-Poiseuille law**, with $Q$ in $\mathrm{m^3/s}$. The mean speed is $v_\text{m} = Q/\pi R^2 = GR^2/8\eta$, half of the speed on the axis.

The striking feature is the *fourth* power of the radius. Two powers come from the area of the section and two from the speed, since fluid farther from the wall is freer to move. Ten per cent less radius costs a third of the flow, and half the radius leaves a sixteenth of it.

![Left: in a pipe, the difference of pressure on the ends of a cylinder of fluid balances the friction on its side; the speed profile is a parabola. Right: profiles between a plate at rest and a plate moving at speed U. Without a pressure gradient the profile is a straight line. A gradient that opposes the motion makes the fluid near the lower plate flow backwards; in the case drawn the net flow is zero](../../../figures/fluid-dynamics/viscous-fluids/poiseuille-and-couette-profiles.svg)

**Resistance.** The law can be written $\Delta p = \mathcal R\,Q$ with $\mathcal R = 8\eta L/\pi R^4$, in the same form as Ohm's law. Resistances of pipes in series add. In parallel, their inverses add.

## Couette flow between plates

Two large parallel plates are a distance $h$ apart. The lower one, at $y = 0$, is at rest; the upper one, at $y = h$, moves along $x$ at speed $U$. With a possible pressure gradient $G$, the equation is $\eta\,\dd^2v/\dd y^2 = -G$. Integrating twice,

$$
v = -\frac{G}{2\eta}\,y^2 + C_1y + C_2 .
$$

The condition $v(0) = 0$ gives $C_2 = 0$, and $v(h) = U$ gives $C_1 = U/h + Gh/2\eta$. Hence

$$
v(y) = \frac{U}{h}\,y + \frac{G}{2\eta}\,y\,(h - y) .
$$

Two flows are simply added, because the equation has become linear.

- **Pure Couette flow**, $G = 0$: the profile is a straight line and the stress $\tau = \eta U/h$ is the same at every height. Each layer passes on to the next exactly the pull it receives.
- **Plane Poiseuille flow**, $U = 0$: a parabola, with the flow rate per unit width

$$
q = \int_0^h\frac{G}{2\eta}\,y(h - y)\,\dd y = \frac{Gh^3}{12\eta} .
$$

- **Both together**: $q = Uh/2 + Gh^3/12\eta$. If the pressure *increases* in the direction of motion, $G$ is negative. The slope at the lower plate is $U/h + Gh/2\eta$, so fluid near that plate flows backwards when $G < -2\eta U/h^2$. At $G = -6\eta U/h^2$ the net flow is zero, and the oil only circulates.

## Worked examples

**Measuring viscosity.** Water is driven through a horizontal glass capillary, with $R = 0.25\unit{mm}$ and $L = 0.20\unit{m}$, by a pressure difference of $5.0\unit{kPa}$. In one minute $2.30\unit{mL}$ comes out, so $Q = 3.83\times10^{-8}\unit{m^3/s}$. Then

$$
\eta = \frac{\pi R^4\,\Delta p}{8LQ} = \frac{\pi\times(0.25\times10^{-3})^4\times5000}{8\times0.20\times3.83\times10^{-8}}\unit{Pa\,s} = 1.0\times10^{-3}\unit{Pa\,s} .
$$

The mean speed is $0.20\unit{m/s}$, and $0.39\unit{m/s}$ on the axis. An error of 1 per cent in the radius becomes one of 4 per cent in $\eta$. For this reason such instruments are usually calibrated with a liquid of known viscosity.

**An oiled bearing.** A shaft of radius $25\unit{mm}$ turns at 50 revolutions per second in a sleeve $40\unit{mm}$ long, separated from it by $50\unit{\mu m}$ of oil with $\eta = 0.030\unit{Pa\,s}$. The gap is so thin compared with the radius that we may treat it as flat, and we take the shaft as centred, which is a fair picture only if its load is small. The surface moves at $U = 2\pi\times50\times0.025 = 7.85\unit{m/s}$. The stress is $\eta U/h = 4.7\unit{kPa}$, and acts on the area $2\pi\times0.025\times0.040 = 6.28\times10^{-3}\unit{m^2}$. The friction force is $30\unit{N}$, and the power turned into heat is $FU = 233\unit{W}$. Real bearings need cooling, and the oil becomes thinner as it warms.

## Checks

- **Dimensions.** $R^4\Delta p/(\eta L)$ is in $\mathrm{m^4\cdot Pa/(Pa\,s\cdot m) = m^3/s}$.
- **Force balance on the whole pipe.** At the wall the stress is $\eta|\dd v/\dd r| = GR/2$. Over the area $2\pi RL$ it gives $\pi R^2\Delta p$, exactly the push of the pressure.
- **Energy.** The pump supplies the power $\Delta p\,Q$. The heat produced per unit volume is $\eta(\dd v/\dd r)^2 = G^2r^2/4\eta$. Integrated over the pipe it is $L\int_0^R(G^2r^2/4\eta)\,2\pi r\,\dd r = \pi G^2R^4L/8\eta = \Delta p\,Q$. All the work becomes heat.
- **No viscosity.** As $\eta \to 0$ at fixed $G$, $v \to \infty$: without friction no steady state exists, and the fluid would accelerate for ever.

## Common mistakes and limits

- **Applying Bernoulli's equation along a long thin pipe.** The section is constant and so is the speed, but the pressure falls. Mechanical energy is not conserved here.
- **Forgetting that the flow must be laminar.** The solution exists at any speed, but it is not always stable. In ordinary pipes, when $2\rho v_\text{m}R/\eta$ (the *Reynolds number*) exceeds roughly 2000, the flow usually becomes turbulent. The pressure drop is then larger than the law says. In the capillary above the number is about 97.
- **Using the law near the entrance or in short tubes.** Fluid enters with a nearly flat profile and needs some length to reach the parabola. Part of the pressure also goes into kinetic energy. The law requires $L/R$ to be much larger than $\mathrm{Re}/48$. In the capillary $L/R = 800$, against $2$.
- **Taking the axial speed for the mean.** The ratio is 2 in a pipe and $\tfrac32$ between fixed plates.
- **Using it for any fluid.** It assumes a constant viscosity, and a density that does not change along the pipe. For a gas with a large pressure drop it must be applied piece by piece. Fluids such as paint, whose viscosity depends on the rate of shear, have other profiles.

## Connections

Gotthilf Hagen and Jean Poiseuille found the law by experiment, independently, around 1840. Poiseuille was a physician interested in the flow of blood in fine vessels. George Stokes gave the theoretical derivation in 1845.

The page applies the [Navier-Stokes equations](navier-stokes-equations.md) where they become linear. When inertia is small but not exactly zero, the same balance between pressure and friction is the basis of *Stokes flow*. The *Reynolds number* tells when these solutions give way to turbulence, by way of the *transition to turbulence*. In *microfluidics* and in *rheology*, Poiseuille and Couette flows are everyday tools.
