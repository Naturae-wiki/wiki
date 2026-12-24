---
id: mechanics/newtonian-dynamics/variable-mass-systems
title: "Variable-mass systems"
summary: "Newton's second law for bodies that gain or lose mass, such as conveyor belts and falling chains."
prerequisites: [mechanics/newtonian-dynamics/conservation-of-momentum]
tags: [dynamics, momentum]
aliases: [sistemi a massa variabile]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Sand pours into a moving railway wagon, and the wagon slows down although nothing seems to pull it back. A rocket throws gas behind it and speeds up. In both cases the body we follow gains or loses matter, and $\vec F = m\vec a$, written for a fixed set of particles, cannot be applied without thought. The cure is always the same: **follow a fixed collection of matter for a short time, including the piece that joins or leaves, and balance its momentum**. The picture to keep in mind is a stream of tiny collisions. Each grain that lands on the body is a small [inelastic collision](inelastic-collisions.md), and each grain thrown off is a small explosion.

## The general equation

At time $t$ the body has mass $m$, in $\mathrm{kg}$, and velocity $\vec v$, in $\mathrm{m/s}$. In the next interval $\dd t$ it takes on a mass $\dd m$ that was moving with velocity $\vec u$ just before joining. The system "body plus $\dd m$" contains the same matter at both instants, so the impulse–momentum theorem holds for it. Its momentum is

- before: $m\vec v + \dd m\,\vec u$;
- after: $(m + \dd m)(\vec v + \dd\vec v)$.

With $\vec F^\text{ext}$ the external force on it, in newtons,

$$
(m + \dd m)(\vec v + \dd\vec v) - m\vec v - \dd m\,\vec u = \vec F^\text{ext}\,\dd t .
$$

Expand the product: $m\vec v$ cancels, and $\dd m\,\dd\vec v$ is of second order, so that it disappears in the limit. Dividing by $\dd t$,

$$
m\,\frac{\dd\vec v}{\dd t} = \vec F^\text{ext} + (\vec u - \vec v)\,\frac{\dd m}{\dd t} .
$$

The last term is the force that the arriving matter exerts on the body, and $\vec u - \vec v$ is its velocity *relative to the body*. The equation also holds when mass is lost. Then $\dd m < 0$, and $\vec u$ is the velocity of the matter just after it leaves. In that case the term is called **thrust**.

**Checks.** A velocity times $\mathrm{kg/s}$ is $\mathrm{kg\,m/s^2}$, a force. With $\dd m/\dd t = 0$, Newton's second law returns.

## Why not simply use d(mv)/dt?

It is tempting to write $\vec F^\text{ext} = \dd(m\vec v)/\dd t = m\,\dd\vec v/\dd t + \vec v\,\dd m/\dd t$. Compare this with the general equation: the two agree only if $\vec u = \vec 0$, that is, if the matter joins from rest or is left at rest. The formula cannot be a general law, because it contains $\vec v$ itself. An observer in another inertial frame measures a different $\vec v$ but the same force and the same acceleration. The general equation passes this test, since $\vec u - \vec v$ is the same for all [inertial observers](../kinematics/galilean-transformations.md).

The [law](newtons-laws.md) $\vec F^\text{ext} = \dd\vec P/\dd t$ is not at fault. It holds for a system that always contains the same matter, and the body alone is not one.

## Worked example: loading and leaking wagons

A wagon of mass $m_0 = 20\,000\unit{kg}$ rolls without friction at $v_0 = 5.0\unit{m/s}$.

**Loading.** Sand falls vertically into it at $\dot m = 500\unit{kg/s}$. The sand has no horizontal velocity, $u = 0$, so

$$
m\,\frac{\dd v}{\dd t} = -v\,\frac{\dd m}{\dd t} \quad\Rightarrow\quad \frac{\dd(mv)}{\dd t} = 0 \quad\Rightarrow\quad v = \frac{m_0v_0}{m_0 + \dot m\,t} .
$$

After $20\unit{s}$ the mass is $30\,000\unit{kg}$ and $v = 3.33\unit{m/s}$. The first sand pushes back with $\dot m v_0 = 2500\unit{N}$. The kinetic energy has dropped from $250$ to $167\unit{kJ}$. The missing $83\unit{kJ}$ became heat as the sand rubbed against the wagon until it moved with it.

**Leaking.** Now sand drops out through a hole in the floor at the same rate. At the moment it leaves, it moves with the wagon: $u = v$. The last term is zero, and **the wagon keeps its speed of $5.0\unit{m/s}$**. Taking $mv$ constant would predict $10\unit{m/s}$ after $20\unit{s}$. That is wrong, because the falling sand carries its own share of the momentum away.

![Speed of a wagon, initially 20 t at 5 m/s, that gains or loses 500 kg of sand per second. Loading (solid): the sand must be brought up to speed and the wagon slows to 3.3 m/s. Leaking (dashed): the sand leaves with the wagon's own velocity and the speed does not change. Assuming that the wagon's mv is constant while it leaks (dotted) would wrongly give 10 m/s.](../../../figures/mechanics/newtonian-dynamics/wagon-loading-leaking.svg)

## Conveyor belt

Sand falls at rate $\dot m$ onto a horizontal belt that a motor keeps at constant speed $v$. Here $\dd v/\dd t = 0$ and $u = 0$, so the motor must supply the force

$$
F = \dot m\,v , \qquad \text{with power}\qquad Fv = \dot m v^2 .
$$

The sand gains kinetic energy at the rate $\frac12\dot m v^2$, only half of the power. The other half is always lost to friction, however rough the belt. To see why, let a grain of mass $\delta m$ be dragged up to speed with acceleration $a$. This takes a time $v/a$, in which the belt moves $v^2/a$ and the grain $v^2/2a$. The grain slips by the difference, $v^2/2a$, against a friction force $\delta m\,a$, and the heat is $\frac12\delta m\,v^2$: the acceleration has cancelled.

With $\dot m = 50\unit{kg/s}$ and $v = 2.0\unit{m/s}$ the force is $100\unit{N}$ and the power $200\unit{W}$, of which $100\unit{W}$ heats the sand and the belt.

## Chains

**Lifting.** A limp chain with mass per unit length $\lambda$, in $\mathrm{kg/m}$, lies in a heap, and one end is pulled straight up at constant speed $v$. When a length $y$ hangs, the weight is $\lambda yg$, and mass joins from rest at the rate $\lambda v$. The general equation with zero acceleration gives the pulling force

$$
F = \lambda gy + \lambda v^2 .
$$

**Falling.** Hold a chain so that its lower end just touches a scale, and let go. After it has dropped by $y$, a length $y$ rests on the scale with weight $\lambda gy$. The links still in the air fall freely and arrive with $v^2 = 2gy$. Mass lands at the rate $\lambda v$ and loses its velocity $v$, which adds a force $\lambda v^2 = 2\lambda gy$. The total is

$$
F = \lambda gy + 2\lambda gy = 3\lambda gy ,
$$

three times the weight already on the scale. As the last link of a chain of length $L$ lands, the scale shows three times the weight of the whole chain, then falls back to $\lambda gL$.

Both results treat the links as stopping or starting in perfectly inelastic collisions. Real chains can deviate somewhat, because neighbouring links also push on one another.

## Rockets

A rocket loses mass, $\dd m/\dd t < 0$, and its gas leaves backwards with speed $v_\text{ex}$ relative to it, so $u - v = -v_\text{ex}$. The thrust is

$$
(u - v)\,\frac{\dd m}{\dd t} = v_\text{ex}\left|\frac{\dd m}{\dd t}\right| ,
$$

directed forwards. Integrating the equation of motion gives the [rocket equation](rocket-equation.md).

## Common mistakes

- **Writing $F = \dd(mv)/\dd t$ for the body alone.** It fails for the leaking wagon and for the rocket.
- **"Losing mass makes a body speed up."** Only if the mass is thrown backwards relative to the body.
- **Mixing up $\vec u$ and $\vec u - \vec v$.** The first is measured in the laboratory, the second from the body. The exhaust speed of a rocket is of the second kind.
- **Using energy conservation.** Sand and chains come up to speed inelastically, and mechanical energy is lost.

## Connections

This page extends [conservation of momentum](conservation-of-momentum.md) and [systems of particles](systems-of-particles.md) to bodies that exchange matter. The main application is the [rocket equation](rocket-equation.md). The motor's balance uses [power](../work-and-energy/power.md).
