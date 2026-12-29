---
id: energy-engineering/fluid-machinery/hydraulic-turbines
title: "Hydraulic turbines"
summary: "Pelton, Francis and Kaplan turbines, specific speed, and the power of a hydroelectric plant."
prerequisites: [energy-engineering/fluid-machinery/euler-turbomachine-equation, energy-engineering/fluid-machinery/pumps-and-cavitation]
tags: [hydropower, turbines, specific-speed, pelton]
aliases: ["turbine idrauliche", "turbine Pelton, Francis e Kaplan", "numero di giri caratteristico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Water turbine"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Water_turbine
    license: CC-BY-SA-4.0
    note: "Checked: large modern turbines above 90 % efficiency, head ranges of the three types, impulse against reaction, specific speed independent of size, meaning of runaway speed."
---

Water stored high above a valley can give the same power in two very different ways: a little water falling a long way, or a lot of water falling a short way. The first arrives as a thin, very fast jet, and the second as a wide, slow river. No single wheel suits both. A hydraulic turbine is a rotor shaped for one combination of height and flow, and one dimensionless number, the specific speed, tells which shape is suitable.

## Head and power

The **gross head** $H_g$ (in $\mathrm{m}$) is the difference in level between the upper and lower water surfaces. The pipe that feeds the turbine, the penstock, loses some of it, as computed in [pressure losses in pipes](pressure-losses-in-pipes.md). What remains is the **net head** $H = H_g - h_\text{loss}$. If the flow rate is $Q$ (in $\mathrm{m^3/s}$), the density $\rho$ and the acceleration of gravity $g$, a weight $\rho gQ$ passes each second, and the shaft receives

$$
P = \eta\,\rho gQH ,
$$

where $\eta$ is the **turbine efficiency**. This is the pump formula turned round: in a [pump](pumps-and-cavitation.md) the shaft power is divided by the efficiency, here it is multiplied. Large turbines exceed $90\%$ near their best point.

Two families do the job:

- In an **impulse** turbine, a nozzle turns the whole head into speed before the water touches the rotor. The jet strikes the wheel in air, at atmospheric pressure. The **Pelton** wheel is of this kind.
- In a **reaction** turbine, the rotor (the **runner**) is filled with water, and the pressure keeps falling inside it. In a **Francis** turbine the water enters radially through adjustable guide vanes, flows inwards and leaves axially. In a **Kaplan** turbine it flows axially past a few propeller blades whose angle can be adjusted.

## The Pelton wheel

A jet of speed $c_1$ hits a row of double buckets moving at speed $u$ in the same direction. Each bucket has a central ridge that splits the jet and turns each half almost backwards.

1. **Jet speed.** From Bernoulli's equation, $c_1 = C_v\sqrt{2gH}$, where the coefficient $C_v \approx 0.98$ accounts for nozzle losses.
2. **Relative speed.** Seen from the bucket, the water arrives at $w_1 = c_1 - u$. The pressure is atmospheric everywhere, so the water leaves at almost the same relative speed, $w_2 = k w_1$, with $k$ slightly below one because of friction.
3. **Exit swirl.** Let the relative velocity at the exit make the angle $\beta_2$ with the backward direction. The component of the absolute velocity along $\vec u$ is $c_{u2} = u - k(c_1 - u)\cos\beta_2$.
4. **Work.** The [Euler turbomachine equation](euler-turbomachine-equation.md) with $u_1 = u_2 = u$ gives the work extracted per kilogram, here counted as positive:
   $$
   w_t = u\,(c_1 - c_{u2}) = u\,(c_1 - u)(1 + k\cos\beta_2) .
   $$

At a given jet speed the only variable is $u$. The product $u(c_1 - u)$ is zero for a blocked wheel and again when the wheel runs as fast as the jet. Setting its derivative to zero, $c_1 - 2u = 0$, gives the best speed

$$
u = \tfrac12 c_1 .
$$

The reason is visible in the ideal case $k = 1$, $\beta_2 = 0$. The water then leaves with $c_{u2} = 2u - c_1 = 0$: it simply drops, having given up all its kinetic energy. Windage and bearing friction move the real optimum slightly lower, typically to $u/c_1$ of $0.45$ to $0.48$.

![Top: velocities on one bucket of the worked example, drawn to scale: jet speed c, bucket speed u, relative speed w at the exit. The absolute exit velocity is what remains after adding u to w. The lower half of the jet behaves symmetrically. Middle: torque and power of the wheel against the ratio of bucket speed to jet speed. Bottom: approximate ranges of specific speed, with circles for the two examples.](../../../figures/energy-engineering/fluid-machinery/pelton-bucket-and-specific-speed.svg)

## Specific speed

Turbines of the same shape behave alike whatever their size, just as in the affinity laws of pumps. For a runner of diameter $D$ turning at $\omega$ (in $\mathrm{rad/s}$), similar velocity triangles require

$$
Q \propto \omega D^3, \qquad gH \propto \omega^2D^2 .
$$

The size can be eliminated. From the second relation $D \propto (gH)^{1/2}/\omega$. Substituting in the first, $Q \propto (gH)^{3/2}/\omega^2$. So the combination $\omega^2Q/(gH)^{3/2}$ is the same for all similar turbines at corresponding points. Its square root is the **specific speed**

$$
\Omega_s = \frac{\omega\sqrt Q}{(gH)^{3/4}} ,
$$

a pure number, normally evaluated at the point of best efficiency. A low value means high head and small flow, a high value the opposite. Approximate ranges are $0.05$ to $0.4$ for Pelton wheels, $0.4$ to $2.2$ for Francis turbines and $1.8$ to $5$ for Kaplan turbines. The boundaries are not sharp, and different books give slightly different numbers.

Many tables use the older form $n_s = n\sqrt P/H^{5/4}$, with $n$ in rpm and $P$ in kilowatts or horsepower. It has units, so its value depends on the system chosen. Always check the definition before comparing.

## Worked example

**High head.** A site has $H_g = 520\unit{m}$ and $Q = 2.0\unit{m^3/s}$, with $20\unit{m}$ lost in the penstock. The generator turns at $500$ rpm. Take $\rho = 998\unit{kg/m^3}$, $C_v = 0.98$, $k = 0.88$ and $\beta_2 = 15^\circ$.

1. **Type.** $\omega = 52.4\unit{rad/s}$ and $gH = 4905\unit{J/kg}$, so $\Omega_s = 0.126$: a Pelton wheel.
2. **Speeds.** $c_1 = 0.98\sqrt{2\cdot9.81\cdot500} = 97.1\unit{m/s}$. Choose $u = 0.47\,c_1 = 45.6\unit{m/s}$.
3. **Size.** The wheel diameter at the jet is $2u/\omega = 1.74\unit{m}$. The jet diameter is $\sqrt{4Q/(\pi c_1)} = 162\unit{mm}$.
4. **Work.** $w_t = 45.6\cdot51.4\cdot1.850 = 4342\unit{J/kg}$, which is $88.5\%$ of $gH$.
5. **Power.** $\rho Qw_t = 8.67\unit{MW}$. If $2\%$ is lost to bearings and windage, the shaft gets $8.49\unit{MW}$, or $83\%$ of the $10.2\unit{MW}$ available from the gross head.
6. **What leaves.** $c_{u2} = 1.89\unit{m/s}$, and the total exit speed is $11.9\unit{m/s}$. The water still carries $1.5\%$ of the jet's kinetic energy.

**Low head.** The same hydraulic power $\rho gQH = 9.79\unit{MW}$ with $H = 20\unit{m}$ needs $Q = 50\unit{m^3/s}$. At $187.5$ rpm the specific speed is $2.65$, in the Kaplan range. A Pelton wheel with the shape of the first example would have to turn at only $8.9$ rpm, and would be enormous.

## The draft tube and cavitation

A Pelton wheel must hang above the tail water, and it loses the height of that gap. A reaction turbine avoids this loss. Its runner discharges into a closed, widening pipe, the **draft tube**, which ends below the lower surface. The column of water makes the pressure under the runner lower than atmospheric, so the full height is used. The widening recovers kinetic energy. In the low-head case, a draft tube of diameter $2.8\unit{m}$ at the top carries water at $8.1\unit{m/s}$, a velocity head of $3.4\unit{m}$, or $17\%$ of the net head. If the area grows four times, only $0.2\unit{m}$ leaves with the water.

The low pressure has a price: the water may boil at the back of the blades. As for pumps, tests give the net positive suction head that the runner requires. Divided by $H$ it is the **Thoma number** $\sigma$. Neglecting losses in the draft tube, the runner may stand above the tail water by at most

$$
z_s = \frac{p_0 - p_v}{\rho g} - \sigma H ,
$$

with $p_0$ the atmospheric pressure and $p_v$ the vapour pressure. With cold water the first term is about $10.1\unit{m}$ at sea level. For $H = 20\unit{m}$ and an assumed $\sigma = 0.5$, $z_s = 0.1\unit{m}$. Since $\sigma$ grows with specific speed, fast runners are often set below the tail water.

## Checks, common mistakes and limits

- **Dimensions.** $\rho gQH$ has units $\mathrm{(N/m^3)(m^3/s)\,m} = \mathrm{W}$. In $\Omega_s$, both $\omega\sqrt Q$ and $(gH)^{3/4}$ have units $\mathrm{m^{3/2}/s^{3/2}}$.
- **Limiting case.** For $k = 1$, $\beta_2 = 0$ and $u = c_1/2$ the work is $c_1^2/2$, the whole kinetic energy of the jet.
- **Runaway.** If the generator loses its load, the torque speeds up the wheel. The Pelton torque vanishes at $u = c_1$, about twice normal speed, and rotors must survive this. The jet is deflected at once, while the valve closes slowly, to avoid a large pressure surge in the penstock.
- **Gross and net head.** The efficiency of the turbine refers to net head. Penstock losses are counted separately, never twice.
- **Specific speed is not a speed.** It is a shape number. A Pelton wheel can turn faster than a Kaplan runner, as in the example.
- **One efficiency for every flow.** At part flow a Francis turbine loses efficiency because the water leaves with swirl. Pelton wheels and Kaplan turbines, which adjust nozzle opening and blade angle, keep a flatter curve.

The generator is usually a [synchronous machine](../../electrical-engineering/electrical-machines/synchronous-machines.md), so $n$ can take only certain values fixed by the grid frequency and the number of poles. Turbines that can also run as pumps are the core of pumped storage, one form of [energy storage](../renewable-energy-and-storage/energy-storage.md).
