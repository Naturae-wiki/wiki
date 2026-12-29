---
id: energy-engineering/fluid-machinery/pumps-and-cavitation
title: "Pumps and cavitation"
summary: "Pump and system curves, efficiency, affinity laws, and the suction head needed to avoid cavitation."
prerequisites: [energy-engineering/fluid-machinery/euler-turbomachine-equation, energy-engineering/fluid-machinery/pressure-losses-in-pipes]
tags: [pumps, cavitation, npsh, affinity-laws]
aliases: ["pompe centrifughe", "cavitazione", "curva caratteristica della pompa"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Net positive suction head"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Net_positive_suction_head
    license: CC-BY-SA-4.0
    note: "Checked, suction part only: NPSH available and required, 3% head-drop criterion, required value rises with flow, need for a margin, bubble damage. Pump curves and affinity laws not covered."
---

A centrifugal pump does not deliver a fixed flow rate. It offers a certain energy to each kilogram of liquid, and that offer shrinks as more liquid passes. The pipework asks for energy too, and its demand grows with the flow. The installation settles where offer and demand agree. Choosing a pump means placing that meeting point where the machine works well. A second condition concerns the inlet: if the pressure there falls too low, the liquid boils locally, and the collapse of the bubbles can damage the impeller.

## Head, power and efficiency

The **head** $H$ of a pump, in metres, is the mechanical energy it gives to the liquid per unit weight. Between the suction flange (s) and the discharge flange (d),

$$
H = \frac{p_d - p_s}{\rho g} + \frac{V_d^2 - V_s^2}{2g} + z_d - z_s ,
$$

with $p$ the pressure (in $\mathrm{Pa}$), $V$ the mean velocity (in $\mathrm{m/s}$), $z$ the height (in $\mathrm{m}$), $\rho$ the density (in $\mathrm{kg/m^3}$) and $g$ the acceleration of gravity. A weight $\rho gQ$ passes each second, where $Q$ is the volume flow rate (in $\mathrm{m^3/s}$). The liquid therefore receives the **hydraulic power** $\rho gQH$. If the shaft absorbs the power $P$, the **efficiency** is

$$
\eta = \frac{\rho gQH}{P} .
$$

The [Euler turbomachine equation](euler-turbomachine-equation.md) predicts, for backward-curved blades and no swirl at the inlet, an ideal head that falls linearly with $Q$. The measured curve lies lower. Slip reduces the work, friction takes a part that grows roughly as $Q^2$, and away from the design flow the liquid meets the blades at the wrong angle. Manufacturers therefore measure $H(Q)$ and $\eta(Q)$. The efficiency is zero at $Q = 0$, where the shaft still absorbs power but no liquid is delivered. It rises to a maximum at the **best efficiency point** and then falls.

## System curve and operating point

Suppose the pump lifts liquid between two open tanks whose surfaces differ in height by $H_\text{st}$, the **static lift**. Both surfaces are at atmospheric pressure and almost at rest. The energy balance from one to the other leaves the lift and the [pressure losses in the pipes](pressure-losses-in-pipes.md):

$$
H_\text{sys}(Q) = H_\text{st} + h_\text{loss}(Q) \approx H_\text{st} + kQ^2 .
$$

The second form assumes turbulent flow with a nearly constant friction factor. In steady operation the head supplied equals the head required, so the **operating point** is the intersection of the two curves.

It is stable when the pump curve falls and the system curve rises. If the flow becomes slightly too large, the pipe requires more head than the pump supplies, and the liquid slows down. If the flow becomes too small, the surplus head accelerates it.

![Top: head against flow rate for a pump at two speeds and for the system it feeds. Dots mark the operating points. Cutting the speed by a tenth lowers the flow from 12.0 to 8.7 litres per second. Bottom: efficiency at 2900 rpm, with the best efficiency point at 13 litres per second.](../../../figures/energy-engineering/fluid-machinery/pump-and-system-curves.svg)

## Affinity laws

What happens if the same pump turns at another speed $n$? Look at the velocity triangles. Blade speeds are proportional to $n$. If the flow rate is also changed in proportion to $n$, the meridional velocities scale in the same way, and every triangle keeps its shape. Then:

1. $Q$ is a velocity times a fixed area, so $Q \propto n$.
2. $H$ is a product of two velocities divided by $g$, so $H \propto n^2$. The losses also scale in this way as long as friction coefficients do not change.
3. $P = \rho gQH/\eta$, so $P \propto n^3$ when $\eta$ stays the same.

$$
\frac{Q'}{Q} = \frac{n'}{n}, \qquad \frac{H'}{H} = \left(\frac{n'}{n}\right)^2, \qquad \frac{P'}{P} = \left(\frac{n'}{n}\right)^3 .
$$

These **affinity laws** connect corresponding points of two pump curves. They do not directly connect two operating points, which also depend on the system. If the curve at speed $n$ is $H = H_0 - aQ^2$, put $Q = Q'/s$ and $H = H'/s^2$ with $s = n'/n$. The result is $H' = s^2H_0 - aQ'^2$: the curve shifts downwards.

## Cavitation and suction head

Liquid boils when its pressure falls to the vapour pressure $p_v$, which depends on temperature (see [phase diagrams](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md)). In a pump the lowest pressure is usually just inside the impeller inlet, where the liquid accelerates around the blade edges before it has gained much energy. Vapour bubbles form there, travel into regions of higher pressure and collapse abruptly. This is **cavitation**. It brings noise, vibration, loss of head and, in time, pitting of the metal.

The margin at the inlet is measured by the **net positive suction head**, the total head at the suction flange above the vapour pressure, with heights measured from the impeller inlet:

$$
\mathrm{NPSH_A} = \frac{p_s}{\rho g} + \frac{V_s^2}{2g} - \frac{p_v}{\rho g} .
$$

The index A stands for available. To express it with known data, write the energy balance from the surface of the supply tank (pressure $p_0$, velocity almost zero) to the flange, which lies a height $z_s$ above that surface. With $h_s$ the head loss in the suction pipe,

$$
\frac{p_0}{\rho g} = \frac{p_s}{\rho g} + \frac{V_s^2}{2g} + z_s + h_s
\quad\Rightarrow\quad
\mathrm{NPSH_A} = \frac{p_0 - p_v}{\rho g} - z_s - h_s .
$$

The pump needs a certain amount, the **required** value $\mathrm{NPSH_R}$, to cover the pressure drop between flange and blade. It is found by test and generally increases with flow rate. The condition is $\mathrm{NPSH_A} > \mathrm{NPSH_R}$, with a margin. The margin is needed because the required value is commonly defined by a $3\%$ loss of head, a state in which some cavitation is already present.

## Worked example

Water at $20\,^\circ\mathrm{C}$ ($\rho = 998\unit{kg/m^3}$, $p_v = 2.34\unit{kPa}$) is raised by $H_\text{st} = 20\unit{m}$ through the pipe studied in [pressure losses in pipes](pressure-losses-in-pipes.md), which loses $5.17\unit{m}$ at $12\unit{L/s}$. With $Q$ in $\mathrm{L/s}$, $k = 5.17/12^2 = 0.0359$. The assumed pump curve at $2900$ rpm is $H = 33 - 0.054\,Q^2$ in metres, and the assumed efficiency is $\eta = 0.72\,[1 - (Q-13)^2/13^2]$.

1. **Operating point.** $33 - 0.054\,Q^2 = 20 + 0.0359\,Q^2$ gives $Q = 12.0\unit{L/s}$ and $H = 25.2\unit{m}$.
2. **Power.** $\rho gQH = 2.97\unit{kW}$. With $\eta = 0.716$ the shaft needs $P = 4.14\unit{kW}$.
3. **Speed reduced to $2610$ rpm** ($s = 0.9$). The curve becomes $H = 26.73 - 0.054\,Q^2$, and the new point is $Q = 8.65\unit{L/s}$, $H = 22.7\unit{m}$. The corresponding flow at full speed is $8.65/0.9 = 9.61\unit{L/s}$, where $\eta = 0.671$. Hence $P = 2.86\unit{kW}$.
4. **The same flow by throttling.** At $2900$ rpm and $8.65\unit{L/s}$ the pump gives $29.0\unit{m}$ with $\eta = 0.639$, so $P = 3.84\unit{kW}$. A valve must waste $6.3\unit{m}$ of head. Slowing the pump needs $25\%$ less shaft power.
5. **Suction.** The pump sits $z_s = 3.0\unit{m}$ above the lower tank, open to the air at $101.3\unit{kPa}$, and the suction pipe accounts for $1.2\unit{m}$ of the loss. Then $\mathrm{NPSH_A} = 10.1 - 3.0 - 1.2 = 5.9\unit{m}$. If the pump requires $3.5\unit{m}$, there is a margin of $2.4\unit{m}$.
6. **Hot water.** At $80\,^\circ\mathrm{C}$, $p_v = 47.4\unit{kPa}$ and $\rho = 972\unit{kg/m^3}$. With the same losses $\mathrm{NPSH_A}$ is only $5.65 - 4.20 = 1.45\unit{m}$, and the pump cavitates.

## Checks, mistakes and limits

- **Limiting case.** Without static lift and with $H_\text{sys} = kQ^2$, the operating points at two speeds do correspond, and the flow scales exactly with $n$. With the lift of the example, a speed of $90\%$ gives only $72\%$ of the flow.
- **Suction lift has a ceiling.** Even with no losses and $\mathrm{NPSH_R} = 0$, cold water at normal atmospheric pressure cannot be drawn up more than about $10.1\unit{m}$. The atmosphere pushes the water up; the pump only lowers the pressure above it.
- **Absolute pressures.** $p_0$ and $p_v$ in the suction formula must both be absolute, not gauge values.
- **Where to put a valve.** A throttling valve belongs on the discharge side. On the suction side it increases $h_s$ and lowers $\mathrm{NPSH_A}$.
- **Bubbles are vapour.** Air that enters through a leak also disturbs a pump, but it does not condense and collapse in the same way.

The affinity laws are approximate: friction factors change slightly with the Reynolds number, and very viscous liquids depart from them clearly. They say nothing about cavitation unless the inlet pressure is scaled too. This page concerns rotodynamic pumps. Positive displacement pumps, such as gear and piston pumps, trap a volume in each turn, so their flow depends mostly on speed and little on pressure.

Cavitation also limits how high the runners of [hydraulic turbines](hydraulic-turbines.md) may be placed above the tail water. In the [Rankine cycle](../thermal-power-and-refrigeration/rankine-cycle.md) the feed pump draws water close to saturation, where $p_0 \approx p_v$, so the necessary suction head comes largely from placing the vessel above the pump.
