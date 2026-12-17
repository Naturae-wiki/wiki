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
**Power** is the rate at which work is done, or more generally the rate at which energy is transferred or converted.

## Definition

The average power over a time $\Delta t$ is $\bar P = W/\Delta t$. The instantaneous power is

$$
P = \frac{\dd W}{\dd t}
$$

Its SI unit is the **watt**: $1\unit{W} = 1\unit{J/s}$, dimensions $[M][L]^2[T]^{-3}$. An older unit is the horsepower, $1\unit{hp} \approx 746\unit{W}$.

## Power of a force

Since $\dd W = \vec F\cdot\dd\vec r$,

$$
P = \vec F\cdot\vec v
$$

For a given engine power, a vehicle can exert a large force at low speed or a small force at high speed: this is why low gears are used for climbing.

## Energy from power

$$
W = \int_{t_1}^{t_2}P\,\dd t
$$

This is why electricity is billed in kilowatt-hours: $1\unit{kWh} = 1000\unit{W}\cdot3600\unit{s} = 3.6\unit{MJ}$.

## Examples

- **Climbing stairs.** A $70\unit{kg}$ person climbs $3.0\unit{m}$ in $4.0\unit{s}$: $P = mgh/t = 70\cdot9.81\cdot3.0/4.0 \approx 515\unit{W}$ of mechanical power. The muscles, with an efficiency around $25\,\%$, consume about four times as much.
- **Car at constant speed.** At constant velocity the engine's driving force balances drag and rolling resistance. With a total resisting force of $500\unit{N}$ at $25\unit{m/s}$ the power at the wheels is $12.5\unit{kW}$. Since [air drag](../newtonian-dynamics/drag-forces.md) grows as $v^2$, the power to overcome it grows as $v^3$.

## Efficiency

A machine that receives power $P_\text{in}$ and delivers useful power $P_\text{out}$ has efficiency

$$
\eta = \frac{P_\text{out}}{P_\text{in}} \le 1
$$

The rest is dissipated, usually as heat. Electric motors reach $\eta \approx 0.9$; car engines turn about $0.2$ – $0.4$ of the fuel's energy into work. The upper limit for heat engines is set by the [second law of thermodynamics](../../thermodynamics/second-law/carnot-theorem.md).
