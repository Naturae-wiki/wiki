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
aliases: [dinamica del moto circolare, forza centripeta]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A body moving on a circle of radius $r$ with speed $v$ has [centripetal acceleration](../kinematics/uniform-circular-motion.md) $v^2/r$ towards the centre. By Newton's second law, the **net force** on it must have a component towards the centre

$$
F_\text{c} = \frac{m v^2}{r} = m\omega^2 r
$$

## Centripetal force is not a new force

"Centripetal force" is the name of a role, not of a type of force. It is provided by the real forces already acting: the tension of a string, gravity for a satellite, friction for a car on a flat curve, the normal force on a roller-coaster. In a [free-body diagram](free-body-diagrams.md) it never appears as a separate arrow.

## Car on a flat curve

Only [static friction](static-friction.md) can push the car towards the centre, so $m v^2/r \le \mu_s m g$:

$$
v_\text{max} = \sqrt{\mu_s g r}
$$

**Example.** $r = 50\unit{m}$, $\mu_s = 0.8$ (dry asphalt): $v_\text{max} \approx 19.8\unit{m/s} \approx 71\unit{km/h}$. On a wet road with $\mu_s = 0.4$ it drops to $50\unit{km/h}$.

## Banked curve

If the road is tilted by an angle $\theta$, the horizontal component of the normal force can provide the centripetal force even without friction. Vertically $N\cos\theta = mg$, horizontally $N\sin\theta = mv^2/r$, so the ideal speed is

$$
v_0 = \sqrt{g r\tan\theta}
$$

independent of the mass. At other speeds, friction makes up the difference.

![Banked curve: the vertical component of the normal force balances the weight, and its horizontal component provides the centripetal force $mv^2/r$.](../../../figures/mechanics/newtonian-dynamics/banked-curve.svg)

## Conical pendulum

A mass on a string of length $L$ moving in a horizontal circle with the string at angle $\theta$ from the vertical: $T\cos\theta = mg$ and $T\sin\theta = m\omega^2 L\sin\theta$. Hence

$$
\omega^2 = \frac{g}{L\cos\theta}, \qquad T = m\omega^2 L
$$

The period $2\pi\sqrt{L\cos\theta/g}$ tends to that of a [simple pendulum](../oscillations/simple-pendulum.md) for small angles.

## Vertical circle

A ball on a string swung in a vertical circle needs, at the top, $T + mg = mv^2/r$. Since $T \ge 0$, the minimum speed at the top is $v = \sqrt{gr}$. At the bottom $T - mg = mv^2/r$: the string tension is largest there.
