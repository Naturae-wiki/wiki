---
id: mechanics/work-and-energy/power
title: "Power"
summary: "The rate of doing work, P = F . v, and its units."
prerequisites: [mechanics/work-and-energy/work]
tags: [dynamics, energy, power]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Power\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.1 \"Work, Power, and the Work–Energy Theorem\": power and its units."
aliases: [potenza]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Walk up a flight of stairs or run up it: the work done against gravity is the same, but the run leaves you out of breath. What differs is how fast the energy is delivered. **Power** is the rate at which work is done or, more generally, at which energy is transferred or converted. The picture to keep in mind is a tap: energy is the water in the bucket, power is the flow. A small flow left running fills a large bucket, and a powerful machine is one that can fill it quickly. This page defines power, connects it to force and velocity, and uses it to find out what limits the top speed of a car.

## Definition and units

If a force or a machine does work $W$, in joules, during a time $\Delta t$, in seconds, its **average power** is $P_\text{avg} = W/\Delta t$. The **instantaneous power** is the limit for a short interval,

$$
P = \frac{\dd W}{\dd t} .
$$

The SI unit is the **watt**, $1\unit{W} = 1\unit{J/s} = 1\unit{kg\,m^2/s^3}$, with dimensions $[M][L]^2[T]^{-3}$. An older unit still used for engines is the mechanical horsepower, $1\unit{hp} \approx 746\unit{W}$. Power is a scalar. It is positive when the force gives energy to the body and negative when it takes energy away, as brakes do.

Turned round, the definition gives the energy delivered between two times, the area under the graph of $P(t)$:

$$
W = \int_{t_1}^{t_2}P\,\dd t .
$$

This is why electricity is billed in **kilowatt-hours**. A kilowatt-hour is an energy, not a power: $1\unit{kWh} = 1000\unit{W}\cdot3600\unit{s} = 3.6\unit{MJ}$.

## Power of a force

In a short time $\dd t$ the point where a force $\vec F$ is applied moves by $\dd\vec r = \vec v\,\dd t$, and the force does the work $\dd W = \vec F\cdot\dd\vec r$. Dividing by $\dd t$,

$$
P = \vec F\cdot\vec v = Fv\cos\theta ,
$$

where $\vec v$ is the velocity of that point and $\theta$ the angle between force and velocity. Only the component of the force along the motion delivers power. The force that keeps a body in uniform circular motion delivers none.

Two consequences are worth keeping in mind.

**The net force.** By the [work-energy theorem](work-energy-theorem.md), the total power of all the forces on a particle is the rate of change of its kinetic energy $K$. Here is the direct proof, with $K = \tfrac12m\,\vec v\cdot\vec v$ and Newton's second law:

$$
\frac{\dd K}{\dd t} = m\,\vec v\cdot\frac{\dd\vec v}{\dd t} = \vec F_\text{net}\cdot\vec v = P_\text{net} .
$$

At constant speed the powers of all the forces add up to zero.

**Rotation.** Let a force $F$ push tangentially at distance $r$ from an axis. The point moves at speed $\omega r$, where $\omega$ is the angular velocity in $\mathrm{rad/s}$, so $P = F\omega r = \tau\omega$, with $\tau = Fr$ the [torque](../angular-momentum/torque.md). A shaft that carries $60\unit{kW}$ at $3000$ turns per minute, that is $\omega = 314\unit{rad/s}$, transmits a torque of $191\unit{N\,m}$.

## Large force or high speed, not both

A given power can be spent as a large force at low speed or as a small force at high speed, because $F = P/v$. This is why low gears are used for climbing: the engine power stays the same, the wheels turn more slowly, and the driving force grows. The same trade is found in every [simple machine](simple-machines.md).

Suppose that a vehicle starts from rest and all its power $P$, held constant, goes into kinetic energy. Then $\tfrac12mv^2 = Pt$, and

$$
v = \sqrt{\frac{2Pt}{m}} .
$$

The speed grows quickly at first and ever more slowly later. With $m = 1700\unit{kg}$ and $P = 60\unit{kW}$, reaching $25\unit{m/s}$ takes $8.9\unit{s}$. Reaching twice that speed would take four times as long, even with no resistance.

**Where the model fails.** At very low speed $P/v$ becomes enormous, which cannot be true. There the force is limited by the grip of the tyres, or by the torque of the engine, and the power delivered is less than the maximum.

## Worked example: what sets the top speed

A van of mass $1700\unit{kg}$ has $60\unit{kW}$ available at its wheels. It meets a constant [rolling resistance](../newtonian-dynamics/rolling-resistance.md) of $200\unit{N}$ and an [air drag](../newtonian-dynamics/drag-forces.md) of $0.48\,v^2$, in newtons with $v$ in metres per second. To keep a steady speed the driving force must balance the total resistance, so the power needed is

$$
P(v) = (200 + 0.48\,v^2)\,v = 200\,v + 0.48\,v^3 .
$$

![Left: the largest driving force the van can exert, the power divided by the speed (solid), and the resisting force (dashed). They meet at 47 m/s, the top speed. Right: the power needed to hold each speed, split into rolling resistance and air drag, with the 60 kW available (dashed line). The marked values are 12.5 kW at 25 m/s and 27.6 kW at 35 m/s.](../../../figures/mechanics/work-and-energy/car-power-and-top-speed.svg)

- **At $25\unit{m/s}$** ($90\unit{km/h}$) the resistance is $500\unit{N}$ and the power $12.5\unit{kW}$, of which $5.0$ go to the tyres and $7.5$ to the air.
- **At $35\unit{m/s}$** ($126\unit{km/h}$) the resistance is $788\unit{N}$ and the power $27.6\unit{kW}$. The speed is $1.4$ times higher, the power $2.2$ times.
- **Top speed.** All the power is used when $200\,v + 0.48\,v^3 = 60\,000$. Solved numerically, this gives $v = 47\unit{m/s}$, or $170\unit{km/h}$. In the left panel it is the point where the two forces cross.
- **Reserve.** At $25\unit{m/s}$ there remain $47.5\unit{kW}$. They can provide an extra force of $47\,500/25 = 1900\unit{N}$, hence an acceleration of $1.1\unit{m/s^2}$.

**The cube law.** At high speed the $v^3$ term dominates, so the top speed grows only as the cube root of the power. Twice the engine, $120\unit{kW}$, gives $61\unit{m/s}$: a gain of $29\,\%$, close to the $26\,\%$ expected from $\sqrt[3]2 = 1.26$.

**Energy per kilometre.** This is a different question. Over a distance $d$ the energy is force times distance, so what counts is the resisting *force*: $0.50\unit{MJ}$ per kilometre at $25\unit{m/s}$, and $0.79\unit{MJ}$ at $35\unit{m/s}$. The faster trip needs $2.2$ times the power but only $1.6$ times the energy, because it is over sooner.

## People and efficiency

A $70\unit{kg}$ person climbs $3.0\unit{m}$ of stairs in $4.0\unit{s}$. The mechanical power is

$$
P = \frac{mgh}{t} = \frac{70\cdot9.81\cdot3.0}{4.0} = 515\unit{W} ,
$$

more than most people can keep up for long. The body spends much more than this. The **efficiency** of a machine, or of a muscle, is the ratio of the useful power it delivers to the power it receives:

$$
\eta = \frac{P_\text{out}}{P_\text{in}} \le 1 .
$$

For muscles it is about $25\,\%$, so the climber uses chemical energy at some $2\unit{kW}$, and three quarters of it becomes heat. Large electric motors exceed $90\,\%$, while car engines turn roughly $20$ to $40\,\%$ of the fuel's energy into work. For a chain of devices the efficiencies multiply: two stages of $0.90$ give $0.81$. For heat engines there is also an upper limit below $1$, set by the temperatures between which they work, which is the content of [Carnot's theorem](../../thermodynamics/second-law/carnot-theorem.md).

## Common mistakes

- **Mixing up power and energy.** "Kilowatts per hour" is almost never what is meant. A $2\unit{kW}$ heater used for $3\unit{h}$ consumes $6\unit{kWh}$.
- **"More power means more work."** It means the same work in less time, or more work in the same time.
- **Using $P = Fv$ with the wrong force.** Name it. At constant velocity the net force has zero power, while the engine and the drag have equal and opposite ones.
- **Mixing average and instantaneous values.** For a constant net force on a body starting from rest, $P = Fv$ grows with time, and the power at the end is twice the average.
- **Forgetting the frame.** Velocity depends on the reference frame, and so does the power of a force.

## Connections

This page builds on [work](work.md) and is the bridge between forces and rates of energy. The power of resisting forces measures how fast mechanical energy is lost, as in the [damped oscillator](../oscillations/damped-oscillator.md). Power supplied at the right rhythm is what builds up a [resonance](../oscillations/resonance.md), and [waves](../mechanical-waves/energy-transport-by-waves.md) carry power from place to place without carrying matter.
