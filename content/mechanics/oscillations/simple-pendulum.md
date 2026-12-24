---
id: mechanics/oscillations/simple-pendulum
title: "Simple pendulum"
summary: "The pendulum for small amplitudes: period 2 pi sqrt(l/g) and its independence of mass."
prerequisites: [mechanics/oscillations/harmonic-oscillator, mechanics/newtonian-dynamics/weight]
tags: [oscillations, pendulum, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Period is approximately independent of amplitude, if the amplitude is small.\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\": the simple pendulum."
aliases: [pendolo semplice]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hang a small heavy object from a long light string, push it gently and time it. A heavier object takes the same time to swing. A slightly wider swing takes, very nearly, the same time too. Only a longer string slows it down. The **simple pendulum** is the idealization behind these facts: a point mass $m$ on a massless, inextensible string of length $L$, swinging in a vertical plane without friction. For small swings it is a harmonic oscillator, with a period fixed by $L$ and the acceleration of gravity $g$ alone.

## The restoring force

Let $\theta$ be the angle between the string and the vertical, in radians, positive to one side. Two forces act on the bob: its [weight](../newtonian-dynamics/weight.md) $mg$, downwards, and the tension of the string, which points to the pivot. The tension is perpendicular to the motion, so it cannot speed the bob up or slow it down. What does so is the component of the weight along the arc, of size $mg\sin\theta$ and always directed back to the lowest point.

![Simple pendulum: the component $mg\sin\theta$ of gravity along the arc pulls the bob back towards the vertical.](../../../figures/mechanics/oscillations/simple-pendulum.svg)

The distance along the arc from the lowest point is $s = L\theta$, so the acceleration along the arc is $L\ddot\theta$. Newton's second law in that direction reads $mL\ddot\theta = -mg\sin\theta$. Dividing by $mL$,

$$
\ddot\theta = -\frac gL\sin\theta .
$$

The [angular momentum theorem](../angular-momentum/angular-momentum-theorem.md) gives the same result: about the pivot the angular momentum is $mL^2\dot\theta$ and the torque of gravity is $-mgL\sin\theta$, while the tension has none.

The mass has cancelled. It appears once as inertia and once as weight, and these are equal ([inertial and gravitational mass](../newtonian-dynamics/inertial-and-gravitational-mass.md)). Comparing pendulums with bobs of different materials is therefore a test of that equality.

## Small swings

The equation is not yet that of a harmonic oscillator, because $\sin\theta$ is not proportional to $\theta$. But the series $\sin\theta = \theta - \theta^3/6 + \dots$ shows that the two nearly agree when $\theta$ is small. Replacing $\sin\theta$ by $\theta$,

$$
\ddot\theta = -\omega_0^2\,\theta, \qquad \omega_0 = \sqrt{\frac gL}, \qquad T = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac Lg} .
$$

This is the [harmonic oscillator](harmonic-oscillator.md), so the motion is $\theta(t) = \theta_0\cos(\omega_0 t + \varphi)$, with $\theta_0$ the angular amplitude and $\varphi$ a phase fixed by the start. Here $\omega_0$ is the angular frequency of the swing, in $\mathrm{rad/s}$; it is not the angular velocity $\dot\theta$ of the string, which changes from moment to moment.

- **The period does not depend on the amplitude**, as long as it is small. Galileo noticed this *isochronism*, and it became the basis of pendulum clocks.
- **The period grows as the square root of the length.** Doubling the period takes a string four times as long.
- A **seconds pendulum**, which takes $1\unit{s}$ to swing from one side to the other and so has $T = 2\unit{s}$, has length $L = g/\pi^2 = 0.994\unit{m}$ for $g = 9.81\unit{m/s^2}$.

## How good is the approximation?

The left panel of the figure compares $\theta$ with $\sin\theta$. The linear formula overestimates the restoring force, by a fraction of about $\theta^2/6$. The real force is weaker, so the real period is **longer**. The first correction is

$$
T \approx 2\pi\sqrt{\frac Lg}\left(1 + \frac{\theta_0^2}{16}\right),
$$

derived, together with the exact result, in [large-amplitude pendulum](large-amplitude-pendulum.md).

| Amplitude $\theta_0$ | Force overestimated at $\theta_0$ | Exact increase of the period |
|---|---|---|
| $5^\circ$ | $0.13\,\%$ | $0.05\,\%$ |
| $10^\circ$ | $0.51\,\%$ | $0.19\,\%$ |
| $30^\circ$ | $4.7\,\%$ | $1.7\,\%$ |
| $60^\circ$ | $21\,\%$ | $7.3\,\%$ |

The period suffers less than the force, mainly because it depends only on the square root of the force, and also because the error is smaller at all the other angles of the swing.

![Left: the restoring force divided by the weight, $\sin\theta$ (solid), and its small-angle replacement $\theta$ in radians (dashed). Right: the tension divided by the weight during a swing of amplitude 60 degrees (solid), compared with its value for a bob held at rest at the same angle (dashed). The two agree only at the turning points.](../../../figures/mechanics/oscillations/pendulum-small-angle-and-tension.svg)

## Worked example: measuring g

Solving the period formula for $g$ gives $g = 4\pi^2L/T^2$: a ruler and a stopwatch measure gravity.

A bob hangs with $L = 1.200\unit{m}$ from pivot to centre of the bob, and $20$ full oscillations take $43.95\unit{s}$. Then $T = 43.95/20 = 2.1975\unit{s}$ and

$$
g = \frac{4\pi^2\cdot1.200}{2.1975^2} = \frac{47.374}{4.8290} = 9.81\unit{m/s^2} .
$$

**How sure is it?** Because $T$ is squared, its relative error counts twice. An error of $1\unit{mm}$ in $L$ is $0.08\,\%$. An error of $0.1\unit{s}$ in the total time is $0.23\,\%$, which contributes $0.46\,\%$ to $g$, or $0.045\unit{m/s^2}$. Timing is the weak point, and counting many oscillations divides the error of the hand on the stopwatch.

**Does the amplitude matter?** If the swings had an amplitude of $10^\circ$, the measured period would be $0.19\,\%$ longer than the small-angle one, and this formula would give a $g$ that is $0.38\,\%$ too small. For careful work, keep the swing within a few degrees or correct for it.

Measured with precision, $g$ varies slightly from place to place, and geophysicists use the variations to map density under the ground. On the Moon, where $g = 1.62\unit{m/s^2}$, the same pendulum would take $5.41\unit{s}$ per oscillation.

## The tension

The string does more than balance the weight: it also has to bend the path of the bob into a circle. At angle $\theta$ and speed $v$, the net force towards the pivot must be $mv^2/L$, so with $T_\text{s}$ the tension (not the period),

$$
T_\text{s} - mg\cos\theta = \frac{mv^2}{L} .
$$

Energy conservation gives the speed. Released from rest at $\theta_0$, the bob has fallen a height $L(\cos\theta - \cos\theta_0)$, so $v^2 = 2gL(\cos\theta - \cos\theta_0)$ and

$$
T_\text{s} = mg\left(3\cos\theta - 2\cos\theta_0\right) .
$$

This holds at any amplitude below $90^\circ$, with no small-angle approximation. It is largest at the bottom, $mg(3 - 2\cos\theta_0)$, and smallest at the turning points, $mg\cos\theta_0$. For $\theta_0 = 60^\circ$ the tension runs from half the weight to twice the weight, as in the right panel of the figure. For $\theta_0 \to 0$ it is $mg$, the value for a bob at rest.

## Checks and common mistakes

- **Dimensions.** $[L/g] = [L]/([L][T]^{-2}) = [T]^2$, so $\sqrt{L/g}$ is a time. No other combination of $L$, $g$ and $m$ is: dimensions alone exclude the mass.
- **No gravity.** For $g \to 0$ the period becomes infinite. In free fall a pendulum does not swing.
- **Degrees.** $\sin\theta \approx \theta$ holds only in radians.
- **Length to the wrong point.** $L$ runs to the centre of the bob, not to the end of the string.
- **Half a period.** One swing from side to side is $T/2$. Count returns to the same point *in the same direction*.
- **Tension equal to $mg\cos\theta$.** True for a bob held at rest, and at the turning points only.

## Limits and connections

The bob of a real pendulum has a size and its string has a mass, so it is a rigid body whose period depends on how the mass is distributed ([physical pendulum](physical-pendulum.md)). For a ball of radius $2\unit{cm}$ on the string of the example the correction to the period is only $0.006\,\%$. Air drag and friction at the pivot slowly shrink the swing ([damped oscillator](damped-oscillator.md)); in a clock, an escapement gives the lost energy back at each swing. Over many hours the plane of the swing also turns, because the Earth does ([Foucault pendulum](../kinematics/foucault-pendulum.md)).
