---
id: mechanics/newtonian-dynamics/dynamics-of-circular-motion
title: "Dynamics of circular motion"
summary: "The net centripetal force required for circular motion, with banked curves and the conical pendulum."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws, mechanics/kinematics/uniform-circular-motion]
tags: [dynamics, circular-motion]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 6.2 \"Uniform Circular Motion\": centripetal force, banked curves."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Uniform Circular Motion\"."
  - title: "Banked turn"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Banked_turn"
    license: "CC-BY-SA-4.0"
    note: "Rated speed independent of mass; direction of friction at the maximum and minimum speeds."
aliases: [dinamica del moto circolare, forza centripeta]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Whirl a ball on a string around your head and you feel the string tug at your hand. Let go, and the ball flies off along the tangent. While it was circling, the string was bending its path all the time; left alone, a body goes straight. The picture to keep in mind is a straight road that is turned a little at every instant: moving on a circle, even at constant speed, takes a steady pull towards the centre. This page finds how large that pull is, and which real forces provide it on a bend, in a swinging pendulum and in a loop.

## The radial equation

A body on a circle of radius $r$, in metres, with speed $v$ has a [centripetal acceleration](../kinematics/uniform-circular-motion.md) $v^2/r$ towards the centre. Let $F_\text{in}$ be the sum of the components towards the centre of all the forces on the body, in newtons. [Newton's second law](newtons-laws.md) along the radius reads

$$
F_\text{in} = \frac{mv^2}{r} = m\omega^2 r ,
$$

where $m$ is the mass and $\omega = v/r$ the angular speed in $\mathrm{rad/s}$. If the speed changes, there is also a [tangential acceleration](../kinematics/non-uniform-circular-motion.md) and a tangential force, but the radial equation stays the same, with $v$ the speed at that instant.

**"Centripetal force" is a role, not a kind of force.** It is the name for this net inward component. The tension of a string, the friction on a tyre, gravity for a satellite or the [normal force](normal-force.md) on a roller-coaster can play the role, alone or together. In a [free-body diagram](free-body-diagrams.md) only these real forces are drawn; $mv^2/r$ belongs on the other side of the equation.

The method follows. Draw the real forces, find the centre of the circle, take one axis towards it, set the net force along that axis equal to $mv^2/r$, and use the other axis for balance. The dimensions agree: $[M][L]^2[T]^{-2}/[L] = [M][L][T]^{-2}$, a force.

## A flat bend

A car takes a level bend of radius $r$. The weight and the normal force are vertical and cancel, $N = mg$. Only [static friction](static-friction.md) is horizontal, so it must supply all of $mv^2/r$. It cannot exceed $\mu_s mg$, hence

$$
\frac{mv^2}{r} \le \mu_s mg \quad\Rightarrow\quad v_\text{max} = \sqrt{\mu_s g r} .
$$

For $r = 50\unit{m}$ and $\mu_s = 0.8$, typical of dry asphalt, this is $19.8\unit{m/s}$, or $71\unit{km/h}$. With $\mu_s = 0.4$ on a wet road it drops to $50\unit{km/h}$. The mass does not matter: a loaded lorry needs more force and has proportionally more grip. The square root means that half the grip still allows $71\,\%$ of the speed, but also that going $10\,\%$ faster needs $21\,\%$ more grip.

## A banked bend

Tilt the road by an angle $\theta$ towards the inside, and the normal force leans inward and can do the job without friction. The centre of the circle is at the same height as the car, so the convenient axes are horizontal and vertical, *not* along the slope:

$$
N\cos\theta = mg, \qquad N\sin\theta = \frac{mv^2}{r} .
$$

Dividing the second by the first removes $N$ and $m$:

$$
\tan\theta = \frac{v_0^2}{gr} \quad\Rightarrow\quad v_0 = \sqrt{gr\tan\theta} .
$$

![Banked curve without friction, seen from behind the car: the vertical component of the normal force balances the weight, and its horizontal component is the net force $mv^2/r$ towards the centre (dashed).](../../../figures/mechanics/newtonian-dynamics/banked-curve.svg)

At this design speed the tyres need no sideways grip. Driving faster, the car tends to slide outward and up, so friction $f$ points down the slope and adds to the inward force. At the limit $f = \mu_s N$ the two equations become $N(\cos\theta - \mu_s\sin\theta) = mg$ and $N(\sin\theta + \mu_s\cos\theta) = mv^2/r$. Dividing again,

$$
v_\text{max} = \sqrt{gr\,\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}} .
$$

Driving slower, friction points up the slope, and the same steps with $\mu_s \to -\mu_s$ give the *lowest* speed without sliding down. There is such a lowest speed only if $\tan\theta > \mu_s$; on a gentler bank the car can even stand still.

**Worked example.** Take $r = 100\unit{m}$, $\theta = 15^\circ$ and a slippery road, $\mu_s = 0.20$. The design speed is $16.2\unit{m/s}$ ($58\unit{km/h}$), the maximum $22.0\unit{m/s}$ ($79\unit{km/h}$) and the minimum $8.0\unit{m/s}$ ($29\unit{km/h}$). The same bend without banking would allow at most $50\unit{km/h}$. As checks, $\theta = 0$ gives back $\sqrt{\mu_s gr}$, and $\mu_s = 0$ gives $v_0$.

## The conical pendulum

A mass on a string of length $L$ circles in a horizontal plane, while the string sweeps out a cone of half-angle $\theta$. The radius is $r = L\sin\theta$. The two real forces are the weight and the [tension](tension.md) $T$:

$$
T\cos\theta = mg, \qquad T\sin\theta = m\omega^2 L\sin\theta .
$$

The second gives $T = m\omega^2L$. Put into the first, $\omega^2 = g/(L\cos\theta)$, and the time for one turn is

$$
t_\text{turn} = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{L\cos\theta}{g}} .
$$

With $L = 1.00\unit{m}$ and $\theta = 30^\circ$ it is $1.87\unit{s}$, and the tension is $mg/\cos30^\circ = 1.15\,mg$. For small angles the time tends to $2\pi\sqrt{L/g} = 2.01\unit{s}$, the period of a [simple pendulum](../oscillations/simple-pendulum.md). For $\theta \to 90^\circ$ it goes to zero and the tension to infinity: the string can never be quite horizontal, because something has to hold up the weight.

![Real forces in two circular motions, with arrows to scale in each. Left: in a conical pendulum the tension and the weight add up to a horizontal net force towards the centre (dashed). Right: a ball on a string in a vertical circle, with the least possible speed at the top. The tension $T$ grows from zero at the top to $6mg$ at the bottom.](../../../figures/mechanics/newtonian-dynamics/circular-motion-forces.svg)

## The vertical circle

Swing a ball on a string in a vertical circle of radius $r$. At the top both forces point down, towards the centre. At the bottom the tension points to the centre and the weight away from it:

$$
T_\text{top} + mg = \frac{mv_\text{top}^2}{r}, \qquad T_\text{bottom} - mg = \frac{mv_\text{bottom}^2}{r} .
$$

A string cannot push, so $T_\text{top} \ge 0$, which requires $v_\text{top} \ge \sqrt{gr}$. At this least speed the weight alone bends the path. Slower than that, gravity bends the path more than the circle requires, and the ball leaves it before reaching the top.

The speed at the bottom follows from the [conservation of energy](../work-and-energy/conservation-of-mechanical-energy.md), since the tension does no work and the height changes by $2r$:

$$
v_\text{bottom}^2 = v_\text{top}^2 + 4gr = 5gr \quad\Rightarrow\quad T_\text{bottom} = mg + 5mg = 6mg .
$$

For $m = 0.20\unit{kg}$ and $r = 0.80\unit{m}$: $v_\text{top} = 2.8\unit{m/s}$, $v_\text{bottom} = 6.3\unit{m/s}$, and the string must withstand $11.8\unit{N}$, although the ball weighs only $2.0\unit{N}$.

## Common mistakes

- **Drawing a centripetal force besides the real ones.** That counts the same thing twice.
- **An outward "centrifugal force" in the ground frame.** Nothing pulls the ball outward; when the string breaks it leaves along the tangent, not along the radius. A [centrifugal force](../kinematics/centrifugal-force.md) appears only in the rotating frame.
- **"At the top the ball is weightless, so no force acts."** The weight still acts there, and is exactly what curves the path.
- **Tilted axes on a banked bend.** The acceleration is horizontal. Setting $N = mg\cos\theta$, as on a static slope, is wrong here: $N = mg/\cos\theta$ without friction.

The model treats the car as a point. Real cars can also tip over, and their weight shifts to the outer wheels.

## Connections

This page builds on [Newton's laws](newtons-laws.md) and [uniform circular motion](../kinematics/uniform-circular-motion.md). With gravity as the inward force it gives [circular orbits](../gravitation-and-central-forces/circular-orbits.md).
