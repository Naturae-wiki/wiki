---
id: structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils
title: "Seepage through soils"
summary: "Darcy's law, permeability, flow nets, uplift and piping under a dam."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress, differential-equations/partial-differential-equations/laplace-and-poisson-equations]
tags: [soil-mechanics, darcy-law, permeability, flow-net, piping]
aliases: [filtrazione nei terreni, legge di Darcy, rete di flusso, sifonamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "A semi-implicit double-point Material Point Method for both free-surface flow and seepage in deformable porous media"
    author: "Mian Xie, Pedro Navas, Susana López-Querol"
    url: https://arxiv.org/abs/2608.00578
    license: CC-BY-4.0
    note: "Checked eq. 15 and section 3.1: linear Darcy drag n²ρg/k times relative velocity, equivalent to n times pore velocity = k i, and the extra non-linear term needed at high velocity."
---

A concrete dam on sand can hold back a lake, yet water still passes. It enters the river bed upstream, creeps between the grains under the dam and comes up on the other side. This **seepage** matters for three reasons. The lake loses water. The water under the dam is under pressure and pushes the dam upwards. And where it emerges, it pulls on the grains, and if it pulls hard enough it carries them away. One picture answers all three questions: the map of the energy of the water as it is gradually used up along the way.

## Hydraulic head and Darcy's law

Water in soil moves so slowly that its kinetic energy is negligible. Its energy per unit weight is then the **hydraulic head**

$$
h = z + \frac{u}{\gamma_w} ,
$$

in $\mathrm{m}$, where $z$ is the height above a chosen level, $u$ the pore pressure and $\gamma_w = 9.81\unit{kN/m^3}$ the unit weight of water. It is the level to which water would rise in a thin open pipe ending at that point. Water flows from high $h$ to low $h$, not simply from high to low pressure: in a still lake the pressure grows with depth, but $h$ is uniform and nothing moves.

If the head drops by $\Delta h$ over a length $L$ of soil, the **hydraulic gradient** is $i = \Delta h/L$. **Darcy's law** states that the flow is proportional to it:

$$
v = k\,i, \qquad Q = k\,i\,A ,
$$

where $Q$ is the volume of water per second ($\mathrm{m^3/s}$), $A$ the **whole** cross-section, grains included, and $v = Q/A$ the **discharge velocity**. The constant $k$ is the **hydraulic conductivity**, which soil engineers often call **permeability**. It is a velocity, in $\mathrm{m/s}$. In space, $\vec v = -k\,\nabla h$, with the minus sign because water moves down the head.

Water passes only through the pores, which occupy a fraction $n$ of the section, the [porosity](soil-phase-relations.md). Its average forward speed in them, the **seepage velocity**, is larger: $v_s = v/n$.

Conductivity varies enormously. Typical orders of magnitude are $10^{-2}\unit{m/s}$ and above for clean gravel, $10^{-5}$ to $10^{-3}\unit{m/s}$ for sands and below $10^{-9}\unit{m/s}$ for many clays. The reason is the size of the pores. In [slow viscous flow in a tube](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md) the mean speed for a given gradient grows with the square of the diameter, and pores follow roughly the same rule.

## From Darcy's law to Laplace's equation

Consider steady plane flow in the $x$, $z$ plane through saturated soil that does not deform. In a small rectangle of sides $\dd x$ and $\dd z$, and unit thickness, as much water must leave as enters. The net outflow through the two vertical sides is $(\partial v_x/\partial x)\,\dd x\,\dd z$, and through the other two $(\partial v_z/\partial z)\,\dd z\,\dd x$. Their sum must vanish:

$$
\frac{\partial v_x}{\partial x} + \frac{\partial v_z}{\partial z} = 0 .
$$

Insert $v_x = -k\,\partial h/\partial x$ and $v_z = -k\,\partial h/\partial z$. If the soil is uniform and has the same $k$ in all directions, $k$ cancels and

$$
\frac{\partial^2 h}{\partial x^2} + \frac{\partial^2 h}{\partial z^2} = 0 .
$$

This is [Laplace's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). When the boundaries are fixed and carry given heads or are impervious, the pattern of heads depends on the geometry and not on $k$: sand and clay under the same dam have the same $h$ and very different discharges.

## Flow nets

The solution can be drawn as a **flow net**, made of two families of curves. **Equipotentials** join points of equal head. **Flow lines** follow the water. Since $\vec v$ is along $-\nabla h$, the two families cross at right angles.

Draw equipotentials with equal drops of head between them, $N_d$ drops in all, and flow lines that divide the flow into $N_f$ equal channels. Choose the spacing so that each cell is a "curved square", about as long as it is wide. If the total head lost is $H$, a cell of length $a$ and width $a$ has gradient $(H/N_d)/a$. Per metre of dam, its channel carries

$$
\Delta q = k\,\frac{H/N_d}{a}\,a = \frac{kH}{N_d} .
$$

The size $a$ cancels, so all the cells carry the same flow, whether large or small. With $N_f$ channels the discharge per metre of dam is

$$
q = k\,H\,\frac{N_f}{N_d} .
$$

![Top: flow net under a dam with a flat base 13 m wide, on 8 m of sand above impervious rock. Solid lines with arrows are flow lines, dashed lines are equipotentials, each 0.5 m of head below the previous one. Bottom: the uplift head on the base in the same solution, compared with a straight line (dotted).](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/flow-net-under-dam.svg)

**Worked example.** The dam in the figure has a base $B = 13\unit{m}$ wide, resting on the surface of $8\unit{m}$ of sand with $k = 2\times10^{-5}\unit{m/s}$. The water stands $H = 5\unit{m}$ deep upstream, and at ground level downstream. The net has $N_f = 4$ channels and $N_d = 10$ drops of $0.5\unit{m}$, so

$$
q = 2\times10^{-5} \times 5 \times \frac{4}{10} = 4.0\times10^{-5}\unit{m^2/s} ,
$$

which is $3.5\unit{m^3}$ per day for each metre of dam. The exact solution, from which the figure is drawn, has $0.399$ in place of $4/10$.

## Uplift and piping under the dam

**Uplift.** Measure $z$ from the ground. On the base $z = 0$, so $u = \gamma_w h$. The head falls from $5\unit{m}$ at the upstream edge to $0$ at the downstream edge, and is $2.5\unit{m}$ in the middle. By symmetry its average is $H/2$, and the upward force per metre of dam is

$$
U = \gamma_w\,\frac{H}{2}\,B = 9.81 \times 2.5 \times 13 = 319\unit{kN/m} .
$$

This force acts against the weight of the dam and reduces the friction that keeps it from sliding.

**Exit gradient.** Flowing water exerts on the soil a **seepage force** $i\gamma_w$ per unit volume, in the direction of flow. Where water rises vertically to the surface, the [effective stress](effective-stress.md) vanishes when $i$ reaches the critical gradient $i_c = \gamma'/\gamma_w$, with $\gamma'$ the buoyant unit weight. The **factor of safety** compares this with the gradient at the exit:

$$
F = \frac{i_c}{i_E} .
$$

In the figure the equipotentials crowd together at the downstream edge. In the ideal solution the gradient there is infinite, so a flat base alone is not safe on sand. The remedy is a **cutoff**, a vertical wall going down from the edge. For one thin wall of depth $d$ in a very deep layer, with a head difference $H$ and no dam base, Laplace's equation has an exact solution. On the downstream face of the wall the head at depth $y$ is

$$
h = \frac{H}{\pi}\arcsin\frac{y}{d} ,
$$

which is $0$ at the surface and $H/2$ at the tip. Its slope at $y = 0$ is the exit gradient, $i_E = H/(\pi d)$. If a base of width $B$ stands upstream of the wall, the path is longer and the gradient smaller:

$$
i_E = \frac{H}{\pi d\sqrt{\lambda}}, \qquad \lambda = \frac{1 + \sqrt{1 + (B/d)^2}}{2} .
$$

For our dam with $d = 3\unit{m}$, $\lambda = 2.72$ and $i_E = 0.32$. For sand with $\gamma' = 10.2\unit{kN/m^3}$, $i_c = 1.04$, and this gives $F = 3.2$. The formula assumes a very deep layer. Solving the same problem with rock at $8\unit{m}$ gives $i_E = 0.28$, so here it errs on the safe side.

If $F$ is too low, grains are lifted at the exit. This shortens the path of the water, the gradient rises, and erosion works its way back towards the lake as a growing channel. This is **piping**, and it can destroy a dam. Designers demand values of $F$ well above 1, because a thin layer or crack that nobody noticed can concentrate the flow.

## Checks, mistakes and limits

**Dimensions.** In $q = kHN_f/N_d$ the units are $\mathrm{(m/s)\times m = m^2/s}$, a volume per second per metre of dam.

**Limiting cases.** With $B = 0$, $\lambda = 1$ and the single wall is recovered. As $d \to 0$, $i_E \to \infty$, as for the flat base.

Mistakes to avoid:

- **Using $v$ as the speed of the water.** A dissolved substance carried along without delay travels at $v/n$, which is faster.
- **Confusing head and pressure.** In a net, find $h$ first, then $u = \gamma_w(h - z)$, remembering that $z$ is negative below the ground.
- **Expecting a less permeable soil to reduce uplift.** In a uniform soil it reduces $q$, but not $h$.

Darcy's law is linear because the flow in the pores is slow and viscous. In coarse gravel and rockfill, inertia adds a term that grows with the square of the velocity. Many natural deposits conduct better horizontally than vertically, and then the coordinates must be rescaled before drawing squares. Inside an earth dam the top flow line is itself unknown.

When a load squeezes the skeleton, the water content changes in time and the balance above gains a new term: that leads to the [consolidation of clay](consolidation-of-clay.md). Seepage also lowers the strength available on a slope, as in [earth pressure and slope stability](earth-pressure-and-slope-stability.md).
