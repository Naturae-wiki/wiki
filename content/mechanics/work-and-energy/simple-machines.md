---
id: mechanics/work-and-energy/simple-machines
title: "Simple machines"
summary: "Levers, pulleys and inclined planes as devices that trade force for distance at fixed work."
prerequisites: [mechanics/work-and-energy/work]
tags: [dynamics, energy, work]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.3 \"Simple Machines\": mechanical advantage, levers, pulleys, inclined planes."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Simple Machines: The Pulley\" and \"Simple Machines: The Lever\"."
aliases: [macchine semplici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **simple machine** changes the magnitude or direction of a force. Levers, pulleys, inclined planes, wedges, screws and wheels with axles all work on the same principle: they trade force for distance, while the work stays the same (or decreases because of friction).

## Mechanical advantage

If an input force $F_\text{in}$ produces an output force $F_\text{out}$, the **mechanical advantage** is

$$
\mathrm{MA} = \frac{F_\text{out}}{F_\text{in}}
$$

For an ideal (frictionless, massless) machine, energy conservation requires equal input and output work, $F_\text{in}d_\text{in} = F_\text{out}d_\text{out}$, so

$$
\mathrm{MA}_\text{ideal} = \frac{d_\text{in}}{d_\text{out}}
$$

A large force advantage means the input end must move a correspondingly larger distance. No machine can produce more work than it receives.

## Lever

A rigid bar turning about a fulcrum. For balance, the [torques](../angular-momentum/torque.md) about the fulcrum must cancel: $F_\text{in}\ell_\text{in} = F_\text{out}\ell_\text{out}$, so $\mathrm{MA} = \ell_\text{in}/\ell_\text{out}$, the ratio of the lever arms. Archimedes: "Give me a place to stand and I will move the Earth."

## Pulleys

With an ideal rope, the [tension](../newtonian-dynamics/tension.md) is the same everywhere. A fixed pulley only changes the direction ($\mathrm{MA} = 1$). A block and tackle in which $n$ rope segments support the load has $\mathrm{MA} = n$, and the rope must be pulled $n$ times the distance the load rises.

## Inclined plane

Pushing a load of weight $mg$ up a frictionless slope of length $L$ to height $h$ needs a force $mg\,h/L$: $\mathrm{MA} = L/h = 1/\sin\theta$. Wedges and screws are inclined planes wrapped or moved: a screw with pitch $p$ turned by a handle of radius $R$ has $\mathrm{MA} = 2\pi R/p$, which can exceed 100.

## Efficiency

Real machines lose work to friction. The efficiency is

$$
\eta = \frac{W_\text{out}}{W_\text{in}} = \frac{\mathrm{MA}_\text{actual}}{\mathrm{MA}_\text{ideal}} < 1
$$

**Example.** A block and tackle with four supporting segments lifts a $200\unit{kg}$ load ($1960\unit{N}$) with a pull of $600\unit{N}$. Actual $\mathrm{MA} = 3.27$, ideal $4$, efficiency $82\,\%$. Raising the load by $1\unit{m}$ requires pulling $4\unit{m}$ of rope and doing $2400\unit{J}$ of work, of which $1960\unit{J}$ go into potential energy.
