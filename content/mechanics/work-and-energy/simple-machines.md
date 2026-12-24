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
Few people could lift one side of a car by hand, yet a child can raise it with a jack. The jack does not create energy. It lets a small force act over a long distance instead of a large force over a short one: the child turns the handle many times and the car rises by a few centimetres. A **simple machine** is a device of this kind, with no engine inside: a lever, a pulley, a wheel with an axle, an inclined plane, a wedge or a screw. The rule behind all of them is that force can be traded for distance, while their product, the [work](work.md), cannot be increased.

## Mechanical advantage

You push on the machine with an input force $F_\text{in}$ along a distance $d_\text{in}$, and the machine pushes on the load with an output force $F_\text{out}$ along a distance $d_\text{out}$. Forces are in newtons, distances in metres. The **mechanical advantage** is the pure number

$$
\mathrm{MA} = \frac{F_\text{out}}{F_\text{in}} .
$$

Suppose the machine is **ideal**: no friction, parts of negligible weight, nothing that bends and stores energy. If it also runs steadily, its own kinetic energy does not change, so the work it receives equals the work it delivers, $F_\text{in}d_\text{in} = F_\text{out}d_\text{out}$. Hence

$$
\mathrm{MA}_\text{ideal} = \frac{d_\text{in}}{d_\text{out}} .
$$

This is a powerful shortcut. The ideal advantage can be found from geometry alone, by moving the input a little and seeing how far the output moves, with no forces inside the machine to work out. Dividing both distances by the time taken, the speeds are in the same ratio: a machine that multiplies the force by $4$ divides the speed by $4$, and the [power](power.md) is unchanged.

## Lever, wheel and axle

A lever is a rigid bar that turns about a fixed point, the fulcrum. Let the two forces act at right angles to the bar, at distances $\ell_\text{in}$ and $\ell_\text{out}$ from the fulcrum. If the bar turns through a small angle $\dd\theta$, in radians, the two points move by $\ell_\text{in}\,\dd\theta$ and $\ell_\text{out}\,\dd\theta$, so

$$
\mathrm{MA}_\text{ideal} = \frac{\ell_\text{in}}{\ell_\text{out}} .
$$

The balance of [torques](../angular-momentum/torque.md), $F_\text{in}\ell_\text{in} = F_\text{out}\ell_\text{out}$, gives the same result. A wheel of radius $R$ fixed to an axle of radius $r$ is a lever that can keep turning, with $\mathrm{MA} = R/r$.

The advantage can be less than one. If a muscle pulls on the forearm $4\unit{cm}$ from the elbow and the hand holds a weight $35\unit{cm}$ from it, $\mathrm{MA} = 4/35 = 0.11$: to hold $5.0\unit{kg}$, or $49\unit{N}$, the muscle must pull with about $430\unit{N}$, even without counting the weight of the arm. What is gained is distance and speed: the hand moves almost nine times as far as the point where the muscle pulls.

## Worked example: a block and tackle

A single pulley fixed to the ceiling only turns the direction of a rope. A *moving* pulley does more. A light rope running over pulleys without friction has the same [tension](../newtonian-dynamics/tension.md) $T$ along its whole length, and if $n$ strands hold up the load, they carry $nT$. So $\mathrm{MA}_\text{ideal} = n$. The distances agree: to raise the load by $1\unit{m}$, each of the $n$ strands must become $1\unit{m}$ shorter, and the hand draws in $n$ metres.

![Left: a tackle in which four strands hold a 200 kg load. Right: force of the hand against distance for raising it 1 m. Lifting directly and using the ideal tackle give rectangles of different shape but equal area, 1962 J. A real tackle pulled with 600 N adds the dashed strip, 438 J spent on friction.](../../../figures/mechanics/work-and-energy/tackle-force-and-distance.svg)

The tackle in the figure has $n = 4$ and a load of $200\unit{kg}$, whose weight is $1962\unit{N}$. The ideal pull is $1962/4 = 490.5\unit{N}$ over $4\unit{m}$. The area of a rectangle in the graph is a work, and the machine changes its shape but not its area.

A real tackle needs more, say $600\unit{N}$. Then $\mathrm{MA} = 1962/600 = 3.27$ instead of $4$. Raising the load by $1\unit{m}$ takes $600\cdot4 = 2400\unit{J}$, of which $1962\unit{J}$ go into the [potential energy](gravitational-potential-energy-near-the-earth.md) of the load and $438\unit{J}$ are lost, mostly to friction in the pulleys and to bending the rope.

## Efficiency

The **efficiency** compares the work delivered with the work supplied:

$$
\eta = \frac{W_\text{out}}{W_\text{in}} = \frac{F_\text{out}d_\text{out}}{F_\text{in}d_\text{in}} = \frac{\mathrm{MA}}{\mathrm{MA}_\text{ideal}} .
$$

The last step uses $d_\text{in}/d_\text{out} = \mathrm{MA}_\text{ideal}$, which is fixed by geometry and holds with friction too. In the example $\eta = 3.27/4 = 0.82$. An ideal machine has $\eta = 1$; a real one has less.

## Ramp, wedge and screw

A load of weight $mg$ is pushed up a slope of length $L$ and height $h$, inclined at $\theta$, by a force along the slope. The input moves $L$ while the load rises $h$, so

$$
\mathrm{MA}_\text{ideal} = \frac Lh = \frac1{\sin\theta} .
$$

With kinetic friction of coefficient $\mu$, the [inclined plane](../newtonian-dynamics/inclined-plane.md) requires $F = mg\,(\sin\theta + \mu\cos\theta)$. The efficiency becomes

$$
\eta = \frac{mgh}{FL} = \frac{\sin\theta}{\sin\theta + \mu\cos\theta} = \frac1{1 + \mu/\tan\theta} .
$$

Take $\mu = 0.20$. At $30^\circ$ the advantage is $1.49$ instead of $2$, an efficiency of $74\,\%$. At $10^\circ$ it is $2.70$ instead of $5.76$, only $47\,\%$. A gentler ramp needs less force but wastes more work, because the load is dragged further. As $\theta \to 0$ the advantage approaches $1/\mu = 5$, however long the ramp.

A wedge is a ramp that is driven under the load. A screw is a ramp wound round a cylinder: one full turn of a handle of radius $R$ raises the load by the pitch $p$, the spacing of the threads, so $\mathrm{MA}_\text{ideal} = 2\pi R/p$. With $R = 0.30\unit{m}$ and $p = 4.0\unit{mm}$ this is $471$. Friction in the thread makes the real value much smaller.

**Why a jack stays up.** On the ramp, let go of the load. It stays where it is if $\tan\theta \le \mu$ (taking one coefficient for rest and motion), and then the formula gives $\eta \le 1/2$. The friction that holds the load without help is the same friction that eats at least half of the work on the way up. A screw jack that does not sink by itself pays for its safety with a low efficiency.

## Common mistakes

- **"Machines save work."** They reduce the force. With friction the work is larger than in lifting directly.
- **Counting the wrong strands.** Count those that pull on the moving block. A strand that comes down from a fixed pulley to your hand does not hold up the load.
- **Mixing arms and lengths.** For a lever the distances run from the fulcrum, and at right angles to the forces.
- **Forgetting the machine's own weight.** The lower block of a tackle must be lifted as well.
- **Adding advantages.** When one machine drives another, the advantages multiply, and so do the efficiencies: two stages of $4$ give $16$.

## Connections

The page rests on the definition of work. Equating the works for a small displacement of a machine at rest is an early form of the [principle of virtual work](../lagrangian-mechanics/virtual-work-principle.md), which extends the method to any ideal mechanism. The energy lost in real machines is the subject of [work of non-conservative forces](work-of-non-conservative-forces.md).
