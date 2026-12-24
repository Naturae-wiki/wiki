---
id: mechanics/gravitation-and-central-forces/orbit-equation
title: "Orbit equation"
summary: "The Binet equation for the shape of an orbit under a central force."
prerequisites: [mechanics/gravitation-and-central-forces/effective-potential, mechanics/kinematics/kinematics-in-polar-coordinates]
tags: [dynamics, central-forces, orbits]
aliases: ["equazione dell'orbita", equazione di Binet]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Often we do not care *when* a planet is somewhere, only *what path* it follows. The position as a function of time is awkward: even for gravity there is no simple formula for $r(t)$. The shape $r(\theta)$ is much friendlier. The **orbit equation**, also called the **Binet equation**, comes from throwing the time away and using $u = 1/r$ in place of the distance. For the inverse-square force the result is the equation of a harmonic oscillator pushed by a constant force, which anyone who has studied a mass on a spring can solve. The ellipses of Kepler are, in this disguise, plain cosine waves.

## Statement

A body of mass $m$, in kilograms, moves under a [central force](central-forces.md) $\vec F = f(r)\,\vers r$, with $f$ in newtons, negative for attraction. Its angular momentum $L = mr^2\dot\theta$ is constant and not zero. Let $u(\theta) = 1/r(\theta)$, in $\mathrm{m^{-1}}$, be the inverse distance as a function of the polar angle. Then

$$
\frac{\dd^2u}{\dd\theta^2} + u = -\frac{m}{L^2u^2}\,f\!\left(\frac1u\right) .
$$

It can be read in both directions: given the force, solve for the orbit; given the orbit, differentiate and read off the force.

**Dimensions.** $mf/(L^2u^2)$ has $[M]\cdot[M][L][T]^{-2}\cdot[L]^2/([M]^2[L]^4[T]^{-2}) = [L]^{-1}$, like $u$.

## Derivation

Conservation of $L$ allows us to trade time for angle. Since $\dot\theta = L/(mr^2) = Lu^2/m$, any quantity on the orbit satisfies

$$
\frac{\dd}{\dd t} = \dot\theta\,\frac{\dd}{\dd\theta} = \frac{Lu^2}{m}\,\frac{\dd}{\dd\theta} .
$$

Apply this to $r = 1/u$. The factor $u^2$ cancels, which is the reason for choosing $u$:

$$
\dot r = \frac{Lu^2}{m}\cdot\left(-\frac1{u^2}\frac{\dd u}{\dd\theta}\right) = -\frac Lm\,\frac{\dd u}{\dd\theta} .
$$

Apply it once more:

$$
\ddot r = \frac{Lu^2}{m}\,\frac{\dd}{\dd\theta}\left(-\frac Lm\,\frac{\dd u}{\dd\theta}\right) = -\frac{L^2u^2}{m^2}\,\frac{\dd^2u}{\dd\theta^2} .
$$

The radial acceleration in [polar coordinates](../kinematics/kinematics-in-polar-coordinates.md) is $\ddot r - r\dot\theta^2$, and the second term is $r\dot\theta^2 = \frac1u\cdot\frac{L^2u^4}{m^2} = L^2u^3/m^2$. Newton's law $m(\ddot r - r\dot\theta^2) = f$ becomes

$$
-\frac{L^2u^2}{m}\left(\frac{\dd^2u}{\dd\theta^2} + u\right) = f ,
$$

and dividing by $-L^2u^2/m$ gives the statement.

**Check: no force.** With $f = 0$ the solution is $u = A\cos(\theta - \theta_0)$, that is $r\cos(\theta - \theta_0) = 1/A$. This is a straight line at distance $1/A$ from the origin, as it should be.

## The inverse-square force

For gravity, $f = -GMm/r^2 = -GMm\,u^2$. The $u^2$ cancels and the right-hand side is a constant:

$$
\frac{\dd^2u}{\dd\theta^2} + u = \frac1p, \qquad p = \frac{L^2}{GMm^2} .
$$

The general solution is the constant $1/p$ plus the general solution of the equation with zero on the right, as for any [linear equation of second order](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md). Writing the amplitude as $e/p$ with $e \ge 0$,

$$
u = \frac1p\left[1 + e\cos(\theta - \theta_0)\right] \quad\Longleftrightarrow\quad r(\theta) = \frac{p}{1 + e\cos(\theta - \theta_0)} .
$$

This is a **conic section** with a focus at the centre of force. The length $p$, the *semi-latus rectum*, is set by $L$ alone. The pure numbers $e$ (the *eccentricity*) and $\theta_0$ (the direction of closest approach) are set by the initial conditions. The closest distance is $p/(1 + e)$. For $e < 1$ the farthest is $p/(1 - e)$; for $e \ge 1$ the denominator reaches zero and the body goes to infinity. The classification is in [orbits](orbits.md).

The comparison with a spring explains why the orbit closes. A mass on a spring that also carries a constant load oscillates about a displaced position, at its natural frequency, whatever the amplitude. Here the "displaced position" is the circular orbit $u = 1/p$, the amplitude is $e/p$, and the coefficient $1$ in front of $u$ makes the natural period exactly $2\pi$ in the angle, one full turn. A coefficient slightly different from $1$ would spoil the match.

![Left: inverse distance against angle. For the inverse-square force (solid) it is a cosine wave with period 360°. Adding a small attractive inverse-cube force (dashed) stretches the period, here to 400°. Right: the same solutions as orbits. The solid one closes, with nearest point A and farthest point B; the dashed one returns to its nearest distance only at C, so the ellipse turns.](../../../figures/mechanics/gravitation-and-central-forces/orbit-equation-u-and-r.svg)

For two bodies that both move, use the [two-body problem](two-body-problem.md): $m$ becomes the [reduced mass](reduced-mass.md) $\mu$ and $M$ the total mass, so that the product $GMm$ still equals $Gm_1m_2$.

## Worked example: a badly aimed satellite

An engine stops at $r_0 = 8000\unit{km}$ from the centre of the Earth, with speed $8.00\unit{km/s}$ directed $20^\circ$ above the horizontal. What is the orbit? Take $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$ and measure $\theta$ from this point.

The transverse and radial velocities are $v_\theta = 8000\cos20^\circ = 7518\unit{m/s}$ and $v_r = 8000\sin20^\circ = 2736\unit{m/s}$. Then $L/m = r_0v_\theta = 6.014\times10^{10}\unit{m^2/s}$ and $p = (L/m)^2/(GM_\oplus) = 9.074\times10^6\unit{m}$.

The two initial conditions fix $e$ and $\theta_0$. From $pu(0) = p/r_0$, and from $\dot r = -(L/m)\,\dd u/\dd\theta$ with $\dd u/\dd\theta = (e/p)\sin\theta_0$ at $\theta = 0$,

$$
e\cos\theta_0 = \frac p{r_0} - 1 = 0.134, \qquad e\sin\theta_0 = -\frac{p\,v_r}{L/m} = -0.413 .
$$

Squaring and adding, $e = 0.434$, and the direction of closest approach is $\theta_0 = -72^\circ$: it lies behind the launch point, which makes sense for a body already climbing. The distances are

$$
r_\text{min} = \frac{p}{1 + e} = 6327\unit{km}, \qquad r_\text{max} = \frac{p}{1 - e} = 16\,035\unit{km}.
$$

The Earth's radius is $6371\unit{km}$. The satellite will rise to a great height and then hit the ground before completing a turn. With the same speed aimed horizontally, $r_\text{min}$ would be $8000\unit{km}$ and the orbit would last.

## Backwards: from the orbit to the force

Suppose a body moves on a circle of radius $a$ that passes *through* the centre of force. In polar coordinates $r = 2a\cos\theta$, so $u = \sec\theta/(2a)$. Using $(\sec\theta)'' = 2\sec^3\theta - \sec\theta$,

$$
\frac{\dd^2u}{\dd\theta^2} + u = \frac{2\sec^3\theta}{2a} = \frac{2(2au)^3}{2a} = 8a^2u^3 .
$$

The orbit equation then gives $f = -\frac{L^2u^2}{m}\cdot8a^2u^3 = -8a^2L^2/(mr^5)$: an attraction falling as the fifth power of the distance. The same procedure applied to an ellipse with the force at a focus returns the inverse square.

## A small extra force: turning ellipses

Add a weak inverse-cube attraction $-\beta u^3$ to gravity. The extra term on the right-hand side is $(m\beta/L^2)\,u$; moving it to the left,

$$
\frac{\dd^2u}{\dd\theta^2} + \gamma^2u = \frac1p, \qquad \gamma^2 = 1 - \frac{m\beta}{L^2} .
$$

If $\gamma^2 > 0$, the inverse distance now oscillates as $\cos\gamma(\theta - \theta_0)$ and repeats after $360^\circ/\gamma$. For $\gamma = 0.9$ that is $400^\circ$: each closest approach is $40^\circ$ further on, as in the figure. This is the simplest model of **precession**. General relativity adds a different small term, of fourth power in $1/r$, with the same kind of effect: $0.1''$ per turn for Mercury, or $43''$ per century.

If the inverse cube is strong enough that $\gamma^2 \le 0$, the solutions are no longer oscillating, and the body can spiral into the centre. With the inverse cube alone the curves are known as *Cotes's spirals*.

## Common mistakes

- **Using it for $L = 0$.** The motion is then along a radius, $\theta$ does not change and cannot serve as the variable.
- **Losing the sign of $f$.** An attraction has $f < 0$, which makes the right-hand side positive.
- **Expecting times.** The equation gives the shape. Times follow afterwards from $\dd t = (mr^2/L)\,\dd\theta$, the area law of [Kepler](keplers-laws.md).
- **Putting the centre of the ellipse at the origin.** The angle $\theta$ is measured at the focus, where the force is centred.

## Connections

The [effective potential](effective-potential.md) tells between which distances the body moves; the orbit equation fills in the curve. The eccentricity is linked to the energy in [orbital energy](orbital-energy.md), and the absence of precession for a pure inverse square has a deeper reason in the [Runge–Lenz vector](runge-lenz-vector.md).
