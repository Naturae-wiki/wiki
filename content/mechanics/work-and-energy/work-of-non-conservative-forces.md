---
id: mechanics/work-and-energy/work-of-non-conservative-forces
title: "Work of non-conservative forces"
summary: "The change in mechanical energy equals the work of non-conservative forces such as friction."
prerequisites: [mechanics/work-and-energy/conservation-of-mechanical-energy, mechanics/newtonian-dynamics/kinetic-friction]
tags: [dynamics, energy, friction]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.2 \"Mechanical Energy and Conservation of Energy\": non-conservative forces and friction."
aliases: [lavoro delle forze non conservative]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A block slides down a ramp and arrives more slowly than energy conservation predicts. A crate pulled up by a winch ends with more mechanical energy than it had. In both cases some force does work that is not recorded by any potential energy: friction in the first, the pull of the rope in the second. Think of the mechanical energy $E = K + U$ as money in a bank account with two pockets. Conservative forces move it from one pocket to the other. **Non-conservative** forces pay in or take out, and the balance changes by exactly the amount they pay.

## The balance

Let a particle of mass $m$ move from $A$ to $B$. Sort the forces on it into two groups:

- [conservative forces](conservative-forces.md), such as gravity and springs, whose total work is $W_\text{c} = -\Delta U$, with $U$ the sum of their [potential energies](potential-energy.md);
- all the others, with total work $W_\text{nc}$: friction, drag, the pull of a rope or a hand.

The [work-energy theorem](work-energy-theorem.md) uses the work of every force:

$$
\Delta K = W_\text{c} + W_\text{nc} = -\Delta U + W_\text{nc} .
$$

Taking $\Delta U$ to the left side,

$$
\Delta E = \Delta(K + U) = W_\text{nc} .
$$

All terms are in joules. With $W_\text{nc} = 0$ the [conservation of mechanical energy](conservation-of-mechanical-energy.md) returns. If $W_\text{nc} < 0$, as for a block sliding on a fixed surface, mechanical energy is removed. If $W_\text{nc} > 0$, as when a winch pulls a crate along, it is supplied, at the expense of some other store such as a battery, fuel or food.

## Friction counts the length of the path

[Kinetic friction](../newtonian-dynamics/kinetic-friction.md) on a surface at rest points against the velocity. In a small step of length $\dd s$ it does the work $-f_k\,\dd s$, where $f_k$ is its magnitude in newtons. If $f_k$ is constant, the total over a path of length $s$ is

$$
W_\text{nc} = -f_k\,s .
$$

What appears is the *length* of the path, not the displacement. Going out and back doubles the loss instead of cancelling it. This is why friction has no potential energy: a function of position returns to the same value when the body does.

Read as a graph, the formula says that $E$ plotted against the distance slid is a line that falls with slope $-f_k$.

## Worked example: down a ramp and across the floor

A $2.0\unit{kg}$ block starts from rest at the top of a ramp $1.5\unit{m}$ high and $3.0\unit{m}$ long, and reaches the bottom at $4.0\unit{m/s}$. How large is the friction force, and how far does the block slide on a level floor of the same material? Assume that it passes from ramp to floor without losing speed at the corner.

**On the ramp.** Take $U = 0$ at the floor.

- At the top $E = mgh = 2.0\cdot9.81\cdot1.5 = 29.4\unit{J}$.
- At the bottom $E = \tfrac12\cdot2.0\cdot4.0^2 = 16.0\unit{J}$.
- So $W_\text{nc} = 16.0 - 29.4 = -13.4\unit{J}$, and $f_k = 13.4/3.0 = 4.5\unit{N}$.

The ramp makes an angle of $30^\circ$, since $\sin\theta = 1.5/3.0$. The normal force is $mg\cos30^\circ = 17.0\unit{N}$, so the friction coefficient is $\mu_k = 4.48/17.0 = 0.263$. Without friction the block would have arrived at $\sqrt{2gh} = 5.4\unit{m/s}$.

**On the floor.** The normal force is now the full weight, $19.6\unit{N}$, and friction rises to $5.2\unit{N}$. The block stops when the remaining $16.0\unit{J}$ are gone, after $16.0/5.17 = 3.1\unit{m}$.

![Top: the ramp and the floor, with the starting and stopping positions of the block. Bottom: energies against the distance slid. The mechanical energy E (solid) falls along two straight lines, with slope −4.5 N on the ramp and −5.2 N on the floor, while U (dashed) turns partly into K (dotted). The shaded part above E is the energy turned into internal energy.](../../../figures/mechanics/work-and-energy/energy-lost-to-friction.svg)

**Check.** On a slope the work of friction is $-\mu_kmg\cos\theta\cdot s$, and $s\cos\theta$ is the horizontal distance covered. So the whole trip costs $\mu_kmg$ times the total horizontal distance $d$, and setting this equal to $mgh$ gives

$$
d = \frac h{\mu_k} = \frac{1.5}{0.263} = 5.7\unit{m} .
$$

Directly, $3.0\cos30^\circ + 3.1 = 5.7\unit{m}$. The mass and the angle have dropped out. As $\mu_k \to 0$ the block never stops, as it should.

## When energy is supplied

A winch pulls a $20\unit{kg}$ crate up the same ramp, from rest, with a rope tension of $160\unit{N}$ along the slope. With $\mu_k = 0.263$ friction is $45\unit{N}$. Both forces are non-conservative, and their works add:

$$
W_\text{nc} = (160 - 45)\cdot3.0 = 345\unit{J} .
$$

The potential energy grows by $20\cdot9.81\cdot1.5 = 294\unit{J}$, so $345 - 294 = 51\unit{J}$ are left as kinetic energy, and the crate reaches the top at $\sqrt{2\cdot51/20} = 2.3\unit{m/s}$. The winch has supplied $160\cdot3.0 = 480\unit{J}$, and all of it can be traced: $294$ to height, $51$ to motion, $135$ to friction.

If the tension were just enough to keep the speed constant, $E$ would still grow through $U$. On a level floor, at constant speed, $W_\text{nc} = 0$ and $E$ stays the same although friction is at work all the time: the pull supplies exactly what friction removes.

## Where the energy goes

Total energy is conserved; it is only the mechanical part that shrinks. The energy taken by friction becomes [internal energy](../../thermodynamics/first-law/internal-energy.md) of the block and the surface, which get slightly warmer. The effect is easy to miss: if all $13.4\unit{J}$ of the example went into the $2.0\unit{kg}$ block, made of iron with a [specific heat](../../thermodynamics/temperature-and-heat/heat-capacity.md) of about $450\unit{J/(kg\,K)}$, it would warm by $0.015\unit{K}$.

[Drag](../newtonian-dynamics/drag-forces.md) works in the same way on the air or water. An $80\unit{kg}$ skydiver falling at a steady $55\unit{m/s}$ has constant $K$, while $U$ drops by $mgv = 43\unit{kJ}$ every second. All of it goes into the air, first as swirling motion and then as internal energy, except for a small share that warms the skydiver.

Including internal energy in the account leads to the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md). The way back is restricted. No engine working in a cycle can turn heat drawn from a single source entirely into work with no other effect, which is the [Kelvin-Planck statement](../../thermodynamics/second-law/kelvin-planck-statement.md) of the second law.

## When both surfaces move

Let two bodies slide on each other with velocities $\vec v_1$ and $\vec v_2$. Friction on the first is $\vec f$, against its relative velocity $\vec v_\text{rel} = \vec v_1 - \vec v_2$, and on the second $-\vec f$. The total power of the pair is

$$
\vec f\cdot\vec v_1 - \vec f\cdot\vec v_2 = \vec f\cdot\vec v_\text{rel} = -f_k\,|\vec v_\text{rel}| ,
$$

so the total work is $-f_k\,s_\text{rel}$, where $s_\text{rel}$ is the distance slid by one surface over the other. It is negative whenever there is sliding, and it has the same value in every inertial frame. The two separate works do not share these properties: a box slipping on the bed of an accelerating truck is pushed forward, and friction does positive work on it.

## Common mistakes

- **Counting a force twice.** Gravity belongs in $\Delta U$ or among the works, never in both. $W_\text{nc}$ contains only forces without a potential energy in the balance.
- **Taking non-conservative to mean "loses energy".** Motors and hands add it, and the magnetic force on a moving charge does no work at all.
- **Multiplying friction by the displacement.** On a curved or repeated path use the length actually slid.
- **Using $\mu_kmg$ on a slope.** The normal force there is smaller.
- **Applying the particle formula to a body with an engine or muscles.** A car speeds up through friction from the road, but its energy comes from the fuel. Inside such a body other energies change, and they must be included.

## Connections

This page completes the energy balance begun with the work-energy theorem. It is the working tool for [simple machines](simple-machines.md) with friction, for the [damped oscillator](../oscillations/damped-oscillator.md), whose energy drains away at the rate of the drag power, and for [inelastic collisions](../newtonian-dynamics/inelastic-collisions.md), where the internal forces take kinetic energy from the pair.
